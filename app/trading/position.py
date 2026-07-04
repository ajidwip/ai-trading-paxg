from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Position:

    side: str

    entry_price: float

    quantity: float = 1.0

    stop_loss: float = 0.0

    take_profit: float = 0.0

    open_time: datetime = field(default_factory=datetime.now)

    is_open: bool = True