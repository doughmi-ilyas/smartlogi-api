import logging

from app.core.exceptions import NotFoundError
from app.core.pagination import Page
from app.recipients.mapper import to_recipient_read
from app.recipients.models import Recipient
from app.recipients.repository import RecipientRepository
from app.recipients.schemas import RecipientCreate, RecipientRead, RecipientUpdate

logger = logging.getLogger(__name__)


class RecipientService:
    def __init__(self, repository: RecipientRepository):
        self.repository = repository

    def _get_or_404(self, recipient_id: int) -> Recipient:
        recipient = self.repository.get_by_id(recipient_id)
        if recipient is None:
            raise NotFoundError("Recipient", recipient_id)
        return recipient

    def get_all_recipients(self, page: int, size: int, search: str | None, sort_by: str, order: str) -> Page[RecipientRead]:
        items, total = self.repository.get_all(page, size, search, sort_by, order)
        return Page(items=[to_recipient_read(i) for i in items], total=total, page=page, size=size)

    def get_recipient_by_id(self, recipient_id: int) -> RecipientRead:
        return to_recipient_read(self._get_or_404(recipient_id))

    def create_recipient(self, data: RecipientCreate) -> RecipientRead:
        recipient = self.repository.create(Recipient(**data.model_dump()))
        logger.info("Recipient %s created", recipient.id)
        return to_recipient_read(recipient)

    def update_recipient(self, recipient_id: int, data: RecipientUpdate) -> RecipientRead:
        recipient = self._get_or_404(recipient_id)
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(recipient, key, value)
        recipient = self.repository.update(recipient)
        logger.info("Recipient %s updated", recipient_id)
        return to_recipient_read(recipient)

    def delete_recipient(self, recipient_id: int) -> None:
        self.repository.delete(self._get_or_404(recipient_id))
        logger.info("Recipient %s deleted", recipient_id)
