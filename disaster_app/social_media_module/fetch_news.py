# fetch_news.py
import requests

NEWS_API_KEY = "b9bc9f67d1f84be7b038b7528c7adda1"  # 🔑 Your API key added here

def fetch_news(query="flood OR earthquake OR cyclone", language="en", page_size=5):
    """
    Fetch latest disaster-related news articles from NewsAPI
    This function name matches what gemini_client.py and pipeline.py expect
    """
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": query,
        "language": language,
        "pageSize": page_size,
        "sortBy": "publishedAt",
        "apiKey": NEWS_API_KEY
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()  # Raises an exception for bad status codes
        
        data = response.json()
        articles = data.get("articles", [])
        
        # Clean and structure the articles
        cleaned_articles = []
        for article in articles:
            # Skip articles with missing essential data
            if not article.get("title") or article.get("title") == "[Removed]":
                continue
                
            cleaned_articles.append({
                "title": article.get("title", "No title"),
                "description": article.get("description", "No description"),
                "url": article.get("url", ""),
                "publishedAt": article.get("publishedAt", "")
            })
        
        return cleaned_articles
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching news: {e}")
        return []
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return []

# Keep your original function name as an alias for compatibility
def fetch_disaster_news(query="flood OR earthquake OR cyclone", language="en", page_size=5):
    """Alias for fetch_news function"""
    return fetch_news(query, language, page_size)

if __name__ == "__main__":
    print("🔄 Testing news fetch...")
    news = fetch_news()
    
    if news:
        print(f"✅ Found {len(news)} articles:")
        print("-" * 50)
        for n in news:
            print(f"📰 {n['title']} ({n['publishedAt']})")
            print(f"   {n['description']}")
            print(f"   {n['url']}\n")
    else:
        print("❌ No articles found or error occurred")