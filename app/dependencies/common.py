from fastapi import Depends
from sqlalchemy.orm import Session

from app.auth.repository import UserRepository
from app.auth.service import AuthService
from app.clients.repository import ClientRepository
from app.clients.service import ClientService
from app.core.database import get_db
from app.couriers.repository import CourierRepository
from app.couriers.service import CourierService
from app.history.repository import HistoryRepository
from app.parcels.repository import ParcelRepository
from app.parcels.service import ParcelService
from app.recipients.repository import RecipientRepository
from app.recipients.service import RecipientService
from app.zones.repository import ZoneRepository
from app.zones.service import ZoneService


def get_parcel_service(db: Session = Depends(get_db)):
    return ParcelService(ParcelRepository(db), HistoryRepository(db), CourierRepository(db))


def get_client_service(db: Session = Depends(get_db)):
    return ClientService(ClientRepository(db))


def get_recipient_service(db: Session = Depends(get_db)):
    return RecipientService(RecipientRepository(db))


def get_courier_service(db: Session = Depends(get_db)):
    return CourierService(CourierRepository(db))


def get_zone_service(db: Session = Depends(get_db)):
    return ZoneService(ZoneRepository(db))


def get_auth_service(db: Session = Depends(get_db)):
    return AuthService(UserRepository(db), ClientRepository(db), CourierRepository(db))
