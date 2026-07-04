from fastapi import APIRouter
from app.database.database import get_connection

router = APIRouter()

# ==========================
# GET ALL TRADES
# ==========================
@router.get("/trades")
async def get_trades():

    db = await get_connection()

    cursor = await db.execute("""
        SELECT 
            id,
            side,
            entry_price,
            exit_price,
            stop_loss,
            take_profit,
            status,
            open_time,
            close_time
        FROM positions WHERE status='OPEN'
        ORDER BY id DESC
    """)

    rows = await cursor.fetchall()
    await db.close()

    return [
        {
            "id": r[0],
            "side": r[1],
            "entry_price": r[2],
            "exit_price": r[3],
            "stop_loss": r[4],
            "take_profit": r[5],
            "status": r[6],
            "open_time": r[7],
            "close_time": r[8],
        }
        for r in rows
    ]

# ==========================
# GET TRANSACTIONS
# ==========================
@router.get("/transactions")
async def get_transactions():

    db = await get_connection()

    cursor = await db.execute("""
        SELECT 
            event,
            side,
            price,
            event_time,
            rsi
        FROM transactions
        ORDER BY id DESC LIMIT 30
    """)

    rows = await cursor.fetchall()
    await db.close()

    return [
        {
            "event": r[0],
            "side": r[1],
            "price": r[2],
            "event_time": r[3],
            "rsi": r[4]
        }
        for r in rows
    ]

# ==========================
# GET SNAPSHOTS ALL
# ==========================
@router.get("/snapshotsall")
async def get_snapshotsall():

    db = await get_connection()

    cursor = await db.execute("""
        SELECT 
            candle_time,
            price,
            volume,
            rsi,
            macd,
            ai_signal,
            ai_confidence
        FROM feature_snapshots
        ORDER BY id DESC LIMIT 30
    """)

    rows = await cursor.fetchall()
    await db.close()

    return [
        {
            "candle_time": r[0],
            "price": r[1],
            "volume": r[2],
            "rsi": r[3],
            "macd": r[4],
            "ai_signal": r[5],
            "ai_confidence": r[6]
        }
        for r in rows
    ]

# ==========================
# GET SNAPSHOTS
# ==========================
@router.get("/snapshots")
async def get_snapshots():

    db = await get_connection()

    cursor = await db.execute("""
        SELECT 
            candle_time,
            price,
            ai_signal,
            ai_confidence
        FROM feature_snapshots
        ORDER BY id DESC LIMIT 1
    """)

    rows = await cursor.fetchall()
    await db.close()

    return [
        {
            "candle_time": r[0],
            "price": r[1],
            "ai_signal": r[2],
            "ai_confidence": r[3]
        }
        for r in rows
    ]

# ==========================
# GET CLOSED TRADES
# ==========================
@router.get("/trades/closed")
async def get_closed_trades():

    db = await get_connection()

    cursor = await db.execute("""
        SELECT 
            id,
            side,
            entry_price,
            exit_price,
            status,
            open_time,
            close_time
        FROM positions
        WHERE status='CLOSED'
        ORDER BY id DESC
    """)

    rows = await cursor.fetchall()
    await db.close()

    result = []

    for r in rows:

        side = r[1]
        entry = r[2]
        exit_price = r[3]

        # 🔥 FIX PNL LOGIC
        pnl = (
            exit_price - entry
            if side == "BUY"
            else entry - exit_price
        )

        result.append({
            "id": r[0],
            "side": side,
            "entry_price": entry,
            "exit_price": exit_price,
            "pnl": pnl,
            "status": r[4],
            "open_time": r[5],
            "close_time": r[6],
        })

    return result


# ==========================
# GET PERFORMANCE (WINRATE)
# ==========================
@router.get("/performance")
async def get_performance():

    db = await get_connection()

    cursor = await db.execute("""
        SELECT 
            side,
            entry_price,
            exit_price
        FROM positions
        WHERE status='CLOSED'
    """)

    rows = await cursor.fetchall()
    await db.close()

    total = len(rows)
    wins = 0
    total_pnl = 0

    for r in rows:

        side = r[0]
        entry = r[1]
        exit_price = r[2]

        pnl = (
            exit_price - entry
            if side == "BUY"
            else entry - exit_price
        )

        total_pnl += pnl

        if pnl > 0:
            wins += 1

    winrate = (wins / total * 100) if total > 0 else 0

    return {
        "total_trades": total,
        "wins": wins,
        "winrate": winrate,
        "total_pnl": total_pnl
    }