"""
FastAPI Items REST API - Main Application Entry Point.

This module initializes the FastAPI application, configures dependencies,
registers routers, and sets up startup logic including mock data initialization.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.repositories.item_repository import InMemoryItemRepository
from app.routers import items
from app.services.item_service import ItemService


# Global repository instance (singleton pattern)
_repository: InMemoryItemRepository | None = None


def get_repository() -> InMemoryItemRepository:
    """
    Get or create the singleton repository instance.
    
    Returns:
        InMemoryItemRepository: The global repository instance.
    """
    global _repository
    if _repository is None:
        _repository = InMemoryItemRepository()
    return _repository


def get_item_service() -> ItemService:
    """
    Dependency injection provider for ItemService.
    
    Creates an ItemService instance with the configured repository.
    This function is used by FastAPI's dependency injection system.
    
    Returns:
        ItemService: An instance of the item service with the repository dependency.
    """
    repository = get_repository()
    return ItemService(repository)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan context manager.
    
    Handles startup and shutdown logic for the FastAPI application.
    On startup, initializes the repository with mock data.
    
    Args:
        app (FastAPI): The FastAPI application instance.
    """
    # Startup: Initialize repository with mock data
    repository = get_repository()
    repository.initialize_mock_data()
    
    yield
    
    # Shutdown: Cleanup logic can be added here if needed


# Create FastAPI application instance
app = FastAPI(
    title="FastAPI Items REST API",
    description="A REST API for managing items with CRUD operations",
    version="1.0.0",
    lifespan=lifespan
)

# Register routers
app.include_router(items.router)

# Override the router's dependency with our implementation using FastAPI's dependency_overrides
app.dependency_overrides[items.get_item_service] = get_item_service

