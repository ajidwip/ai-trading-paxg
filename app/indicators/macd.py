import pandas as pd


class MACDIndicator:

    def __init__(self, fast=12, slow=26, signal=9):

        self.fast = fast
        self.slow = slow
        self.signal = signal

        self.prices = []

    def update(self, close_price: float):

        self.prices.append(close_price)

        if len(self.prices) < self.slow:
            return None, None, None

        series = pd.Series(self.prices)

        ema_fast = series.ewm(span=self.fast, adjust=False).mean()
        ema_slow = series.ewm(span=self.slow, adjust=False).mean()

        macd_line = ema_fast - ema_slow
        signal_line = macd_line.ewm(span=self.signal, adjust=False).mean()
        histogram = macd_line - signal_line

        return (
            float(macd_line.iloc[-1]),
            float(signal_line.iloc[-1]),
            float(histogram.iloc[-1])
        )