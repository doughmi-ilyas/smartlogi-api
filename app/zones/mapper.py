from app.zones.models import Zone
from app.zones.schemas import ZoneRead


def to_zone_read(zone: Zone) -> ZoneRead:
    return ZoneRead(
        id=zone.id,
        name=zone.name,
        postal_code=zone.postal_code,
    )
