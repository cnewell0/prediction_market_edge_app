from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, HttpUrl, ConfigDict

class NewsEvent(BaseModel):
    """
    Standardized news event model.
    """
    source: str
    title: str
    url: str
    published_at: datetime
    content: Optional[str] = None
    summary: Optional[str] = None
    
    # NLP Enriched Fields (Metadata)
    tickers: List[str] = [] # e.g. ["BTC", "CPI"]
    sentiment_score: float = 0.0 # -1.0 to 1.0
    relevance_score: float = 0.0 # 0.0 to 1.0 (How relevant to prediction markets?)
    
    model_config = ConfigDict(arbitrary_types_allowed=True)
