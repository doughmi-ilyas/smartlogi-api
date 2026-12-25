from pydantic import BaseModel


class ZoneCreate(BaseModel):
    name: str
    postal_code: str


class ZoneUpdate(BaseModel):
    name: str | None = None
    postal_code: str | None = None


class ZoneRead(ZoneCreate):
    id: int


class ZonePage(BaseModel):
    items: list[ZoneRead]
    total: int
    page: int
    size: int
