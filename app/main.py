from fastapi import FastAPI, HTTPException
from typing import List
from .models import Item, ItemCreate, ItemUpdate
from .storage import Storage

app = FastAPI(title="FastAPI Starter", version="0.1.0")
store = Storage()

@app.get("/")
def root():
    return {"message": "FastAPI starter is running"}

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.get("/items", response_model=List[Item])
def list_items():
    return store.list_items()

@app.post("/items", response_model=Item, status_code=201)
def create_item(payload: ItemCreate):
    return store.create_item(payload)

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    item = store.get_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, payload: ItemUpdate):
    item = store.update_item(item_id, payload)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    ok = store.delete_item(item_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"deleted": True}
