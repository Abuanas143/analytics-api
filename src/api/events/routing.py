import os
from itertools import count
from .db.Session import get_Session
from sqlmodel import Session , select
from fastapi import APIRouter, Depends, HTTPException
from .models import( 
    EventModel,
    EventListSchema,
    EventCreateSchema,
    EventUpdateSchema,
    get_utc_now
)


router = APIRouter()
#/api/events

@router.get("/", response_model=EventListSchema)
def read_events(session: Session = Depends(get_Session)):
    print(os.environ.get("DATABASE_URL"))
    query = select(EventModel).order_by(EventModel.updated_at.desc()).limit(10)
    result = session.exec(query).all()
    return {
        "results": result,
        "count": len(result)
    }


@router.post("/" , response_model=EventModel)
def create_event(payload: EventCreateSchema, session: Session = Depends(get_Session)) -> EventModel:
    data = payload.model_dump()
    obj = EventModel.model_validate(data)
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj





@router.get("/{event_id}", response_model=EventModel)
def read_event(event_id: int , session: Session = Depends(get_Session)):
    query = select(EventModel).where(EventModel.id == event_id)
    result = session.exec(query).first()
    if not result:
        raise HTTPException(status_code=404, detail="Event not found")
    return result

@router.put("/{event_id}", response_model=EventModel)
def update_event(event_id: int, payload: EventUpdateSchema, session: Session = Depends(get_Session)):
        query = select(EventModel).where(EventModel.id == event_id)
        obj = session.exec(query).first()
        if not obj:
            raise HTTPException(status_code=404, detail="Event not found")
        
        data = payload.model_dump(exclude_none=True)
        for k, v in data.items():
            if k == "id":
                continue
            setattr(obj, k, v)
        obj.updated_at = get_utc_now()
        session.add(obj)
        session.commit()
        session.refresh(obj)
        return obj

#@router.delete("/{event_id}")
#def delete_event(event_id: int) -> EventModel:
   # return EventModel(id=event_id) 

