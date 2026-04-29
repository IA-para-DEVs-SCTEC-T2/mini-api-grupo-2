"""
API routes for item management.

This module defines the FastAPI router with endpoints for CRUD operations
on items. It uses dependency injection to access the service layer and
follows REST conventions for HTTP methods and status codes.
"""

from fastapi import APIRouter, Depends, status

from app.models.item import Item, ItemCreate
from app.services.item_service import ItemService


router = APIRouter(prefix="/items", tags=["items"])


def get_item_service() -> ItemService:
    """
    Dependency injection provider for ItemService.
    
    This function will be overridden in the main application to provide
    the actual service instance with the configured repository.
    
    Returns:
        ItemService: An instance of the item service.
    """
    # This is a placeholder that will be overridden by the main app
    # using dependency_overrides or by providing a proper implementation
    raise NotImplementedError("ItemService dependency must be configured in main.py")


@router.get("", response_model=list[Item], status_code=status.HTTP_200_OK)
def get_items(service: ItemService = Depends(get_item_service)) -> list[Item]:
    """
    Retrieve all items from the collection.
    
    Returns a JSON array containing all items in the collection. If the
    collection is empty, returns an empty array.
    
    Args:
        service (ItemService): The item service instance, injected via
                              FastAPI's dependency injection system.
    
    Returns:
        list[Item]: A list of all items with their complete properties
                   (id, name, description, price, tax).
    
    Response:
        - 200 OK: Successfully retrieved items (may be empty array)
    
    Example Response:
        [
            {
                "id": 1,
                "name": "Laptop",
                "description": "High-performance laptop",
                "price": 999.99,
                "tax": 80.00
            },
            {
                "id": 2,
                "name": "Mouse",
                "description": "Wireless mouse",
                "price": 25.50,
                "tax": 2.00
            }
        ]
    """
    return service.get_all_items()


@router.post("", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(
    item: ItemCreate,
    service: ItemService = Depends(get_item_service)
) -> Item:
    """
    Create a new item in the collection.
    
    Accepts item data in the request body, validates it, generates a unique ID,
    and adds it to the collection. Returns the created item with its assigned ID.
    
    Args:
        item (ItemCreate): The item data to create. Must include required fields
                          (name, price) and may include optional fields
                          (description, tax).
        service (ItemService): The item service instance, injected via
                              FastAPI's dependency injection system.
    
    Returns:
        Item: The created item with all fields from the request plus a
             generated unique ID.
    
    Response:
        - 201 Created: Item successfully created
        - 422 Unprocessable Entity: Validation error (missing required fields,
                                    invalid types, or constraint violations)
    
    Example Request:
        {
            "name": "Keyboard",
            "description": "Mechanical keyboard",
            "price": 75.00,
            "tax": 6.00
        }
    
    Example Response:
        {
            "id": 4,
            "name": "Keyboard",
            "description": "Mechanical keyboard",
            "price": 75.00,
            "tax": 6.00
        }
    """
    return service.create_item(item)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(
    item_id: int,
    service: ItemService = Depends(get_item_service)
) -> None:
    """
    Delete an item from the collection by its ID.
    
    Removes the item with the specified ID from the collection. Returns
    204 No Content on success, or 404 if the item doesn't exist.
    
    Args:
        item_id (int): The unique identifier of the item to delete.
        service (ItemService): The item service instance, injected via
                              FastAPI's dependency injection system.
    
    Returns:
        None: No content is returned on successful deletion.
    
    Response:
        - 204 No Content: Item successfully deleted
        - 404 Not Found: Item with the specified ID does not exist
        - 422 Unprocessable Entity: Invalid ID format (not an integer)
    
    Example:
        DELETE /items/3
        
        Success Response: 204 No Content (empty body)
        
        Error Response (404):
        {
            "detail": "Item with id 3 not found"
        }
    """
    service.delete_item(item_id)
