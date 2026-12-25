from pydantic import BaseModel


class RecipientCreate(BaseModel):
    first_name: str
    last_name: str
    email: str
    phone: str
    address: str


class RecipientUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone: str | None = None
    address: str | None = None


class RecipientRead(RecipientCreate):
    id: int


class RecipientPage(BaseModel):
    items: list[RecipientRead]
    total: int
    page: int
    size: int
