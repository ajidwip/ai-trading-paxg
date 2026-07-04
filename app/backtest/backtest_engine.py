from app.database.candle_repository import CandleRepository
from app.database.models import Candle
from app.services.candle_service import CandleService
from app.utils.logger import get_logger


class BacktestEngine:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

        self.repository = CandleRepository()

        self.service = CandleService()

    async def run(self):

        self.logger.info("BACKTEST STARTED")

        await self.service.initialize()

        rows = await self.repository.get_last(5000)

        rows = list(reversed(rows))

        self.logger.info(
            f"Loaded {len(rows)} candles"
        )

        for index, row in enumerate(rows):

            if index % 100 == 0:

                self.logger.info(
                    f"Progress {index}/{len(rows)}"
                )

            candle = Candle(

                symbol=row[0],
                open=float(row[1]),
                high=float(row[2]),
                low=float(row[3]),
                close=float(row[4]),
                volume=float(row[5]),
                open_time=row[6],
                close_time=row[7]

            )

            await self.service.save(
                candle,
                save_database=False
            )

        self.logger.info("BACKTEST FINISHED")