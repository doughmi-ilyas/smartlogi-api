from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.clients.models import Client

SORTABLE_FIELDS = ['id', 'first_name', 'last_name', 'email', 'phone', 'address']


class ClientRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, page: int, size: int, search: str | None, sort_by: str, order: str):
        query = self.db.query(Client)
        if search:
            pattern = f"%{search}%"
            query = query.filter(or_(
                Client.first_name.ilike(pattern),
                Client.last_name.ilike(pattern),
                Client.email.ilike(pattern),
                Client.phone.ilike(pattern),
                Client.address.ilike(pattern),
            ))
        total = query.count()
        column = getattr(Client, sort_by if sort_by in SORTABLE_FIELDS else "id")
        query = query.order_by(column.desc() if order == "desc" else column.asc())
        items = query.offset((page - 1) * size).limit(size).all()
        return items, total

    def get_by_id(self, client_id: int):
        return self.db.query(Client).filter(Client.id == client_id).first()

    def create(self, client: Client):
        self.db.add(client)
        self.db.commit()
        self.db.refresh(client)
        return client

    def update(self, client: Client):
        self.db.commit()
        self.db.refresh(client)
        return client

    def delete(self, client: Client):
        self.db.delete(client)
        self.db.commit()
