import csv
import os


class DatasetRepository:

    def __init__(self, path="data/dataset.csv"):

        self.path = path

        os.makedirs("data", exist_ok=True)

        if not os.path.exists(self.path):

            with open(self.path, "w", newline="") as f:
                writer = csv.writer(f)

                writer.writerow([
                    "ema20",
                    "ema50",
                    "ema200",
                    "rsi",
                    "macd",
                    "signal",
                    "hist",
                    "atr",
                    "volume",
                    "label"
                ])

    def save(self, features, label):

        with open(self.path, "a", newline="") as f:

            writer = csv.writer(f)

            writer.writerow(features + [label])