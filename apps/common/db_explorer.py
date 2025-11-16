"""Script to explore the production database and summarize care homes data."""
import os
import sys
from decouple import config
import psycopg2
from psycopg2.extras import RealDictCursor
import json
from collections import defaultdict

def explore_database():
    """Connect to production database and explore care homes data."""
    db_url = config('DATABASE_PROD', default=None)
    
    if not db_url:
        print("❌ DATABASE_PROD not found in .env")
        return
    
    print("=" * 80)
    print("PRODUCTION DATABASE EXPLORATION")
    print("=" * 80)
    print(f"\n📊 Connecting to: {db_url.split('@')[1] if '@' in db_url else 'database'}")
    
    try:
        # Connect to database
        conn = psycopg2.connect(db_url)
        conn.set_session(readonly=True)  # Ensure read-only access
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        print("✅ Connected successfully!\n")
        
        # 1. List all tables
        print("-" * 80)
        print("📋 DATABASE TABLES")
        print("-" * 80)
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            ORDER BY table_name;
        """)
        tables = [row['table_name'] for row in cur.fetchall()]
        for table in tables:
            print(f"  • {table}")
        
        # 2. Get care homes table schema
        print("\n" + "-" * 80)
        print("🏠 CARE HOMES TABLE SCHEMA")
        print("-" * 80)
        cur.execute("""
            SELECT column_name, data_type, character_maximum_length, is_nullable
            FROM information_schema.columns
            WHERE table_name = 'care_homes_carehome'
            ORDER BY ordinal_position;
        """)
        care_homes_columns = cur.fetchall()
        if care_homes_columns:
            for col in care_homes_columns:
                max_len = f"({col['character_maximum_length']})" if col['character_maximum_length'] else ""
                nullable = "NULL" if col['is_nullable'] == 'YES' else "NOT NULL"
                print(f"  • {col['column_name']}: {col['data_type']}{max_len} {nullable}")
        else:
            # Try alternative table names
            for table_name in ['care_homes', 'carehomes', 'homes']:
                cur.execute(f"""
                    SELECT column_name, data_type
                    FROM information_schema.columns
                    WHERE table_name = '{table_name}'
                    LIMIT 1;
                """)
                if cur.fetchone():
                    print(f"  ℹ️  Table might be named: {table_name}")
                    break
        
        # 3. Count care homes
        print("\n" + "-" * 80)
        print("📊 CARE HOMES STATISTICS")
        print("-" * 80)
        
        # Find care homes table
        care_homes_table = None
        for table_name in ['care_homes', 'care_homes_carehome', 'carehomes']:
            try:
                cur.execute(f"""
                    SELECT EXISTS (
                        SELECT FROM information_schema.tables 
                        WHERE table_name = '{table_name}'
                    );
                """)
                if cur.fetchone()['exists']:
                    care_homes_table = table_name
                    break
            except:
                conn.rollback()
                continue
        
        total = 0
        if care_homes_table:
            try:
                # Total count
                cur.execute(f"SELECT COUNT(*) as total FROM {care_homes_table};")
                total = cur.fetchone()['total']
                print(f"  Total care homes: {total:,}")
                
                # Active vs inactive
                try:
                    cur.execute(f"SELECT COUNT(*) as count FROM {care_homes_table} WHERE is_active = true;")
                    active = cur.fetchone()['count']
                    print(f"  Active: {active:,}")
                    print(f"  Inactive: {total - active:,}")
                except Exception as e:
                    conn.rollback()
                
                # Featured
                try:
                    cur.execute(f"SELECT COUNT(*) as count FROM {care_homes_table} WHERE featured = true;")
                    featured = cur.fetchone()['count']
                    print(f"  Featured: {featured:,}")
                except Exception as e:
                    conn.rollback()
                
                # By CQC rating
                try:
                    cur.execute(f"""
                        SELECT cqc_rating, COUNT(*) as count
                        FROM {care_homes_table}
                        GROUP BY cqc_rating
                        ORDER BY count DESC;
                    """)
                    ratings = cur.fetchall()
                    if ratings:
                        print(f"\n  📈 By CQC Rating:")
                        for rating in ratings:
                            print(f"    • {rating['cqc_rating']}: {rating['count']:,}")
                except Exception as e:
                    conn.rollback()
                
                # By town
                try:
                    cur.execute(f"""
                        SELECT COUNT(DISTINCT town_id) as towns_count
                        FROM {care_homes_table}
                        WHERE town_id IS NOT NULL;
                    """)
                    towns = cur.fetchone()['towns_count']
                    print(f"\n  🏘️  Unique towns: {towns:,}")
                except Exception as e:
                    conn.rollback()
            except Exception as e:
                conn.rollback()
                print(f"  ⚠️  Error getting stats: {e}")
        
        # 4. Sample care homes data
        print("\n" + "-" * 80)
        print("📝 SAMPLE CARE HOMES DATA (first 5 records)")
        print("-" * 80)
        
        samples = []
        if care_homes_table:
            try:
                # Get column names first
                cur.execute(f"""
                    SELECT column_name 
                    FROM information_schema.columns
                    WHERE table_name = '{care_homes_table}'
                    ORDER BY ordinal_position;
                """)
                columns = [row['column_name'] for row in cur.fetchall()]
                
                # Select specific columns
                key_columns = ['id', 'name', 'address', 'cqc_rating', 'is_active', 'featured', 'phone', 'email', 'website']
                select_cols = [col for col in key_columns if col in columns]
                if not select_cols:
                    select_cols = columns[:10]  # Fallback to first 10
                
                cur.execute(f"""
                    SELECT {', '.join(select_cols)}
                    FROM {care_homes_table}
                    LIMIT 5;
                """)
                samples = cur.fetchall()
                
                if samples:
                    sample = samples[0]
                    print(f"\n  Fields ({len(columns)} total): {', '.join(list(sample.keys())[:15])}{'...' if len(sample.keys()) > 15 else ''}\n")
                    
                    for i, home in enumerate(samples, 1):
                        print(f"  {i}. {home.get('name', 'N/A')}")
                        if 'address' in home and home.get('address'):
                            addr = str(home['address'])
                            addr = addr[:60] + '...' if len(addr) > 60 else addr
                            print(f"     Address: {addr}")
                        if 'cqc_rating' in home and home.get('cqc_rating'):
                            print(f"     CQC Rating: {home['cqc_rating']}")
                        if 'is_active' in home:
                            print(f"     Active: {home['is_active']}")
                        if 'featured' in home:
                            print(f"     Featured: {home['featured']}")
                        print()
            except Exception as e:
                conn.rollback()
                print(f"  ⚠️  Error getting samples: {e}")
        
        # 5. Related tables (regions, counties, towns)
        print("-" * 80)
        print("🗺️  LOCATION DATA")
        print("-" * 80)
        
        location_tables = {
            'regions': ['locations_region', 'regions', 'region'],
            'counties': ['locations_county', 'counties', 'county'],
            'towns': ['locations_town', 'towns', 'town'],
        }
        
        for loc_type, table_names in location_tables.items():
            for table_name in table_names:
                try:
                    cur.execute(f"SELECT COUNT(*) as count FROM {table_name};")
                    result = cur.fetchone()
                    if result:
                        count = result['count']
                        print(f"  {loc_type.capitalize()}: {count:,} ({table_name})")
                        
                        # Get sample
                        cur.execute(f"SELECT name, slug FROM {table_name} LIMIT 3;")
                        samples = cur.fetchall()
                        if samples:
                            names = [s['name'] for s in samples]
                            print(f"    Sample: {', '.join(names)}")
                        break
                except:
                    continue
        
        # 6. Summary
        print("\n" + "=" * 80)
        print("📋 SUMMARY")
        print("=" * 80)
        
        summary = {
            "database": db_url.split('@')[1].split('/')[0] if '@' in db_url else "unknown",
            "tables": tables,
            "care_homes_table": care_homes_table,
            "total_care_homes": total if care_homes_table else 0,
            "sample_count": len(samples) if care_homes_table and samples else 0
        }
        
        print(json.dumps(summary, indent=2, default=str))
        
        cur.close()
        conn.close()
        print("\n✅ Database exploration complete!")
        
    except psycopg2.Error as e:
        print(f"\n❌ Database error: {e}")
        import traceback
        traceback.print_exc()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    explore_database()

