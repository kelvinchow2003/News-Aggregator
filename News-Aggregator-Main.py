import feedparser
from datetime import datetime
def get_tpa_news():
   # Google News RSS URL with specific parameters:
   # q=Toronto+Parking+Authority: The search query
   # gl=CA: Geo-location Canada
   # hl=en-CA: Host language English (Canada)
   rss_url = "https://news.google.com/rss/search?q=Toronto+Parking+Authority&hl=en-CA&gl=CA&ceid=CA:en"
   print(f"Fetching news for: Toronto Parking Authority...\n")
   # Parse the feed
   feed = feedparser.parse(rss_url)
   if not feed.entries:
       print("No news found. Check your internet connection.")
       return
   # Loop through entries and print details
   for i, entry in enumerate(feed.entries[:10], 1): # Limit to top 10
       title = entry.title
       link = entry.link
       pub_date = entry.published
       source = entry.source.title if 'source' in entry else "Unknown Source"
       print(f"{i}. {title}")
       print(f"   Source: {source}")
       print(f"   Date: {pub_date}")
       print(f"   Link: {link}")
       print("-" * 60)
if __name__ == "__main__":
   get_tpa_news()