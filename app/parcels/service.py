import logging

from app.auth.models import CLIENT_EXPEDITEUR, LIVREUR, User
from app.core.exceptions import BusinessError, ForbiddenError, NotFoundError
from app.couriers.repository import CourierRepository
from app.history.mapper import to_history_read
from app.history.repository import HistoryRepository
from app.history.schemas import HistoryRead
from app.parcels.mapper import to_parcel_read
from app.parcels.models import Parcel
from app.parcels.repository import ParcelRepository
from app.parcels.schemas import (
    ParcelAssign,
    ParcelCreate,
    ParcelPage,
    ParcelRead,
    ParcelStatusUpdate,
    ParcelUpdate,
    PublicParcelStatus,
)

logger = logging.getLogger(__name__)


class ParcelService:
    def __init__(
        self,
        repository: ParcelRepository,
        history: HistoryRepository,
        couriers: CourierRepository,
    ):
        self.repository = repository
        self.history = history
        self.couriers = couriers

    def _get_or_404(self, parcel_id: int) -> Parcel:
        parcel = self.repository.get_by_id(parcel_id)
        if parcel is None:
            raise NotFoundError("Parcel", parcel_id)
        return parcel

    def _check_owner(self, parcel: Parcel, user: User) -> None:
        if user.role == LIVREUR and parcel.courier_id != user.courier_id:
            raise ForbiddenError("This parcel is not assigned to you")
        if user.role == CLIENT_EXPEDITEUR and parcel.client_id != user.client_id:
            raise ForbiddenError("This parcel is not yours")

    def get_all_parcels(self, page: int, size: int, filters: dict, search: str | None, sort_by: str, order: str, user: User) -> ParcelPage:
        if user.role == LIVREUR:
            filters["courier_id"] = user.courier_id
        if user.role == CLIENT_EXPEDITEUR:
            filters["client_id"] = user.client_id
        items, total = self.repository.get_all(page, size, filters, search, sort_by, order)
        return ParcelPage(items=[to_parcel_read(p) for p in items], total=total, page=page, size=size)

    def get_parcel_by_id(self, parcel_id: int, user: User) -> ParcelRead:
        parcel = self._get_or_404(parcel_id)
        self._check_owner(parcel, user)
        return to_parcel_read(parcel)

    def get_public_status(self, parcel_id: int) -> PublicParcelStatus:
        parcel = self._get_or_404(parcel_id)
        last = self.history.get_last(parcel_id)
        return PublicParcelStatus(
            status=parcel.status,
            last_update=last.changed_at if last else parcel.created_at,
            destination_city=parcel.destination_city,
        )

    def create_parcel(self, data: ParcelCreate, user: User) -> ParcelRead:
        values = data.model_dump()
        if user.role == CLIENT_EXPEDITEUR:
            values["client_id"] = user.client_id
        parcel = self.repository.create(Parcel(**values, status="CREATED"))
        self.history.add(parcel.id, parcel.status, "Parcel created")
        logger.info("Parcel %s created (city=%s)", parcel.id, parcel.destination_city)
        return to_parcel_read(parcel)

    def update_parcel(self, parcel_id: int, data: ParcelUpdate) -> ParcelRead:
        parcel = self._get_or_404(parcel_id)
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(parcel, key, value)
        parcel = self.repository.update(parcel)
        logger.info("Parcel %s corrected", parcel_id)
        return to_parcel_read(parcel)

    def change_status(self, parcel_id: int, data: ParcelStatusUpdate, user: User) -> ParcelRead:
        parcel = self._get_or_404(parcel_id)
        self._check_owner(parcel, user)
        if parcel.status == "DELIVERED":
            raise BusinessError("This parcel is already delivered")
        if parcel.status == data.status:
            raise BusinessError(f"Parcel is already {data.status}")

        old_status = parcel.status
        parcel.status = data.status
        parcel = self.repository.update(parcel)
        comment = data.comment or f"Status changed from {old_status} to {data.status}"
        self.history.add(parcel.id, parcel.status, comment)
        logger.info("Parcel %s status %s -> %s", parcel_id, old_status, data.status)
        return to_parcel_read(parcel)

    def assign_courier(self, parcel_id: int, data: ParcelAssign) -> ParcelRead:
        parcel = self._get_or_404(parcel_id)
        courier = self.couriers.get_by_id(data.courier_id)
        if courier is None:
            raise NotFoundError("Courier", data.courier_id)
        if parcel.status == "DELIVERED":
            raise BusinessError("A delivered parcel cannot be reassigned")

        parcel.courier_id = courier.id
        parcel = self.repository.update(parcel)
        logger.info("Parcel %s assigned to courier %s", parcel_id, courier.id)
        return to_parcel_read(parcel)

    def delete_parcel(self, parcel_id: int) -> None:
        self.repository.delete(self._get_or_404(parcel_id))
        logger.info("Parcel %s deleted", parcel_id)

    def get_parcel_history(self, parcel_id: int) -> list[HistoryRead]:
        self._get_or_404(parcel_id)
        return [to_history_read(h) for h in self.history.get_by_parcel(parcel_id)]
