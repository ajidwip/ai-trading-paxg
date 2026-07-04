from app.config.settings import (
    BUY_RSI_ENTRY,
    SELL_RSI_ENTRY,
    BUY_RSI_EXIT,
    SELL_RSI_EXIT
)


class RSIFilter:

    @staticmethod
    def buy_cross(previous_rsi, current_rsi):

        if previous_rsi is None:
            return False

        return (
            previous_rsi <= BUY_RSI_ENTRY
            and
            current_rsi > BUY_RSI_ENTRY
        )

    @staticmethod
    def sell_cross(previous_rsi, current_rsi):

        if previous_rsi is None:
            return False

        return (
            previous_rsi >= SELL_RSI_ENTRY
            and
            current_rsi < SELL_RSI_ENTRY
        )

    @staticmethod
    def close_buy(previous_rsi, current_rsi):

        if previous_rsi is None:
            return False

        return (
            previous_rsi >= BUY_RSI_EXIT
            and
            current_rsi < BUY_RSI_EXIT
        )

    @staticmethod
    def close_sell(previous_rsi, current_rsi):

        if previous_rsi is None:
            return False

        return (
            previous_rsi <= SELL_RSI_EXIT
            and
            current_rsi > SELL_RSI_EXIT
        )

    @staticmethod
    def buy_exit(previous_rsi, current_rsi):

        if previous_rsi is None:
            return False

        return (
            previous_rsi >= BUY_RSI_EXIT
            and
            current_rsi < BUY_RSI_EXIT
        )

    @staticmethod
    def sell_exit(previous_rsi, current_rsi):

        if previous_rsi is None:
            return False

        return (
            previous_rsi <= SELL_RSI_EXIT
            and
            current_rsi > SELL_RSI_EXIT
        )