import sqlite3
import pandas as pd

from app.indicators.label_engine import LabelEngine

from app.indicators.ema import EMAIndicator
from app.indicators.rsi import RSIIndicator
from app.indicators.macd import MACDIndicator
from app.indicators.atr import ATRIndicator
import math


DATABASE = "data/trading.db"
OUTPUT = "data/dataset.csv"

WINDOW = 15


print("======================================")
print("GENERATE DATASET V2")
print("======================================")

conn = sqlite3.connect(DATABASE)

df = pd.read_sql_query(

    """
    SELECT
        open,
        high,
        low,
        close,
        volume,
        close_time
    FROM candles
    ORDER BY close_time ASC
    """,

    conn

)

conn.close()

print(f"Loaded Candle : {len(df)}")


ema20 = EMAIndicator(20)
ema50 = EMAIndicator(50)
ema200 = EMAIndicator(200)

rsi = RSIIndicator()

macd = MACDIndicator()

atr = ATRIndicator()

label_engine = LabelEngine()

dataset = []


buy_count = 0
sell_count = 0
hold_count = 0


for i in range(len(df) - WINDOW):

    current = df.iloc[i]

    ema20_value = ema20.update(current["close"])
    ema50_value = ema50.update(current["close"])
    ema200_value = ema200.update(current["close"])

    rsi_value = rsi.update(current["close"])

    macd_line, macd_signal, macd_hist = macd.update(current["close"])

    atr_value = atr.update(

        current["high"],
        current["low"],
        current["close"]

    )

    values = [

        ema20_value,
        ema50_value,
        ema200_value,
        rsi_value,
        atr_value,
        macd_line,
        macd_signal,
        macd_hist

    ]

    if any(v is None for v in values):
        continue

    if any(math.isnan(v) for v in values):
        continue

    future = df.iloc[i + 1:i + WINDOW + 1]

    label = label_engine.generate(

        current_close=current["close"],

        future_df=future

    )

    if label == 2:

        buy_count += 1

    elif label == 0:

        sell_count += 1

    else:

        hold_count += 1

    dataset.append({

        "ema20": ema20_value,

        "ema50": ema50_value,

        "ema200": ema200_value,

        "rsi": rsi_value,

        "macd": macd_line,

        "macd_signal": macd_signal,

        "macd_hist": macd_hist,

        "atr": atr_value,

        "volume": current["volume"],

        "label": label

    })


dataset = pd.DataFrame(dataset)

dataset.to_csv(

    OUTPUT,

    index=False

)

total = len(dataset)

print()

print("======================================")

print("DATASET GENERATED")

print("======================================")

print(f"Total Dataset : {total}")

print()

print(f"BUY  : {buy_count} ({buy_count/total*100:.2f}%)")

print(f"SELL : {sell_count} ({sell_count/total*100:.2f}%)")

print(f"HOLD : {hold_count} ({hold_count/total*100:.2f}%)")

print()

print(f"Saved : {OUTPUT}")