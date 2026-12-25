from sqlalchemy.orm import Session

from app.history.models import DeliveryHistory


class HistoryRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_parcel(self, parcel_id: int):
        return (
            self.db.query(DeliveryHistory)
            .filter(DeliveryHistory.parcel_id == parcel_id)
            .order_by(DeliveryHistory.changed_at)
            .all()
        )

    def add(self, parcel_id: int, status: str, comment: str | None = None):
        entry = DeliveryHistory(parcel_id=parcel_id, status=status, comment=comment)
        self.db.add(entry)
        self.db.commit()
        return entry

    def get_last(self, parcel_id: int):
        return (
            self.db.query(DeliveryHistory)
            .filter(DeliveryHistory.parcel_id == parcel_id)
            .order_by(DeliveryHistory.changed_at.desc())
            .first()
        )
