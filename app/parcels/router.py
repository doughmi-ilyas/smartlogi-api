from typing import Literal

from fastapi import APIRouter, Depends, Query

from app.auth.models import CLIENT_EXPEDITEUR, GESTIONNAIRE, LIVREUR, User
from app.dependencies.auth import require_roles
from app.dependencies.common import get_parcel_service
from app.history.schemas import HistoryRead
from app.parcels.schemas import (
    ParcelAssign,
    ParcelCreate,
    ParcelPriority,
    ParcelPage,
    ParcelRead,
    ParcelStatus,
    ParcelStatusUpdate,
    ParcelUpdate,
    PublicParcelStatus,
)
from app.parcels.service import ParcelService

router = APIRouter(prefix="/parcels", tags=["Parcels"])
public_router = APIRouter(prefix="/public", tags=["Public"])

all_roles = require_roles(GESTIONNAIRE, LIVREUR, CLIENT_EXPEDITEUR)
manager_only = [Depends(require_roles(GESTIONNAIRE))]


@router.get("/", response_model=ParcelPage)
def get_all_parcels(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    status: ParcelStatus | None = None,
    priority: ParcelPriority | None = None,
    city: str | None = Query(None, description="Destination city (exact)"),
    zone_id: int | None = None,
    courier_id: int | None = None,
    client_id: int | None = None,
    recipient_id: int | None = None,
    search: str | None = Query(None, description="Keyword: id, description or city"),
    sort_by: str = "created_at",
    order: Literal["asc", "desc"] = "desc",
    user: User = Depends(all_roles),
    service: ParcelService = Depends(get_parcel_service),
):
    filters = {
        "status": status,
        "priority": priority,
        "destination_city": city,
        "zone_id": zone_id,
        "courier_id": courier_id,
        "client_id": client_id,
        "recipient_id": recipient_id,
    }
    return service.get_all_parcels(page, size, filters, search, sort_by, order, user)


@router.get("/{parcel_id}", response_model=ParcelRead)
def get_parcel_by_id(
    parcel_id: int,
    user: User = Depends(all_roles),
    service: ParcelService = Depends(get_parcel_service),
):
    return service.get_parcel_by_id(parcel_id, user)


@router.post("/", response_model=ParcelRead, status_code=201)
def create_parcel(
    data: ParcelCreate,
    user: User = Depends(require_roles(GESTIONNAIRE, CLIENT_EXPEDITEUR)),
    service: ParcelService = Depends(get_parcel_service),
):
    return service.create_parcel(data, user)


@router.put("/{parcel_id}", response_model=ParcelRead, dependencies=manager_only)
def update_parcel(parcel_id: int, data: ParcelUpdate, service: ParcelService = Depends(get_parcel_service)):
    return service.update_parcel(parcel_id, data)


@router.patch("/{parcel_id}/status", response_model=ParcelRead)
def change_parcel_status(
    parcel_id: int,
    data: ParcelStatusUpdate,
    user: User = Depends(require_roles(GESTIONNAIRE, LIVREUR)),
    service: ParcelService = Depends(get_parcel_service),
):
    return service.change_status(parcel_id, data, user)


@router.patch("/{parcel_id}/assign", response_model=ParcelRead, dependencies=manager_only)
def assign_parcel(parcel_id: int, data: ParcelAssign, service: ParcelService = Depends(get_parcel_service)):
    return service.assign_courier(parcel_id, data)


@router.delete("/{parcel_id}", status_code=204, dependencies=manager_only)
def delete_parcel(parcel_id: int, service: ParcelService = Depends(get_parcel_service)):
    service.delete_parcel(parcel_id)


@router.get("/{parcel_id}/history", response_model=list[HistoryRead], dependencies=manager_only)
def get_parcel_history(parcel_id: int, service: ParcelService = Depends(get_parcel_service)):
    return service.get_parcel_history(parcel_id)


@public_router.get("/colis/{parcel_id}/statut", response_model=PublicParcelStatus)
def get_public_parcel_status(parcel_id: int, service: ParcelService = Depends(get_parcel_service)):
    return service.get_public_status(parcel_id)
