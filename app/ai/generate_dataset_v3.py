import sqlite3
import json
import pandas as pd

from app.indicators.ema import EMAIndicator
from app.indicators.rsi import RSIIndicator
from app.indicators.macd import MACDIndicator
from app.indicators.atr import ATRIndicator
from app.indicators.label_engine import LabelEngine

DATABASE = "data/trading.db"
OUTPUT = "data/dataset.csv"

SEQUENCE = 15
LOOKAHEAD = 15

print("=" * 40)
print("GENERATE DATASET V3 (SEQUENCE)")
print("=" * 40)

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
    FROM (
        SELECT
            open,
            high,
            low,
            close,
            volume,
            close_time
        FROM candles
        ORDER BY close_time DESC
        LIMIT 100000
    )
    ORDER BY close_time ASC;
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

sequence_buffer = []
dataset = []

buy_count = 0
sell_count = 0
hold_count = 0

for i in range(len(df) - LOOKAHEAD):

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

    if None in (
        ema20_value,
        ema50_value,
        ema200_value,
        rsi_value,
        atr_value,
        macd_line,
        macd_signal,
        macd_hist
    ):
        continue

    features = [

        ema20_value,

        ema50_value,

        ema200_value,

        rsi_value,

        macd_line,

        macd_signal,

        macd_hist,

        atr_value,

        current["volume"]

    ]

    sequence_buffer.append(features)

    if len(sequence_buffer) < SEQUENCE:
        continue

    future = df.iloc[
        i + 1:
        i + LOOKAHEAD + 1
    ]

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

        "sequence": json.dumps(sequence_buffer),

        "label": label

    })

    sequence_buffer.pop(0)

dataset = pd.DataFrame(dataset)

dataset.to_csv(

    OUTPUT,

    index=False

)

total = len(dataset)

print()

print("=" * 40)
print("DATASET GENERATED")
print("=" * 40)

print(f"Total Dataset : {total}")
print()

print(f"BUY  : {buy_count} ({buy_count/total*100:.2f}%)")
print(f"SELL : {sell_count} ({sell_count/total*100:.2f}%)")
print(f"HOLD : {hold_count} ({hold_count/total*100:.2f}%)")

print()

print(f"Saved : {OUTPUT}")