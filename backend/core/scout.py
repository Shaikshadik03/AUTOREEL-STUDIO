import feedparser
import random

FEEDS = [
    "https://techcrunch.com/category/artificial-intelligence/feed/",
    "https://www.artificialintelligence-news.com/feed/",
    "https://www.theverge.com/rss/artificial-intelligence/index.xml"
]

def get_trending_news():
    """
    Fetches the top news articles from popular AI RSS feeds and returns
    a randomly selected trending article to base our script on.
    """
    print("[Scout] Searching for the latest AI news...")
    
    all_entries = []
    
    for feed_url in FEEDS:
        try:
            feed = feedparser.parse(feed_url)
            for entry in feed.entries[:3]:  # Top 3 from each
                all_entries.append({
                    "title": entry.title,
                    "summary": entry.get('summary', entry.get('description', '')),
                    "link": entry.link
                })
        except Exception as e:
            print(f"[Scout] Warning: Could not parse feed {feed_url} - {e}")
            
    if not all_entries:
        print("[Scout] Failed to fetch any news. Using a fallback topic.")
        return {
            "title": "New AI Models released today",
            "summary": "Major tech companies have released new open source AI models that change how developers write code.",
            "link": "https://news.ycombinator.com/"
        }
        
    # Pick a random interesting news piece from today to keep videos diverse
    selected_news = random.choice(all_entries)
    
    print(f"[Scout] Found Trending Topic: {selected_news['title']}")
    return selected_news

if __name__ == "__main__":
    # Test the scout
    news = get_trending_news()
    print("\n--- TEST RESULT ---")
    print("Title:", news['title'])
    print("Summary:", news['summary'][:150] + "...")
