from contextlib import asynccontextmanager
from fastapi import FastAPI
from typing import Union
from api.events import router as events_router
from api.events.db.Session import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield
    print("Shutting down...")

app = FastAPI(lifespan=lifespan)
app.include_router(events_router, prefix="/api/events")
#/api/events


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

@app.get("/healthz")
def read_api_health():
    return {"status": "ok"}