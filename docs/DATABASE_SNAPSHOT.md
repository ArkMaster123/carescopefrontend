# Production Database Snapshot Summary

**Date**: February 10, 2025  
**Database**: Production PostgreSQL (connection details stored securely in environment variables)  
**Connection**: READ-ONLY via environment variable configuration

---

## 🏠 Care Homes Overview

### Total Records
- **Total Care Homes**: **14,755**

### CQC Ratings Breakdown
| Rating | Count | Percentage |
|--------|-------|------------|
| **Good** | 10,914 | 74.0% |
| **Requires improvement** | 2,099 | 14.2% |
| **Not Rated** | 984 | 6.7% |
| **Outstanding** | 629 | 4.3% |
| **Inadequate** | 126 | 0.9% |
| **Insufficient evidence to rate** | 2 | <0.1% |
| **Not applicable** | 1 | <0.1% |

### Quality Highlights
- ✅ **11,543 care homes** with "Good" or "Outstanding" ratings (78.3%)
- ⭐ **629 Outstanding** care homes (4.3% of total)
- 📊 **10,914 Good** rated care homes (74.0% of total)

---

## 📋 Database Schema

### Main Table: `care_homes`
- **82 columns** total with comprehensive data
- **Key Identity Fields**:
  - `id` (uuid), `name`, `address`, `postcode`
  - `cqc_location_id`, `cqc_provider_id`
  - `care_group_id`, `provider_name`, `company_name`

- **Contact Information**:
  - `phone`, `email`, `email_addresses`, `website`
  - `has_phone`, `has_email` (boolean flags)
  - `contact_data` (jsonb), `contact_names_data` (jsonb)

- **CQC & Ratings**:
  - `cqc_rating`, `cqc_rating_score`
  - `last_inspection_date`, `next_inspection_date`
  - Service information: `care_type`, `services` (array), `specialties` (array)

- **Capacity & Operations**:
  - `beds` (integer), `occupancy_rate`, `staff_count`, `staff_ratio`, `staff_turnover`

- **Financial Data**:
  - `annual_revenue`, `annual_profit`, `profit_margin`
  - `debt_ratio`, `cash_flow`, `liquidity_ratio`
  - `average_weekly_fee`, `market_share`

- **Location & Geography**:
  - `latitude`, `longitude`
  - `geographic_area_id`
  - `region`, `local_authority`
  - `location_score`

- **Scoring & Risk Assessment**:
  - `operational_health_score`, `financial_health_score`, `market_position_score`
  - `overall_score`
  - `financial_risk_score`, `operational_risk_score`, `market_risk_score`, `total_risk_score`
  - `risk_level`, `risk_trend`
  - Age/Family/Property/Contact/Scale scores

- **Directors & Ownership**:
  - `directors_data` (jsonb), `director_count`, `over_60_directors`
  - `director_ages`, `director_ages_data` (jsonb), `min_director_age`, `max_director_age`, `avg_director_age`
  - `ownership_type`, `group_size_category`, `sector_type`

- **Additional Data**:
  - `companies_house_data` (jsonb)
  - `specialisms_services`, `service_types`
  - `detailed_info`
  - `source_database`, `original_record_id`

- **Audit Fields**:
  - `created_at`, `updated_at`

### Related Tables
- `cqc_care_homes` - CQC data integration
- `care_groups` - Care home groups/chains
- `care_home_applications` - Application tracking
- Location tables: Regions, Counties, Towns (via geography taxonomy)

---

## ⭐ Top Quality Care Homes Sample

### Outstanding Rated Examples (Top 15)
1. **128 Beech Hill** (Outstanding) - Haywards Heath, West Sussex - Voyage 1 Limited
2. **1 & 2 Hedgerows** (Outstanding) - Staplehurst, Kent - Kent County Council
3. **22 Abbey Drive (West)** (Outstanding) - Grimsby, Humberside - Linkage Community Trust
4. **22 Levick Court** (Outstanding) - Middlesbrough, Cleveland - 43 beds - Middlesbrough Borough Council
5. **23 Cecil Road** (Outstanding) - Dronfield, Derbyshire - Voyage 1 Limited
6. **2a Court Road** (Outstanding) - Kingswood, Bristol - Milestones Trust
7. **3-4 Priors Court Cottages** (Outstanding) - Thatcham, Berkshire - Prior's Court Foundation
8. **3L Care Limited** (Outstanding) - Winsford, Cheshire - 3L Care Limited
9. **50 Vassall Road** (Outstanding) - Fishponds, Bristol - Milestones Trust
10. **5 Horse Leaze** (Outstanding) - Beckton, London - Ambient Support Limited
11. **Abbey House** (Outstanding) - Grimsby, Humberside - Linkage Community Trust
12. **Abbotswood Court** (Outstanding) - Romsey, Hampshire - 63 beds - Hartwood Care (4) Limited
13. **Acer Court Care Home** (Outstanding) - Nuthall, Nottinghamshire - Avery Homes Nuthall Limited
14. **Acorn House** (Outstanding) - Purley-on-Thames, Berkshire - Purley Park Trust Limited
15. **Active Support Clifton Ltd** (Outstanding) - Clifton, Shefford - 6 beds - Active Support Clifton Ltd

### Outstanding Care Homes by Region
| Region | Count |
|--------|-------|
| **South East** | 145 |
| **South West** | 118 |
| **East** | 75 |
| **North West** | 65 |
| **East Midlands** | 61 |
| **Yorkshire & Humberside** | 55 |
| **West Midlands** | 39 |
| **North East** | 39 |
| **London** | 32 |

---

## 🔍 Database Tables (52 total)

### Core Tables
- `care_homes` - Main care homes directory
- `care_groups` - Care home groups/chains
- `care_home_applications` - Application tracking

### CQC Integration
- `cqc_care_homes` - CQC care homes data
- `cqc_care_groups` - CQC care groups
- `cqcdata_*` - CQC data management tables

### Location & Geography
- `geographic_taxonomy` - Location hierarchy
- `authority_taxonomy` - Authority classification
- `geocoding_cache`, `geocoding_audit` - Geocoding data

### Market Intelligence
- `market_intelligence` - Market analysis data
- `planning_applications`, `planning_apps` - Planning data
- `development_projects` - Development tracking
- `builder_companies`, `construction_companies` - Industry data

### CRM & Contacts
- `decision_makers` - Contact management
- `decision_makers_source` - Source tracking
- `user_data` - User information

### Support Tables
- `address_matches` - Address matching
- `homecare_agencies`, `homecare_groups` - Homecare data
- Django standard tables (auth, content types, sessions, migrations)

---

## 📊 Data Quality Notes

### Field Coverage (Top Quality Care Homes)
For Outstanding & Good rated care homes (11,543 total):
- **Phone**: 11,261/11,543 (97.6% coverage)
- **Email**: 11,543/11,543 (100.0% coverage - using has_email flag)
- **Website**: 7,259/11,543 (62.9% coverage)

### Data Richness
- Comprehensive financial metrics (revenue, profit, cash flow)
- Risk scoring across financial, operational, and market dimensions
- Director and ownership information with age demographics
- Location coordinates (latitude/longitude) for mapping
- Operational metrics (beds, occupancy, staff ratios)
- CQC inspection dates and next inspection tracking

### Active vs Inactive
- Active status field available for filtering
- Featured flag for highlighting premium properties

---

## 🚀 Next Steps for Django Integration

1. **Connect Django to Production DB** (read-only)
   - Use environment variable for database connection string
   - Ensure SSL mode enabled
   - Set up read-only user if needed

2. **Map Django Models to Existing Schema**
   - Align `CareHome` model with `care_homes` table structure
   - Map location relationships (town/county/region)
   - Integrate CQC data if needed

3. **Create API Client**
   - Direct database queries for care homes data
   - Filter by CQC rating, location, active status
   - Support pagination for large result sets

4. **Update Views to Use Production Data**
   - Replace mock/local data with production queries
   - Implement caching for frequently accessed data
   - Add search and filtering capabilities

---

## ⚠️ Important Notes

- **READ-ONLY Access**: Database connection is read-only
- **No Modifications**: Do not attempt to write/update production data
- **Large Dataset**: 14,755 care homes - implement pagination
- **Real-time Data**: Data may change - consider caching strategy
- **SSL Required**: Connection requires SSL (`sslmode=require`)

---

## 📝 Usage Example

```python
# In Django settings
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'OPTIONS': {
            'options': '-c default_transaction_isolation=read committed'
        },
        # Use dj_database_url to parse database connection from environment variable
    }
}
```

```python
# In views (read-only queries)
from django.db import connection

def get_care_homes():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, name, address, cqc_rating, phone, email, website
            FROM care_homes
            WHERE is_active = true AND cqc_rating IN ('Good', 'Outstanding')
            ORDER BY 
                CASE cqc_rating 
                    WHEN 'Outstanding' THEN 1 
                    WHEN 'Good' THEN 2 
                END
            LIMIT 20;
        """)
        return cursor.fetchall()
```

