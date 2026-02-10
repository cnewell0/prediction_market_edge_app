import logging
import feedparser
from typing import List
from datetime import datetime
from src.models import NewsEvent
from src.news.base import NewsClient
from dateutil import parser as date_parser

class RSSNewsClient(NewsClient):
    def __init__(self, feed_urls: List[str]):
        self.feed_urls = feed_urls

    def fetch_news(self) -> List[NewsEvent]:
        events = []
        for url in self.feed_urls:
            try:
                feed = feedparser.parse(url)
                if feed.bozo:
                    logging.warning(f"Error parsing feed {url}: {feed.bozo_exception}")
                    continue
                
                for entry in feed.entries:
                    try:
                        # Attempt to parse timestamp
                        if hasattr(entry, 'published'):
                            pub_date = date_parser.parse(entry.published)
                        elif hasattr(entry, 'updated'):
                            pub_date = date_parser.parse(entry.updated)
                        else:
                            pub_date = datetime.now()

                        event = NewsEvent(
                            source=feed.feed.get('title', url),
                            title=entry.get('title', 'No Title'),
                            url=entry.get('link', ''),
                            published_at=pub_date,
                            content=entry.get('summary', '') or entry.get('description', '')
                        )
                        events.append(event)
                    except Exception as e:
                        logging.error(f"Error processing entry in {url}: {e}")
            except Exception as e:
                logging.error(f"Error fetching feed {url}: {e}")
        
        return events
