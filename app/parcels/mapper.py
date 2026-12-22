from app.parcels.models import Parcel
from app.parcels.schemas import ParcelRead


def to_parcel_read(parcel: Parcel) -> ParcelRead:
    return ParcelRead(
        id=parcel.id,
        description=parcel.description,
        weight=parcel.weight,
        status=parcel.status,
        priority=parcel.priority,
        destination_city=parcel.destination_city,
        courier_id=parcel.courier_id,
        client_id=parcel.client_id,
        recipient_id=parcel.recipient_id,
        zone_id=parcel.zone_id,
        created_at=parcel.created_at,
    )
