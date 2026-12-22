import logging

from app.core.exceptions import NotFoundError
from app.core.pagination import Page
from app.clients.mapper import to_client_read
from app.clients.models import Client
from app.clients.repository import ClientRepository
from app.clients.schemas import ClientCreate, ClientRead, ClientUpdate

logger = logging.getLogger(__name__)


class ClientService:
    def __init__(self, repository: ClientRepository):
        self.repository = repository

    def _get_or_404(self, client_id: int) -> Client:
        client = self.repository.get_by_id(client_id)
        if client is None:
            raise NotFoundError("Client", client_id)
        return client

    def get_all_clients(self, page: int, size: int, search: str | None, sort_by: str, order: str) -> Page[ClientRead]:
        items, total = self.repository.get_all(page, size, search, sort_by, order)
        return Page(items=[to_client_read(i) for i in items], total=total, page=page, size=size)

    def get_client_by_id(self, client_id: int) -> ClientRead:
        return to_client_read(self._get_or_404(client_id))

    def create_client(self, data: ClientCreate) -> ClientRead:
        client = self.repository.create(Client(**data.model_dump()))
        logger.info("Client %s created", client.id)
        return to_client_read(client)

    def update_client(self, client_id: int, data: ClientUpdate) -> ClientRead:
        client = self._get_or_404(client_id)
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(client, key, value)
        client = self.repository.update(client)
        logger.info("Client %s updated", client_id)
        return to_client_read(client)

    def delete_client(self, client_id: int) -> None:
        self.repository.delete(self._get_or_404(client_id))
        logger.info("Client %s deleted", client_id)
