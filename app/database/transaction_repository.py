import sqlite3

from app.database.database import get_connection


class TransactionRepository:

    async def save(
        self,
        trade_id,
        event,
        side,
        price,
        ema20,
        ema50,
        ema200,
        rsi,
        macd,
        atr,
        volume,
        confidence,
        stop_loss,
        take_profit,
        pnl=None
    ):

        conn = await get_connection()

        await conn.execute("""

        INSERT INTO transactions(

            trade_id,

            event,

            side,

            price,

            event_time,

            ema20,

            ema50,

            ema200,

            rsi,

            macd,

            atr,

            volume,

            confidence,

            stop_loss,

            take_profit,

            pnl

        )

        VALUES(?,?,?,?,datetime('now'),?,?,?,?,?,?,?,?,?,?,?)

        """,

        (

            trade_id,

            event,

            side,

            price,

            ema20,

            ema50,

            ema200,

            rsi,

            macd,

            atr,

            volume,

            confidence,

            stop_loss,

            take_profit,

            pnl

        ))

        await conn.commit()

        await conn.close()