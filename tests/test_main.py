"""
Tests for the main application entry point.

Verifies that the FastAPI application initializes correctly with mock data
and that dependency injection is properly configured.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app, get_repository


@pytest.fixture
def client():
    """
    Create a test client for the FastAPI application.
    
    The TestClient context manager ensures the lifespan events are triggered,
    which initializes the mock data.
    
    Returns:
        TestClient: A test client instance for making requests.
    """
    with TestClient(app) as test_client:
        yield test_client


def test_app_initialization():
    """
    Test that the application initializes successfully.
    
    Verifies that the FastAPI app instance is created and has the
    expected configuration.
    """
    assert app.title == "FastAPI Items REST API"
    assert app.version == "1.0.0"


def test_mock_data_initialization(client):
    """
    Test that mock data is initialized on startup.
    
    Verifies that the repository is populated with at least 3 items
    when the application starts, as required by Requirement 4.1.
    
    **Validates: Requirements 4.1, 4.2, 4.3**
    """
    # Make a GET request to retrieve all items
    response = client.get("/items")
    
    assert response.status_code == 200
    items = response.json()
    
    # Verify at least 3 mock items exist
    assert len(items) >= 3
    
    # Verify each item has a unique ID
    item_ids = [item["id"] for item in items]
    assert len(item_ids) == len(set(item_ids)), "Item IDs must be unique"
    
    # Verify each item has the required fields
    for item in items:
        assert "id" in item
        assert "name" in item
        assert "price" in item
        assert item["name"], "Item name should not be empty"
        assert item["price"] > 0, "Item price should be positive"


def test_router_registration(client):
    """
    Test that the items router is properly registered.
    
    Verifies that the /items endpoint is accessible and responds correctly.
    """
    response = client.get("/items")
    assert response.status_code == 200


def test_dependency_injection(client):
    """
    Test that dependency injection is working correctly.
    
    Verifies that the service layer can access the repository through
    dependency injection and perform operations.
    """
    # Create a new item
    new_item = {
        "name": "Test Item",
        "description": "Test description",
        "price": 50.0,
        "tax": 5.0
    }
    
    response = client.post("/items", json=new_item)
    assert response.status_code == 201
    
    created_item = response.json()
    assert created_item["name"] == new_item["name"]
    assert created_item["price"] == new_item["price"]
    assert "id" in created_item


def test_repository_singleton():
    """
    Test that the repository is a singleton.
    
    Verifies that multiple calls to get_repository() return the same instance.
    """
    repo1 = get_repository()
    repo2 = get_repository()
    
    assert repo1 is repo2, "Repository should be a singleton"

