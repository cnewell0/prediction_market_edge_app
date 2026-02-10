import pytest
from datetime import datetime
from src.models import NewsEvent
from src.edge.rules import RuleBasedModel

@pytest.fixture
def base_event():
    return NewsEvent(
        source="Test",
        title="Test Event",
        url="http://test.com",
        published_at=datetime.now(),
        tickers=["BTC"]
    )

def test_rule_model_buy_yes(base_event):
    model = RuleBasedModel(sentiment_threshold=0.5, relevance_threshold=0.5)
    base_event.sentiment_score = 0.8
    base_event.relevance_score = 0.9
    
    signal = model.evaluate(base_event)
    assert signal.direction == "YES"
    assert signal.confidence > 0.7
    assert "Positive sentiment" in signal.reasoning

def test_rule_model_buy_no(base_event):
    model = RuleBasedModel(sentiment_threshold=0.5, relevance_threshold=0.5)
    base_event.sentiment_score = -0.8
    base_event.relevance_score = 0.9
    
    signal = model.evaluate(base_event)
    assert signal.direction == "NO"
    assert signal.confidence > 0.7
    assert "Negative sentiment" in signal.reasoning

def test_rule_model_hold_low_relevance(base_event):
    model = RuleBasedModel(sentiment_threshold=0.5, relevance_threshold=0.8)
    base_event.sentiment_score = 0.9
    base_event.relevance_score = 0.4 # Below threshold
    
    signal = model.evaluate(base_event)
    assert signal.direction == "HOLD"
    assert "Low relevance" in signal.reasoning

def test_rule_model_hold_neutral_sentiment(base_event):
    model = RuleBasedModel(sentiment_threshold=0.5, relevance_threshold=0.5)
    base_event.sentiment_score = 0.1 # Neutral
    base_event.relevance_score = 0.9
    
    signal = model.evaluate(base_event)
    assert signal.direction == "HOLD"
    assert "neutral range" in signal.reasoning
