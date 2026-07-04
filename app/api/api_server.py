from fastapi import FastAPI

from app.api.routes.status import router as status_router
from app.api.routes.ws import router as ws_router
from app.api.routes.trades import router as trades_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI Trading API",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # sementara untuk development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(status_router)

app.include_router(ws_router)

app.include_router(trades_router, prefix="/api")