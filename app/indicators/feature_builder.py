class FeatureBuilder:

    def __init__(self):
        self.last_features = None

    def safe_float(self, value, default=0.0):
        if value is None:
            return default
        return float(value)

    def build(
        self,
        ema20,
        ema50,
        ema200,
        rsi,
        macd,
        atr,
        candle
    ):

        if macd is None:
            macd_line, signal, hist = 0.0, 0.0, 0.0
        else:

            macd_line, signal, hist = macd

            macd_line = 0.0 if macd_line is None else macd_line
            signal = 0.0 if signal is None else signal
            hist = 0.0 if hist is None else hist

        ema20 = 0.0 if ema20 is None else ema20
        ema50 = 0.0 if ema50 is None else ema50
        ema200 = 0.0 if ema200 is None else ema200

        rsi = 50 if rsi is None else rsi
        atr = 0 if atr is None else atr

        features = [

            self.safe_float(ema20),
            self.safe_float(ema50),
            self.safe_float(ema200),

            self.safe_float(rsi),

            self.safe_float(macd_line),
            self.safe_float(signal),
            self.safe_float(hist),

            self.safe_float(atr),

            self.safe_float(candle.volume)

        ]

        self.last_features = features

        return features