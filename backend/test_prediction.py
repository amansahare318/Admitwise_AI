#!/usr/bin/env python3
"""
Test script for the prediction system with MySQL database
"""

import requests
import json

def test_prediction_api():
    """Test the prediction API with sample data"""
    
    # Test data
    test_data = {
        "exam_year": 2025,
        "score": 120,
        "caste_category": "General",
        "branch": "Computer Science",
        "city": "Nagpur",
        "state": "Maharashtra"
    }
    
    print("🧪 Testing Prediction API...")
    print(f"📋 Test Data: {test_data}")
    
    try:
        # Make API call
        response = requests.post('http://localhost:5000/predict', 
                               json=test_data,
                               headers={'Content-Type': 'application/json'})
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Prediction successful!")
            print(f"📊 Found {len(result.get('predictions', []))} college predictions")
            
            # Show top 5 predictions
            predictions = result.get('predictions', [])
            for i, pred in enumerate(predictions[:5], 1):
                print(f"\n{i}. {pred['college_name']}")
                print(f"   Branch: {pred['branch']}")
                print(f"   Admission Chance: {pred['admission_chance']}%")
                print(f"   Your Score: {pred['user_score']}")
                print(f"   Cutoff: {pred['weighted_cutoff']}")
                print(f"   Confidence: {pred['confidence']}")
        else:
            print(f"❌ Prediction failed: {response.status_code}")
            print(f"Error: {response.text}")
            
    except Exception as e:
        print(f"❌ Error testing prediction: {e}")

def test_upload_api():
    """Test the file upload API"""
    
    print("\n🧪 Testing File Upload API...")
    
    # Create a sample text file for testing
    sample_text = """
    CET Score Card
    Student Name: John Doe
    CET Score: 125/200
    Category: General
    Rank: 15000
    Percentile: 85.5%
    """
    
    try:
        # Test with sample text
        response = requests.post('http://localhost:5000/upload', 
                               files={'file': ('test.txt', sample_text, 'text/plain')})
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Upload successful!")
            print(f"📋 Extracted Data: {result}")
        else:
            print(f"❌ Upload failed: {response.status_code}")
            print(f"Error: {response.text}")
            
    except Exception as e:
        print(f"❌ Error testing upload: {e}")

if __name__ == "__main__":
    print("🚀 AdmitWise AI - Prediction System Test")
    print("=" * 50)
    
    # Test prediction API
    test_prediction_api()
    
    # Test upload API
    test_upload_api()
    
    print("\n✅ Testing completed!")
