"""
Service layer for item business logic.

This module provides the business logic layer that sits between the API routes
and the repository layer. It handles validation orchestration, error translation,
and business rules for item operations.
"""

import logging

from fastapi import HTTPException, status

from app.models.item import Item, ItemCreate
from app.repositories.base import IItemRepository


# Configure logger for this module
logger = logging.getLogger(__name__)


class ItemService:
    """
    Service class for item business logic and validation orchestration.
    
    This service layer handles business rules and translates repository
    responses into appropriate HTTP exceptions for the API layer.
    
    Attributes:
        repository (IItemRepository): The repository instance for data access,
                                     injected via dependency injection.
    """
    
    def __init__(self, repository: IItemRepository) -> None:
        """
        Initialize the service with a repository dependency.
        
        Args:
            repository (IItemRepository): The repository instance to use for
                                         data access operations.
        """
        self.repository = repository
    
    def get_all_items(self) -> list[Item]:
        """
        Retrieve all items from the repository.
        
        Delegates to the repository layer to fetch all items in the collection.
        
        Returns:
            list[Item]: A list containing all items. Returns an empty list
                       if no items exist in the collection.
        """
        return self.repository.get_all()
    
    def create_item(self, item_data: ItemCreate) -> Item:
        """
        Create a new item with validation orchestration.
        
        Validates the item data (handled by Pydantic at the API layer) and
        delegates to the repository for creation. The repository generates
        a unique ID for the new item.
        
        Args:
            item_data (ItemCreate): The item data to create, excluding the ID.
                                   Validation is performed by Pydantic before
                                   this method is called.
        
        Returns:
            Item: The created item with a generated unique ID and all fields
                 from the request preserved.
        """
        return self.repository.create(item_data)
    
    def delete_item(self, item_id: int) -> None:
        """
        Delete an item by its ID.
        
        Attempts to delete the item from the repository. If the item does not
        exist, raises an HTTP 404 exception with a descriptive error message.
        
        Args:
            item_id (int): The unique identifier of the item to delete.
        
        Raises:
            HTTPException: 404 status code if the item with the specified ID
                          does not exist in the collection.
        """
        if not self.repository.exists(item_id):
            # Log 404 errors with the requested ID for debugging
            logger.warning(f"Attempted to delete non-existent item with id {item_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Item with id {item_id} not found"
            )
        
        self.repository.delete(item_id)
