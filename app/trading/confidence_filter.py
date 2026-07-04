from app.utils.logger import get_logger


class ConfidenceFilter:

    def __init__(self):

        self.logger = get_logger(self.__class__.__name__)

        # confidence minimum agar boleh entry
        self.minimum_probability = 0.70

    def allow(self, signal, probability):

        if signal == "BUY":

            confidence = float(probability[2])

        elif signal == "SELL":

            confidence = float(probability[0])

        else:

            self.logger.info("HOLD -> Skip")

            return False

        self.logger.info(
            f"CONFIDENCE -> {confidence:.2%}"
        )

        if confidence < self.minimum_probability:

            self.logger.info(
                f"CONFIDENCE TOO LOW ({confidence:.2%})"
            )

            return False

        return True