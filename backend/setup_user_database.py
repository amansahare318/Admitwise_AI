#!/usr/bin/env python3
"""
Setup script for user_data database
Run this to create the user_data schema and tables
"""

import mysql.connector
import os

# Database configuration
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Aman@567",  # Update with your password
    "port": 3306
}

def setup_user_database():
    """Create user_data schema and tables"""
    try:
        # Connect to MySQL server (without specifying database)
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        print("🔗 Connected to MySQL server")
        
        # Read and execute the SQL file
        with open('create_user_schema.sql', 'r') as file:
            sql_script = file.read()
        
        # Split the script into individual statements
        statements = [stmt.strip() for stmt in sql_script.split(';') if stmt.strip()]
        
        for statement in statements:
            if statement:
                print(f"📝 Executing: {statement[:50]}...")
                cursor.execute(statement)
        
        conn.commit()
        print("✅ Database schema created successfully!")
        
        # Verify tables were created
        cursor.execute("USE user_data")
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        
        print(f"\n📊 Created {len(tables)} tables:")
        for table in tables:
            print(f"  - {table[0]}")
        
        cursor.close()
        conn.close()
        
        print("\n🎉 User data database setup completed!")
        print("You can now use the application with user data storage.")
        
    except Exception as e:
        print(f"❌ Error setting up database: {e}")
        return False
    
    return True

if __name__ == "__main__":
    print("🚀 Setting up user_data database...")
    success = setup_user_database()
    
    if success:
        print("\n✅ Setup completed successfully!")
    else:
        print("\n❌ Setup failed. Please check the error messages above.")
