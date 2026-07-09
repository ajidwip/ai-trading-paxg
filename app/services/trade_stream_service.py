import json
import websockets

from app.utils.logger import get_logger


class TradeStreamService:

    def __init__(self, position_manager):

        self.logger = get_logger(self.__class__.__name__)

        self.position_manager = position_manager

        self.url = "wss://stream.binance.com:9443/ws/paxgusdt@trade"

    async def start(self):

        self.logger.info("TRADE STREAM STARTED")

        while True:

            try:

                async with websockets.connect(self.url) as ws:

                    self.logger.info("TRADE STREAM CONNECTED")

                    async for message in ws:

                        data = json.loads(message)

                        price = float(data["p"])

                        #self.logger.info(f"LIVE PRICE -> {price}")

                        #await self.position_manager.check_take_profit(price)

            except Exception as ex:

                self.logger.error(ex)