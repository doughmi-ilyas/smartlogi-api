from app.history.models import DeliveryHistory
from app.history.schemas import HistoryRead


def to_history_read(entry: DeliveryHistory) -> HistoryRead:
    return HistoryRead(
        id=entry.id,
        parcel_id=entry.parcel_id,
        status=entry.status,
        changed_at=entry.changed_at,
        comment=entry.comment,
    )
