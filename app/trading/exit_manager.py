from app.utils.logger import get_logger


class ExitManager:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

    def should_exit(
        self,
        position,
        entry,
        current,
        stop_loss,
        take_profit
    ):

        if position == "BUY":

            if current <= stop_loss:
                return True, "STOP LOSS"

            if current >= take_profit:
                return True, "TAKE PROFIT"

        elif position == "SELL":

            if current >= stop_loss:
                return True, "STOP LOSS"

            if current <= take_profit:
                return True, "TAKE PROFIT"

        return False, ""