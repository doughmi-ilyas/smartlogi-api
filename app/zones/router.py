from typing import Literal

from fastapi import APIRouter, Depends, Query

from app.auth.models import GESTIONNAIRE
from app.dependencies.auth import require_roles
from app.dependencies.common import get_zone_service
from app.zones.schemas import ZoneCreate, ZonePage, ZoneRead, ZoneUpdate
from app.zones.service import ZoneService

router = APIRouter(
    prefix="/zones",
    tags=["Zones"],
    dependencies=[Depends(require_roles(GESTIONNAIRE))],
)


@router.get("/", response_model=ZonePage)
def get_all_zones(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    search: str | None = Query(None, description="Keyword search"),
    sort_by: str = "id",
    order: Literal["asc", "desc"] = "asc",
    service: ZoneService = Depends(get_zone_service),
):
    return service.get_all_zones(page, size, search, sort_by, order)


@router.get("/{zone_id}", response_model=ZoneRead)
def get_zone_by_id(zone_id: int, service: ZoneService = Depends(get_zone_service)):
    return service.get_zone_by_id(zone_id)


@router.post("/", response_model=ZoneRead, status_code=201)
def create_zone(data: ZoneCreate, service: ZoneService = Depends(get_zone_service)):
    return service.create_zone(data)


@router.put("/{zone_id}", response_model=ZoneRead)
def update_zone(zone_id: int, data: ZoneUpdate, service: ZoneService = Depends(get_zone_service)):
    return service.update_zone(zone_id, data)


@router.delete("/{zone_id}", status_code=204)
def delete_zone(zone_id: int, service: ZoneService = Depends(get_zone_service)):
    service.delete_zone(zone_id)
