from abc import ABC, abstractmethod
from typing import Dict, Any

class MarketClient(ABC):
    """Abstract base class for market data and execution clients."""

    @abstractmethod
    def get_market(self, market_id: str) -> Dict[str, Any]:
        """Fetch market details by ID."""
        pass

    @abstractmethod
    def get_orderbook(self, market_id: str) -> Dict[str, Any]:
        """Fetch current orderbook for a market."""
        pass

    @abstractmethod
    def place_order(self, market_id: str, side: str, count: int, price: float) -> Dict[str, Any]:
        """Place a limit order."""
        pass
