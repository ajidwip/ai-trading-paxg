import uvicorn
from fastapi import FastAPI


if __name__ == "__main__":

    uvicorn.run(
        "app.api.api_server:app",
        host="0.0.0.0",
        port=8005,
        reload=False
    )