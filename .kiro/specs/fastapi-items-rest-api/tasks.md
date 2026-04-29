# Implementation Plan: FastAPI Items REST API

## Overview

This implementation plan breaks down the FastAPI Items REST API into discrete coding tasks following a layered architecture approach. The implementation will proceed from foundational data models through repository, service, and API layers, with property-based tests integrated throughout to validate correctness properties early.

## Tasks

- [x] 1. Set up project structure and dependencies
  - Create directory structure: `app/models/`, `app/repositories/`, `app/services/`, `app/routers/`
  - Create `requirements.txt` with dependencies: fastapi, uvicorn, pydantic
  - Create `tests/` directory structure
  - Add testing dependencies to `requirements.txt`: pytest, hypothesis, httpx, pytest-asyncio
  - _Requirements: 5.1, 5.4, 5.6_

- [ ] 2. Implement data models and validation
  - [x] 2.1 Create Pydantic models in `app/models/item.py`
    - Implement `ItemBase` with fields: name (str), description (str | None), price (float), tax (float | None)
    - Add validation for price > 0
    - Implement `Item` extending `ItemBase` with id field
    - Create `ItemCreate` type alias for ItemBase
    - Add comprehensive type hints
    - _Requirements: 2.3, 2.7, 5.6_


- [ ] 3. Implement repository layer
  - [x] 3.1 Create abstract repository interface in `app/repositories/base.py`
    - Define `IItemRepository` abstract base class
    - Add abstract methods: `get_all()`, `create()`, `delete()`, `exists()`
    - Include full type hints and docstrings
    - _Requirements: 5.3, 5.6_

  - [x] 3.2 Implement in-memory repository in `app/repositories/item_repository.py`
    - Implement `InMemoryItemRepository` class
    - Add `_items: dict[int, Item]` and `_next_id: int` state
    - Implement `get_all()` returning list of all items
    - Implement `create()` with ID generation and storage
    - Implement `delete()` returning boolean success
    - Implement `exists()` for ID checking
    - Add `initialize_mock_data()` method with 3 sample items
    - _Requirements: 2.1, 2.6, 3.1, 4.1, 4.2, 4.3, 5.1_

- [x] 4. Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [x] 5. Implement service layer
  - [x] 5.1 Create service class in `app/services/item_service.py`
    - Implement `ItemService` class with repository dependency injection
    - Implement `get_all_items()` delegating to repository
    - Implement `create_item()` with validation orchestration
    - Implement `delete_item()` raising HTTPException(404) if not found
    - Add comprehensive type hints and error handling
    - _Requirements: 1.1, 2.1, 2.2, 3.1, 3.3, 3.4, 5.1, 5.2, 5.5_

- [x] 6. Implement API routes
  - [x] 6.1 Create router in `app/routers/items.py`
    - Implement GET /items endpoint returning list[Item] with status 200
    - Implement POST /items endpoint accepting ItemCreate, returning Item with status 201
    - Implement DELETE /items/{item_id} endpoint returning status 204
    - Use FastAPI dependency injection for ItemService
    - Add proper response models and status codes
    - _Requirements: 1.1, 1.3, 2.1, 2.2, 3.1, 3.2_

- [x] 7. Implement application entry point
  - [x] 7.1 Create main application in `app/main.py`
    - Create FastAPI application instance
    - Initialize InMemoryItemRepository singleton
    - Call `initialize_mock_data()` on startup
    - Register items router
    - Implement `get_item_service()` dependency provider
    - Add CORS middleware if needed
    - _Requirements: 4.1, 5.2_

- [x] 8. Configure property-based testing
  - [x] 8.1 Create Hypothesis strategies in `tests/conftest.py`
    - Create `item_data()` strategy for generating valid ItemCreate data
    - Create `invalid_item_data()` strategy for missing/invalid fields
    - Configure Hypothesis settings (min 100 iterations)
    - Set up pytest fixtures for test client and repository
    - _Requirements: 2.3, 2.4_

- [x] 9. Final checkpoint - Ensure all tests pass
  - Run full test suite with pytest
  - Verify all 6 correctness properties pass with 100+ iterations
  - Ensure all tests pass, ask the user if questions arise.

- [x] 10. Add error handling and validation edge cases
  - [x] 10.1 Enhance error responses
    - Verify FastAPI returns proper 422 errors for validation failures
    - Add logging for 404 errors with requested IDs
    - Test malformed JSON handling
    - Test invalid ID format handling (non-integer)
    - _Requirements: 2.4, 2.5, 3.4, 3.5_
