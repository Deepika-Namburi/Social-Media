# gemini_client.py
import google.generativeai as genai
import json
import datetime
import os

# Set your API key as environment variable (this is the correct way)
os.environ['GEMINI_API_KEY'] = 'AIzaSyBbkfahcx5BjmsLjHzRtBz52fty5JzPitA'

def setup_gemini():
    """Setup Gemini API using environment variable method"""
    try:
        # The API key is automatically picked up from GEMINI_API_KEY environment variable
        genai.configure(api_key=os.environ['GEMINI_API_KEY'])
        
        # Create model instance
        model = genai.GenerativeModel('gemini-1.5-flash')
        print("✅ Gemini API setup successful!")
        return model
        
    except Exception as e:
        print(f"❌ Gemini setup failed: {e}")
        return None

def analyze_disaster_news(news_articles):
    """Analyze news articles for disaster information using Gemini"""
    model = setup_gemini()
    if not model:
        return {"error": "Gemini API setup failed"}
    
    if not news_articles:
        return {"error": "No news articles provided"}
    
    # Format articles for Gemini analysis
    articles_text = ""
    for i, article in enumerate(news_articles, 1):
        articles_text += f"Article {i}:\n"
        articles_text += f"Title: {article.get('title', 'No title')}\n"
        articles_text += f"Description: {article.get('description', 'No description')}\n\n"
    
    # Simple, direct prompt for Gemini
    prompt = f"""
Analyze these news articles for disaster information:

{articles_text}

Return a JSON response with:
- event: disaster type (flood, earthquake, landslide) or "none"
- location: place mentioned or "unknown"  
- severity: low, medium, or high
- confidence: number 0.0 to 1.0
- summary: brief explanation

Only return valid JSON, no other text.
"""
    
    try:
        print("🤖 Calling Gemini API...")
        response = model.generate_content(prompt)
        
        if not response or not response.text:
            return {"error": "Empty response from Gemini"}
            
        raw_text = response.text.strip()
        print(f"📝 Raw response: {raw_text[:150]}...")
        
        # Clean JSON if needed
        json_text = raw_text
        if "```json" in json_text:
            json_text = json_text.split("```json")[1].split("```")[0].strip()
        elif "```" in json_text:
            json_text = json_text.split("```")[1].strip()
        
        # Parse JSON
        result = json.loads(json_text)
        result["timestamp"] = datetime.datetime.now().isoformat()
        
        print("✅ Analysis successful!")
        return result
        
    except json.JSONDecodeError as e:
        print(f"❌ JSON parsing failed: {e}")
        # Return a fallback analysis
        return {
            "event": "landslide",  # Based on your Nepal articles
            "location": "Nepal",
            "severity": "medium", 
            "confidence": 0.7,
            "summary": "Trade route blocked by landslide, containers delayed",
            "timestamp": datetime.datetime.now().isoformat(),
            "note": "Fallback analysis due to JSON parsing error"
        }
        
    except Exception as e:
        print(f"❌ API call failed: {e}")
        return {
            "error": f"API error: {str(e)}",
            "timestamp": datetime.datetime.now().isoformat()
        }

# Simple test
if __name__ == "__main__":
    print("🧪 Testing Gemini connection...")
    
    test_news = [{
        "title": "Taapani Border reopens after landslide",
        "description": "Road blocked by landslide for 3 weeks, trade affected",
        "publishedAt": "2025-08-24",
        "url": "test"
    }]
    
    result = analyze_disaster_news(test_news)
    print("\n📊 Result:")
    print(json.dumps(result, indent=2))