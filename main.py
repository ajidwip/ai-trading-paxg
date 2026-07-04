import asyncio

from app.database.init_db import init_database
from app.websocket.binance_socket import BinanceSocket
from app.services.candle_service import CandleService
from app.services.trade_stream_service import TradeStreamService


async def main():

    # ==========================
    # INIT DATABASE
    # ==========================

    await init_database()

    # ==========================
    # INIT INDICATORS
    # ==========================

    candle_service = CandleService()

    await candle_service.initialize()

    trade_stream = TradeStreamService(
        candle_service.trading_engine.position_manager
    )

    asyncio.create_task(
        trade_stream.start()
    )

    # ==========================
    # START BINANCE SOCKET
    # ==========================

    socket = BinanceSocket(candle_service)

    await socket.connect()


if __name__ == "__main__":

    asyncio.run(main())