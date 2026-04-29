from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from app.models.item import Item, ItemCreate
from app.services.item_service import ItemService
from app.dependencies import get_item_service

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=List[Item], summary="List all items")
def get_items(service: ItemService = Depends(get_item_service)) -> List[Item]:
    return service.list_items()


@router.post("/", response_model=Item, status_code=status.HTTP_201_CREATED, summary="Create a new item")
def create_item(item: ItemCreate, service: ItemService = Depends(get_item_service)) -> Item:
    return service.add_item(item)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete an item by ID")
def delete_item(item_id: int, service: ItemService = Depends(get_item_service)) -> None:
    deleted = service.remove_item(item_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
