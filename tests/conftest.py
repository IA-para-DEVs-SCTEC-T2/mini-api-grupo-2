"""
Pytest configuration and shared fixtures for property-based testing.

This module provides Hypothesis strategies for generating test data and
pytest fixtures for test client and repository setup.
"""

import pytest
from fastapi.testclient import TestClient
from hypothesis import settings

from app.main import app, get_repository
from app.repositories.item_repository import InMemoryItemRepository
from app.services.item_service import ItemService


# Configure Hypothesis settings for property-based tests
# Minimum 100 iterations as specified in the design document
settings.register_profile("default", max_examples=100)
settings.load_profile("default")


# ============================================================================
# Pytest Fixtures
# ============================================================================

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


@pytest.fixture
def repository():
    """
    Create a fresh repository instance for each test.
    
    Returns:
        InMemoryItemRepository: A new empty repository instance.
    """
    return InMemoryItemRepository()


@pytest.fixture
def service(repository):
    """
    Create a service instance with the test repository.
    
    Args:
        repository: The repository fixture (injected by pytest).
    
    Returns:
        ItemService: A service instance configured with the test repository.
    """
    return ItemService(repository)


@pytest.fixture
def clean_client():
    """
    Create a test client with a clean repository (no mock data).
    
    This fixture overrides the global repository with a fresh instance
    to ensure tests start with an empty collection.
    
    Returns:
        TestClient: A test client with an empty repository.
    """
    # Create a fresh repository without mock data
    clean_repo = InMemoryItemRepository()
    
    # Override the global repository
    import app.main
    original_repo = app.main._repository
    app.main._repository = clean_repo
    
    with TestClient(app) as test_client:
        yield test_client
    
    # Restore the original repository
    app.main._repository = original_repo


# ============================================================================
# Hypothesis Strategies
# ============================================================================

from hypothesis import strategies as st


@st.composite
def item_data(draw):
    """
    Hypothesis strategy for generating valid ItemCreate data.
    
    Generates random but valid item data that satisfies all validation rules:
    - name: non-empty string (1-100 characters)
    - description: optional string (up to 500 characters) or None
    - price: positive float (0.01 to 10000.00)
    - tax: optional non-negative float (0 to 1000.00) or None
    
    Args:
        draw: Hypothesis draw function for generating values.
    
    Returns:
        dict: A dictionary with valid item data suitable for ItemCreate.
    
    **Validates: Requirements 2.3, 2.4**
    """
    return {
        "name": draw(st.text(
            alphabet=st.characters(blacklist_categories=("Cs", "Cc")),
            min_size=1,
            max_size=100
        )),
        "description": draw(st.one_of(
            st.none(),
            st.text(
                alphabet=st.characters(blacklist_categories=("Cs", "Cc")),
                max_size=500
            )
        )),
        "price": draw(st.floats(
            min_value=0.01,
            max_value=10000.0,
            allow_nan=False,
            allow_infinity=False
        )),
        "tax": draw(st.one_of(
            st.none(),
            st.floats(
                min_value=0.0,
                max_value=1000.0,
                allow_nan=False,
                allow_infinity=False
            )
        ))
    }


@st.composite
def invalid_item_data(draw):
    """
    Hypothesis strategy for generating invalid ItemCreate data.
    
    Generates item data with missing required fields or invalid field values
    to test validation error handling:
    - Missing 'name' field
    - Missing 'price' field
    - Missing both 'name' and 'price' fields
    - Invalid price (negative, zero, or non-numeric)
    - Invalid tax (negative)
    - Invalid field types
    
    Args:
        draw: Hypothesis draw function for generating values.
    
    Returns:
        dict: A dictionary with invalid item data that should fail validation.
    
    **Validates: Requirements 2.3, 2.4**
    """
    # Choose which type of invalid data to generate
    invalid_type = draw(st.sampled_from([
        "missing_name",
        "missing_price",
        "missing_both",
        "negative_price",
        "zero_price",
        "negative_tax",
        "invalid_name_type",
        "invalid_price_type",
        "empty_name"
    ]))
    
    if invalid_type == "missing_name":
        # Missing required 'name' field
        return {
            "price": draw(st.floats(min_value=0.01, max_value=10000.0)),
            "description": draw(st.one_of(st.none(), st.text(max_size=100))),
            "tax": draw(st.one_of(st.none(), st.floats(min_value=0.0, max_value=100.0)))
        }
    
    elif invalid_type == "missing_price":
        # Missing required 'price' field
        return {
            "name": draw(st.text(min_size=1, max_size=100)),
            "description": draw(st.one_of(st.none(), st.text(max_size=100))),
            "tax": draw(st.one_of(st.none(), st.floats(min_value=0.0, max_value=100.0)))
        }
    
    elif invalid_type == "missing_both":
        # Missing both required fields
        return {
            "description": draw(st.one_of(st.none(), st.text(max_size=100))),
            "tax": draw(st.one_of(st.none(), st.floats(min_value=0.0, max_value=100.0)))
        }
    
    elif invalid_type == "negative_price":
        # Negative price value
        return {
            "name": draw(st.text(min_size=1, max_size=100)),
            "price": draw(st.floats(min_value=-10000.0, max_value=-0.01)),
            "description": draw(st.one_of(st.none(), st.text(max_size=100))),
            "tax": draw(st.one_of(st.none(), st.floats(min_value=0.0, max_value=100.0)))
        }
    
    elif invalid_type == "zero_price":
        # Zero price value (must be > 0)
        return {
            "name": draw(st.text(min_size=1, max_size=100)),
            "price": 0.0,
            "description": draw(st.one_of(st.none(), st.text(max_size=100))),
            "tax": draw(st.one_of(st.none(), st.floats(min_value=0.0, max_value=100.0)))
        }
    
    elif invalid_type == "negative_tax":
        # Negative tax value
        return {
            "name": draw(st.text(min_size=1, max_size=100)),
            "price": draw(st.floats(min_value=0.01, max_value=10000.0)),
            "description": draw(st.one_of(st.none(), st.text(max_size=100))),
            "tax": draw(st.floats(min_value=-100.0, max_value=-0.01))
        }
    
    elif invalid_type == "invalid_name_type":
        # Invalid type for name field (not a string)
        return {
            "name": draw(st.one_of(st.integers(), st.floats(), st.booleans())),
            "price": draw(st.floats(min_value=0.01, max_value=10000.0)),
            "description": draw(st.one_of(st.none(), st.text(max_size=100))),
            "tax": draw(st.one_of(st.none(), st.floats(min_value=0.0, max_value=100.0)))
        }
    
    elif invalid_type == "invalid_price_type":
        # Invalid type for price field (not a number)
        return {
            "name": draw(st.text(min_size=1, max_size=100)),
            "price": draw(st.text(min_size=1, max_size=10)),
            "description": draw(st.one_of(st.none(), st.text(max_size=100))),
            "tax": draw(st.one_of(st.none(), st.floats(min_value=0.0, max_value=100.0)))
        }
    
    elif invalid_type == "empty_name":
        # Empty string for name (min_length=1 in model)
        return {
            "name": "",
            "price": draw(st.floats(min_value=0.01, max_value=10000.0)),
            "description": draw(st.one_of(st.none(), st.text(max_size=100))),
            "tax": draw(st.one_of(st.none(), st.floats(min_value=0.0, max_value=100.0)))
        }
