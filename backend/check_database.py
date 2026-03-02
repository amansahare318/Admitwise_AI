#!/usr/bin/env python3
"""
Quick script to check database tables and data
"""

import mysql.connector
import pandas as pd

# Database configuration
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "Aman@567",  
    "database": "cutoff_db",
    "port": 3306 
}

def check_database():
    """Check database tables and data"""
    try:
        # Connect to database
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        
        print("🔍 Database Connection Successful!")
        print("=" * 50)
        
        # Show all tables
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        
        print(f"📊 Found {len(tables)} tables:")
        for table in tables:
            print(f"  - {table[0]}")
        
        print("\n" + "=" * 50)
        
        # Check each table
        for table in tables:
            table_name = table[0]
            print(f"\n📋 Table: {table_name}")
            
            # Count total records
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            total_count = cursor.fetchone()[0]
            print(f"  Total Records: {total_count:,}")
            
            # Count by year
            cursor.execute(f"SELECT year, COUNT(*) as count FROM {table_name} GROUP BY year ORDER BY year")
            year_data = cursor.fetchall()
            
            print("  Records by Year:")
            for year, count in year_data:
                print(f"    {year}: {count:,} records")
            
            # Show sample data
            cursor.execute(f"SELECT * FROM {table_name} LIMIT 3")
            sample_data = cursor.fetchall()
            
            if sample_data:
                print("  Sample Data (first 3 rows):")
                # Get column names
                cursor.execute(f"DESCRIBE {table_name}")
                columns = [col[0] for col in cursor.fetchall()]
                print(f"    Columns: {', '.join(columns)}")
                
                for i, row in enumerate(sample_data, 1):
                    print(f"    Row {i}: {row}")
        
        cursor.close()
        conn.close()
        
        print("\n✅ Database check completed successfully!")
        
    except Exception as e:
        print(f"❌ Error checking database: {e}")

if __name__ == "__main__":
    check_database()
