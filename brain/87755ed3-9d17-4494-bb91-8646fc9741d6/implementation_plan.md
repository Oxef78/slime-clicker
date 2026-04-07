# Implementation Plan - Phase 1: Core Infrastructure

Initialize a modular trading bot platform connected to Binance Spot Testnet.

## User Review Required

> [!IMPORTANT]
> This system is strictly for **Binance Testnet**. You must provide your Testnet API Key and Secret in the `.env` file. The application will fail-fast if a production URL is detected.

## Proposed Changes

### Project Structure
A modular structure to separate logic, strategies, and persistence.

```text
/
├── backend/
│   ├── api/                # FastAPI endpoints
│   ├── engine/             # BotManager & task loops
│   ├── models/             # SQLModel schemas
│   ├── strategies/         # Trading strategies (BaseStrategy)
│   ├── utils/
│   │   └── binance_client.py # CCXT wrapper
│   ├── config.py           # Env & Fail-fast validation
│   └── main.py             # FastAPI entry point
├── frontend/               # React (Vite)
├── tests/
│   ├── conftest.py
│   ├── test_unit.py
│   └── test_exchange.py
├── .env.example
├── requirements.txt
└── pyproject.toml
```

### [NEW] [config.py](file:///c:/Users/dell/Desktop/AntiGravity - BotTradingProjet 1/backend/config.py)
This file will handle environment variables and ensure `BINANCE_BASE_URL` is set to the testnet.

### [NEW] [binance_client.py](file:///c:/Users/dell/Desktop/AntiGravity - BotTradingProjet 1/backend/utils/binance_client.py)
A wrapper for CCXT to interact with the Binance Testnet.

## Phase 2: Bot Engine & Strategy

### [NEW] [base_strategy.py](file:///c:/Users/dell/Desktop/AntiGravity - BotTradingProjet 1/backend/strategies/base_strategy.py)
An abstract base class for all strategies, defining the interface for signal calculation and execution.

### [NEW] [sma_strategy.py](file:///c:/Users/dell/Desktop/AntiGravity - BotTradingProjet 1/backend/strategies/sma_strategy.py)
A concrete implementation of the Simple Moving Average strategy.

### [NEW] [bot_manager.py](file:///c:/Users/dell/Desktop/AntiGravity - BotTradingProjet 1/backend/engine/bot_manager.py)
Gathers klines via WebSocket or polling, and runs the strategy logic in a loop.

### [NEW] [schemas.py](file:///c:/Users/dell/Desktop/AntiGravity - BotTradingProjet 1/backend/models/schemas.py)
SQLModel schemas for `Bot`, `Trade`, and `ExecutionReport`.

## Phase 3: Frontend Dashboard

### [NEW] [frontend/](file:///c:/Users/dell/Desktop/AntiGravity - BotTradingProjet 1/frontend/)
Initializing a React project using Vite.

### Themes & Components
- **Tailwind CSS**: For all styling.
- **Lucide React**: For icons.
- **Dashboard Layout**: A sidebar for navigation and a main content area for bot management and portfolio overview.

### Features
- **Portfolio Panel**: Displays real-time Testnet balances.
- **Bot List**: Overview of all bots, their status, and PnL.

## Verification Plan
### Manual Verification
- Verify the dashboard loads correctly.
- Check if balances are fetched and displayed from the backend.
