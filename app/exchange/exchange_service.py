from app.utils.logger import get_logger
from app.exchange.binance_exchange import BinanceExchange


class ExchangeService:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

        self.mode = "paper"  # paper | binance

        self.paper_balance = 1000
        self.position = None

        self.binance = BinanceExchange()

    async def open_order(self, side, price, qty=1):

        if self.mode == "paper":

            self.position = {
                "side": side,
                "entry": price,
                "qty": qty
            }

            self.logger.info(f"PAPER OPEN {side} @ {price}")

            return self.position

        else:

            return self.binance.open_order(
                symbol="PAXGUSDT",
                side=side,
                quantity=qty
            )

    async def close_order(self, price):

        if self.mode == "paper":

            if self.position is None:
                return None

            entry = self.position["entry"]
            side = self.position["side"]

            pnl = (price - entry) if side == "BUY" else (entry - price)

            self.paper_balance += pnl

            self.logger.info(
                f"PAPER CLOSE {side} PnL={pnl:.2f} BAL={self.paper_balance:.2f}"
            )

            self.position = None

            return pnl

        else:

            if self.position is None:
                return None

            return self.binance.close_order(
                symbol="PAXGUSDT",
                side=self.position["side"],
                quantity=self.position["qty"]
            )

    def get_balance(self):

        return self.balance