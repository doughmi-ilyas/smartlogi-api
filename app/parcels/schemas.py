from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

ParcelStatus = Literal["CREATED", "COLLECTED", "IN_STOCK", "IN_TRANSIT", "DELIVERED"]
ParcelPriority = Literal["LOW", "NORMAL", "HIGH"]


class ParcelCreate(BaseModel):
    description: str = Field(min_length=1, max_length=255)
    weight: float = Field(gt=0)
    priority: ParcelPriority = "NORMAL"
    destination_city: str = Field(min_length=1, max_length=100)
    client_id: int | None = None
    recipient_id: int | None = None
    zone_id: int | None = None


class ParcelUpdate(BaseModel):
    description: str | None = None
    weight: float | None = Field(default=None, gt=0)
    priority: ParcelPriority | None = None
    destination_city: str | None = None
    client_id: int | None = None
    recipient_id: int | None = None
    zone_id: int | None = None


class ParcelStatusUpdate(BaseModel):
    status: ParcelStatus
    comment: str | None = None


class ParcelAssign(BaseModel):
    courier_id: int


class ParcelRead(BaseModel):
    id: int
    description: str
    weight: float
    status: str
    priority: str
    destination_city: str
    courier_id: int | None
    client_id: int | None
    recipient_id: int | None
    zone_id: int | None
    created_at: datetime


class PublicParcelStatus(BaseModel):
    status: str
    last_update: datetime
    destination_city: str


class ParcelPage(BaseModel):
    items: list[ParcelRead]
    total: int
    page: int
    size: int
