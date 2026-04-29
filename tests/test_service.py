"""
Unit tests for the service layer.

Tests the ItemService class with mocked repository to verify business logic
and error handling in isolation.
"""

import pytest
from fastapi import HTTPException

from app.models.item import Item, ItemCreate
from app.repositories.item_repository import InMemoryItemRepository
from app.services.item_service import ItemService


@pytest.fixture
def repository():
    """Create a fresh repository instance for each test."""
    return InMemoryItemRepository()


@pytest.fixture
def service(repository):
    """Create a service instance with the test repository."""
    return ItemService(repository)


def test_get_all_items_returns_all_items(service, repository):
    """Test that get_all_items returns all items from the repository."""
    # Arrange: Add some items to the repository
    item1 = repository.create(ItemCreate(name="Item 1", price=10.0))
    item2 = repository.create(ItemCreate(name="Item 2", price=20.0))
    
    # Act: Get all items through the service
    items = service.get_all_items()
    
    # Assert: All items are returned
    assert len(items) == 2
    assert item1 in items
    assert item2 in items


def test_get_all_items_returns_empty_list_when_no_items(service):
    """Test that get_all_items returns an empty list when repository is empty."""
    # Act: Get all items from empty repository
    items = service.get_all_items()
    
    # Assert: Empty list is returned
    assert items == []


def test_create_item_delegates_to_repository(service):
    """Test that create_item delegates to repository and returns created item."""
    # Arrange: Create item data
    item_data = ItemCreate(
        name="Test Item",
        description="Test description",
        price=99.99,
        tax=8.00
    )
    
    # Act: Create item through service
    created_item = service.create_item(item_data)
    
    # Assert: Item is created with all fields preserved and ID generated
    assert created_item.id == 1
    assert created_item.name == "Test Item"
    assert created_item.description == "Test description"
    assert created_item.price == 99.99
    assert created_item.tax == 8.00


def test_create_item_with_minimal_fields(service):
    """Test creating an item with only required fields."""
    # Arrange: Create item data with only required fields
    item_data = ItemCreate(name="Minimal Item", price=5.0)
    
    # Act: Create item through service
    created_item = service.create_item(item_data)
    
    # Assert: Item is created with required fields and None for optional fields
    assert created_item.id == 1
    assert created_item.name == "Minimal Item"
    assert created_item.description is None
    assert created_item.price == 5.0
    assert created_item.tax is None


def test_delete_item_succeeds_for_existing_item(service, repository):
    """Test that delete_item successfully deletes an existing item."""
    # Arrange: Create an item
    item = repository.create(ItemCreate(name="Item to delete", price=10.0))
    
    # Act: Delete the item through service
    service.delete_item(item.id)
    
    # Assert: Item is deleted from repository
    assert not repository.exists(item.id)
    assert len(repository.get_all()) == 0


def test_delete_item_raises_404_for_non_existent_item(service):
    """Test that delete_item raises HTTPException with 404 for non-existent items."""
    # Arrange: Use a non-existent item ID
    non_existent_id = 999
    
    # Act & Assert: Deleting non-existent item raises 404
    with pytest.raises(HTTPException) as exc_info:
        service.delete_item(non_existent_id)
    
    assert exc_info.value.status_code == 404
    assert "not found" in exc_info.value.detail.lower()
    assert str(non_existent_id) in exc_info.value.detail


def test_delete_item_preserves_other_items(service, repository):
    """Test that deleting one item does not affect other items."""
    # Arrange: Create multiple items
    item1 = repository.create(ItemCreate(name="Item 1", price=10.0))
    item2 = repository.create(ItemCreate(name="Item 2", price=20.0))
    item3 = repository.create(ItemCreate(name="Item 3", price=30.0))
    
    # Act: Delete the middle item
    service.delete_item(item2.id)
    
    # Assert: Other items remain
    remaining_items = repository.get_all()
    assert len(remaining_items) == 2
    assert item1 in remaining_items
    assert item3 in remaining_items
    assert item2 not in remaining_items
