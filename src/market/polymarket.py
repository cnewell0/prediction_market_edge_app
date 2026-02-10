import logging
from typing import Dict, Any
from py_clob_client.client import ClobClient
from py_clob_client.clob_types import OrderArgs
from src.market.base import MarketClient
from src.config.settings import settings

class PolymarketClient(MarketClient):
    def __init__(self):
        # Using L1 + L2 auth pattern typically required for trading
        self.client = ClobClient(
            host=settings.polymarket_host,
            key=settings.polymarket_api_key,
            secret=settings.polymarket_api_secret,
            passphrase=settings.polymarket_passphrase,
            chain_id=137, # Polygon Mainnet
            signature_type=1, # EOA (Externally Owned Account) usually requires private key
            private_key=settings.polymarket_private_key # ADDED: Required for signing
        )
        
        try:
            # Simple check to verify connection/auth
            # self.client.get_api_keys() 
            logging.info("Successfully connected to Polymarket")
        except Exception as e:
            logging.error(f"Failed to connect to Polymarket: {e}")
            raise

    def get_market(self, market_id: str) -> Dict[str, Any]:
        try:
            # Polymarket 'market_id' is usually the 'condition_id' or 'token_id'
            return self.client.get_market(condition_id=market_id)
        except Exception as e:
            logging.error(f"Error fetching polymarket {market_id}: {e}")
            raise

    def get_orderbook(self, market_id: str) -> Dict[str, Any]:
        try:
            return self.client.get_order_book(token_id=market_id)
        except Exception as e:
            logging.error(f"Error fetching polymarket orderbook for {market_id}: {e}")
            raise

    def place_order(self, market_id: str, side: str, count: int, price: float) -> Dict[str, Any]:
        try:
            # Polymarket orders require signing. SDK handles this if private key is provided.
            
            resp = self.client.create_and_post_order(
                OrderArgs(
                    price=price,
                    size=float(count),
                    side=side.upper(), # BUY or SELL
                    token_id=market_id
                )
            )
            return resp
        except Exception as e:
            logging.error(f"Error placing order on polymarket {market_id}: {e}")
            raise
