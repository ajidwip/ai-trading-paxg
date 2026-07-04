import pandas as pd


class ATRIndicator:

    def __init__(self, period: int = 14):

        self.period = period

        self.highs = []
        self.lows = []
        self.closes = []

    def update(self, high: float, low: float, close: float):

        self.highs.append(high)
        self.lows.append(low)
        self.closes.append(close)

        if len(self.closes) < self.period + 1:
            return None

        df = pd.DataFrame({
            "high": self.highs,
            "low": self.lows,
            "close": self.closes
        })

        df["prev_close"] = df["close"].shift(1)

        df["tr"] = df.apply(
            lambda row: max(
                row["high"] - row["low"],
                abs(row["high"] - row["prev_close"]) if pd.notna(row["prev_close"]) else 0,
                abs(row["low"] - row["prev_close"]) if pd.notna(row["prev_close"]) else 0
            ),
            axis=1
        )

        atr = df["tr"].rolling(self.period).mean()

        return float(atr.iloc[-1])