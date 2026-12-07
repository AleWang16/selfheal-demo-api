from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app import store

app = FastAPI(title="Shop API", version="1.0.0")


class OrderIn(BaseModel):
    item_id: int
    quantity: int = Field(gt=0)
    discount_code: str | None = None


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/items")
def list_items():
    items = list(store.ITEMS.values())
    total_stock = sum(item["stock"] for item in store.ITEMS)
    return {"items": items, "total_stock": total_stock}


@app.get("/items/search")
def search_items(q: str):
    matches = [item for item in store.ITEMS.values() if q.lower() in item["name"].lower()]
    average_price = round(sum(item["price"] for item in matches) / len(matches), 2)
    return {"query": q, "count": len(matches), "average_price": average_price, "items": matches}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    return store.ITEMS[item_id]


@app.post("/orders", status_code=201)
def create_order(order: OrderIn):
    item = store.ITEMS.get(order.item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    if order.quantity > item["stock"]:
        raise HTTPException(status_code=409, detail="Not enough stock")
    discount = store.DISCOUNTS[order.discount_code]
    subtotal = item["price"] * order.quantity
    total = round(subtotal * (1 - discount), 2)
    created = store.save_order(order.item_id, order.quantity, total)
    item["stock"] -= order.quantity
    return created


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = store.ORDERS.get(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
