"""
Item data models for the FastAPI Items REST API.

This module defines Pydantic models for item validation and serialization.
"""

from pydantic import BaseModel, Field


class ItemBase(BaseModel):
    """
    Base schema for item data validation.
    
    Contains the core fields required for item creation and updates.
    """
    
    name: str = Field(..., description="Item name", min_length=1)
    description: str | None = Field(None, description="Optional item description")
    price: float = Field(..., description="Item price", gt=0)
    tax: float | None = Field(None, description="Optional tax amount", ge=0)


class Item(ItemBase):
    """
    Complete item representation including unique identifier.
    
    Extends ItemBase with an auto-generated ID field.
    """
    
    id: int = Field(..., description="Unique item identifier")


# Type alias for item creation requests (excludes ID)
ItemCreate = ItemBase
