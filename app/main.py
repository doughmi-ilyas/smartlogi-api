import logging

from fastapi import FastAPI

from app.auth.router import router as auth_router
from app.chatbot.router import router as chatbot_router
from app.clients.router import router as client_router
from app.core.exceptions import register_exception_handlers
from app.couriers.router import router as courier_router
from app.parcels.router import public_router
from app.parcels.router import router as parcel_router
from app.recipients.router import router as recipient_router
from app.zones.router import router as zone_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
)

app = FastAPI(
    title="SmartLogi API",
    description="Smart Delivery Management System",
    version="1.0.0"
)

register_exception_handlers(app)

app.include_router(auth_router)
app.include_router(public_router)
app.include_router(parcel_router)
app.include_router(client_router)
app.include_router(recipient_router)
app.include_router(courier_router)
app.include_router(zone_router)
app.include_router(chatbot_router)


@app.get("/health")
def health_check():
    return {"status": "healthy"}
