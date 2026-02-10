import pytest
from src.risk.manager import RiskManager
from src.config.settings import Settings

@pytest.fixture
def risk_manager():
    # Reset settings via env vars or direct manipulation if needed
    # For now, we assume default .env values
    rm = RiskManager()
    rm.reset_daily_loss()
    rm.reset_kill_switch()
    return rm

def test_valid_trade(risk_manager):
    assert risk_manager.check_trade(size=10, price=2) is True

def test_max_daily_loss_exceeded(risk_manager):
    risk_manager.record_loss(101.0)
    with pytest.raises(ValueError, match="Max daily loss exceeded"):
        risk_manager.check_trade(size=10, price=2)

def test_max_position_size_exceeded(risk_manager):
    with pytest.raises(ValueError, match="Max position size exceeded"):
        risk_manager.check_trade(size=100, price=1)

def test_kill_switch_engaged(risk_manager):
    risk_manager.engage_kill_switch()
    with pytest.raises(ValueError, match="Kill switch is engaged"):
        risk_manager.check_trade(size=1, price=1)
