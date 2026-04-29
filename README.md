# Items API

A simple REST API built with **FastAPI** and **Python 3.11** to manage a list of items. The project follows clean code principles and SOLID design, with a layered architecture separating models, repositories, services, and routers.

## Project Structure

```
app/
├── main.py               # App entry point
├── dependencies.py       # Dependency injection
├── models/
│   └── item.py           # Pydantic models and validation
├── repositories/
│   └── item_repository.py  # Data access layer (in-memory)
├── services/
│   └── item_service.py   # Business logic layer
└── routers/
    └── items.py          # Route definitions
```

## Requirements

- Python 3.11
- pip

## Setup

**1. Install Python 3.11** (if not already installed):

```bash
winget install Python.Python.3.11
```

**2. Install dependencies:**

```bash
py -3.11 -m pip install -r requirements.txt
```

**3. Run the server:**

```bash
py -3.11 -m uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.

## Interactive Docs

| Interface | URL |
|-----------|-----|
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |

## API Routes

### GET /items
Returns the full list of items.

**Response `200 OK`:**
```json
[
  {
    "id": 1,
    "name": "Wireless Headphones",
    "description": "Noise-cancelling over-ear headphones",
    "price": 199.99,
    "in_stock": true
  }
]
```

---

### POST /items
Creates a new item. All fields are validated.

**Request body:**
```json
{
  "name": "Monitor 27\"",
  "description": "4K IPS display",
  "price": 349.99,
  "in_stock": true
}
```

**Validation rules:**
- `name` — required, 1–100 characters
- `description` — optional, max 500 characters
- `price` — required, must be greater than 0
- `in_stock` — optional, defaults to `true`

**Response `201 Created`:**
```json
{
  "id": 6,
  "name": "Monitor 27\"",
  "description": "4K IPS display",
  "price": 349.99,
  "in_stock": true
}
```

---

### DELETE /items/{id}
Deletes an item by ID.

**Response `204 No Content`** — item deleted successfully.

**Response `404 Not Found`** — item does not exist:
```json
{
  "detail": "Item with id 99 not found"
}
```

---

### GET /health
Health check endpoint.

**Response `200 OK`:**
```json
{ "status": "ok" }
```
