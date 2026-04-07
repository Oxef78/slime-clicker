Ä
from backend.strategies.base_strategy import BaseStrategy
from typing import List, Dict
import pandas as pd

class SMAStrategy(BaseStrategy):
    def __init__(self, name: str, short_window: int = 10, long_window: int = 20):
        super().__init__(name, {"short_window": short_window, "long_window": long_window})
        self.short_window = short_window
        self.long_window = long_window

    async def on_candle(self, symbol: str, candles: List[Dict]) -> str:
        """
        candles: list of dicts with 'timestamp', 'open', 'high', 'low', 'close', 'volume'
        """
        if len(candles) < self.long_window + 1:
            return "HOLD"

        df = pd.DataFrame(candles)
        df['sma_short'] = df['close'].rolling(window=self.short_window).mean()
        df['sma_long'] = df['close'].rolling(window=self.long_window).mean()

        # Simple crossover logic
        current_short = df['sma_short'].iloc[-1]
        current_long = df['sma_long'].iloc[-1]
        previous_short = df['sma_short'].iloc[-2]
        previous_long = df['sma_long'].iloc[-2]

        if previous_short <= previous_long and current_short > current_long:
            return "BUY"
        elif previous_short >= previous_long and current_short < current_long:
            return "SELL"
        
        return "HOLD"
Ä
*cascade082gfile:///c:/Users/dell/Desktop/AntiGravity%20-%20BotTradingProjet%201/backend/strategies/sma_strategy.py