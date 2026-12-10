import socket
from fastapi import FastAPI

app = FastAPI(title="Demo API")

items = [
    {"id": 1, "name": "Laptop"},
    {"id": 2, "name": "Phone"},
    {"id": 3, "name": "Tablet"},
]

@app.get("/")
def root():
    return {"message": "Hello from FastAPI", "served_by": socket.gethostname()}

@app.get("/health")
def health():
    return {"status": "ok", "served_by": socket.gethostname()}

@app.get("/items")
def list_items():
    return {"items": items, "served_by": socket.gethostname()}

@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return {"item": item, "served_by": socket.gethostname()}
    return {"error": "Item not found", "served_by": socket.gethostname()}