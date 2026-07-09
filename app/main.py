from fastapi import FastAPI

from . import store
from .models import Crm

# build variant 3
app = FastAPI(title="Crm service", version="0.1.3")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/crms")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/crms")
def create(item: Crm):
    store.add(item.name)
    return item
