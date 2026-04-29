"""
Abstract repository interface for item data access.

This module defines the contract for item repository implementations,
following the Repository pattern for clean separation of concerns.
"""

from abc import ABC, abstractmethod

from app.models.item import Item, ItemCreate


class IItemRepository(ABC):
    """
    Abstract base class defining the contract for item data access operations.
    
    This interface ensures that any repository implementation provides
    the required methods for managing items, enabling dependency injection
    and testability through polymorphism.
    """
    
    @abstractmethod
    def get_all(self) -> list[Item]:
        """
        Retrieve all items from the repository.
        
        Returns:
            list[Item]: A list containing all items in the repository.
                       Returns an empty list if no items exist.
        """
        pass
    
    @abstractmethod
    def create(self, item_data: ItemCreate) -> Item:
        """
        Create and store a new item in the repository.
        
        The implementation should generate a unique ID for the item
        and persist it in the underlying storage mechanism.
        
        Args:
            item_data (ItemCreate): The item data to create, excluding the ID.
        
        Returns:
            Item: The created item with a generated unique ID.
        """
        pass
    
    @abstractmethod
    def delete(self, item_id: int) -> bool:
        """
        Delete an item from the repository by its ID.
        
        Args:
            item_id (int): The unique identifier of the item to delete.
        
        Returns:
            bool: True if the item was found and deleted, False if the item
                  with the specified ID does not exist.
        """
        pass
    
    @abstractmethod
    def exists(self, item_id: int) -> bool:
        """
        Check if an item exists in the repository.
        
        Args:
            item_id (int): The unique identifier of the item to check.
        
        Returns:
            bool: True if an item with the specified ID exists, False otherwise.
        """
        pass
