import pytest
from unittest.mock import MagicMock, patch
from src.market.polymarket import PolymarketClient

@pytest.fixture
def mock_clob_client():
    with patch("src.market.polymarket.ClobClient") as mock_client:
        yield mock_client

def test_polymarket_init(mock_clob_client):
    client = PolymarketClient()
    mock_clob_client.assert_called_once()

def test_polymarket_get_market(mock_clob_client):
    client = PolymarketClient()
    mock_instance = mock_clob_client.return_value
    mock_instance.get_market.return_value = {"condition_id": "123"}
    
    result = client.get_market("123")
    assert result["condition_id"] == "123"
    mock_instance.get_market.assert_called_with(condition_id="123")

def test_polymarket_place_order(mock_clob_client):
    client = PolymarketClient()
    mock_instance = mock_clob_client.return_value
    mock_instance.create_and_post_order.return_value = {"orderID": "abc"}
    
    result = client.place_order("token123", "buy", 10, 0.50)
    assert result["orderID"] == "abc"
    
    # Check that OrderArgs was constructed correctly
    # Accessing the call args requires inspecting the object passed
    args, _ = mock_instance.create_and_post_order.call_args
    order_args = args[0]
    assert order_args.token_id == "token123"
    assert order_args.side == "BUY"
    assert order_args.size == 10.0
    assert order_args.price == 0.50
