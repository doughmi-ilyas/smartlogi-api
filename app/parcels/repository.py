from sqlalchemy import String, cast, or_
from sqlalchemy.orm import Session

from app.parcels.models import Parcel

SORTABLE_FIELDS = ["id", "created_at", "weight", "priority", "status", "destination_city"]


class ParcelRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, page: int, size: int, filters: dict, search: str | None, sort_by: str, order: str):
        query = self.db.query(Parcel)

        # exact filters: status, priority, zone_id, courier_id, client_id, recipient_id
        for field, value in filters.items():
            if value is not None:
                query = query.filter(getattr(Parcel, field) == value)

        if search:
            pattern = f"%{search}%"
            query = query.filter(or_(
                Parcel.description.ilike(pattern),
                Parcel.destination_city.ilike(pattern),
                cast(Parcel.id, String).ilike(pattern),
            ))

        total = query.count()
        column = getattr(Parcel, sort_by if sort_by in SORTABLE_FIELDS else "created_at")
        query = query.order_by(column.desc() if order == "desc" else column.asc())
        items = query.offset((page - 1) * size).limit(size).all()
        return items, total

    def get_by_id(self, parcel_id: int):
        return self.db.query(Parcel).filter(Parcel.id == parcel_id).first()

    def create(self, parcel: Parcel):
        self.db.add(parcel)
        self.db.commit()
        self.db.refresh(parcel)
        return parcel

    def update(self, parcel: Parcel):
        self.db.commit()
        self.db.refresh(parcel)
        return parcel

    def delete(self, parcel: Parcel):
        self.db.delete(parcel)
        self.db.commit()
