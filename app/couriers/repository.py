from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.couriers.models import Courier

SORTABLE_FIELDS = ['id', 'first_name', 'last_name', 'phone', 'vehicle']


class CourierRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, page: int, size: int, search: str | None, sort_by: str, order: str):
        query = self.db.query(Courier)
        if search:
            pattern = f"%{search}%"
            query = query.filter(or_(
                Courier.first_name.ilike(pattern),
                Courier.last_name.ilike(pattern),
                Courier.phone.ilike(pattern),
                Courier.vehicle.ilike(pattern),
            ))
        total = query.count()
        column = getattr(Courier, sort_by if sort_by in SORTABLE_FIELDS else "id")
        query = query.order_by(column.desc() if order == "desc" else column.asc())
        items = query.offset((page - 1) * size).limit(size).all()
        return items, total

    def get_by_id(self, courier_id: int):
        return self.db.query(Courier).filter(Courier.id == courier_id).first()

    def create(self, courier: Courier):
        self.db.add(courier)
        self.db.commit()
        self.db.refresh(courier)
        return courier

    def update(self, courier: Courier):
        self.db.commit()
        self.db.refresh(courier)
        return courier

    def delete(self, courier: Courier):
        self.db.delete(courier)
        self.db.commit()
