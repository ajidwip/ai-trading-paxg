from app.trading.executors.base_executor import BaseExecutor
from app.utils.logger import get_logger
from app.models.trade_position import TradePosition
import time
import random


class PaperExecutor(BaseExecutor):

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

        self.position = None

    def initialize(self):

        self.logger.info("PAPER EXECUTOR READY")

        return None

    def set_margin_type(self):

        return True

    def set_leverage(self):

        return True

    def can_trade(self):

        return True

    def open_position(self, side, price=None):

        order_id = str(int(time.time() * 1000)) + str(random.randint(100,999))

        self.position = TradePosition(
            side=side,
            quantity=0.01,
            entry_price=price,
            unrealized_pnl=0,
            leverage=0
        )

        return {
            "orderId": order_id,
            "status": "FILLED",
            "price": price
        }

    def close_position(
        self,
        side
    ):

        self.position = None

        return True

    def verify_order(
        self,
        side
    ):

        return {
            "status": "FILLED"
        }

    def get_position(self):

        return self.position

    def get_balance(self):

        return 999999

    def get_current_price(self):

        return 0

    def get_unrealized_pnl(self):

        return 0