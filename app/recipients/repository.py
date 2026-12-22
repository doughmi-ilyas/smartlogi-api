from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.recipients.models import Recipient

SORTABLE_FIELDS = ['id', 'first_name', 'last_name', 'email', 'phone', 'address']


class RecipientRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, page: int, size: int, search: str | None, sort_by: str, order: str):
        query = self.db.query(Recipient)
        if search:
            pattern = f"%{search}%"
            query = query.filter(or_(
                Recipient.first_name.ilike(pattern),
                Recipient.last_name.ilike(pattern),
                Recipient.email.ilike(pattern),
                Recipient.phone.ilike(pattern),
                Recipient.address.ilike(pattern),
            ))
        total = query.count()
        column = getattr(Recipient, sort_by if sort_by in SORTABLE_FIELDS else "id")
        query = query.order_by(column.desc() if order == "desc" else column.asc())
        items = query.offset((page - 1) * size).limit(size).all()
        return items, total

    def get_by_id(self, recipient_id: int):
        return self.db.query(Recipient).filter(Recipient.id == recipient_id).first()

    def create(self, recipient: Recipient):
        self.db.add(recipient)
        self.db.commit()
        self.db.refresh(recipient)
        return recipient

    def update(self, recipient: Recipient):
        self.db.commit()
        self.db.refresh(recipient)
        return recipient

    def delete(self, recipient: Recipient):
        self.db.delete(recipient)
        self.db.commit()
