from dataclasses import dataclass


@dataclass
class TradePosition:

    side: str

    quantity: float

    entry_price: float

    unrealized_pnl: float

    leverage: int