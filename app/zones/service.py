import logging

from app.core.exceptions import NotFoundError
from app.core.pagination import Page
from app.zones.mapper import to_zone_read
from app.zones.models import Zone
from app.zones.repository import ZoneRepository
from app.zones.schemas import ZoneCreate, ZoneRead, ZoneUpdate

logger = logging.getLogger(__name__)


class ZoneService:
    def __init__(self, repository: ZoneRepository):
        self.repository = repository

    def _get_or_404(self, zone_id: int) -> Zone:
        zone = self.repository.get_by_id(zone_id)
        if zone is None:
            raise NotFoundError("Zone", zone_id)
        return zone

    def get_all_zones(self, page: int, size: int, search: str | None, sort_by: str, order: str) -> Page[ZoneRead]:
        items, total = self.repository.get_all(page, size, search, sort_by, order)
        return Page(items=[to_zone_read(i) for i in items], total=total, page=page, size=size)

    def get_zone_by_id(self, zone_id: int) -> ZoneRead:
        return to_zone_read(self._get_or_404(zone_id))

    def create_zone(self, data: ZoneCreate) -> ZoneRead:
        zone = self.repository.create(Zone(**data.model_dump()))
        logger.info("Zone %s created", zone.id)
        return to_zone_read(zone)

    def update_zone(self, zone_id: int, data: ZoneUpdate) -> ZoneRead:
        zone = self._get_or_404(zone_id)
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(zone, key, value)
        zone = self.repository.update(zone)
        logger.info("Zone %s updated", zone_id)
        return to_zone_read(zone)

    def delete_zone(self, zone_id: int) -> None:
        self.repository.delete(self._get_or_404(zone_id))
        logger.info("Zone %s deleted", zone_id)
