from fastapi import FastAPI
from app.routers import items

app = FastAPI(
    title="Items API",
    description="A simple REST API to manage items",
    version="1.0.0",
)

app.include_router(items.router)


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}
