Œimport ccxt.async_support as ccxt
from backend.config import settings
import logging

logger = logging.getLogger(__name__)

class BinanceClient:
    def __init__(self):
        self.exchange = ccxt.binance({
            'apiKey': settings.BINANCE_API_KEY,
            'secret': settings.BINANCE_API_SECRET,
            'enableRateLimit': True,
            'options': {
                'defaultType': 'spot',
            }
        })
        # Set the base URL for Testnet
        self.exchange.urls['api']['public'] = settings.BINANCE_BASE_URL.replace('/api', '')
        self.exchange.urls['api']['private'] = settings.BINANCE_BASE_URL.replace('/api', '')

    async def get_balance(self):
        """Fetch real-time Testnet balance."""
        try:
            balance = await self.exchange.fetch_balance()
            # Filter non-zero balances
            return {k: v for k, v in balance['total'].items() if v > 0}
        except Exception as e:
            logger.error(f"Error fetching balance: {e}")
            raise

    async def create_order(self, symbol: str, order_type: str, side: str, amount: float, price: float = None):
        """Create a LIMIT or MARKET order on Testnet."""
        try:
            if order_type.upper() == 'MARKET':
                return await self.exchange.create_market_order(symbol, side, amount)
            elif order_type.upper() == 'LIMIT':
                if price is None:
                    raise ValueError("Price is required for LIMIT orders")
                return await self.exchange.create_order(symbol, 'limit', side, amount, price)
        except Exception as e:
            logger.error(f"Error creating order: {e}")
            raise

    async def close(self):
        await self.exchange.close()
Œ*cascade082dfile:///c:/Users/dell/Desktop/AntiGravity%20-%20BotTradingProjet%201/backend/utils/binance_client.py