›import pytest
from backend.strategies.sma_strategy import SMAStrategy

@pytest.mark.asyncio
@pytest.mark.unit
async def test_sma_strategy_logic():
    strategy = SMAStrategy("test_sma", short_window=2, long_window=4)
    
    # Not enough data
    candles = [
        {'close': 10},
        {'close': 11},
        {'close': 12},
    ]
    signal = await strategy.on_candle("BTC/USDT", candles)
    assert signal == "HOLD"

    # Bullish Crossover
    # Short window (2): (11+12)/2 = 11.5
    # Long window (4): (10+10+11+12)/4 = 10.75
    # Previous candles needed for crossover check
    candles = [
        {'close': 10},
        {'close': 10},
        {'close': 10},
        {'close': 10}, # Prev Short: 10, Prev Long: 10
        {'close': 12}, # Current Short: (10+12)/2 = 11, Current Long: (10+10+10+12)/4 = 10.5
    ]
    # Current short (11) > Current long (10.5)
    # Previous short (10) == Previous long (10)
    # This should trigger a BUY
    signal = await strategy.on_candle("BTC/USDT", candles)
    assert signal == "BUY"

    # Bearish Crossover
    candles = [
        {'close': 20},
        {'close': 20},
        {'close': 20},
        {'close': 20}, # Prev Short: 20, Prev Long: 20
        {'close': 10}, # Current Short: (20+10)/2 = 15, Current Long: (20+20+20+10)/4 = 17.5
    ]
    # Current short (15) < Current long (17.5)
    # Previous short (20) == Previous long (20)
    # This should trigger a SELL
    signal = await strategy.on_candle("BTC/USDT", candles)
    assert signal == "SELL"
›*cascade082Wfile:///c:/Users/dell/Desktop/AntiGravity%20-%20BotTradingProjet%201/tests/test_unit.py