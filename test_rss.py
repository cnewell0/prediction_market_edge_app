from src.news.rss import RSSNewsClient
from src.config.settings import settings

def test_rss_fetch():
    print(f"Fetching news from: {settings.rss_feeds}")
    client = RSSNewsClient(feed_urls=settings.rss_feeds)
    events = client.fetch_news()
    
    print(f"Fetched {len(events)} events.")
    for event in events[:3]:
        print(f"- [{event.published_at}] {event.title} ({event.source})")

if __name__ == "__main__":
    test_rss_fetch()
