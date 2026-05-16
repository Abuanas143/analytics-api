from pydantic import BaseModel


class EventSchema(BaseModel):
    id: str
    

# {"id": "12"}    