import pytest
from unittest.mock import MagicMock, patch
from src.models import NewsEvent
from src.processor import NewsProcessor
from src.nlp.openai_client import OpenAIClient
from datetime import datetime

# Sample News Event
SAMPLE_EVENT = NewsEvent(
    source="Test Feed",
    title="Bitcoin hits $100k",
    url="http://test.com/btc",
    published_at=datetime.now(),
    content="BTC creates a new all time high."
)

@pytest.fixture
def mock_news_client():
    client = MagicMock()
    client.fetch_news.return_value = [SAMPLE_EVENT]
    return client

@pytest.fixture
def mock_nlp_client():
    client = MagicMock()
    client.analyze_text.return_value = {
        "summary": "BTC hits ATH",
        "tickers": ["BTC"],
        "sentiment_score": 0.9,
        "relevance_score": 0.95
    }
    return client

def test_processor_flow(mock_news_client, mock_nlp_client):
    processor = NewsProcessor([mock_news_client], mock_nlp_client)
    results = processor.process_news()
    
    assert len(results) == 1
    assert results[0].tickers == ["BTC"]
    assert results[0].sentiment_score == 0.9
    
    mock_news_client.fetch_news.assert_called_once()
    mock_nlp_client.analyze_text.assert_called_once()

@patch("src.nlp.openai_client.OpenAI")
def test_openai_client(mock_openai):
    # Mock the chain: client.chat.completions.create -> response -> choices[0].message.content
    mock_completion = MagicMock()
    mock_completion.choices[0].message.content = '{"summary": "Test", "tickers": ["TEST"], "sentiment_score": 0.5, "relevance_score": 0.8}'
    
    mock_openai.return_value.chat.completions.create.return_value = mock_completion
    
    # Needs settings patch if checking API key logic, but with dummy key it passes init if env var set
    client = OpenAIClient() 
    # Force client injection if init skips it due to missing key in test env
    client.client = mock_openai.return_value 
    
    result = client.analyze_text("Some news text")
    assert result["tickers"] == ["TEST"]
    assert result["sentiment_score"] == 0.5
