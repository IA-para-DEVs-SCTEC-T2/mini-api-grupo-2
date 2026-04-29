from typing import List, Optional
from app.models.item import Item, ItemCreate


class ItemRepository:
    def __init__(self):
        self._items: List[Item] = self._seed_data()
        self._next_id: int = len(self._items) + 1

    def _seed_data(self) -> List[Item]:
        return [
            Item(id=1, name="Wireless Headphones", description="Noise-cancelling over-ear headphones", price=199.99, in_stock=True),
            Item(id=2, name="Mechanical Keyboard", description="RGB backlit with tactile switches", price=129.50, in_stock=True),
            Item(id=3, name="USB-C Hub", description="7-in-1 multiport adapter", price=45.00, in_stock=False),
            Item(id=4, name="Webcam 4K", description="Ultra HD webcam with autofocus", price=89.99, in_stock=True),
            Item(id=5, name="Desk Lamp", description="LED adjustable brightness lamp", price=34.99, in_stock=True),
        ]

    def get_all(self) -> List[Item]:
        return self._items

    def get_by_id(self, item_id: int) -> Optional[Item]:
        return next((item for item in self._items if item.id == item_id), None)

    def create(self, item_data: ItemCreate) -> Item:
        new_item = Item(id=self._next_id, **item_data.dict())
        self._items.append(new_item)
        self._next_id += 1
        return new_item

    def delete(self, item_id: int) -> bool:
        item = self.get_by_id(item_id)
        if item is None:
            return False
        self._items.remove(item)
        return True
