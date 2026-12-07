"""In-memory data. Resets every time the app starts."""

ITEMS: dict[int, dict] = {
    1: {"id": 1, "name": "Blue Mug", "price": 12.5, "stock": 40},
    2: {"id": 2, "name": "Red Mug", "price": 12.5, "stock": 25},
    3: {"id": 3, "name": "Notebook", "price": 6.0, "stock": 100},
    4: {"id": 4, "name": "Desk Lamp", "price": 34.99, "stock": 8},
    5: {"id": 5, "name": "Phone Stand", "price": 15.75, "stock": 30},
}

DISCOUNTS: dict[str, float] = {
    "WELCOME10": 0.10,
    "STAFF25": 0.25,
}

ORDERS: dict[int, dict] = {}


def save_order(item_id: int, quantity: int, total: float) -> dict:
    order_id = len(ORDERS) + 1
    order = {"id": order_id, "item_id": item_id, "quantity": quantity, "total": total}
    ORDERS[order_id] = order
    return order
