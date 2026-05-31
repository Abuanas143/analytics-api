from datetime import datetime
from typing import List, Optional
import sqlmodel
from sqlmodel import SQLModel, Field
from timescaledb import TimescaleModel
from timescaledb.utils import get_utc_now


class EventCreateSchema(SQLModel):
    page: str
    description: Optional[str] = Field(default="")


class EventUpdateSchema(SQLModel):
    page: Optional[str] = None
    description: Optional[str] = None


class EventModel(TimescaleModel, table=True):
    page: str = Field(index=True)
    description: Optional[str] = Field(default="")
    updated_at: datetime = Field(
        default_factory=get_utc_now,
        sa_type=sqlmodel.DateTime(timezone=True),
        nullable=False,
    )
    __chunk_time_interval__ = "INTERVAL 1 days"
    __drop_after__ = "INTERVAL 3 days"

    

# {"id": 12}
    


class EventListSchema(SQLModel):
    results: List[EventModel]
    count: int    