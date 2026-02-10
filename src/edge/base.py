from abc import ABC, abstractmethod
from typing import Dict, Any
from src.models import NewsEvent, TradeSignal

class EdgeModel(ABC):
    """Abstract base class for edge models."""

    @abstractmethod
    def evaluate(self, event: NewsEvent, market_context: Dict[str, Any] = None) -> TradeSignal:
        """
        Evaluate a news event to generate a trade signal.
        market_context: Optional dictionary containing current market price/orderbook.
        """
        pass
