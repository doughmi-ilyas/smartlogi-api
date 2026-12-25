from typing import Literal

from fastapi import APIRouter, Depends, Query

from app.auth.models import GESTIONNAIRE
from app.dependencies.auth import require_roles
from app.dependencies.common import get_courier_service
from app.couriers.schemas import CourierCreate, CourierPage, CourierRead, CourierUpdate
from app.couriers.service import CourierService

router = APIRouter(
    prefix="/couriers",
    tags=["Couriers"],
    dependencies=[Depends(require_roles(GESTIONNAIRE))],
)


@router.get("/", response_model=CourierPage)
def get_all_couriers(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    search: str | None = Query(None, description="Keyword search"),
    sort_by: str = "id",
    order: Literal["asc", "desc"] = "asc",
    service: CourierService = Depends(get_courier_service),
):
    return service.get_all_couriers(page, size, search, sort_by, order)


@router.get("/{courier_id}", response_model=CourierRead)
def get_courier_by_id(courier_id: int, service: CourierService = Depends(get_courier_service)):
    return service.get_courier_by_id(courier_id)


@router.post("/", response_model=CourierRead, status_code=201)
def create_courier(data: CourierCreate, service: CourierService = Depends(get_courier_service)):
    return service.create_courier(data)


@router.put("/{courier_id}", response_model=CourierRead)
def update_courier(courier_id: int, data: CourierUpdate, service: CourierService = Depends(get_courier_service)):
    return service.update_courier(courier_id, data)


@router.delete("/{courier_id}", status_code=204)
def delete_courier(courier_id: int, service: CourierService = Depends(get_courier_service)):
    service.delete_courier(courier_id)
