class LabelEngine:

    def __init__(
        self,
        point_target=0.0005,
        window=15
    ):
        self.point_target = point_target
        self.window = window

    def generate(
        self,
        current_close,
        future_df
    ):

        buy_target = current_close + self.point_target
        sell_target = current_close - self.point_target

        for _, candle in future_df.iterrows():

            close = candle["close"]

            if close >= buy_target:
                return 2      # BUY

            if close <= sell_target:
                return 0      # SELL

        return 1              # HOLD