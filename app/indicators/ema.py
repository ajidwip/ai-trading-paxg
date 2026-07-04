import pandas as pd


class EMAIndicator:

    def __init__(self, period: int = 20):

        self.period = period
        self.prices = []

    def update(self, close_price: float):

        self.prices.append(close_price)

        # butuh minimal data
        if len(self.prices) < self.period:
            return None

        series = pd.Series(self.prices)

        ema = series.ewm(span=self.period, adjust=False).mean()

        return float(ema.iloc[-1])