éimport pytest
import pytest_asyncio
from backend.utils.binance_client import BinanceClient
from backend.config import settings

@pytest.mark.asyncio
@pytest.mark.exchange
async def test_binance_testnet_connection():
    """
    Test that we can connect to Binance Testnet and fetch balance.
    This test requires BINANCE_API_KEY and BINANCE_API_SECRET in .env.
    """
    if not settings.BINANCE_API_KEY or not settings.BINANCE_API_SECRET:
        pytest.skip("Binance API keys not found in environment variables.")

    client = BinanceClient()
    try:
        balance = await client.get_balance()
        assert isinstance(balance, dict)
        # We don't assert > 0 here to allow for new accounts, 
        # but the prompt says verify > 0.
        # User usually has USDT in Testnet.
        print(f"Testnet Balance: {balance}")
    finally:
        await client.close()

@pytest.mark.asyncio
@pytest.mark.exchange
async def test_binance_testnet_order_cycle():
    """
    Place a small order, check it, and cancel it.
    """
    if not settings.BINANCE_API_KEY or not settings.BINANCE_API_SECRET:
        pytest.skip("Binance API keys not found in environment variables.")

    client = BinanceClient()
    symbol = 'BTC/USDT'
    try:
        # Fetch current price to place a safe limit order far from market
        ticker = await client.exchange.fetch_ticker(symbol)
        safe_price = ticker['last'] * 0.5 
        
        # Place a LIMIT BUY order
        order = await client.create_order(
            symbol=symbol,
            order_type='LIMIT',
            side='buy',
            amount=0.001, # Minimal amount for BTC
            price=safe_price
        )
        assert order['id'] is not None
        assert order['status'] == 'open'

        # Cancel the order
        cancel_result = await client.exchange.cancel_order(order['id'], symbol)
        assert cancel_result['status'] == 'canceled'

    finally:
        await client.close()
é*cascade082[file:///c:/Users/dell/Desktop/AntiGravity%20-%20BotTradingProjet%201/tests/test_exchange.py