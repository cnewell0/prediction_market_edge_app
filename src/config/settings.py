from typing import Optional, List
from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Risk
    max_daily_loss: float = Field(..., description="Maximum allowed daily loss")
    max_position_size: float = Field(..., description="Maximum allowed position size per trade")
    kill_switch_enabled: bool = Field(False, description="Master kill switch")
    
    # NLP & News
    openai_api_key: Optional[str] = Field(None, description="OpenAI API Key for NLP")
    rss_feeds: List[str] = Field(
        default=[
            "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=10000664", # CNBC Finance
            "https://feeds.content.dowjones.io/public/rss/mw_topstories", # MarketWatch Top Stories
            "https://cointelegraph.com/rss" # Cointelegraph (Crypto)
        ], 
        description="List of RSS feed URLs"
    )

    # Kalshi
    kalshi_api_key: str = Field(..., description="Kalshi API Key")
    kalshi_api_secret: str = Field(..., description="Kalshi API Secret")
    kalshi_host: str = Field("https://demo-api.kalshi.co/trade-api/v2", description="Kalshi API Host")

    # Polymarket
    polymarket_api_key: str = Field(..., description="Polymarket API Key")
    polymarket_api_secret: str = Field(..., description="Polymarket API Secret")
    polymarket_passphrase: str = Field(..., description="Polymarket API Passphrase")
    polymarket_host: str = Field("https://clob.polymarket.com", description="Polymarket CLOB Host")
    polymarket_private_key: Optional[str] = Field(None, description="Ethereum Private Key for signing orders (L1)") # ADDED
    
    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore" # Ignore extra fields in .env
    }

settings = Settings()
