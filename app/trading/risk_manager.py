from app.utils.logger import get_logger


class RiskManager:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

        # multiplier ATR
        self.sl_multiplier = 1.5
        self.tp_multiplier = 3.0

    def calculate(self, side, entry_price, atr):

        # ATR belum tersedia
        if atr is None or atr <= 0:

            return 0, 0

        if side == "BUY":

            stop_loss = entry_price - (atr * self.sl_multiplier)

            take_profit = entry_price + (atr * self.tp_multiplier)

        else:

            stop_loss = entry_price + (atr * self.sl_multiplier)

            take_profit = entry_price - (atr * self.tp_multiplier)

        self.logger.info(
            f"RISK -> SL={round(stop_loss,2)} TP={round(take_profit,2)}"
        )

        return stop_loss, take_profit