from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)
    first_name: str
    last_name: str
    phone: str
    address: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class CourierAccountCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)
    courier_id: int


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserRead(BaseModel):
    id: int
    email: str
    role: str
    is_active: bool
    created_at: datetime
    client_id: int | None
    courier_id: int | None
