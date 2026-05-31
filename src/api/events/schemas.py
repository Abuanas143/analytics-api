from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field

class EventCreateSchema(BaseModel):
    page: str
    description: Optional[str] = Field(default="")


class EventUpdateSchema(BaseModel):
    page: Optional[str] = None
    description: Optional[str] = None


class EventSchema(BaseModel):
    id: int
    page: str
    description: Optional[str] = ""
    time: datetime
    

# {"id": 12}
    


class EventListSchema(BaseModel):
    results: List[EventSchema]
    count: int    