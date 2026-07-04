from app.database.database import get_connection


class FeatureSnapshotRepository:

    async def save(
        self,
        candle_time,
        price,
        volume,
        ema20,
        ema50,
        ema200,
        rsi,
        macd,
        macd_signal,
        macd_hist,
        atr,
        ai_signal,
        ai_confidence,
        position
    ):

        conn = await get_connection()

        await conn.execute("""

        INSERT INTO feature_snapshots(

            candle_time,

            price,

            volume,

            ema20,
            ema50,
            ema200,

            rsi,

            macd,
            macd_signal,
            macd_hist,

            atr,

            ai_signal,

            ai_confidence,

            position

        )

        VALUES(
            ?,?,?,?,?,?,?,?,?,?,?,?,?,?
        )

        """, (

            candle_time,

            price,

            volume,

            ema20,
            ema50,
            ema200,

            rsi,

            macd,
            macd_signal,
            macd_hist,

            atr,

            ai_signal,

            ai_confidence,

            position

        ))

        await conn.commit()

        await conn.close()