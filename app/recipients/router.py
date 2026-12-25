from typing import Literal

from fastapi import APIRouter, Depends, Query

from app.auth.models import CLIENT_EXPEDITEUR, GESTIONNAIRE
from app.dependencies.auth import require_roles
from app.dependencies.common import get_recipient_service
from app.recipients.schemas import RecipientCreate, RecipientPage, RecipientRead, RecipientUpdate
from app.recipients.service import RecipientService

router = APIRouter(prefix="/recipients", tags=["Recipients"])

manager_only = [Depends(require_roles(GESTIONNAIRE))]


@router.get("/", response_model=RecipientPage, dependencies=manager_only)
def get_all_recipients(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    search: str | None = Query(None, description="Keyword search"),
    sort_by: str = "id",
    order: Literal["asc", "desc"] = "asc",
    service: RecipientService = Depends(get_recipient_service),
):
    return service.get_all_recipients(page, size, search, sort_by, order)


@router.get("/{recipient_id}", response_model=RecipientRead, dependencies=manager_only)
def get_recipient_by_id(recipient_id: int, service: RecipientService = Depends(get_recipient_service)):
    return service.get_recipient_by_id(recipient_id)


@router.post(
    "/",
    response_model=RecipientRead,
    status_code=201,
    dependencies=[Depends(require_roles(GESTIONNAIRE, CLIENT_EXPEDITEUR))],
)
def create_recipient(data: RecipientCreate, service: RecipientService = Depends(get_recipient_service)):
    return service.create_recipient(data)


@router.put("/{recipient_id}", response_model=RecipientRead, dependencies=manager_only)
def update_recipient(recipient_id: int, data: RecipientUpdate, service: RecipientService = Depends(get_recipient_service)):
    return service.update_recipient(recipient_id, data)


@router.delete("/{recipient_id}", status_code=204, dependencies=manager_only)
def delete_recipient(recipient_id: int, service: RecipientService = Depends(get_recipient_service)):
    service.delete_recipient(recipient_id)
