import logging
from datetime import datetime
from threading import Lock

from src.config.settings import settings

class RiskManager:
    def __init__(self):
        self._lock = Lock()
        self._current_daily_loss = 0.0
        self._kill_switch = settings.kill_switch_enabled

    def check_trade(self, size: float, price: float) -> bool:
        """
        Checks if a trade complies with risk limits.
        Returns True if allowed, raises ValueError if rejected.
        """
        with self._lock:
            if self._kill_switch:
                raise ValueError("Kill switch is engaged")

            if self._current_daily_loss >= settings.max_daily_loss:
                raise ValueError(f"Max daily loss exceeded: {self._current_daily_loss}")

            trade_value = size * price
            if trade_value > settings.max_position_size:
                raise ValueError(f"Max position size exceeded: {trade_value} > {settings.max_position_size}")

            return True

    def record_loss(self, amount: float):
        with self._lock:
            self._current_daily_loss += amount

    def engage_kill_switch(self):
        with self._lock:
            self._kill_switch = True
            logging.critical("KILL SWITCH ENGAGED")

    def reset_kill_switch(self):
        with self._lock:
            self._kill_switch = False
            logging.info("Kill switch reset")

    def reset_daily_loss(self):
        with self._lock:
            self._current_daily_loss = 0.0
