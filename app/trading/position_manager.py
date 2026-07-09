import time

from app.utils.logger import get_logger
from app.trading.trade_history import TradeHistory
from app.database.position_repository import PositionRepository
from app.analytics.performance_analyzer import PerformanceAnalyzer
from app.core.app_state import app_state
from app.database.system_status_repository import SystemStatusRepository
from app.trading.rsi_filter import RSIFilter
from app.database.transaction_repository import TransactionRepository
from app.trading.executors.executor_factory import ExecutorFactory
from app.config.settings import (
    BUY_RSI_EXIT,
    SELL_RSI_EXIT,
    TAKE_PROFIT,
    STOP_LOSS,
    TRAILING_STOP,
    AI_MIN_CONFIDENCE
)


class PositionManager:

    def __init__(self):

        self.executor = ExecutorFactory.create()

        self.order_id = None

        self.position_qty = 0.0

        self.trade_history = TradeHistory()

        self.performance = PerformanceAnalyzer(self.trade_history)

        self.status_repository = SystemStatusRepository()

        from app.database.position_repository import PositionRepository
        self.position_repository = PositionRepository()

        self.logger = get_logger(self.__class__.__name__)

        # ==========================
        # POSITION
        # ==========================

        self.position = None

        self.entry_price = 0.0

        self.stop_loss = 0.0

        self.take_profit = 0.0

        self.highest_price = 0.0

        self.lowest_price = 0.0

        self.entry_time = None

        self.atr = 0.0

        # ==========================
        # SAFETY
        # ==========================

        self.last_trade_time = 0

        self.cooldown_seconds = 60

        self.max_position = 1

        self.rsi_filter = RSIFilter()

        self.transaction_repository = TransactionRepository()

        self.trade_id = 0

        self.current_trade_id = None

        self.reverse_counter = 0

    # =======================================
    # SAFETY
    # =======================================

    async def initialize(self):

        row = await self.position_repository.get_open_position()

        if row is None:

            self.logger.info("NO OPEN POSITION")

            return

        self.position = row[0]

        self.entry_price = float(row[1])

        self.stop_loss = float(row[2])

        self.take_profit = float(row[3])

        self.atr = float(row[4])

        self.entry_time = row[5]

        if self.position == "BUY":

            self.highest_price = self.entry_price

            self.lowest_price = 0

        else:

            self.lowest_price = self.entry_price

            self.highest_price = 0

        # =====================================
        # SYNC BINANCE
        # =====================================

        position = self.executor.initialize()

        if position is not None:

            self.position = position.side

            self.entry_price = float(position.entry_price)

            self.position_qty = float(position.quantity)

            self.logger.info(

                f"""
        =============================
        BINANCE POSITION RESTORED

        Side : {self.position}

        Entry : {self.entry_price}

        Qty : {self.position_qty}
        =============================
        """
            )

    def can_trade(self):

        now = time.time()

        if now - self.last_trade_time < self.cooldown_seconds:

            self.logger.info("COOLDOWN ACTIVE")

            return False

        if self.position is not None:

            self.logger.info(

                f"LOCAL POSITION : {self.position}"

            )

            return False

        position = None

        position = self.executor.get_position()

        if position is None:

            self.logger.error("Position not found after order")

            return "FAILED"

        if position is not None:

            self.logger.info(

                "BINANCE STILL HAS POSITION"

            )

            return False

        return True

    def has_position(self):

        return self.position is not None

    def get_position(self):

        return self.position

    # =======================================
    # OPEN POSITION
    # =======================================

    async def open_position(self,

        side,

        price,

        atr,

        ema20,

        ema50,

        ema200,

        rsi,

        macd,

        volume,

        confidence):

        if not self.can_trade():
            return "BLOCKED"

        self.reverse_counter = 0

        order = self.executor.open_position(
            side=side,
            price=price
        )

        if order is None:
            self.logger.error("FAILED OPEN ORDER")
            return "FAILED"

        self.order_id = order["orderId"]

        verify = self.executor.verify_order(
            self.order_id
        )

        self.logger.info(
            f"ORDER STATUS : {verify['status']}"
        )

        self.position = side

        position = None

        position = self.executor.get_position()

        if position is None:

            self.logger.error("Position not found after order")

            return "FAILED"

        self.entry_price = float(

            position.entry_price

        )

        self.position_qty = abs(

            float(position.quantity)

        )

        self.entry_time = time.time()

        self.atr = atr

        if side == "BUY":

            self.highest_price = price

            self.lowest_price = 0

            self.stop_loss = price - (atr * STOP_LOSS)

            self.take_profit = price + (atr * TAKE_PROFIT)

        else:

            self.lowest_price = price

            self.highest_price = 0

            self.stop_loss = price + (atr * STOP_LOSS)

            self.take_profit = price - (atr * TAKE_PROFIT)

            self.order_id = order["orderId"]

        position = None

        position = self.executor.get_position()

        if position is None:

            self.logger.error("Position not found after order")

            return "FAILED"

        if position is not None:

            self.entry_price = float(

                position.entry_price

            )

            self.position_qty = abs(

                float(position.quantity)

            )

        self.last_trade_time = time.time()

        self.trade_id += 1
        self.current_trade_id = self.trade_id

        await self.transaction_repository.save(

            trade_id=self.current_trade_id,

            event="ENTRY",

            side=side,

            price=price,

            ema20=ema20,

            ema50=ema50,

            ema200=ema200,

            rsi=rsi,

            macd=macd,

            atr=atr,

            volume=volume,

            confidence=confidence,

            stop_loss=self.stop_loss,

            take_profit=self.take_profit,

            pnl=None

        )

        self.logger.info(
            f"""
            ==============================
            POSITION OPENED

            Side  : {side}
            Entry : {price:.2f}

            SL    : {self.stop_loss:.2f}
            TP    : {self.take_profit:.2f}

            ATR   : {atr:.2f}
            ==============================
            """
                    )

        app_state.position = self.position

        app_state.entry = self.entry_price

        app_state.sl = self.stop_loss

        app_state.tp = self.take_profit

        await self.position_repository.save_position(
            side=self.position,
            entry=self.entry_price,
            stop_loss=self.stop_loss,
            take_profit=self.take_profit,
            atr=self.atr,
            open_time=int(self.entry_time)
        )
        return "OPENED"

    # =======================================
    # CHECK EXIT
    # =======================================

    async def check_exit(
        self,
        current_price,
        previous_rsi,
        current_rsi,
        ema20,
        ema50,
        ema200,
        macd,
        volume,
        ai_signal,
        ai_confidence
    ):

        if self.position is None:
            return None

        # ---------------- BUY ----------------

        if self.position == "BUY":

            # if current_price > self.highest_price:
            #     self.highest_price = current_price

            # trailing_stop = self.highest_price - (self.atr * TRAILING_STOP)

            # if current_price <= trailing_stop:
            #     self.logger.info("TRAILING STOP BUY")
            #     return await self.close_position(
            #         current_price=current_price,
            #         exit_reason="TRAILING_STOP",
            #         ema20=ema20,
            #         ema50=ema50,
            #         ema200=ema200,
            #         rsi=current_rsi,
            #         macd=macd,
            #         volume=volume
            #     )

            # if current_price <= self.stop_loss:
            #     self.logger.info("STOP LOSS BUY")
            #     return await self.close_position(
            #         current_price=current_price,
            #         exit_reason="STOP_LOSS",
            #         ema20=ema20,
            #         ema50=ema50,
            #         ema200=ema200,
            #         rsi=current_rsi,
            #         macd=macd,
            #         volume=volume
            #     )

            # # RSI EXIT BUY
            # if self.rsi_filter.buy_exit(
            #     previous_rsi,
            #     current_rsi
            # ):
            #     self.logger.info("RSI EXIT BUY")
            #     return await self.close_position(
            #         current_price=current_price,
            #         exit_reason="RSI_EXIT",
            #         ema20=ema20,
            #         ema50=ema50,
            #         ema200=ema200,
            #         rsi=current_rsi,
            #         macd=macd,
            #         volume=volume
            #     )

            # ===========================
            # AI REVERSE EXIT BUY
            # ===========================

            if ai_signal == "SELL" and ai_confidence >= AI_MIN_CONFIDENCE:

                self.reverse_counter += 1

            else:

                self.reverse_counter = 0


            if self.reverse_counter >= 1:

                self.logger.info(
                    f"AI REVERSE EXIT BUY ({self.reverse_counter})"
                )

                self.reverse_counter = 0

                return await self.close_position(
                    current_price=current_price,
                    exit_reason="AI_REVERSE",
                    ema20=ema20,
                    ema50=ema50,
                    ema200=ema200,
                    rsi=current_rsi,
                    macd=macd,
                    volume=volume
                )


            #if current_price >= self.take_profit:
              #  self.logger.info("TAKE PROFIT BUY")
               # return await self.close_position(current_price)

        # ---------------- SELL ----------------

        else:

            # if self.lowest_price == 0 or current_price < self.lowest_price:
            #     self.lowest_price = current_price

            # trailing_stop = self.lowest_price + (self.atr * TRAILING_STOP)

            # if current_price >= trailing_stop:
            #     self.logger.info("TRAILING STOP SELL")
            #     return await self.close_position(
            #         current_price=current_price,
            #         exit_reason="TRAILING_STOP",
            #         ema20=ema20,
            #         ema50=ema50,
            #         ema200=ema200,
            #         rsi=current_rsi,
            #         macd=macd,
            #         volume=volume
            #     )


            # if current_price >= self.stop_loss:
            #     self.logger.info("STOP LOSS SELL")
            #     return await self.close_position(
            #         current_price=current_price,
            #         exit_reason="STOP_LOSS",
            #         ema20=ema20,
            #         ema50=ema50,
            #         ema200=ema200,
            #         rsi=current_rsi,
            #         macd=macd,
            #         volume=volume
            #     )

            # # RSI EXIT SELL
            # if self.rsi_filter.sell_exit(
            #     previous_rsi,
            #     current_rsi
            # ):
            #     self.logger.info("RSI EXIT SELL")
            #     return await self.close_position(
            #         current_price=current_price,
            #         exit_reason="RSI_EXIT",
            #         ema20=ema20,
            #         ema50=ema50,
            #         ema200=ema200,
            #         rsi=current_rsi,
            #         macd=macd,
            #         volume=volume
            #     )

            # ===========================
            # AI REVERSE EXIT SELL
            # ===========================

            if ai_signal == "BUY" and ai_confidence >= AI_MIN_CONFIDENCE:

                self.reverse_counter += 1

            else:

                self.reverse_counter = 0


            if self.reverse_counter >= 1:

                self.logger.info(
                    f"AI REVERSE EXIT SELL ({self.reverse_counter})"
                )

                self.reverse_counter = 0

                return await self.close_position(
                    current_price=current_price,
                    exit_reason="AI_REVERSE",
                    ema20=ema20,
                    ema50=ema50,
                    ema200=ema200,
                    rsi=current_rsi,
                    macd=macd,
                    volume=volume
                )

            #if current_price <= self.take_profit:
             #   self.logger.info("TAKE PROFIT SELL")
              #  return await self.close_position(current_price)

        return None

    async def check_take_profit(self,
        current_price):

        if self.position is None:
            return

        #self.logger.info(
         #       f"LIVE PRICE -> {current_price}"
          #  )

        # BUY
        if self.position == "BUY":

            if current_price >= self.take_profit:

                self.logger.info(
                    f"REALTIME TP BUY -> {current_price}"
                )

                await self.close_position(
                    current_price=current_price,
                    exit_reason="TAKE_PROFIT",
                    ema20=None,
                    ema50=None,
                    ema200=None,
                    rsi=None,
                    macd=None,
                    volume=None
                )

        # SELL
        else:

            if current_price <= self.take_profit:

                self.logger.info(
                    f"REALTIME TP SELL -> {current_price}"
                )

                await self.close_position(
                    current_price=current_price,
                    exit_reason="TAKE_PROFIT",
                    ema20=None,
                    ema50=None,
                    ema200=None,
                    rsi=None,
                    macd=None,
                    volume=None
                )

    # =======================================
    # CLOSE POSITION
    # =======================================

    async def close_position(self,
        current_price,
        exit_reason,
        ema20,
        ema50,
        ema200,
        rsi,
        macd,
        volume):

        if self.position is None:
            return "NO POSITION"
        
        self.reverse_counter = 0

        pnl = self.executor.get_unrealized_pnl()

        self.trade_history.add_trade(
            self.position,
            self.entry_price,
            current_price ,
            pnl
        )
        self.logger.info(f"TRADE HISTORY SIZE: {len(self.trade_history.history)}")
        self.logger.info("=================================")
        self.logger.info(f"POSITION CLOSED : {self.position}")
        self.logger.info(f"ENTRY           : {self.entry_price}")
        self.logger.info(f"EXIT            : {current_price }")
        self.logger.info(f"PnL             : {pnl:.2f}")
        self.logger.info(f"TOTAL TRADE     : {self.trade_history.total_trade()}")
        self.logger.info(f"WIN RATE        : {self.trade_history.win_rate()} %")
        self.logger.info(f"TOTAL PNL       : {self.trade_history.total_profit():.2f}")
        self.logger.info("=================================")

        side = self.position

        entry = self.entry_price

        await self.transaction_repository.save(

            trade_id=self.current_trade_id,

            event=exit_reason,

            side=side,

            price=current_price,

            ema20=ema20,

            ema50=ema50,

            ema200=ema200,

            rsi=rsi,

            macd=macd,

            atr=self.atr,

            volume=volume,

            confidence=None,

            stop_loss=self.stop_loss,

            take_profit=self.take_profit,

            pnl=pnl

        )

        self.position = None
        self.entry_price = 0
        self.stop_loss = 0
        self.take_profit = 0
        self.highest_price = 0
        self.lowest_price = 0
        self.entry_time = None
        self.atr = 0

        self.last_trade_time = time.time()

        await self.position_repository.close_position(
            exit_price=current_price ,
            close_time=int(time.time())
        )
        report = self.performance.generate_report()

        app_state.position = None

        app_state.entry = 0

        app_state.sl = 0

        app_state.tp = 0

        app_state.total_trade = self.trade_history.total_trade()

        app_state.win_rate = self.trade_history.win_rate()

        app_state.total_pnl = self.trade_history.total_profit()

        self.logger.info(report)

        result = self.executor.close_position(side)

        if result is None:

            self.logger.error(

                "FAILED CLOSE POSITION"

            )

            return

        await self.status_repository.update(
            current_price=current_price ,
            signal="CLOSED",
            confidence=0,
            position=None,
            entry=0,
            stop_loss=0,
            take_profit=0
        )

        self.current_trade_id = None

        self.position_qty = 0

        self.order_id = None

        return {
            "status": "CLOSED",
            "side": side,
            "entry": entry,
            "exit": current_price ,
            "pnl": pnl
        }
    # =======================================
    # STATUS
    # =======================================

    def status(self):

        if self.position is None:

            return {
                "position": None
            }

        return {

            "position": self.position,
            "entry": self.entry_price,
            "qty": self.position_qty,
            "sl": self.stop_loss,
            "tp": self.take_profit,
            "highest": self.highest_price,
            "lowest": self.lowest_price,
            "atr": self.atr
        }

        # ===================================================
        # SINGLETON INSTANCE
        # ===================================================

        #position_manager = PositionManager()