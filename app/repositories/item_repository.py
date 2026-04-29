"""
In-memory repository implementation for item data access.

This module provides a concrete implementation of IItemRepository using
an in-memory dictionary for storage, suitable for development and testing.
"""

from app.models.item import Item, ItemCreate
from app.repositories.base import IItemRepository


class InMemoryItemRepository(IItemRepository):
    """
    In-memory implementation of the item repository.
    
    Stores items in a dictionary with integer IDs as keys. Provides
    automatic ID generation and maintains a counter for unique IDs.
    
    Attributes:
        _items (dict[int, Item]): Dictionary mapping item IDs to Item objects.
        _next_id (int): Counter for generating unique sequential IDs.
    """
    
    def __init__(self) -> None:
        """Initialize the repository with empty storage."""
        self._items: dict[int, Item] = {}
        self._next_id: int = 1
    
    def get_all(self) -> list[Item]:
        """
        Retrieve all items from the repository.
        
        Returns:
            list[Item]: A list containing all items in the repository.
                       Returns an empty list if no items exist.
        """
        return list(self._items.values())
    
    def create(self, item_data: ItemCreate) -> Item:
        """
        Create and store a new item in the repository.
        
        Generates a unique ID for the item and stores it in the repository.
        
        Args:
            item_data (ItemCreate): The item data to create, excluding the ID.
        
        Returns:
            Item: The created item with a generated unique ID.
        """
        item = Item(
            id=self._next_id,
            name=item_data.name,
            description=item_data.description,
            price=item_data.price,
            tax=item_data.tax
        )
        self._items[self._next_id] = item
        self._next_id += 1
        return item
    
    def delete(self, item_id: int) -> bool:
        """
        Delete an item from the repository by its ID.
        
        Args:
            item_id (int): The unique identifier of the item to delete.
        
        Returns:
            bool: True if the item was found and deleted, False if the item
                  with the specified ID does not exist.
        """
        if item_id in self._items:
            del self._items[item_id]
            return True
        return False
    
    def exists(self, item_id: int) -> bool:
        """
        Check if an item exists in the repository.
        
        Args:
            item_id (int): The unique identifier of the item to check.
        
        Returns:
            bool: True if an item with the specified ID exists, False otherwise.
        """
        return item_id in self._items
    
    def initialize_mock_data(self) -> None:
        """
        Populate the repository with sample items for testing and development.
        
        Creates 3 mock items as specified in the design document:
        - Laptop ($999.99)
        - Mouse ($25.50)
        - Keyboard ($75.00)
        """
        mock_items = [
            ItemCreate(
                name="Laptop",
                description="High-performance laptop",
                price=999.99,
                tax=80.00
            ),
            ItemCreate(
                name="Mouse",
                description="Wireless mouse",
                price=25.50,
                tax=2.00
            ),
            ItemCreate(
                name="Keyboard",
                description=None,
                price=75.00,
                tax=None
            )
        ]
        
        for item_data in mock_items:
            self.create(item_data)
