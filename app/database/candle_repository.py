from app.database.database import get_connection
from app.database.models import Candle


class CandleRepository:

    async def get_last(self, limit=100):

        db = await get_connection()

        cursor = await db.execute(
            """
            SELECT
                symbol,
                open,
                high,
                low,
                close,
                volume,
                open_time,
                close_time
            FROM
            (
                SELECT
                    symbol,
                    open,
                    high,
                    low,
                    close,
                    volume,
                    open_time,
                    close_time
                FROM candles
                ORDER BY close_time DESC
                LIMIT ?
            )
            ORDER BY close_time ASC
            """,
            (limit,)
        )

        rows = await cursor.fetchall()

        await db.close()

        return rows

    async def insert(self, candle: Candle):

        db = await get_connection()

        await db.execute(
            """
            INSERT INTO candles(
                symbol,
                open,
                high,
                low,
                close,
                volume,
                open_time,
                close_time
            )
            VALUES(?,?,?,?,?,?,?,?)
            """,
            (
                candle.symbol,
                candle.open,
                candle.high,
                candle.low,
                candle.close,
                candle.volume,
                candle.open_time,
                candle.close_time,
            ),
        )

        await db.commit()

        await db.close()