# External Care Homes API Summary

## Configuration

- **Base URL**: `https://carehomeapi.165.140.118.234.sslip.io`
- **Authentication**: Bearer token via `apikey` header and `Authorization: Bearer` header
- **API Key**: Configured in `.env` as `CARE_HOMES_API_KEY`

## API Client

Located at: `apps/common/api_client.py`

The `CareHomesAPIClient` class provides a read-only interface to the external API with the following methods:

- `get_care_homes(limit, offset, filters, select)` - Get list of care homes
- `get_care_home(care_home_id)` - Get single care home by ID
- `get_regions()` - Get all regions
- `get_counties(region_id)` - Get counties, optionally filtered by region
- `get_towns(county_id)` - Get towns, optionally filtered by county
- `search_care_homes(query)` - Search care homes by query string

## Expected Endpoint Structure

Based on Supabase/PostgREST API conventions:

- `GET /rest/v1/care_homes?select=*&limit=10`
- `GET /rest/v1/regions?select=*`
- `GET /rest/v1/counties?select=*`
- `GET /rest/v1/towns?select=*`

## Current Status

⚠️ **Note**: All API endpoints are currently returning `404 Not Found` responses. This suggests:

1. The endpoint paths may be different than expected
2. The base URL structure may need adjustment
3. Additional headers or authentication may be required
4. The API may not be fully deployed/accessible

## Next Steps

1. Verify the correct API endpoint paths with the API provider
2. Test authentication headers and ensure API key is valid
3. Update endpoint paths in `apps/common/api_client.py` once confirmed
4. Update Django views to use the API client instead of local database queries

## Django Integration

Once the API endpoints are confirmed and working:

### Views to Update

- `apps/care_homes/views.py`:
  - `CareHomeListView` - Use `api_client.get_care_homes()`
  - `CareHomeDetailView` - Use `api_client.get_care_home()`
  - `FeaturedCareHomesView` - Use `api_client.get_care_homes(filters={'featured': True})`

- `apps/locations/views.py`:
  - `RegionListView` - Use `api_client.get_regions()`
  - `CountyListView` - Use `api_client.get_counties()`
  - `TownListView` - Use `api_client.get_towns()`

### Benefits

- **Read-only access**: No database writes needed
- **Real-time data**: Always fetches latest data from source
- **Separate concerns**: API layer separated from Django ORM
- **Scalability**: External API handles data management

