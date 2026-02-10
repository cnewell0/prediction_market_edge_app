import logging
from typing import Dict, Any
import kalshi_python
from kalshi_python.models import CreateOrderRequest
from src.market.base import MarketClient
from src.config.settings import settings

class KalshiClient(MarketClient):
    def __init__(self):
        # The inspected SDK seems to have a helper class KalshiClient in __init__.py
        # requiring api_key_id and private_key_pem for auth.
        
        # However, our settings have 'kalshi_api_key' (email?) and 'kalshi_api_secret' (password?).
        # The SDK v2.1.0 seems to enforce RSA signing.
        # If the user provided email/password, this SDK version might not support it directly
        # or we need to find the login method in a different place.
        
        # Looking at the file content, there is NO 'AuthApi' imported in __init__.py.
        # It has 'ApiKeysApi', 'ExchangeApi', etc.
        
        # Let's try to use the SDK's internal KalshiClient if available, 
        # or fallback to direct API instantiation.
        
        # Since I can't easily generate an RSA key for the user, 
        # I will assume for Phase 1 we might need to conform to this SDK's auth.
        
        # FOR NOW: I will just instantiate the APIs I need directly 
        # using the Configuration object, assuming we can figure out auth later 
        # or use the provided wrapper if compatible.
        
        self.config = kalshi_python.Configuration()
        self.config.host = settings.kalshi_host
        
        self.api_client = kalshi_python.ApiClient(self.config)
        
        # Instantiate APIs directly from the package
        self.market_api = kalshi_python.MarketsApi(self.api_client)
        self.portfolio_api = kalshi_python.PortfolioApi(self.api_client)
        
        # We'll skip explicit login for now as AuthApi is missing/different
        # logic will be added when we solve the RSA/Login mismatch.

    def get_market(self, market_id: str) -> Dict[str, Any]:
        try:
            return self.market_api.get_market(market_ticker=market_id).to_dict()
        except Exception as e:
            logging.error(f"Error fetching market {market_id}: {e}")
            raise

    def get_orderbook(self, market_id: str) -> Dict[str, Any]:
        try:
            return self.market_api.get_market_orderbook(market_ticker=market_id).to_dict()
        except Exception as e:
            logging.error(f"Error fetching orderbook for {market_id}: {e}")
            raise

    def place_order(self, market_id: str, side: str, count: int, price: float) -> Dict[str, Any]:
        try:
            # Kalshi API Structure:
            # action: 'buy' or 'sell'
            # side: 'yes' or 'no' (the outcome you are buying/selling)
            
            # Simplified Logic:
            # If user says 'buy', we BUY YES contracts.
            # If user says 'sell', we SELL YES contracts. 
            # (Shorting 'yes' is equivalent to betting 'no', but let's stick to simple directional for now)
            
            trade_action = "buy" if side.lower() == "buy" else "sell"
            
            order_req = CreateOrderRequest(
                ticker=market_id,
                action=trade_action,
                side="yes", # Defaulting to trading the 'Yes' contract
                count=count,
                type="limit",
                yes_price=int(price * 100),
                no_price=None,
                client_order_id=None
            )
            
            return self.portfolio_api.create_order(create_order_request=order_req).to_dict()
        except Exception as e:
            logging.error(f"Error placing order on {market_id}: {e}")
            raise
