from app.database.database import get_connection


class PositionRepository:

    async def save_position(
        self,
        side,
        entry,
        stop_loss,
        take_profit,
        atr,
        open_time
    ):

        db = await get_connection()

        await db.execute(
            """
            INSERT INTO positions(
                side,
                entry_price,
                stop_loss,
                take_profit,
                atr,
                open_time,
                status
            )
            VALUES(?,?,?,?,?,?,?)
            """,
            (
                side,
                entry,
                stop_loss,
                take_profit,
                atr,
                open_time,
                "OPEN"
            )
        )

        await db.commit()

        await db.close()

    async def close_position(
        self,
        exit_price,
        close_time
    ):

        db = await get_connection()

        await db.execute(
            """
            UPDATE positions
            SET
                exit_price=?,
                close_time=?,
                status='CLOSED'
            WHERE id=(
                SELECT id
                FROM positions
                WHERE status='OPEN'
                ORDER BY id DESC
                LIMIT 1
            )
            """,
            (
                exit_price,
                close_time
            )
        )

        await db.commit()

        await db.close()

    async def get_open_position(self):

        db = await get_connection()

        cursor = await db.execute(
            """
            SELECT
                side,
                entry_price,
                stop_loss,
                take_profit,
                atr,
                open_time
            FROM positions
            WHERE status='OPEN'
            ORDER BY id DESC
            LIMIT 1
            """
        )

        row = await cursor.fetchone()

        await db.close()

        return row