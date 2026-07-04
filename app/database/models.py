from dataclasses import dataclass


@dataclass
class Candle:

    symbol: str

    open: float

    high: float

    low: float

    close: float

    volume: float

    open_time: int

    close_time: int