from abc import ABC, abstractmethod
from typing import List
from src.models import NewsEvent

class NewsClient(ABC):
    """Abstract base class for news ingestion clients."""

    @abstractmethod
    def fetch_news(self) -> List[NewsEvent]:
        """Fetch latest news events from the source."""
        pass
