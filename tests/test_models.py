"""
Unit tests for Pydantic data models.

Tests validation rules and model behavior.
"""

import pytest
from pydantic import ValidationError

from app.models import Item, ItemBase, ItemCreate


class TestItemBase:
    """Tests for ItemBase model."""
    
    def test_valid_item_base_with_all_fields(self):
        """Test creating ItemBase with all fields populated."""
        item = ItemBase(
            name="Laptop",
            description="High-performance laptop",
            price=999.99,
            tax=80.00
        )
        assert item.name == "Laptop"
        assert item.description == "High-performance laptop"
        assert item.price == 999.99
        assert item.tax == 80.00
    
    def test_valid_item_base_with_required_fields_only(self):
        """Test creating ItemBase with only required fields."""
        item = ItemBase(name="Mouse", price=25.50)
        assert item.name == "Mouse"
        assert item.description is None
        assert item.price == 25.50
        assert item.tax is None
    
    def test_missing_name_raises_validation_error(self):
        """Test that missing name field raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            ItemBase(price=100.0)
        
        errors = exc_info.value.errors()
        assert any(error["loc"] == ("name",) for error in errors)
    
    def test_missing_price_raises_validation_error(self):
        """Test that missing price field raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            ItemBase(name="Test Item")
        
        errors = exc_info.value.errors()
        assert any(error["loc"] == ("price",) for error in errors)
    
    def test_negative_price_raises_validation_error(self):
        """Test that negative price raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            ItemBase(name="Test Item", price=-10.0)
        
        errors = exc_info.value.errors()
        assert any(
            error["loc"] == ("price",) and error["type"] == "greater_than"
            for error in errors
        )
    
    def test_zero_price_raises_validation_error(self):
        """Test that zero price raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            ItemBase(name="Test Item", price=0.0)
        
        errors = exc_info.value.errors()
        assert any(
            error["loc"] == ("price",) and error["type"] == "greater_than"
            for error in errors
        )
    
    def test_positive_price_is_valid(self):
        """Test that positive price is valid."""
        item = ItemBase(name="Test Item", price=0.01)
        assert item.price == 0.01
    
    def test_negative_tax_raises_validation_error(self):
        """Test that negative tax raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            ItemBase(name="Test Item", price=100.0, tax=-5.0)
        
        errors = exc_info.value.errors()
        assert any(
            error["loc"] == ("tax",) and error["type"] == "greater_than_equal"
            for error in errors
        )
    
    def test_zero_tax_is_valid(self):
        """Test that zero tax is valid."""
        item = ItemBase(name="Test Item", price=100.0, tax=0.0)
        assert item.tax == 0.0


class TestItem:
    """Tests for Item model."""
    
    def test_item_extends_item_base(self):
        """Test that Item includes all ItemBase fields plus id."""
        item = Item(
            id=1,
            name="Keyboard",
            description="Mechanical keyboard",
            price=75.00,
            tax=6.00
        )
        assert item.id == 1
        assert item.name == "Keyboard"
        assert item.description == "Mechanical keyboard"
        assert item.price == 75.00
        assert item.tax == 6.00
    
    def test_item_requires_id(self):
        """Test that Item requires an id field."""
        with pytest.raises(ValidationError) as exc_info:
            Item(name="Test", price=10.0)
        
        errors = exc_info.value.errors()
        assert any(error["loc"] == ("id",) for error in errors)
    
    def test_item_with_minimal_fields(self):
        """Test Item with only required fields."""
        item = Item(id=42, name="Widget", price=19.99)
        assert item.id == 42
        assert item.name == "Widget"
        assert item.price == 19.99
        assert item.description is None
        assert item.tax is None


class TestItemCreate:
    """Tests for ItemCreate type alias."""
    
    def test_item_create_is_item_base(self):
        """Test that ItemCreate is an alias for ItemBase."""
        assert ItemCreate is ItemBase
    
    def test_item_create_usage(self):
        """Test using ItemCreate for type hints."""
        item_data: ItemCreate = ItemCreate(name="Test", price=50.0)
        assert item_data.name == "Test"
        assert item_data.price == 50.0
