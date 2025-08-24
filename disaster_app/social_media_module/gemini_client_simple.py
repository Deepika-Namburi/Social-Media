# gemini_client.py
import google.generativeai as genai
import json
import datetime
import os

# 🔑 Your Gemini API key from Google AI Studio
GEMINI_API_KEY = "AIzaSyBbkfahcx5BjmsLjHzRtBz52fty5JzPitA"

def setup_gemini():
    """Setup Gemini API with direct API key method"""
    try:
        if not GEMINI_API_KEY or GEMINI_API_KEY == "PASTE_YOUR_GEMINI_API_KEY_HERE":
            print("❌ GEMINI_API_KEY not set!")
            print("📋 Steps to fix:")
            print("   1. Go to: https://aistudio.google.com/app/apikey")
            print("   2. Create API Key")
            print("   3. Replace GEMINI_API_KEY in this file with your key")
            return None
            
        # Configure with API key (much simpler than service account)
        genai.configure(api_key=GEMINI_API_KEY)
        
        # Test the connection with a simple model
        model = genai.GenerativeModel('gemini-1.5-flash')
        print("✅ Gemini API connected successfully!")
        return model
        
    except Exception as e:
        print(f"❌ Gemini setup failed: {e}")
        print("💡 Make sure you copied the full API key from Google AI Studio")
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
        articles_text += f"Description: {article.get('description', 'No description')}\n"
        articles_text += f"Date: {article.get('publishedAt', 'Unknown')}\n\n"
    
    # Create analysis prompt
    prompt = f"""
You are an expert disaster analysis AI. Analyze these news articles and determine if they report any real disasters or emergencies.

{articles_text}

Respond with ONLY a valid JSON object containing:
{{
  "event": "disaster type (flood, earthquake, landslide, fire, storm) or 'none'",
  "location": "specific place mentioned or 'unknown'", 
  "severity": "low, medium, or high",
  "confidence": 0.8,
  "summary": "brief explanation of what disaster was detected"
}}

Rules:
- confidence must be between 0.0 and 1.0
- For infrastructure damage due to natural disasters (landslides blocking roads), this IS a disaster
- For politics/sports news, set event="none" and confidence below 0.3
- Respond ONLY with JSON, no extra text
"""
    
    try:
        print("🤖 Asking Gemini to analyze news...")
        response = model.generate_content(prompt)
        raw_text = response.text.strip()
        
        print(f"📝 Gemini raw response: {raw_text[:200]}...")
        
        # Clean JSON if wrapped in code blocks
        json_text = raw_text
        if "```json" in json_text:
            json_text = json_text.split("```json")[1].split("```")[0].strip()
        elif "```" in json_text:
            json_text = json_text.split("```")[1].strip()
            
        # Parse the JSON
        result = json.loads(json_text)
        
        # Add metadata
        result["timestamp"] = datetime.datetime.now().isoformat()
        result["processed_articles"] = len(news_articles)
        
        print("✅ Analysis complete!")
        return result
        
    except json.JSONDecodeError as e:
        print(f"❌ Could not parse Gemini response as JSON: {e}")
        return {
            "error": "Invalid JSON response",
            "raw_response": raw_text,
            "timestamp": datetime.datetime.now().isoformat()
        }
    except Exception as e:
        print(f"❌ Gemini API error: {e}")
        return {
            "error": f"API call failed: {str(e)}",
            "timestamp": datetime.datetime.now().isoformat()
        }

# Test function
if __name__ == "__main__":
    test_articles = [
        {
            "title": "Landslide blocks major highway in Nepal",
            "description": "Heavy rains trigger landslide, cutting off trade route",
            "publishedAt": "2025-08-24",
            "url": "test"
        }
    ]
    
    result = analyze_disaster_news(test_articles)
    print("\n📊 TEST RESULT:")
    print(json.dumps(result, indent=2))