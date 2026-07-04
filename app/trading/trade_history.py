from app.utils.logger import get_logger


class TradeHistory:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

        self.history = []

    def add_trade(
        self,
        side,
        entry,
        exit_price,
        pnl
    ):

        trade = {

            "side": side,
            "entry": entry,
            "exit": exit_price,
            "pnl": pnl
        }

        self.history.append(trade)

        self.logger.info(
            f"TRADE HISTORY SAVED -> {trade}"
        )

    def total_trade(self):

        return len(self.history)

    def total_profit(self):

        return sum(
            x["pnl"]
            for x in self.history
        )

    def win_rate(self):

        if len(self.history) == 0:
            return 0

        win = len(
            [
                x
                for x in self.history
                if x["pnl"] > 0
            ]
        )

        return round(
            win / len(self.history) * 100,
            2
        )