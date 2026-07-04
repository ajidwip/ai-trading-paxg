import pandas as pd


class RSIIndicator:

    def __init__(self, period: int = 14):

        self.period = period
        self.prices = []

    def update(self, close_price: float):

        self.prices.append(close_price)

        if len(self.prices) < self.period + 1:
            return None

        series = pd.Series(self.prices)

        delta = series.diff()

        gain = (delta.where(delta > 0, 0)).rolling(self.period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(self.period).mean()

        rs = gain / loss

        rsi = 100 - (100 / (1 + rs))

        return float(rsi.iloc[-1])