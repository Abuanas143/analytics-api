from datetime import datetime
from typing import List, Optional
import sqlmodel
from sqlmodel import SQLModel, Field
from timescaledb import TimescaleModel
from timescaledb.utils import get_utc_now


class EventCreateSchema(SQLModel):
    page: str
    user_agent: Optional[str] = Field(default="", index=True)
    ip_address: Optional[str] = Field(default="", index=True)
    referrer: Optional[str] = Field(default="", index=True)
    session_id: Optional[str] = Field(default=None, index=True)
    duration: Optional[int] = Field(default=0)


class EventModel(TimescaleModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    time: datetime = Field(
        default_factory=get_utc_now,
        sa_type=sqlmodel.DateTime(timezone=True),
        nullable=False,
    )
    page: str = Field(index=True)
    user_agent: Optional[str] = Field(default="", index=True)
    ip_address: Optional[str] = Field(default="", index=True)
    referrer: Optional[str] = Field(default="", index=True)
    session_id: Optional[str] = Field(default=None, index=True)
    duration: Optional[int] = Field(default=0)

    __chunk_time_interval__ = "INTERVAL 1 days"
    __drop_after__ = "INTERVAL 3 months"





class EventUpdateSchema(SQLModel):
    page: Optional[str] = None
    description: Optional[str] = None

class EventListSchema(SQLModel):
    results: List[EventModel]
    count: int


class EventBucketSchema(SQLModel):
    bucket: datetime
    operating_system: Optional[str] = ""
    avg_duration: Optional[float] = 0.0
    page: str
    count: int
