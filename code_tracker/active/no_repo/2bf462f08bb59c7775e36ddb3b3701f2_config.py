´import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    BINANCE_API_KEY: str = os.getenv("BINANCE_API_KEY", "")
    BINANCE_API_SECRET: str = os.getenv("BINANCE_API_SECRET", "")
    BINANCE_BASE_URL: str = os.getenv("BINANCE_BASE_URL", "https://testnet.binance.vision/api")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./trading_bot.db")
    DEBUG: bool = True

    def validate_testnet(self):
        """
        FAIL-FAST: Ensure we are only connecting to the Binance Testnet.
        """
        if "testnet.binance.vision" not in self.BINANCE_BASE_URL:
            raise ValueError(
                f"CRITICAL SECURITY ERROR: BINANCE_BASE_URL ({self.BINANCE_BASE_URL}) "
                "is not a recognized Binance Testnet URL. Application refused to start."
            )

settings = Settings()
settings.validate_testnet()
´*cascade082Vfile:///c:/Users/dell/Desktop/AntiGravity%20-%20BotTradingProjet%201/backend/config.py