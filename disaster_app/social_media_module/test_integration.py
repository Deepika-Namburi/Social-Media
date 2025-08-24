# test_integration.py
"""
Quick test script to verify your entire social media module works
Run this after creating all files to ensure everything is connected properly
"""

import json
from pipeline import run_sos_verification

def test_your_module():
    print("🧪 TESTING YOUR SOCIAL MEDIA MODULE")
    print("=" * 60)
    
    # Test case: Simulating an SOS from Rajasthan (your example coordinates)
    test_latitude = 26.9856
    test_longitude = 75.8500
    
    print(f"📍 Simulating SOS from coordinates: {test_latitude}, {test_longitude}")
    print("🔄 Running your news + Gemini analysis pipeline...\n")
    
    try:
        # This calls your complete pipeline
        results = run_sos_verification(
            latitude=test_latitude, 
            longitude=test_longitude
        )
        
        print("\n🎯 YOUR MODULE OUTPUT:")
        print("-" * 40)
        
        if results["status"] == "success":
            disaster_info = results["disaster_info"]
            print(f"✅ Event Detected: {disaster_info.get('event', 'Unknown')}")
            print(f"📍 Location: {disaster_info.get('location', 'Unknown')}")
            print(f"⚠️  Severity: {disaster_info.get('severity', 'Unknown')}")
            print(f"🎯 Confidence: {disaster_info.get('confidence', 0)}")
            print(f"📝 Summary: {disaster_info.get('summary', 'No summary')}")
            
            print(f"\n📰 Based on {len(results['source_articles'])} news articles")
            
            print("\n📊 READY FOR SATELLITE CROSS-CHECK:")
            print("✅ This data can now be sent to your teammate for satellite validation")
            
        else:
            print(f"❌ Status: {results['status']}")
            print(f"📝 Message: {results['message']}")
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        print("\nCheck that:")
        print("1. All files (fetch_news.py, gemini_client.py, pipeline.py) are in the same folder")
        print("2. Your JSON key file is in the same folder")
        print("3. All dependencies are installed")
        
    print("\n" + "=" * 60)
    print("🏁 TEST COMPLETE")

if __name__ == "__main__":
    test_your_module()