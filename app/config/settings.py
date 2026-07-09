import os
from dotenv import load_dotenv

load_dotenv()

BINANCE_WS = os.getenv(
    "BINANCE_WS",
    "wss://stream.binance.com:9443/ws"
)

SYMBOL = os.getenv(
    "SYMBOL",
    "paxgusdt"
)

TIMEFRAME = os.getenv(
    "TIMEFRAME",
    "1m"
)

DATABASE = os.getenv(
    "DATABASE",
    "data/trading.db"
)

# Entry
BUY_RSI_ENTRY = 40
SELL_RSI_ENTRY = 60

# Exit
BUY_RSI_EXIT = 80
SELL_RSI_EXIT = 20

# Take Profit
TAKE_PROFIT = 20

# Stop Loss
STOP_LOSS = 20

# Trailing Stop
TRAILING_STOP = 20

# AI
AI_MIN_CONFIDENCE = 0.50

# ====================================
# BINANCE FUTURES
# ====================================

BINANCE_API_KEY = "nJrYjBiA2r7bDFMCuvlup2cT5PWmCyFFbbIlrAIMIUlya1UBcYxxf61iYtcE5IhU"

BINANCE_API_SECRET = "usA7XN4dmnOw1FFDbdZdyaueXZrdbriingAq1dyqpzOZybwU3W4pQ2Dmw0CGEIHC"

BINANCE_BASE_URL = "https://fapi.binance.com"

BINANCE_SYMBOL = "PAXGUSDT"

BINANCE_MARGIN_TYPE = "CROSSED"

BINANCE_LEVERAGE = 10

# Persentase modal yg dipakai

TRADE_RISK_PERCENT = 100

# Minimal margin

MIN_TRADE_USDT = 10

# Maksimal margin

MAX_TRADE_USDT = 1000

# ==========================================
# TRADING MODE
# ==========================================

TRADING_MODE = "PAPER"

# pilihan:
# PAPER
# REAL

MODE = os.getenv("MODE", "COLLECT")