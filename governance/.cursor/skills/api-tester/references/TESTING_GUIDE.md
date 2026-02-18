# Testing Guide

Complete guide to testing FastAPI applications with governance compliance.

## Overview

This guide covers:
1. Writing effective tests
2. Achieving >80% coverage
3. Validating governance rules
4. Generating audit reports

## Test Structure

### Directory Layout

```
project/
├── app/
│   ├── routers/
│   │   ├── __init__.py
│   │   └── task.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── task.py
│   └── services/
│       ├── __init__.py
│       └── task_service.py
└── tests/
    ├── __init__.py
    ├── conftest.py
    └── test_task.py
```

## Writing Tests

### Basic Test Structure

```python
import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_list_tasks(client: AsyncClient):
    """Test listing all tasks."""
    response = await client.get("/tasks/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

@pytest.mark.asyncio
async def test_create_task(client: AsyncClient):
    """Test creating a task."""
    data = {
        "title": "Test Task",
        "description": "A test task"
    }
    response = await client.post("/tasks/", json=data)
    assert response.status_code == 201
    assert response.json()["title"] == "Test Task"

@pytest.mark.asyncio
async def test_get_task(client: AsyncClient):
    """Test getting a task by ID."""
    response = await client.get("/tasks/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1

@pytest.mark.asyncio
async def test_update_task(client: AsyncClient):
    """Test updating a task."""
    data = {"title": "Updated Task"}
    response = await client.put("/tasks/1", json=data)
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Task"

@pytest.mark.asyncio
async def test_delete_task(client: AsyncClient):
    """Test deleting a task."""
    response = await client.delete("/tasks/1")
    assert response.status_code == 204
```

### Conftest Setup

Create `tests/conftest.py`:

```python
import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db

@pytest.fixture
async def async_client():
    """Create an async test client."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

@pytest.fixture
async def db_session():
    """Create a test database session."""
    engine = create_async_engine("sqlite+aiosqlite:///:memory:")
    
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    async_session = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    
    async with async_session() as session:
        yield session
    
    await engine.dispose()
```

## Coverage

### Running with Coverage

```bash
pytest tests/ --cov=app --cov-report=html --cov-report=term-missing
```

### Interpreting Coverage Reports

- **100%:** All lines executed
- **80-99%:** Good coverage
- **<80%:** Need more tests

### Improving Coverage

1. Open `htmlcov/index.html` in browser
2. Click on a file to see uncovered lines
3. Add tests for those lines
4. Re-run coverage

### Coverage Goals

- **Minimum:** 80%
- **Target:** 85-90%
- **Excellent:** 95%+

## Governance Validation

### Async Standard

Tests validate:
- All endpoints are async
- No blocking I/O
- Proper use of await

### Pydantic V2 Standard

Tests validate:
- Correct schema syntax
- Proper validation
- Correct serialization

### Accountability Policy

Tests validate:
- Decision logs exist
- PR_EXPLAINER exists
- Test reports generated

## Running the Full Audit

```bash
python .cursor/skills/api-tester/scripts/run_tests.py
```

This will:
1. Run all tests
2. Generate coverage report
3. Validate governance rules
4. Create audit report
5. Generate decision log

## Best Practices

1. **Test Names:** Use descriptive names (test_create_task_with_valid_data)
2. **Assertions:** Use specific assertions (assert response.status_code == 201)
3. **Fixtures:** Use fixtures for setup/teardown
4. **Mocking:** Mock external services
5. **Edge Cases:** Test error conditions
6. **Async:** Always use `@pytest.mark.asyncio`

## Common Issues

### Tests are slow

- Use in-memory database
- Mock external calls
- Use fixtures for setup

### Coverage is low

- Add tests for error cases
- Test edge conditions
- Test all branches

### Tests are flaky

- Avoid hardcoded timeouts
- Use proper async/await
- Clean up resources

## Resources

- [pytest documentation](https://docs.pytest.org/)
- [pytest-asyncio](https://github.com/pytest-dev/pytest-asyncio)
- [Coverage.py](https://coverage.readthedocs.io/)
