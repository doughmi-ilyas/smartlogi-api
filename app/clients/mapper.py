from app.clients.models import Client
from app.clients.schemas import ClientRead


def to_client_read(client: Client) -> ClientRead:
    return ClientRead(
        id=client.id,
        first_name=client.first_name,
        last_name=client.last_name,
        email=client.email,
        phone=client.phone,
        address=client.address,
    )
