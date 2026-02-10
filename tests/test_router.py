import pytest
from datetime import datetime
from src.models import NewsEvent
from src.edge.router import TopicRouter

@pytest.fixture
def router():
    return TopicRouter()

def test_router_by_ticker(router):
    event = NewsEvent(
        source="Test", 
        title="Something happened", 
        url="http://test.com", 
        published_at=datetime.now(),
        tickers=["BTC"]
    )
    markets = router.get_related_markets(event)
    assert "BTC-USD" in markets
    assert "CRYPTO:BTC" in markets

def test_router_by_keyword(router):
    event = NewsEvent(
        source="Test", 
        title="Fed Powell speaks today", 
        url="http://test.com", 
        published_at=datetime.now(),
        tickers=[]
    )
    markets = router.get_related_markets(event)
    assert "FED-RATES" in markets # Matches 'POWELL' or 'FED'

def test_router_no_match(router):
    event = NewsEvent(
        source="Test", 
        title="Random unrelated news", 
        url="http://test.com", 
        published_at=datetime.now(),
        tickers=["UNKNOWN"]
    )
    markets = router.get_related_markets(event)
    assert len(markets) == 0
