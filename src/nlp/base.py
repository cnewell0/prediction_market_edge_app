from abc import ABC, abstractmethod
from typing import Dict, Any

class NLPClient(ABC):
    """Abstract base class for NLP services."""

    @abstractmethod
    def analyze_text(self, text: str) -> Dict[str, Any]:
        """
        Analyze text to extract structure.
        Returns a dict with keys: summary, tickers, sentiment_score, relevance_score.
        """
        pass
