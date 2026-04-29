"""
Tests for error handling and validation edge cases.

This module tests FastAPI's error responses for various failure scenarios
including validation errors, malformed JSON, and invalid ID formats.

**Validates: Requirements 2.4, 2.5, 3.4, 3.5**
"""

import json
import logging

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    """
    Create a test client for the FastAPI application.
    
    Returns:
        TestClient: A test client instance for making requests.
    """
    with TestClient(app) as test_client:
        yield test_client


# ============================================================================
# Test 422 Validation Errors
# ============================================================================

def test_post_missing_required_field_name_returns_422(client):
    """
    Test that POST request missing 'name' field returns 422.
    
    **Validates: Requirements 2.4**
    """
    # Arrange: Item data missing required 'name' field
    invalid_item = {
        "price": 50.0,
        "description": "Test item",
        "tax": 5.0
    }
    
    # Act: Send POST request
    response = client.post("/items", json=invalid_item)
    
    # Assert: 422 status code with validation error
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail
    
    # Verify error mentions the missing field
    error_str = json.dumps(error_detail).lower()
    assert "name" in error_str or "field required" in error_str


def test_post_missing_required_field_price_returns_422(client):
    """
    Test that POST request missing 'price' field returns 422.
    
    **Validates: Requirements 2.4**
    """
    # Arrange: Item data missing required 'price' field
    invalid_item = {
        "name": "Test Item",
        "description": "Test description",
        "tax": 5.0
    }
    
    # Act: Send POST request
    response = client.post("/items", json=invalid_item)
    
    # Assert: 422 status code with validation error
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail
    
    # Verify error mentions the missing field
    error_str = json.dumps(error_detail).lower()
    assert "price" in error_str or "field required" in error_str


def test_post_negative_price_returns_422(client):
    """
    Test that POST request with negative price returns 422.
    
    **Validates: Requirements 2.4**
    """
    # Arrange: Item data with negative price
    invalid_item = {
        "name": "Test Item",
        "price": -10.0,
        "description": "Test description"
    }
    
    # Act: Send POST request
    response = client.post("/items", json=invalid_item)
    
    # Assert: 422 status code with validation error
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail


def test_post_zero_price_returns_422(client):
    """
    Test that POST request with zero price returns 422.
    
    **Validates: Requirements 2.4**
    """
    # Arrange: Item data with zero price
    invalid_item = {
        "name": "Test Item",
        "price": 0.0,
        "description": "Test description"
    }
    
    # Act: Send POST request
    response = client.post("/items", json=invalid_item)
    
    # Assert: 422 status code with validation error
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail


def test_post_invalid_price_type_returns_422(client):
    """
    Test that POST request with non-numeric price returns 422.
    
    **Validates: Requirements 2.4**
    """
    # Arrange: Item data with string price
    invalid_item = {
        "name": "Test Item",
        "price": "not a number",
        "description": "Test description"
    }
    
    # Act: Send POST request
    response = client.post("/items", json=invalid_item)
    
    # Assert: 422 status code with validation error
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail


def test_post_invalid_name_type_returns_422(client):
    """
    Test that POST request with non-string name returns 422.
    
    **Validates: Requirements 2.4**
    """
    # Arrange: Item data with numeric name
    invalid_item = {
        "name": 12345,
        "price": 50.0,
        "description": "Test description"
    }
    
    # Act: Send POST request
    response = client.post("/items", json=invalid_item)
    
    # Assert: 422 status code with validation error
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail


# ============================================================================
# Test Malformed JSON Handling
# ============================================================================

def test_post_malformed_json_returns_422(client):
    """
    Test that POST request with malformed JSON returns 422.
    
    **Validates: Requirements 2.5**
    """
    # Arrange: Malformed JSON (missing closing brace)
    malformed_json = '{"name": "Test Item", "price": 50.0'
    
    # Act: Send POST request with malformed JSON
    response = client.post(
        "/items",
        content=malformed_json,
        headers={"Content-Type": "application/json"}
    )
    
    # Assert: 422 status code
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail


def test_post_invalid_json_syntax_returns_422(client):
    """
    Test that POST request with invalid JSON syntax returns 422.
    
    **Validates: Requirements 2.5**
    """
    # Arrange: Invalid JSON (single quotes instead of double quotes)
    invalid_json = "{'name': 'Test Item', 'price': 50.0}"
    
    # Act: Send POST request with invalid JSON
    response = client.post(
        "/items",
        content=invalid_json,
        headers={"Content-Type": "application/json"}
    )
    
    # Assert: 422 status code
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail


def test_post_empty_body_returns_422(client):
    """
    Test that POST request with empty body returns 422.
    
    **Validates: Requirements 2.5**
    """
    # Act: Send POST request with empty body
    response = client.post(
        "/items",
        content="",
        headers={"Content-Type": "application/json"}
    )
    
    # Assert: 422 status code
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail


def test_post_non_json_content_returns_422(client):
    """
    Test that POST request with non-JSON content returns 422.
    
    **Validates: Requirements 2.5**
    """
    # Arrange: Plain text instead of JSON
    plain_text = "This is not JSON"
    
    # Act: Send POST request with plain text
    response = client.post(
        "/items",
        content=plain_text,
        headers={"Content-Type": "application/json"}
    )
    
    # Assert: 422 status code
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail


# ============================================================================
# Test Invalid ID Format Handling
# ============================================================================

def test_delete_non_integer_id_returns_422(client):
    """
    Test that DELETE request with non-integer ID returns 422.
    
    **Validates: Requirements 3.5**
    """
    # Act: Send DELETE request with string ID
    response = client.delete("/items/not-a-number")
    
    # Assert: 422 status code for invalid ID format
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail


def test_delete_float_id_returns_422(client):
    """
    Test that DELETE request with float ID returns 422.
    
    **Validates: Requirements 3.5**
    """
    # Act: Send DELETE request with float ID
    response = client.delete("/items/3.14")
    
    # Assert: 422 status code for invalid ID format
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail


def test_delete_special_characters_id_returns_422(client):
    """
    Test that DELETE request with special characters in ID returns 422.
    
    **Validates: Requirements 3.5**
    """
    # Act: Send DELETE request with special characters
    response = client.delete("/items/@#$%")
    
    # Assert: 422 status code for invalid ID format
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail


def test_delete_empty_id_returns_404_or_405(client):
    """
    Test that DELETE request with empty ID returns 404 or 405.
    
    Empty ID means the path becomes /items/ which either doesn't match
    the route (404) or matches a different method (405).
    
    **Validates: Requirements 3.5**
    """
    # Act: Send DELETE request with empty ID (trailing slash)
    response = client.delete("/items/")
    
    # Assert: Either 404 (not found) or 405 (method not allowed)
    assert response.status_code in [404, 405]


# ============================================================================
# Test 404 Error Logging
# ============================================================================

def test_delete_non_existent_item_logs_warning(client, caplog):
    """
    Test that deleting a non-existent item logs a warning with the ID.
    
    **Validates: Requirements 3.4**
    """
    # Arrange: Use a non-existent item ID
    non_existent_id = 99999
    
    # Act: Send DELETE request with logging capture
    with caplog.at_level(logging.WARNING):
        response = client.delete(f"/items/{non_existent_id}")
    
    # Assert: 404 status code
    assert response.status_code == 404
    
    # Assert: Warning was logged with the ID
    assert any(
        "non-existent" in record.message.lower() and str(non_existent_id) in record.message
        for record in caplog.records
    )


def test_delete_non_existent_item_returns_descriptive_error(client):
    """
    Test that deleting a non-existent item returns a descriptive error message.
    
    **Validates: Requirements 3.4**
    """
    # Arrange: Use a non-existent item ID
    non_existent_id = 99999
    
    # Act: Send DELETE request
    response = client.delete(f"/items/{non_existent_id}")
    
    # Assert: 404 status code with descriptive error
    assert response.status_code == 404
    error_detail = response.json()
    assert "detail" in error_detail
    assert str(non_existent_id) in error_detail["detail"]
    assert "not found" in error_detail["detail"].lower()


# ============================================================================
# Test Error Response Format
# ============================================================================

def test_validation_error_has_detail_field(client):
    """
    Test that validation errors include a 'detail' field.
    
    **Validates: Requirements 2.4**
    """
    # Arrange: Invalid item data
    invalid_item = {"name": "Test"}  # Missing required 'price'
    
    # Act: Send POST request
    response = client.post("/items", json=invalid_item)
    
    # Assert: Response has 'detail' field
    assert response.status_code == 422
    error_detail = response.json()
    assert "detail" in error_detail
    assert isinstance(error_detail["detail"], (list, str, dict))


def test_not_found_error_has_detail_field(client):
    """
    Test that 404 errors include a 'detail' field.
    
    **Validates: Requirements 3.4**
    """
    # Act: Send DELETE request for non-existent item
    response = client.delete("/items/99999")
    
    # Assert: Response has 'detail' field
    assert response.status_code == 404
    error_detail = response.json()
    assert "detail" in error_detail
    assert isinstance(error_detail["detail"], str)
