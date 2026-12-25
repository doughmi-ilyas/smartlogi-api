from typing import Literal

from fastapi import APIRouter, Depends, Query

from app.auth.models import GESTIONNAIRE
from app.dependencies.auth import require_roles
from app.dependencies.common import get_client_service
from app.clients.schemas import ClientCreate, ClientPage, ClientRead, ClientUpdate
from app.clients.service import ClientService

router = APIRouter(
    prefix="/clients",
    tags=["Clients"],
    dependencies=[Depends(require_roles(GESTIONNAIRE))],
)


@router.get("/", response_model=ClientPage)
def get_all_clients(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    search: str | None = Query(None, description="Keyword search"),
    sort_by: str = "id",
    order: Literal["asc", "desc"] = "asc",
    service: ClientService = Depends(get_client_service),
):
    return service.get_all_clients(page, size, search, sort_by, order)


@router.get("/{client_id}", response_model=ClientRead)
def get_client_by_id(client_id: int, service: ClientService = Depends(get_client_service)):
    return service.get_client_by_id(client_id)


@router.post("/", response_model=ClientRead, status_code=201)
def create_client(data: ClientCreate, service: ClientService = Depends(get_client_service)):
    return service.create_client(data)


@router.put("/{client_id}", response_model=ClientRead)
def update_client(client_id: int, data: ClientUpdate, service: ClientService = Depends(get_client_service)):
    return service.update_client(client_id, data)


@router.delete("/{client_id}", status_code=204)
def delete_client(client_id: int, service: ClientService = Depends(get_client_service)):
    service.delete_client(client_id)
