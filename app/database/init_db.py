from app.database.database import get_connection


async def init_database():

    db = await get_connection()

    await db.execute("""
    CREATE TABLE IF NOT EXISTS transactions (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        trade_id INTEGER,

        event TEXT,

        side TEXT,

        price REAL,

        event_time TEXT,

        ema20 REAL,
        ema50 REAL,
        ema200 REAL,

        rsi REAL,

        macd REAL,

        atr REAL,

        volume REAL,

        confidence REAL,

        stop_loss REAL,

        take_profit REAL,

        pnl REAL

    )
    """)

    # ==================================================
    # CANDLES
    # ==================================================
    await db.execute("""
    CREATE TABLE IF NOT EXISTS candles(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        symbol TEXT,

        open REAL,

        high REAL,

        low REAL,

        close REAL,

        volume REAL,

        open_time INTEGER,

        close_time INTEGER
    )
    """)

    # ==================================================
    # POSITIONS
    # ==================================================

    await db.execute("""
    CREATE TABLE IF NOT EXISTS positions(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        side TEXT,

        entry_price REAL,

        exit_price REAL,

        stop_loss REAL,

        take_profit REAL,

        atr REAL,

        open_time INTEGER,

        close_time INTEGER,

        status TEXT
    )
    """)


    # ==================================================
    # FEATURE SNAPSHOTS
    # ==================================================

    await db.execute("""
    CREATE TABLE IF NOT EXISTS feature_snapshots (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        candle_time TEXT,

        price REAL,

        volume REAL,

        ema20 REAL,

        ema50 REAL,

        ema200 REAL,

        rsi REAL,

        macd REAL,

        macd_signal REAL,

        macd_hist REAL,

        atr REAL,

        ai_signal TEXT,

        ai_confidence REAL,

        position TEXT

    )
    """)

    await db.execute("""
    CREATE TABLE IF NOT EXISTS system_status(

        id INTEGER PRIMARY KEY,

        current_price REAL,

        signal TEXT,

        confidence REAL,

        position TEXT,

        entry REAL,

        stop_loss REAL,

        take_profit REAL,

        updated_at INTEGER

    )
    """)

    cursor = await db.execute(
    "SELECT COUNT(*) FROM system_status"
    )

    count = (await cursor.fetchone())[0]

    if count == 0:

        await db.execute("""
        INSERT INTO system_status
        (
            id,
            current_price,
            signal,
            confidence,
            position,
            entry,
            stop_loss,
            take_profit,
            updated_at
        )
        VALUES
        (
            1,
            0,
            'HOLD',
            0,
            NULL,
            0,
            0,
            0,
            0
        )
        """)

    await db.commit()

    await db.close()