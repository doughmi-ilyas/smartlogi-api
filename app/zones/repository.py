from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.zones.models import Zone

SORTABLE_FIELDS = ['id', 'name', 'postal_code']


class ZoneRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, page: int, size: int, search: str | None, sort_by: str, order: str):
        query = self.db.query(Zone)
        if search:
            pattern = f"%{search}%"
            query = query.filter(or_(
                Zone.name.ilike(pattern),
                Zone.postal_code.ilike(pattern),
            ))
        total = query.count()
        column = getattr(Zone, sort_by if sort_by in SORTABLE_FIELDS else "id")
        query = query.order_by(column.desc() if order == "desc" else column.asc())
        items = query.offset((page - 1) * size).limit(size).all()
        return items, total

    def get_by_id(self, zone_id: int):
        return self.db.query(Zone).filter(Zone.id == zone_id).first()

    def create(self, zone: Zone):
        self.db.add(zone)
        self.db.commit()
        self.db.refresh(zone)
        return zone

    def update(self, zone: Zone):
        self.db.commit()
        self.db.refresh(zone)
        return zone

    def delete(self, zone: Zone):
        self.db.delete(zone)
        self.db.commit()
