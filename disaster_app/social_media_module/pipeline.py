# pipeline.py
"""
Complete Social Media & News Intelligence Pipeline
Your main module that teammates will use for SOS verification
"""

import json
import datetime
from fetch_news import fetch_news
from gemini_client import analyze_disaster_news

def social_media_intelligence_pipeline(query="flood OR earthquake OR disaster OR landslide", location=None, page_size=5):
    """
    Main function: Fetch news → Analyze with Gemini → Return structured disaster data
    This is what your satellite processing teammate will call
    """
    print(f"🔄 Starting Social Media Intelligence Pipeline...")
    print(f"🔍 Search query: {query}")
    if location:
        print(f"📍 Location filter: {location}")
    
    # Step 1: Fetch live news
    try:
        search_query = f"{query} AND {location}" if location else query
        print("📰 Fetching live disaster news...")
        
        news_articles = fetch_news(query=search_query, page_size=page_size)
        
        if not news_articles:
            return {
                "status": "no_news",
                "message": "No relevant news articles found",
                "social_media_score": 0.0,
                "timestamp": datetime.datetime.now().isoformat()
            }
        
        print(f"✅ Found {len(news_articles)} relevant articles")
        
    except Exception as e:
        print(f"❌ Error fetching news: {e}")
        return {
            "status": "error",
            "message": f"News fetch failed: {str(e)}",
            "social_media_score": 0.0,
            "timestamp": datetime.datetime.now().isoformat()
        }
    
    # Step 2: Analyze with Gemini AI
    try:
        print("🤖 Analyzing with Gemini AI...")
        disaster_analysis = analyze_disaster_news(news_articles)
        
        if "error" in disaster_analysis:
            return {
                "status": "analysis_error", 
                "message": disaster_analysis["error"],
                "social_media_score": 0.0,
                "raw_articles": news_articles[:3],  # First 3 for debug
                "timestamp": datetime.datetime.now().isoformat()
            }
        
        # Step 3: Calculate social media score for satellite cross-check
        confidence = disaster_analysis.get("confidence", 0.0)
        severity = disaster_analysis.get("severity", "low")
        
        # Convert to 0-100 scale for your teammates
        social_media_score = confidence * 100
        
        # Adjust based on severity
        severity_multiplier = {"low": 0.7, "medium": 1.0, "high": 1.3}
        social_media_score *= severity_multiplier.get(severity, 1.0)
        social_media_score = min(100, social_media_score)  # Cap at 100
        
        print(f"📊 Social Media Score: {social_media_score:.1f}/100")
        
        # Step 4: Format for satellite team
        final_result = {
            "status": "success",
            "social_media_score": round(social_media_score, 1),
            "disaster_info": {
                "event_type": disaster_analysis.get("event", "unknown"),
                "location": disaster_analysis.get("location", "unknown"),
                "severity": disaster_analysis.get("severity", "unknown"),
                "confidence": disaster_analysis.get("confidence", 0.0),
                "summary": disaster_analysis.get("summary", "No summary available")
            },
            "evidence": {
                "articles_analyzed": len(news_articles),
                "source_headlines": [art["title"] for art in news_articles[:3]],
                "latest_article_time": news_articles[0].get("publishedAt", "unknown")
            },
            "timestamp": datetime.datetime.now().isoformat(),
            "ready_for_satellite_validation": True
        }
        
        print("✅ Social media analysis complete!")
        return final_result
        
    except Exception as e:
        print(f"❌ Analysis failed: {e}")
        return {
            "status": "error",
            "message": f"AI analysis failed: {str(e)}",
            "social_media_score": 0.0,
            "timestamp": datetime.datetime.now().isoformat()
        }

def process_sos_alert(latitude, longitude, alert_type="general"):
    """
    Function your teammates call when SOS alert comes in
    Returns social media intelligence for cross-check with satellite data
    """
    print(f"🚨 Processing SOS Alert at {latitude}, {longitude}")
    
    # Build location-aware search query
    location_terms = f"latitude {latitude} longitude {longitude}"
    
    # Search for disasters near coordinates
    if alert_type == "flood":
        query = f"flood OR flooding OR water level OR monsoon"
    elif alert_type == "earthquake":
        query = f"earthquake OR tremor OR seismic OR aftershock"  
    elif alert_type == "landslide":
        query = f"landslide OR mudslide OR rockfall OR slope failure"
    else:
        query = f"disaster OR emergency OR flood OR earthquake OR landslide OR cyclone"
    
    # Run analysis pipeline
    result = social_media_intelligence_pipeline(
        query=query,
        location=f"near {latitude},{longitude}",
        page_size=7
    )
    
    # Add SOS-specific metadata
    result["sos_metadata"] = {
        "alert_coordinates": [latitude, longitude],
        "alert_type": alert_type,
        "processed_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")
    }
    
    return result

def save_intelligence_report(data, filename=None):
    """Save analysis for satellite team"""
    if not filename:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"social_media_intelligence_{timestamp}.json"
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"💾 Intelligence report saved: {filename}")
        return filename
    except Exception as e:
        print(f"❌ Failed to save report: {e}")
        return None

# Main execution for testing
if __name__ == "__main__":
    print("🧪 TESTING COMPLETE SOCIAL MEDIA PIPELINE")
    print("=" * 70)
    
    # Test 1: General disaster intelligence
    print("\n🔍 TEST 1: General Disaster News Analysis")
    print("-" * 50)
    
    result1 = social_media_intelligence_pipeline()
    print(f"\n📊 Social Media Score: {result1.get('social_media_score', 0)}/100")
    if result1.get('disaster_info'):
        info = result1['disaster_info']
        print(f"🎯 Event: {info.get('event_type')}")
        print(f"📍 Location: {info.get('location')}")
        print(f"⚠️  Severity: {info.get('severity')}")
        print(f"📝 Summary: {info.get('summary')}")
    
    # Save report
    report_file = save_intelligence_report(result1)
    
    print(f"\n{'='*70}")
    print("🎯 YOUR MODULE IS READY!")
    print("📤 Send this JSON to your satellite processing teammate:")
    print(f"   - Social Media Score: {result1.get('social_media_score', 0)}/100")
    print(f"   - Report File: {report_file}")
    print("📡 They will cross-check with satellite data for final verification")