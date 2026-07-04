from app.config.settings import TRADING_MODE

from app.trading.executors.paper_executor import PaperExecutor
from app.trading.executors.binance_executor import BinanceExecutor


class ExecutorFactory:

    @staticmethod
    def create():

        if TRADING_MODE.upper() == "REAL":
            return BinanceExecutor()

        return PaperExecutor()