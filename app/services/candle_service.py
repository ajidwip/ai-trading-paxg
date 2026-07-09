from app.database.models import Candle
from app.database.candle_repository import CandleRepository
from app.utils.logger import get_logger

from app.indicators.ema import EMAIndicator
from app.indicators.rsi import RSIIndicator
from app.indicators.macd import MACDIndicator
from app.indicators.atr import ATRIndicator
from app.indicators.feature_builder import FeatureBuilder

from app.ai.predict import AIPredictor

from app.trading.trading_engine import TradingEngine

from app.core.app_state import app_state

from app.trading.rsi_filter import RSIFilter

from app.database.feature_snapshot_repository import FeatureSnapshotRepository

from datetime import datetime


class CandleService:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)
        self.logger.info("CANDLE SERVICE INIT STARTED")

        self.repository = CandleRepository()

        # ==========================
        # INDICATORS
        # ==========================

        self.ema20 = EMAIndicator(period=20)
        self.ema50 = EMAIndicator(period=50)
        self.ema200 = EMAIndicator(period=200)
        self.rsi14 = RSIIndicator(period=14)
        self.macd = MACDIndicator()
        self.atr = ATRIndicator()

        # ==========================
        # FEATURE & DATASET
        # ==========================

        self.feature_builder = FeatureBuilder()
        self.snapshot_repo = FeatureSnapshotRepository()

        # ==========================
        # AI
        # ==========================

        self.ai = AIPredictor()

        # ==========================
        # TRADING
        # ==========================

        self.trading_engine = TradingEngine()

        self.logger.info("CANDLE SERVICE READY")

        self.previous_rsi = None

    async def initialize(self):

        self.logger.info("Loading candle history...")

        rows = await self.repository.get_last(200)

        rows = list(reversed(rows))

        self.logger.info(f"Loaded {len(rows)} candles")

        for row in rows:

            close = float(row[4])
            high = float(row[2])
            low = float(row[3])
            volume = float(row[5])

            ema20 = self.ema20.update(close)
            ema50 = self.ema50.update(close)
            ema200 = self.ema200.update(close)

            rsi = self.rsi14.update(close)

            macd = self.macd.update(close)

            atr = self.atr.update(
                high,
                low,
                close
            )

            candle = Candle(
                symbol="PAXGUSDT",
                open=0,
                high=high,
                low=low,
                close=close,
                volume=volume,
                open_time=0,
                close_time=0
            )

            feature = self.feature_builder.build(
                ema20,
                ema50,
                ema200,
                rsi,
                macd,
                atr,
                candle
            )

            if feature is not None:
                self.ai.warmup(feature)

        self.logger.info("Indicators initialized.")

        await self.trading_engine.initialize()

    async def save(
        self,
        candle: Candle,
        save_database=True
    ):

        # ==========================
        # SAVE CANDLE
        # ==========================

        app_state.current_price = candle.close

        if save_database:
            await self.repository.insert(candle)

        # ==========================
        # UPDATE INDICATORS
        # ==========================

        ema20 = self.ema20.update(candle.close)
        ema50 = self.ema50.update(candle.close)
        ema200 = self.ema200.update(candle.close)

        rsi = self.rsi14.update(candle.close)

        macd = self.macd.update(candle.close)

        macd_line = macd[0] if macd is not None else 0.0

        atr = self.atr.update(
            candle.high,
            candle.low,
            candle.close
        )

        # ==========================
        # BUILD FEATURE
        # ==========================

        features = self.feature_builder.build(
            ema20,
            ema50,
            ema200,
            rsi,
            macd,
            atr,
            candle
        )

        if features is None:

            self.logger.info("FEATURES -> None (skip)")

            return

        current_rsi = rsi

        if current_rsi is None:
            return

        # ==========================
        # AI PREDICT
        # ==========================

        self.logger.info("AI BLOCK REACHED")

        action, probability = self.ai.predict(features)

        signal = "HOLD"

        if action == 2:

            signal = "BUY"

        elif action == 0:

            signal = "SELL"

        self.logger.info(
            f"AI SIGNAL -> {signal} | Prob : {probability}"
        )

        macd_line, macd_signal, macd_hist = macd

        candle_time = datetime.utcnow()

        await self.snapshot_repo.save(

            candle_time=candle_time,

            price=candle.close,

            volume=candle.volume,

            ema20=ema20,

            ema50=ema50,

            ema200=ema200,

            rsi=current_rsi,

            macd=macd_line,

            macd_signal=macd_signal,

            macd_hist=macd_hist,

            atr=atr,

            ai_signal=signal,

            ai_confidence=float(max(probability)),

            position=self.trading_engine.position_manager.position

        )

        # ==========================
        # TRADING ENGINE
        # ==========================

        await self.trading_engine.process(
            signal=signal,
            price=candle.close,
            atr=atr,
            probability=probability,
            previous_rsi=self.previous_rsi,
            current_rsi=current_rsi,
            ema20=ema20,
            ema50=ema50,
            ema200=ema200,
            macd=macd_line,
            volume=candle.volume
        )

        self.logger.info(
            f"FEATURE SNAPSHOT -> {features}"
        )

        # ==========================
        # CLEAN BUFFER
        # ==========================

        self.previous_rsi = current_rsi