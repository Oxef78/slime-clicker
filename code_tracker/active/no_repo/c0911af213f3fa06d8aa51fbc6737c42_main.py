´from fastapi import FastAPI
from backend.config import settings

app = FastAPI(title="BotTradingProjet 1 - Binance Testnet Only")

@app.get("/")
async def root():
    return {"status": "online", "mode": "Binance Testnet Only"}

@app.get("/health")
async def health():
    return {"status": "ok"}
´*cascade082Tfile:///c:/Users/dell/Desktop/AntiGravity%20-%20BotTradingProjet%201/backend/main.py