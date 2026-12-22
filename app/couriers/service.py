import logging

from app.core.exceptions import NotFoundError
from app.core.pagination import Page
from app.couriers.mapper import to_courier_read
from app.couriers.models import Courier
from app.couriers.repository import CourierRepository
from app.couriers.schemas import CourierCreate, CourierRead, CourierUpdate

logger = logging.getLogger(__name__)


class CourierService:
    def __init__(self, repository: CourierRepository):
        self.repository = repository

    def _get_or_404(self, courier_id: int) -> Courier:
        courier = self.repository.get_by_id(courier_id)
        if courier is None:
            raise NotFoundError("Courier", courier_id)
        return courier

    def get_all_couriers(self, page: int, size: int, search: str | None, sort_by: str, order: str) -> Page[CourierRead]:
        items, total = self.repository.get_all(page, size, search, sort_by, order)
        return Page(items=[to_courier_read(i) for i in items], total=total, page=page, size=size)

    def get_courier_by_id(self, courier_id: int) -> CourierRead:
        return to_courier_read(self._get_or_404(courier_id))

    def create_courier(self, data: CourierCreate) -> CourierRead:
        courier = self.repository.create(Courier(**data.model_dump()))
        logger.info("Courier %s created", courier.id)
        return to_courier_read(courier)

    def update_courier(self, courier_id: int, data: CourierUpdate) -> CourierRead:
        courier = self._get_or_404(courier_id)
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(courier, key, value)
        courier = self.repository.update(courier)
        logger.info("Courier %s updated", courier_id)
        return to_courier_read(courier)

    def delete_courier(self, courier_id: int) -> None:
        self.repository.delete(self._get_or_404(courier_id))
        logger.info("Courier %s deleted", courier_id)
