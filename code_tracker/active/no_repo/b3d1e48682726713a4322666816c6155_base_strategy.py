Àfrom abc import ABC, abstractmethod
from typing import List, Dict

class BaseStrategy(ABC):
    def __init__(self, name: str, config: Dict = None):
        self.name = name
        self.config = config or {}

    @abstractmethod
    async def on_candle(self, symbol: str, candles: List[Dict]) -> str:
        """
        Logic to be executed on each new candle.
        Should return 'BUY', 'SELL', or 'HOLD'.
        """
        pass

    def calculate_signals(self, data):
        """Helper for unit testing logic without async if needed."""
        pass
À*cascade082hfile:///c:/Users/dell/Desktop/AntiGravity%20-%20BotTradingProjet%201/backend/strategies/base_strategy.py