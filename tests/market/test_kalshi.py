import pytest
from unittest.mock import MagicMock, patch
from src.market.kalshi import KalshiClient

@pytest.fixture
def mock_kalshi_api():
    with patch("kalshi_python.MarketsApi") as mock_market, \
         patch("kalshi_python.PortfolioApi") as mock_portfolio:
        
        yield {
            "market": mock_market,
            "portfolio": mock_portfolio
        }



def test_kalshi_get_market(mock_kalshi_api):
    client = KalshiClient()
    mock_market_instance = mock_kalshi_api["market"].return_value
    mock_market_instance.get_market.return_value.to_dict.return_value = {"ticker": "TEST"}
    
    result = client.get_market("TEST")
    assert result["ticker"] == "TEST"
    mock_market_instance.get_market.assert_called_with(market_ticker="TEST")

def test_kalshi_place_order(mock_kalshi_api):
    client = KalshiClient()
    mock_portfolio_instance = mock_kalshi_api["portfolio"].return_value
    mock_portfolio_instance.create_order.return_value.to_dict.return_value = {"order_id": "123"}
    
    result = client.place_order("TEST", "buy", 10, 0.50)
    assert result["order_id"] == "123"
    
    # Verify arguments
    call_args = mock_portfolio_instance.create_order.call_args[1]['create_order_request']
    assert call_args.ticker == "TEST"
    assert call_args.action == "buy"
    assert call_args.side == "yes"
    assert call_args.count == 10
    assert call_args.yes_price == 50 # 0.50 * 100
