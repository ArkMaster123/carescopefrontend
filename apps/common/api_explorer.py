"""Script to explore and summarize the external Care Homes API structure."""
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")
django.setup()

from django.conf import settings
from apps.common.api_client import CareHomesAPIClient
import json

def explore_api():
    """Explore the API and generate a summary."""
    client = CareHomesAPIClient()
    
    print("=" * 80)
    print("EXTERNAL CARE HOMES API EXPLORATION")
    print("=" * 80)
    print(f"\nBase URL: {client.base_url}")
    print(f"API Key: {client.api_key[:20]}...")
    print("\n" + "-" * 80)
    
    summary = {
        "base_url": client.base_url,
        "endpoints": {}
    }
    
    # Test various endpoints
    endpoints_to_test = [
        ("care_homes", "rest/v1/care_homes"),
        ("regions", "rest/v1/regions"),
        ("counties", "rest/v1/counties"),
        ("towns", "rest/v1/towns"),
        ("service_types", "rest/v1/service_types"),
    ]
    
    for name, endpoint in endpoints_to_test:
        print(f"\n📋 Testing endpoint: {endpoint}")
        try:
            data = client._make_request(endpoint, params={"select": "*", "limit": 3})
            
            if data is None:
                print(f"   ❌ No data returned")
                summary["endpoints"][name] = {"status": "empty", "sample": None}
            elif isinstance(data, list):
                count = len(data)
                print(f"   ✅ Found {count} record(s)")
                
                if count > 0:
                    sample = data[0]
                    fields = list(sample.keys()) if isinstance(sample, dict) else []
                    print(f"   📝 Fields: {', '.join(fields[:10])}{'...' if len(fields) > 10 else ''}")
                    summary["endpoints"][name] = {
                        "status": "success",
                        "count": count,
                        "fields": fields,
                        "sample": sample
                    }
                else:
                    summary["endpoints"][name] = {"status": "empty_list", "fields": []}
            else:
                print(f"   ✅ Received data (non-list format)")
                summary["endpoints"][name] = {
                    "status": "success",
                    "type": type(data).__name__,
                    "sample": data
                }
                
        except Exception as e:
            print(f"   ❌ Error: {str(e)}")
            summary["endpoints"][name] = {"status": "error", "error": str(e)}
    
    # Try to get full schema of care_homes
    print("\n" + "-" * 80)
    print("\n🔍 Detailed Care Homes Schema:")
    print("-" * 80)
    care_homes = client.get_care_homes(limit=1)
    if care_homes:
        sample = care_homes[0]
        print(json.dumps(sample, indent=2, default=str))
        summary["care_homes_schema"] = sample
    
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(json.dumps(summary, indent=2, default=str))
    
    return summary

if __name__ == "__main__":
    explore_api()

