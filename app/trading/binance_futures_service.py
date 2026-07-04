from binance.um_futures import UMFutures

from app.config.settings import (
    BINANCE_API_KEY,
    BINANCE_API_SECRET,
    BINANCE_SYMBOL,
    BINANCE_LEVERAGE,
    BINANCE_MARGIN_TYPE,
    TRADE_RISK_PERCENT,
    MIN_TRADE_USDT,
    MAX_TRADE_USDT
)

from app.utils.logger import get_logger


class BinanceFuturesService:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

        self.client = UMFutures(

            key=BINANCE_API_KEY,

            secret=BINANCE_API_SECRET

        )

    # ==========================================
    # CONNECTION
    # ==========================================

    def ping(self):

        return self.client.time()

    # ==========================================
    # SYMBOL PRICE
    # ==========================================

    def get_price(self):

        ticker = self.client.ticker_price(

            symbol=BINANCE_SYMBOL

        )

        return float(ticker["price"])

    # ==========================================
    # BALANCE
    # ==========================================

    def get_balance(self):

        balances = self.client.balance()

        for item in balances:

            if item["asset"] == "USDT":

                return float(item["balance"])

        return 0

    # ==========================================
    # SET CROSS
    # ==========================================

    def set_margin_type(self):

        try:

            return self.client.change_margin_type(

                symbol=BINANCE_SYMBOL,

                marginType=BINANCE_MARGIN_TYPE

            )

        except Exception as ex:

            self.logger.info(ex)

    # ==========================================
    # SET LEVERAGE
    # ==========================================

    def set_leverage(self):

        return self.client.change_leverage(

            symbol=BINANCE_SYMBOL,

            leverage=BINANCE_LEVERAGE

        )

    # ==========================================
    # POSITION
    # ==========================================

    def get_position(self):

        positions = self.client.get_position_risk()

        for p in positions:

            if p["symbol"] == BINANCE_SYMBOL:

                qty = float(p["positionAmt"])

                if qty != 0:

                    return p

        return None

    # ==========================================
    # POSITION SIDE
    # ==========================================

    def get_position_side(self):

        pos = self.get_position()

        if pos is None:

            return None

        qty = float(pos["positionAmt"])

        if qty > 0:

            return "BUY"

        return "SELL"

    # ==========================================
    # ENTRY PRICE
    # ==========================================

    def get_entry_price(self):

        pos = self.get_position()

        if pos is None:

            return None

        return float(pos["entryPrice"])

    # ==========================================
    # POSITION SIZE
    # ==========================================

    def get_position_qty(self):

        pos = self.get_position()

        if pos is None:

            return 0

        return abs(

            float(pos["positionAmt"])

        )

    # ==========================================
    # CURRENT PNL
    # ==========================================

    def get_unrealized_pnl(self):

        pos = self.get_position()

        if pos is None:

            return 0

        return float(

            pos["unRealizedProfit"]

        )

    # ==========================================
    # CALCULATE LOT
    # ==========================================

    def calculate_quantity(self):

        balance = self.get_balance()

        if balance <= 0:

            return 0

        margin = balance * (TRADE_RISK_PERCENT / 100)

        if margin < MIN_TRADE_USDT:

            margin = MIN_TRADE_USDT

        if margin > MAX_TRADE_USDT:

            margin = MAX_TRADE_USDT

        price = self.get_price()

        qty = (

            margin *

            BINANCE_LEVERAGE

        ) / price

        qty = round(qty, 3)

        self.logger.info(

            f"""

    Balance : {balance}

    Margin : {margin}

    Qty : {qty}

    """

        )

        return qty

    # ==========================================
    # BUY
    # ==========================================

    def market_buy(self):

        qty = self.calculate_quantity()

        if qty <= 0:

            self.logger.error(

                "Balance Empty"

            )

            return None

        order = self.client.new_order(

            symbol=BINANCE_SYMBOL,

            side="BUY",

            type="MARKET",

            quantity=qty

        )

        self.logger.info(

            f"BUY MARKET {qty}"

        )

        return order

    # ==========================================
    # SELL
    # ==========================================

    def market_sell(self):

        qty = self.calculate_quantity()

        if qty <= 0:

            self.logger.error(

                "Balance Empty"

            )

            return None

        order = self.client.new_order(

            symbol=BINANCE_SYMBOL,

            side="SELL",

            type="MARKET",

            quantity=qty

        )

        self.logger.info(

            f"SELL MARKET {qty}"

        )

        return order

    # ==========================================
    # OPEN
    # ==========================================

    def open_position(self, side):

        if side == "BUY":

            return self.market_buy()

        return self.market_sell()

    # ==========================================
    # CLOSE
    # ==========================================

    def close_position(self, side):

        qty = self.get_position_qty()

        if qty <= 0:

            return None

        close_side = "SELL"

        if side == "SELL":

            close_side = "BUY"

        order = self.client.new_order(

            symbol=BINANCE_SYMBOL,

            side=close_side,

            type="MARKET",

            quantity=qty,

            reduceOnly="true"

        )

        self.logger.info(

            f"CLOSE {side}"

        )

        return order

    # ==========================================
    # CANCEL ALL
    # ==========================================

    def cancel_all_orders(self):

        return self.client.cancel_open_orders(

            symbol=BINANCE_SYMBOL

        )

    # ==========================================
    # VERIFY
    # ==========================================

    def verify_order(self, order_id):

        return self.client.query_order(

            symbol=BINANCE_SYMBOL,

            orderId=order_id

        )