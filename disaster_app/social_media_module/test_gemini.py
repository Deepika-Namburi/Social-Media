# test_gemini.py
"""
Quick test to see if Gemini API is working with your news data
"""

from fetch_news import fetch_news
from gemini_client import analyze_disaster_news
import json

def test_gemini_with_real_news():
    print("🧪 TESTING GEMINI WITH YOUR REAL NEWS DATA")
    print("=" * 60)
    
    # Step 1: Get the news you just fetched
    print("📰 Fetching latest news...")
    news_articles = fetch_news(page_size=3)  # Get top 3 articles
    
    if not news_articles:
        print("❌ No news articles found")
        return
    
    print(f"✅ Got {len(news_articles)} articles")
    print("\nArticles to analyze:")
    for i, article in enumerate(news_articles, 1):
        print(f"{i}. {article['title']}")
    
    print("\n" + "-" * 50)
    print("🤖 Sending to Gemini AI for analysis...")
    
    # Step 2: Analyze with Gemini
    try:
        result = analyze_disaster_news(news_articles)
        
        print("\n📊 GEMINI ANALYSIS RESULT:")
        print("=" * 40)
        
        if "error" in result:
            print(f"❌ Error: {result['error']}")
        else:
            print(f"🎯 Event: {result.get('event', 'Unknown')}")
            print(f"📍 Location: {result.get('location', 'Unknown')}")
            print(f"⚠️  Severity: {result.get('severity', 'Unknown')}")
            print(f"🔢 Confidence: {result.get('confidence', 0)}")
            print(f"📝 Summary: {result.get('summary', 'No summary')}")
            print(f"⏰ Analysis Time: {result.get('analysis_timestamp', 'Unknown')}")
            
            # Save result for inspection
            with open("gemini_test_result.json", "w") as f:
                json.dump(result, f, indent=2)
            print(f"\n💾 Full result saved to: gemini_test_result.json")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    test_gemini_with_real_news()