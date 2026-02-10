import logging
from typing import List
from src.models import NewsEvent
from src.news.base import NewsClient
from src.nlp.base import NLPClient

class NewsProcessor:
    """
    Orchestrates fetching news from clients and enriching them with NLP.
    """
    def __init__(self, news_clients: List[NewsClient], nlp_client: NLPClient):
        self.news_clients = news_clients
        self.nlp_client = nlp_client

    def process_news(self) -> List[NewsEvent]:
        all_events = []
        for client in self.news_clients:
            try:
                events = client.fetch_news()
                logging.info(f"Fetched {len(events)} from client {type(client).__name__}")
                all_events.extend(events)
            except Exception as e:
                logging.error(f"Error fetching news from {type(client).__name__}: {e}")
        
        # Deduplication (naive by URL)
        unique_events = {e.url: e for e in all_events}.values()
        
        enriched_events = []
        for event in unique_events:
            try:
                # Analyze content (summary or full text if available)
                text_to_analyze = f"{event.title}\n{event.content}"
                analysis = self.nlp_client.analyze_text(text_to_analyze)
                
                # Enrich event
                event.summary = analysis.get("summary", event.summary)
                event.tickers = analysis.get("tickers", [])
                event.sentiment_score = analysis.get("sentiment_score", 0.0)
                event.relevance_score = analysis.get("relevance_score", 0.0)
                
                # Filter low relevance
                if event.relevance_score > 0.6:
                    enriched_events.append(event)
            except Exception as e:
                logging.error(f"Error analyzing event {event.url}: {e}")
        
        return enriched_events
