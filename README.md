# Shop API

A small shop API: items, item search and orders. Data is kept in memory and resets on every start.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| GET | `/health` | Liveness check |
| GET | `/items` | All items |
| GET | `/items/search?q=` | Items whose name contains `q`, with their average price |
| GET | `/items/{item_id}` | One item |
| POST | `/orders` | Place an order: `{"item_id": 3, "quantity": 2, "discount_code": "WELCOME10"}` (`discount_code` is optional) |
| GET | `/orders/{order_id}` | One order |

## Run locally

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8080
```

## Test

```bash
python -m pytest -q
```

## Deploy

The `Dockerfile` serves the app on `$PORT` (8080 by default):

```bash
docker build -t shop-api .
docker run -p 8080:8080 shop-api
```

Any host that runs a Dockerfile works (Render, Railway, Fly.io, Cloud Run, ECS).
