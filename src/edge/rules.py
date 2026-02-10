from typing import Dict, Any
from src.models import NewsEvent, TradeSignal
from src.edge.base import EdgeModel

class RuleBasedModel(EdgeModel):
    """
    Simple heuristic model:
    - High Sentiment + High Relevance -> BUY YES
    - Low Sentiment + High Relevance -> BUY NO
    """
    def __init__(self, sentiment_threshold: float = 0.7, relevance_threshold: float = 0.8):
        self.sentiment_threshold = sentiment_threshold
        self.relevance_threshold = relevance_threshold

    def evaluate(self, event: NewsEvent, market_context: Dict[str, Any] = None) -> TradeSignal:
        # Default to HOLD
        signal = TradeSignal(
            event_url=event.url,
            market_ticker=event.tickers[0] if event.tickers else "UNKNOWN",
            direction="HOLD",
            confidence=0.0,
            reasoning="Insufficient signal strength."
        )

        if event.relevance_score < self.relevance_threshold:
            signal.reasoning = f"Low relevance ({event.relevance_score} < {self.relevance_threshold})"
            return signal

        if not event.tickers:
            signal.reasoning = "No tickers identified"
            return signal

        # Directional Logic
        if event.sentiment_score >= self.sentiment_threshold:
            signal.direction = "YES"
            signal.confidence = event.sentiment_score * event.relevance_score
            signal.reasoning = f"Positive sentiment ({event.sentiment_score}) > {self.sentiment_threshold}"
        
        elif event.sentiment_score <= -self.sentiment_threshold: # Assuming sentiment is -1 to 1
            signal.direction = "NO" # Or Sell Yes
            signal.confidence = abs(event.sentiment_score) * event.relevance_score
            signal.reasoning = f"Negative sentiment ({event.sentiment_score}) < -{self.sentiment_threshold}"
            
        else:
            signal.reasoning = f"Sentiment ({event.sentiment_score}) within neutral range."

        return signal
