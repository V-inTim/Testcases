import logging

from fastapi import FastAPI
import uvicorn

from app.routers.device_routers import devices_router
from app.routers.battery_routers import batteries_router


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(name)s - %(message)s'
)


app = FastAPI(title="Test API", version="1.0.0")


app.include_router(devices_router, prefix="/devices")
app.include_router(batteries_router, prefix="/batteries")


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
