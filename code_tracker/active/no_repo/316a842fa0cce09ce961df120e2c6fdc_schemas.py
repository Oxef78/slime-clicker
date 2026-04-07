Ä	from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

class Bot(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    symbol: str
    strategy_name: str
    status: str = "stopped"  # running, stopped, error
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    trades: List["Trade"] = Relationship(back_populates="bot")

class Trade(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    bot_id: int = Field(foreign_key="bot.id")
    symbol: str
    side: str  # buy, sell
    amount: float
    price: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    order_id: str
    
    bot: Bot = Relationship(back_populates="trades")

class ExecutionReport(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    order_id: str
    client_order_id: str
    symbol: str
    side: str
    order_type: str
    status: str
    executed_qty: float
    cumulative_filled_qty: float
    last_executed_price: float
    last_executed_qty: float
    transaction_time: datetime
Ä	*cascade082^file:///c:/Users/dell/Desktop/AntiGravity%20-%20BotTradingProjet%201/backend/models/schemas.py