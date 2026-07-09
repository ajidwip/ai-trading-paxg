from app.utils.logger import get_logger
from app.trading.position_manager import PositionManager
from app.trading.exchange_service import ExchangeService
import asyncio
from app.core.app_state import app_state
from app.database.system_status_repository import SystemStatusRepository

from app.trading.rsi_filter import RSIFilter
from app.config.settings import AI_MIN_CONFIDENCE


class TradingEngine:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

        self.position_manager = PositionManager()

        self.exchange = ExchangeService()

        self.status_repository = SystemStatusRepository()

        # minimal confidence AI
        self.min_probability = AI_MIN_CONFIDENCE
        

    async def initialize(self):

        await self.position_manager.initialize()

        self.logger.info("Trading Engine Ready")

    async def process(self,
        signal,
        price,
        atr,
        probability,
        previous_rsi,
        current_rsi,
        ema20,
        ema50,
        ema200,
        macd,
        volume):

        # ==========================================
        # CHECK EXIT
        # ==========================================

        if self.position_manager.has_position():

            result = await self.position_manager.check_exit(
                current_price=price,

                previous_rsi=previous_rsi,

                current_rsi=current_rsi,

                ema20=ema20,

                ema50=ema50,

                ema200=ema200,

                macd=macd,

                volume=volume,
                
                ai_signal=signal,

                ai_confidence=float(max(probability))

            )

            if result is not None:

                self.logger.info(f"POSITION CLOSED -> {result}")

                return result

            return None

        # ==========================================
        # AI CONFIDENCE
        # ==========================================

        confidence = max(probability)

        self.logger.info(
            f"AI Confidence : {confidence:.2f}"
        )

        app_state.current_price = price
        app_state.last_signal = signal
        app_state.last_probability = confidence

        if confidence < self.min_probability:

            self.logger.info(
                "SIGNAL IGNORED (LOW CONFIDENCE)"
            )

            return None

        # ==========================================
        # OPEN BUY
        # ==========================================

        if signal == "BUY":

            #if not (price > ema50):

            #    self.logger.info(
            #        f"BUY REJECTED | PRICE < EMA 50 ({price} -> {ema50})"
            #    )

            #    return None

            #self.logger.info(
            #    f"PRICE > EMA 50 DETECTED ({price} -> {ema50})"
            #)

            # if not RSIFilter.buy_cross(previous_rsi, current_rsi):

            #     self.logger.info(
            #         f"BUY REJECTED | RSI NOT CROSS ({previous_rsi} -> {current_rsi})"
            #     )

            #     return None

            # self.logger.info(
            #     f"BUY CROSS DETECTED ({previous_rsi} -> {current_rsi})"
            # )

            result = await self.position_manager.open_position(
                side="BUY",
                price=price,
                atr=atr,
                ema20=ema20,
                ema50=ema50,
                ema200=ema200,
                rsi=current_rsi,
                macd=macd,
                volume=volume,
                confidence=confidence
            )

            await self.status_repository.update(
                current_price=price,
                signal=signal,
                confidence=confidence,
                position="BUY",
                entry=self.position_manager.entry_price,
                stop_loss=self.position_manager.stop_loss,
                take_profit=self.position_manager.take_profit
            )

            self.logger.info(f"BUY OPENED -> {result}")

            return result

        # ==========================================
        # OPEN SELL
        # ==========================================

        elif signal == "SELL":

            #if not (price < ema50):

            #    self.logger.info(
            #        f"SELL REJECTED | PRICE > EMA 50 ({price} -> {ema50})"
            #    )

            #    return None

            #self.logger.info(
            #    f"PRICE < EMA 50 DETECTED ({price} -> {ema50})"
            #)

            # if not RSIFilter.sell_cross(previous_rsi, current_rsi):

            #     self.logger.info(
            #         f"SELL REJECTED | RSI NOT CROSS ({previous_rsi} -> {current_rsi})"
            #     )

            #     return None

            # self.logger.info(
            #     f"SELL CROSS DETECTED ({previous_rsi} -> {current_rsi})"
            # )

            result = await self.position_manager.open_position(
                side="SELL",
                price=price,
                atr=atr,
                ema20=ema20,
                ema50=ema50,
                ema200=ema200,
                rsi=current_rsi,
                macd=macd,
                volume=volume,
                confidence=confidence
            )

            await self.status_repository.update(
                current_price=price,
                signal=signal,
                confidence=confidence,
                position="SELL",
                entry=self.position_manager.entry_price,
                stop_loss=self.position_manager.stop_loss,
                take_profit=self.position_manager.take_profit
            )

            self.logger.info(f"SELL OPENED -> {result}")

            return result

        self.logger.info("HOLD")

        return None