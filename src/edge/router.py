from typing import List, Dict, Optional
from src.models import NewsEvent

class TopicRouter:
    """
    Routes news events to relevant market tickers based on keywords/tags.
    
    This is a simple mapping for Phase 3. In the future, this could use embeddings.
    """
    def __init__(self):
        # Static mapping for MVP
        # Format: { "NEWS_KEYWORD": ["MARKET_TICKER_1", "MARKET_TICKER_2"] }
        self.topic_map = {
            "BTC": ["BTC-USD", "CRYPTO:BTC"],
            "BITCOIN": ["BTC-USD", "CRYPTO:BTC"],
            "ETH": ["ETH-USD"],
            "ETHEREUM": ["ETH-USD"],
            "CPI": ["INFLATION-CPI", "ECON:CPI"],
            "INFLATION": ["INFLATION-CPI"],
            "FED": ["FED-RATES", "ECON:FED"],
            "POWELL": ["FED-RATES"]
        }

    def get_related_markets(self, event: NewsEvent) -> List[str]:
        """
        Returns a list of market tickers relevant to the event.
        """
        relevant_markets = set()
        
        # Check explicit tickers found by NLP
        for ticker in event.tickers:
            markets = self.topic_map.get(ticker.upper())
            if markets:
                relevant_markets.update(markets)
        
        # Fallback: Check title keywords if no tickers found (simple containment)
        if not relevant_markets:
            title_upper = event.title.upper()
            for keyword, markets in self.topic_map.items():
                if keyword in title_upper:
                    relevant_markets.update(markets)
                    
        return list(relevant_markets)
