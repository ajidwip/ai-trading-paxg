from app.utils.logger import get_logger


class ExchangeService:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

    def open_buy(self, price):

        self.logger.info(
            f"[PAPER] BUY @ {price:.2f}"
        )

        return True

    def open_sell(self, price):

        self.logger.info(
            f"[PAPER] SELL @ {price:.2f}"
        )

        return True

    def close_buy(self, price):

        self.logger.info(
            f"[PAPER] CLOSE BUY @ {price:.2f}"
        )

        return True

    def close_sell(self, price):

        self.logger.info(
            f"[PAPER] CLOSE SELL @ {price:.2f}"
        )

        return True