#!/usr/bin/env python3
"""
Test script for the file watcher functionality
"""

import os
import sys
import time
from file_watcher import FileWatcher, DatabaseManager

def test_database_connection():
    """Test database connection"""
    print("🔍 Testing database connection...")
    db_manager = DatabaseManager()
    if db_manager.test_connection():
        print("✅ Database connection successful")
        return True
    else:
        print("❌ Database connection failed")
        return False

def test_file_watcher():
    """Test the file watcher with sample data"""
    print("\n🧪 Testing file watcher...")
    
    # Test database connection first
    if not test_database_connection():
        print("❌ Cannot proceed without database connection")
        return False
    
    # Create test directory
    test_dir = "cutoffdata"
    if not os.path.exists(test_dir):
        os.makedirs(test_dir)
        print(f"📁 Created test directory: {test_dir}")
    
    # Start file watcher
    watcher = FileWatcher(test_dir)
    if not watcher.start():
        print("❌ Failed to start file watcher")
        return False
    
    print("✅ File watcher started successfully")
    print("📋 Processing existing files...")
    watcher.process_existing_files()
    
    print("\n👀 File watcher is now monitoring for new files...")
    print("📝 You can now add Excel files to the 'cutoffdata' folder")
    print("⏹️ Press Ctrl+C to stop")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Stopping file watcher...")
        watcher.stop()
        print("✅ File watcher stopped")
        return True

def create_sample_excel():
    """Create a sample Excel file for testing"""
    import pandas as pd
    
    sample_data = {
        'CollegeCode': ['C001', 'C002', 'C003'],
        'CollegeName': ['Test College 1', 'Test College 2', 'Test College 3'],
        'BranchCode': ['CS', 'IT', 'EC'],
        'BranchName': ['Computer Science', 'Information Technology', 'Electronics'],
        'Stage': ['CAP1', 'CAP1', 'CAP1'],
        'SeatType': ['General', 'OBC', 'SC'],
        'Rank': [100, 200, 300],
        'Percentile': [95.5, 90.2, 85.8]
    }
    
    df = pd.DataFrame(sample_data)
    
    # Create sample file
    sample_file = "cutoffdata/Nagpur_CAP1.xlsx"
    with pd.ExcelWriter(sample_file, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='2024', index=False)
        df.to_excel(writer, sheet_name='2023', index=False)
    
    print(f"📄 Created sample Excel file: {sample_file}")
    return sample_file

if __name__ == "__main__":
    print("🚀 AdmitWise AI - File Watcher Test")
    print("=" * 50)
    
    if len(sys.argv) > 1 and sys.argv[1] == "--create-sample":
        create_sample_excel()
    else:
        test_file_watcher()
