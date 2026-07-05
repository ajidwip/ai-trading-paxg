from app.trading.executors.base_executor import BaseExecutor
from app.trading.binance_futures_service import BinanceFuturesService
from app.models.trade_position import TradePosition
from app.config.settings import (
    BINANCE_LEVERAGE
)


class BinanceExecutor(BaseExecutor):

    def __init__(self):

        self.exchange = BinanceFuturesService()

    def initialize(self):

        self.set_margin_type()

        self.set_leverage()

        return self.get_position()

    def set_margin_type(self):

        return self.exchange.set_margin_type()

    def set_leverage(self):

        return self.exchange.set_leverage()

    def can_trade(self):

        return self.exchange.get_position() is None

    def open_position(
        self,
        side,
        price=None
    ):

        return self.exchange.open_position(side)

    def close_position(
        self,
        side
    ):

        return self.exchange.close_position(side)

    def verify_order(
        self,
        order_id
    ):

        return self.exchange.verify_order(order_id)

    def get_position(self):

        position = self.exchange.get_position()

        if position is None:
            return None

        qty = float(position["positionAmt"])

        return TradePosition(

            side="BUY" if qty > 0 else "SELL",

            quantity=abs(qty),

            entry_price=float(position["entryPrice"]),

            unrealized_pnl=float(position["unRealizedProfit"]),

            leverage=BINANCE_LEVERAGE

        )

    def get_balance(self):

        return self.exchange.get_balance()

    def get_current_price(self):

        return self.exchange.get_price()

    def get_unrealized_pnl(self):

        return self.exchange.get_unrealized_pnl()