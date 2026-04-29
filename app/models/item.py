from pydantic import BaseModel, Field
from typing import Optional


class ItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Item name")
    description: Optional[str] = Field(None, max_length=500, description="Item description")
    price: float = Field(..., gt=0, description="Item price, must be greater than 0")
    in_stock: bool = Field(default=True, description="Whether the item is in stock")


class ItemCreate(ItemBase):
    pass


class Item(ItemBase):
    id: int = Field(..., description="Unique item identifier")

    class Config:
        orm_mode = True
