from app.utils.logger import get_logger
import os
import requests


class BinanceExchange:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

        self.api_key = os.getenv("BINANCE_API_KEY")
        self.secret = os.getenv("BINANCE_SECRET")

        # TESTNET BASE URL
        self.base_url = "https://testnet.binancefuture.com"

    # ==========================
    # OPEN POSITION
    # ==========================

    def open_order(self, symbol, side, quantity):

        url = f"{self.base_url}/fapi/v1/order"

        payload = {
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "quantity": quantity
        }

        self.logger.info(f"OPEN ORDER → {payload}")

        # NOTE: nanti kita tambahkan signature HMAC
        # sementara mock response dulu

        return {
            "status": "SIMULATED",
            "data": payload
        }

    # ==========================
    # CLOSE POSITION
    # ==========================

    def close_order(self, symbol, side, quantity):

        close_side = "SELL" if side == "BUY" else "BUY"

        url = f"{self.base_url}/fapi/v1/order"

        payload = {
            "symbol": symbol,
            "side": close_side,
            "type": "MARKET",
            "quantity": quantity
        }

        self.logger.info(f"CLOSE ORDER → {payload}")

        return {
            "status": "SIMULATED",
            "data": payload
        }