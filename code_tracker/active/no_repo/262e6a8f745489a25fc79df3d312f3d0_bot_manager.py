ÿimport asyncio
import logging
from typing import Dict, List
from backend.utils.binance_client import BinanceClient
from backend.strategies.base_strategy import BaseStrategy
from backend.models.schemas import Bot
import ccxt.async_support as ccxt

logger = logging.getLogger(__name__)

class BotManager:
    def __init__(self):
        self.active_bots: Dict[int, asyncio.Task] = {}
        self.client = BinanceClient()

    async def start_bot(self, bot_config: Bot, strategy: BaseStrategy):
        if bot_config.id in self.active_bots:
            logger.warning(f"Bot {bot_config.id} is already running.")
            return

        task = asyncio.create_task(self._bot_loop(bot_config, strategy))
        self.active_bots[bot_config.id] = task
        logger.info(f"Started bot {bot_config.name} (ID: {bot_config.id})")

    async def stop_bot(self, bot_id: int):
        if bot_id in self.active_bots:
            task = self.active_bots.pop(bot_id)
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                logger.info(f"Bot {bot_id} stopped.")

    async def _bot_loop(self, bot_config: Bot, strategy: BaseStrategy):
        try:
            while True:
                # 1. Fetch recent klines (e.g., 1m)
                # Note: In Phase 4 we'll use WebSockets, but for now we poll
                kline_data = await self.client.exchange.fetch_ohlcv(bot_config.symbol, timeframe='1m', limit=100)
                
                # Convert to standard format for strategies
                candles = [
                    {
                        'timestamp': k[0],
                        'open': k[1],
                        'high': k[2],
                        'low': k[3],
                        'close': k[4],
                        'volume': k[5]
                    } for k in kline_data
                ]

                # 2. Get signal from strategy
                signal = await strategy.on_candle(bot_config.symbol, candles)
                
                if signal == "BUY":
                    logger.info(f"BOT {bot_config.id} - SIGNAL: BUY {bot_config.symbol}")
                    # In a real scenario, we'd check balance and place order
                    # await self.client.create_order(bot_config.symbol, 'MARKET', 'buy', amount=...)
                elif signal == "SELL":
                    logger.info(f"BOT {bot_config.id} - SIGNAL: SELL {bot_config.symbol}")
                    # await self.client.create_order(bot_config.symbol, 'MARKET', 'sell', amount=...)

                # 3. Wait for the next candle (polling every 10s for now)
                await asyncio.sleep(10)

        except asyncio.CancelledError:
            logger.info(f"Loop for bot {bot_config.id} cancelled.")
        except Exception as e:
            logger.error(f"Error in bot {bot_config.id} loop: {e}")
            bot_config.status = "error"

    async def close(self):
        for bot_id in list(self.active_bots.keys()):
            await self.stop_bot(bot_id)
        await self.client.close()

bot_manager = BotManager()
ÿ*cascade082bfile:///c:/Users/dell/Desktop/AntiGravity%20-%20BotTradingProjet%201/backend/engine/bot_manager.py