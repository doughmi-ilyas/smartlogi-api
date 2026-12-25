import logging

from app.auth.mapper import to_user_read
from app.auth.models import CLIENT_EXPEDITEUR, LIVREUR, User
from app.auth.repository import UserRepository
from app.auth.schemas import (
    CourierAccountCreate,
    LoginRequest,
    RegisterRequest,
    TokenResponse,
    UserRead,
)
from app.clients.models import Client
from app.clients.repository import ClientRepository
from app.core.exceptions import BusinessError, NotFoundError, UnauthorizedError
from app.core.security import create_access_token, hash_password, verify_password
from app.couriers.repository import CourierRepository

logger = logging.getLogger(__name__)


class AuthService:
    def __init__(self, users: UserRepository, clients: ClientRepository, couriers: CourierRepository):
        self.users = users
        self.clients = clients
        self.couriers = couriers

    def register(self, data: RegisterRequest) -> UserRead:
        if self.users.get_by_email(data.email):
            raise BusinessError("This email is already used")

        client = self.clients.create(Client(
            first_name=data.first_name,
            last_name=data.last_name,
            email=data.email,
            phone=data.phone,
            address=data.address,
        ))
        user = self.users.create(User(
            email=data.email,
            hashed_password=hash_password(data.password),
            role=CLIENT_EXPEDITEUR,
            client_id=client.id,
        ))
        logger.info("User %s registered as client %s", user.id, client.id)
        return to_user_read(user)

    def login(self, data: LoginRequest) -> TokenResponse:
        user = self.users.get_by_email(data.email)
        if user is None or not verify_password(data.password, user.hashed_password):
            raise UnauthorizedError("Wrong email or password")
        if not user.is_active:
            raise UnauthorizedError("This account is disabled")

        logger.info("User %s logged in", user.id)
        return TokenResponse(access_token=create_access_token(user.id, user.role))

    def create_courier_account(self, data: CourierAccountCreate) -> UserRead:
        if self.couriers.get_by_id(data.courier_id) is None:
            raise NotFoundError("Courier", data.courier_id)
        if self.users.get_by_email(data.email):
            raise BusinessError("This email is already used")
        if self.users.get_by_courier_id(data.courier_id):
            raise BusinessError("This courier already has an account")

        user = self.users.create(User(
            email=data.email,
            hashed_password=hash_password(data.password),
            role=LIVREUR,
            courier_id=data.courier_id,
        ))
        logger.info("Courier account %s created for courier %s", user.id, data.courier_id)
        return to_user_read(user)
