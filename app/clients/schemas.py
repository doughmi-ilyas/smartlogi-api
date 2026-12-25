from pydantic import BaseModel


class ClientCreate(BaseModel):
    first_name: str
    last_name: str
    email: str
    phone: str
    address: str


class ClientUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone: str | None = None
    address: str | None = None


class ClientRead(ClientCreate):
    id: int


class ClientPage(BaseModel):
    items: list[ClientRead]
    total: int
    page: int
    size: int
