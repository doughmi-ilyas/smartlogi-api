from sqlalchemy import String, cast, or_
from sqlalchemy.orm import Session

from app.parcels.models import Parcel

SORTABLE_FIELDS = ["id", "created_at", "weight", "priority", "status", "destination_city"]


class ParcelRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, page: int, size: int, filters: dict, search: str | None, sort_by: str, order: str):
        query = self.db.query(Parcel)

        if filters["status"]:
            query = query.filter(Parcel.status == filters["status"])
        if filters["priority"]:
            query = query.filter(Parcel.priority == filters["priority"])
        if filters["destination_city"]:
            query = query.filter(Parcel.destination_city == filters["destination_city"])
        if filters["zone_id"]:
            query = query.filter(Parcel.zone_id == filters["zone_id"])
        if filters["courier_id"]:
            query = query.filter(Parcel.courier_id == filters["courier_id"])
        if filters["client_id"]:
            query = query.filter(Parcel.client_id == filters["client_id"])
        if filters["recipient_id"]:
            query = query.filter(Parcel.recipient_id == filters["recipient_id"])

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
