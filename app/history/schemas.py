from datetime import datetime

from pydantic import BaseModel


class HistoryRead(BaseModel):
    id: int
    parcel_id: int
    status: str
    changed_at: datetime
    comment: str | None
