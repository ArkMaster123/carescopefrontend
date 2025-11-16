"""API client for external Care Homes API."""
import requests
from django.conf import settings
from typing import Dict, List, Optional, Any
import logging

logger = logging.getLogger(__name__)


class CareHomesAPIClient:
    """Client for accessing external Care Homes API."""

    def __init__(self):
        """Initialize API client with base URL and key from settings."""
        self.base_url = settings.CARE_HOMES_API_BASE
        self.api_key = settings.CARE_HOMES_API_KEY
        self.headers = {
            "apikey": self.api_key,
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Prefer": "return=representation",
        }

    def _make_request(
        self, endpoint: str, method: str = "GET", params: Optional[Dict] = None, data: Optional[Dict] = None
    ) -> Optional[Dict]:
        """Make HTTP request to API endpoint."""
        if not self.base_url or not self.api_key:
            logger.warning("CARE_HOMES_API_BASE or CARE_HOMES_API_KEY not configured")
            return None

        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        
        try:
            response = requests.request(
                method=method,
                url=url,
                headers=self.headers,
                params=params,
                json=data,
                timeout=10,
            )
            response.raise_for_status()
            return response.json() if response.content else None
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {e}")
            return None

    def get_care_homes(
        self, 
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        filters: Optional[Dict[str, Any]] = None,
        select: Optional[str] = "*"
    ) -> List[Dict]:
        """Get care homes from API."""
        params = {"select": select}
        if limit:
            params["limit"] = limit
        if offset:
            params["offset"] = offset
        
        # Add filters as query parameters
        if filters:
            params.update(filters)
        
        result = self._make_request("rest/v1/care_homes", params=params)
        return result if isinstance(result, list) else []

    def get_care_home(self, care_home_id: int) -> Optional[Dict]:
        """Get single care home by ID."""
        result = self._make_request(f"rest/v1/care_homes?id=eq.{care_home_id}&select=*")
        if isinstance(result, list) and result:
            return result[0]
        return None

    def get_regions(self) -> List[Dict]:
        """Get all regions from API."""
        result = self._make_request("rest/v1/regions?select=*")
        return result if isinstance(result, list) else []

    def get_counties(self, region_id: Optional[int] = None) -> List[Dict]:
        """Get counties from API, optionally filtered by region."""
        endpoint = "rest/v1/counties?select=*"
        if region_id:
            endpoint = f"rest/v1/counties?region_id=eq.{region_id}&select=*"
        result = self._make_request(endpoint)
        return result if isinstance(result, list) else []

    def get_towns(self, county_id: Optional[int] = None) -> List[Dict]:
        """Get towns from API, optionally filtered by county."""
        endpoint = "rest/v1/towns?select=*"
        if county_id:
            endpoint = f"rest/v1/towns?county_id=eq.{county_id}&select=*"
        result = self._make_request(endpoint)
        return result if isinstance(result, list) else []

    def search_care_homes(self, query: str) -> List[Dict]:
        """Search care homes by query string."""
        params = {
            "select": "*",
            "or": f"(name.ilike.*{query}*,address.ilike.*{query}*)",
        }
        result = self._make_request("rest/v1/care_homes", params=params)
        return result if isinstance(result, list) else []


# Singleton instance
api_client = CareHomesAPIClient()

