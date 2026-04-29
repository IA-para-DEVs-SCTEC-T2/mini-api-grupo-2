# Design Document: FastAPI Items REST API

## Overview

This design specifies a REST API built with Python 3.11 and FastAPI that manages a collection of items through CRUD operations (Create, Read, Delete). The API provides three endpoints for item management with proper validation, error handling, and follows clean code principles and SOLID design patterns.

### Key Design Goals

- **Simplicity**: Straightforward REST API with standard HTTP semantics
- **Validation**: Comprehensive input validation with clear error messages
- **Maintainability**: Clean separation of concerns following SOLID principles
- **Testability**: Dependency injection and clear interfaces for easy testing
- **Type Safety**: Full type hints throughout the codebase

### Technology Stack

- **Python 3.11**: Modern Python with enhanced type hints and performance
- **FastAPI**: High-performance web framework with automatic OpenAPI documentation
- **Pydantic**: Data validation using Python type annotations
- **Uvicorn**: ASGI server for running the application

## Architecture

### High-Level Architecture

The application follows a layered architecture pattern:

```
┌─────────────────────────────────────┐
│         API Layer (Routes)          │
│    - Endpoint definitions           │
│    - HTTP request/response handling │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│       Service Layer (Business)      │
│    - Business logic                 │
│    - Validation orchestration       │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     Repository Layer (Data)         │
│    - Data access abstraction        │
│    - In-memory storage management   │
└─────────────────────────────────────┘
```

### Design Patterns

1. **Repository Pattern**: Abstracts data access logic from business logic
2. **Dependency Injection**: FastAPI's dependency system for loose coupling
3. **Single Responsibility**: Each module has one clear purpose
4. **Interface Segregation**: Abstract base classes define clear contracts

### Module Structure

```
app/
├── main.py              # Application entry point, startup logic
├── models/
│   └── item.py          # Pydantic models for Item schema
├── repositories/
│   ├── base.py          # Abstract repository interface
│   └── item_repository.py  # In-memory item storage implementation
├── services/
│   └── item_service.py  # Business logic for item operations
└── routers/
    └── items.py         # API route definitions
```

## Components and Interfaces

### 1. Data Models (models/item.py)

**ItemBase (Pydantic BaseModel)**
- Purpose: Base schema for item data validation
- Fields:
  - `name: str` - Item name (required)
  - `description: str | None` - Optional description
  - `price: float` - Item price (required, must be positive)
  - `tax: float | None` - Optional tax amount

**Item (extends ItemBase)**
- Purpose: Complete item representation including ID
- Additional Fields:
  - `id: int` - Unique identifier (auto-generated)

**ItemCreate (alias or same as ItemBase)**
- Purpose: Schema for creating new items (excludes ID)

### 2. Repository Layer (repositories/)

**IItemRepository (Abstract Base Class)**
```python
class IItemRepository(ABC):
    @abstractmethod
    def get_all(self) -> list[Item]:
        """Retrieve all items"""
        
    @abstractmethod
    def create(self, item_data: ItemCreate) -> Item:
        """Create and store a new item"""
        
    @abstractmethod
    def delete(self, item_id: int) -> bool:
        """Delete item by ID, return True if found and deleted"""
        
    @abstractmethod
    def exists(self, item_id: int) -> bool:
        """Check if item exists by ID"""
```

**InMemoryItemRepository (implements IItemRepository)**
- Purpose: In-memory storage implementation
- State:
  - `_items: dict[int, Item]` - Dictionary mapping IDs to items
  - `_next_id: int` - Counter for generating unique IDs
- Methods:
  - `get_all()`: Returns list of all items
  - `create(item_data)`: Generates ID, creates Item, stores it
  - `delete(item_id)`: Removes item if exists, returns success boolean
  - `exists(item_id)`: Checks if ID is in storage
  - `initialize_mock_data()`: Populates storage with sample items

### 3. Service Layer (services/item_service.py)

**ItemService**
- Purpose: Business logic and validation orchestration
- Dependencies:
  - `repository: IItemRepository` (injected)
- Methods:
  - `get_all_items() -> list[Item]`: Retrieves all items from repository
  - `create_item(item_data: ItemCreate) -> Item`: Validates and creates item
  - `delete_item(item_id: int) -> None`: Deletes item or raises 404 error

**Design Rationale**: The service layer handles business rules and error translation (e.g., converting repository boolean responses to HTTP exceptions).

### 4. API Routes (routers/items.py)

**GET /items**
- Handler: `get_items(service: ItemService = Depends())`
- Response: `list[Item]` with status 200
- Logic: Calls `service.get_all_items()`

**POST /items**
- Handler: `create_item(item: ItemCreate, service: ItemService = Depends())`
- Response: `Item` with status 201
- Validation: Pydantic automatically validates request body
- Logic: Calls `service.create_item(item)`

**DELETE /items/{item_id}**
- Handler: `delete_item(item_id: int, service: ItemService = Depends())`
- Response: Status 204 (no content) on success
- Error: 404 with error message if item not found
- Logic: Calls `service.delete_item(item_id)`

### 5. Application Entry Point (main.py)

**Startup Logic**
- Creates FastAPI application instance
- Initializes repository with mock data
- Registers routers
- Configures dependency injection

**Dependency Provider**
```python
def get_item_service() -> ItemService:
    """Dependency injection for ItemService"""
    repository = get_repository_instance()
    return ItemService(repository)
```

## Data Models

### Item Schema

```python
{
    "id": 1,                    # int, auto-generated, unique
    "name": "Widget",           # str, required
    "description": "A widget",  # str | None, optional
    "price": 29.99,            # float, required, > 0
    "tax": 2.50                # float | None, optional
}
```

### Validation Rules

1. **name**: Required, non-empty string
2. **price**: Required, must be positive float
3. **description**: Optional string
4. **tax**: Optional float
5. **id**: Auto-generated, sequential integers starting from 1

### Mock Data

Initial dataset (3 items):
```python
[
    {"id": 1, "name": "Laptop", "description": "High-performance laptop", "price": 999.99, "tax": 80.00},
    {"id": 2, "name": "Mouse", "description": "Wireless mouse", "price": 25.50, "tax": 2.00},
    {"id": 3, "name": "Keyboard", "description": None, "price": 75.00, "tax": None}
]
```


## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: GET endpoint returns complete collection

*For any* state of the item collection, when a GET request is made to /items, the API SHALL return HTTP status 200 with a JSON array containing all items in the collection, and each item SHALL include all its properties (id, name, description, price, tax).

**Validates: Requirements 1.1, 1.3, 1.4**

### Property 2: POST endpoint creates and returns item

*For any* valid item data (with required fields name and price), when a POST request is made to /items, the API SHALL add the item to the collection, return HTTP status 201, and the response SHALL contain the created item with all fields from the request preserved plus a generated unique ID.

**Validates: Requirements 2.1, 2.2, 2.7**

### Property 3: Validation rejects invalid requests

*For any* POST request to /items that is missing required fields (name or price) or has invalid field types, the API SHALL return HTTP status 422 with a descriptive error message and SHALL NOT add any item to the collection.

**Validates: Requirements 2.3, 2.4**

### Property 4: ID uniqueness invariant

*For any* sequence of item creation operations, all generated item IDs SHALL be unique—no two items in the collection SHALL have the same ID.

**Validates: Requirements 2.6**

### Property 5: DELETE removes existing items

*For any* item ID that exists in the collection, when a DELETE request is made to /items/{id}, the API SHALL remove the item from the collection, return HTTP status 204, and subsequent GET requests SHALL NOT include the deleted item.

**Validates: Requirements 3.1, 3.2**

### Property 6: DELETE returns 404 for non-existent items

*For any* item ID that does not exist in the collection, when a DELETE request is made to /items/{id}, the API SHALL return HTTP status 404 with a descriptive error message indicating the item was not found, and the collection SHALL remain unchanged.

**Validates: Requirements 3.3, 3.4**

## Error Handling

### Error Response Format

All error responses follow FastAPI's standard error format:

```python
{
    "detail": "Error message describing what went wrong"
}
```

### Error Scenarios

| Scenario | Status Code | Error Message Example |
|----------|-------------|----------------------|
| Missing required field | 422 | "field required" (Pydantic validation) |
| Invalid field type | 422 | "value is not a valid float" |
| Invalid JSON syntax | 422 | "Expecting property name enclosed in double quotes" |
| Item not found | 404 | "Item with id {id} not found" |
| Negative price | 422 | "ensure this value is greater than 0" |

### Error Handling Strategy

1. **Validation Errors**: Pydantic automatically validates request bodies and returns 422 with detailed field-level errors
2. **Not Found Errors**: Service layer raises `HTTPException(status_code=404)` when item doesn't exist
3. **Unexpected Errors**: FastAPI's default exception handler catches and formats unexpected errors
4. **Type Errors**: FastAPI validates path parameters (e.g., item_id must be int) and returns 422 for invalid types

### Logging

- Log all 404 errors with the requested ID for debugging
- Log validation errors at DEBUG level (expected user errors)
- Log unexpected exceptions at ERROR level with full stack traces

## Testing Strategy

### Overview

The testing strategy employs a dual approach combining property-based testing for universal correctness guarantees with example-based unit tests for specific scenarios and edge cases.

### Property-Based Testing

**Framework**: Hypothesis (Python property-based testing library)

**Configuration**:
- Minimum 100 iterations per property test
- Each test tagged with comment referencing design property
- Tag format: `# Feature: fastapi-items-rest-api, Property {number}: {property_text}`

**Property Test Implementation**:

Each correctness property (1-6) will be implemented as a property-based test:

1. **Property 1 Test**: Generate random item collections, verify GET returns all items with correct status and fields
2. **Property 2 Test**: Generate random valid item data, verify POST creates and returns item correctly
3. **Property 3 Test**: Generate requests with missing/invalid fields, verify 422 responses
4. **Property 4 Test**: Generate sequences of item creations, verify all IDs are unique
5. **Property 5 Test**: Generate collections and random existing IDs, verify DELETE removes items
6. **Property 6 Test**: Generate random non-existent IDs, verify 404 responses

**Hypothesis Strategies**:
```python
# Example strategy for generating item data
@st.composite
def item_data(draw):
    return {
        "name": draw(st.text(min_size=1, max_size=100)),
        "description": draw(st.one_of(st.none(), st.text(max_size=500))),
        "price": draw(st.floats(min_value=0.01, max_value=10000)),
        "tax": draw(st.one_of(st.none(), st.floats(min_value=0, max_value=1000)))
    }
```

### Unit Testing

**Framework**: pytest

**Test Categories**:

1. **Example Tests**: Specific scenarios demonstrating correct behavior
   - Create item with all fields populated
   - Create item with only required fields
   - Get items from empty collection
   - Delete the only item in collection

2. **Edge Case Tests**: Boundary conditions
   - Empty collection (covered by property generators)
   - Very long strings in name/description
   - Very large/small price values
   - Malformed JSON (a few examples)
   - Invalid ID formats (a few examples)

3. **Integration Tests**: End-to-end API testing
   - Full CRUD workflow: POST → GET → DELETE → GET
   - Multiple concurrent operations
   - Startup initialization verification (smoke test)

4. **Mock Data Tests** (Smoke Tests):
   - Verify API starts with at least 3 items
   - Verify mock items have unique IDs
   - Verify mock items have valid schema

### Test Organization

```
tests/
├── conftest.py              # Pytest fixtures and test client setup
├── test_properties.py       # Property-based tests (6 tests, 100+ iterations each)
├── test_items_api.py        # Unit tests for API endpoints
├── test_repository.py       # Unit tests for repository layer
├── test_service.py          # Unit tests for service layer
└── test_startup.py          # Smoke tests for initialization
```

### Testing Dependencies

- **pytest**: Test framework
- **hypothesis**: Property-based testing
- **httpx**: Async HTTP client for testing FastAPI
- **pytest-asyncio**: Async test support

### Coverage Goals

- Minimum 90% code coverage
- 100% coverage of business logic (service layer)
- All correctness properties verified with property tests
- All error paths covered with unit tests

### Continuous Integration

- Run all tests on every commit
- Property tests run with 100 iterations in CI
- Optional: Extended property testing (1000+ iterations) in nightly builds
- Type checking with mypy as part of CI pipeline

