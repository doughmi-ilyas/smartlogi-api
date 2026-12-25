from pydantic import BaseModel


class CourierCreate(BaseModel):
    first_name: str
    last_name: str
    phone: str
    vehicle: str
    zone_id: int | None = None


class CourierUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    phone: str | None = None
    vehicle: str | None = None
    zone_id: int | None = None


class CourierRead(CourierCreate):
    id: int


class CourierPage(BaseModel):
    items: list[CourierRead]
    total: int
    page: int
    size: int
