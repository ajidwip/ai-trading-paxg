from fastapi import APIRouter

from app.core.app_state import app_state

router = APIRouter()


@router.get("/api/status")
async def status():

    return {

        "price": app_state.current_price,

        "signal": app_state.last_signal,

        "confidence": app_state.last_probability,

        "position": app_state.position,

        "entry": app_state.entry,

        "sl": app_state.sl,

        "tp": app_state.tp,

        "total_trade": app_state.total_trade,

        "win_rate": app_state.win_rate,

        "total_pnl": app_state.total_pnl

    }