from fastapi import APIRouter, Depends

from app.auth.mapper import to_user_read
from app.auth.models import GESTIONNAIRE, User
from app.auth.schemas import (
    CourierAccountCreate,
    LoginRequest,
    RegisterRequest,
    TokenResponse,
    UserRead,
)
from app.auth.service import AuthService
from app.dependencies.auth import get_current_user, require_roles
from app.dependencies.common import get_auth_service

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=UserRead, status_code=201)
def register(data: RegisterRequest, service: AuthService = Depends(get_auth_service)):
    return service.register(data)


@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, service: AuthService = Depends(get_auth_service)):
    return service.login(data)


@router.get("/me", response_model=UserRead)
def me(user: User = Depends(get_current_user)):
    return to_user_read(user)


@router.post(
    "/couriers",
    response_model=UserRead,
    status_code=201,
    dependencies=[Depends(require_roles(GESTIONNAIRE))],
)
def create_courier_account(data: CourierAccountCreate, service: AuthService = Depends(get_auth_service)):
    return service.create_courier_account(data)
