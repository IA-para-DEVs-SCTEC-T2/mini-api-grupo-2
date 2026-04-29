from typing import List
from app.models.item import Item, ItemCreate
from app.repositories.item_repository import ItemRepository


class ItemService:
    def __init__(self, repository: ItemRepository):
        self._repository = repository

    def list_items(self) -> List[Item]:
        return self._repository.get_all()

    def add_item(self, item_data: ItemCreate) -> Item:
        return self._repository.create(item_data)

    def remove_item(self, item_id: int) -> bool:
        return self._repository.delete(item_id)
