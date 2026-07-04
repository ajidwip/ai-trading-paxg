import asyncio
import json
import websockets

from app.config.settings import BINANCE_WS, SYMBOL, TIMEFRAME
from app.utils.logger import get_logger
from app.database.models import Candle


class BinanceSocket:

    def __init__(self, candle_service):

        self.logger = get_logger(self.__class__.__name__)

        self.url = f"{BINANCE_WS}/{SYMBOL}@kline_{TIMEFRAME}"

        self.service = candle_service

        self.logger.info("BINANCE SOCKET INITIALIZED")

    async def connect(self):

        while True:

            try:
                self.logger.info(f"Connecting : {self.url}")

                async with websockets.connect(self.url) as ws:

                    self.logger.info("Connected to Binance WebSocket")

                    while True:
                        message = await ws.recv()
                        await self.on_message(message)

            except Exception as ex:

                self.logger.error(f"WebSocket Error: {ex}")
                self.logger.info("Reconnect in 5 seconds...")
                await asyncio.sleep(5)

    async def on_message(self, message):

        try:
            data = json.loads(message)
            k = data["k"]

            # ❗ hanya candle close yang diproses
            if not k["x"]:
                return

            self.logger.info("CANDLE CLOSED RECEIVED")

            candle = Candle(
                symbol=data["s"],
                open=float(k["o"]),
                high=float(k["h"]),
                low=float(k["l"]),
                close=float(k["c"]),
                volume=float(k["v"]),
                open_time=k["t"],
                close_time=k["T"]
            )

            self.logger.info(
                f"CANDLE → O:{k['o']} H:{k['h']} L:{k['l']} C:{k['c']}"
            )

            # 🔥 NON-BLOCKING CALL (IMPORTANT)
            asyncio.create_task(self.service.save(candle))

            self.logger.info("SENT TO CANDLE SERVICE")

        except Exception as e:
            self.logger.error(f"on_message error: {e}")