"""Repositories module for data access layer."""

from app.repositories.base import IItemRepository
from app.repositories.item_repository import InMemoryItemRepository

__all__ = ["IItemRepository", "InMemoryItemRepository"]
