import asyncio
import json

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.core.app_state import app_state

router = APIRouter()


@router.websocket("/ws/status")
async def websocket_status(ws: WebSocket):

    await ws.accept()

    print("🔥 WS FILE YANG INI KEPAKE")

    try:
        while True:

            await ws.send_text(
                json.dumps({
                    "price": app_state.current_price,
                    "signal": app_state.last_signal,
                    "confidence": app_state.last_probability
                })
            )

            await asyncio.sleep(1)

    except WebSocketDisconnect:
        print("Dashboard disconnected")