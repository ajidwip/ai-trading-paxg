import time

from app.database.database import get_connection


class SystemStatusRepository:

    async def update(
        self,
        current_price,
        signal,
        confidence,
        position,
        entry,
        stop_loss,
        take_profit
    ):

        db = await get_connection()

        await db.execute(
            """
            UPDATE system_status
            SET

                current_price=?,

                signal=?,

                confidence=?,

                position=?,

                entry=?,

                stop_loss=?,

                take_profit=?,

                updated_at=?

            WHERE id=1
            """,
            (
                current_price,

                signal,

                confidence,

                position,

                entry,

                stop_loss,

                take_profit,

                int(time.time())
            )
        )

        await db.commit()

        await db.close()