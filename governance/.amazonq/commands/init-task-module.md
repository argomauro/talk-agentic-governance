# Command: Init Task Module

## Purpose
Create a new FastAPI module with full governance compliance following all Instructions.

## Usage

```
@workspace /init-task-module <module_name> <description>
```

**Example:**
```
@workspace /init-task-module task "Gestione dei task per il project manager"
```

## What This Command Does

This command creates a complete, governance-compliant FastAPI module with:

1. **Schema** - Pydantic V2 models (Create, Update, Response)
2. **Router** - Async endpoints (GET, POST, PUT, DELETE)
3. **Service** - Business logic layer
4. **Tests** - Unit test suite with >80% coverage
5. **Decision Log** - Traces the decision to create this module
6. **PR Explainer** - Summary for code review

## Step-by-Step Process

### 1. Create Schema (Pydantic V2)

Generate `app/schemas/{module}.py` with:
- `{Module}Create` - For creation requests
- `{Module}Update` - For update requests
- `{Module}Response` - For API responses
- All using Pydantic V2 syntax (following `pydantic-v2-standard.md`)

**Amazon Q Instructions:**
- Use `model_config = ConfigDict(...)` not `class Config`
- Use `field_validator` not `@validator`
- Use type hints with `|` for optional fields

### 2. Create Router (Async)

Generate `app/routers/{module}.py` with:
- `GET /{module}s` - List all
- `POST /{module}s` - Create new
- `GET /{module}s/{id}` - Get by ID
- `PUT /{module}s/{id}` - Update
- `DELETE /{module}s/{id}` - Delete
- All using `async def` (following `async-standard.md`)

**Amazon Q Instructions:**
- Every endpoint must be `async def`
- Use `AsyncSession` for database operations
- Use `await` for all I/O operations
- No `time.sleep()` - use `asyncio.sleep()`

### 3. Create Service Layer

Generate `app/services/{module}_service.py` with:
- `list_all()` - Async method to list all
- `create()` - Async method to create
- `get()` - Async method to get by ID
- `update()` - Async method to update
- `delete()` - Async method to delete

**Amazon Q Instructions:**
- All service methods must be `async def`
- Use dependency injection for database session
- Implement proper error handling

### 4. Create Tests

Generate `tests/test_{module}.py` with:
- Test for each endpoint
- Async test functions using pytest-asyncio
- Target coverage >80%
- Mock external dependencies

**Amazon Q Instructions:**
- Use `pytest.mark.asyncio` for async tests
- Use `httpx.AsyncClient` for testing FastAPI
- Create fixtures for common test data
- Test both success and error cases

### 5. Generate Decision Log

Create `docs/audit/decision-logs-{module}.json` with:
- Timestamp of decision
- Rationale for creating this module
- Instructions applied (async-standard, pydantic-v2-standard, accountability-policy)
- List of artifacts created
- Alternatives considered
- Risk assessment

**Template:**
```json
{
  "task_id": "init-task-module-{module}",
  "timestamp": "2026-02-17T10:00:00Z",
  "agent": "Amazon Q Developer",
  "decisions": [
    {
      "component": "{Module}Router",
      "decision": "Created async CRUD endpoints",
      "rationale": "Following async-standard for scalability",
      "alternatives_considered": ["Sync endpoints", "GraphQL API"],
      "chosen": "Async REST endpoints",
      "risk_level": "low"
    },
    {
      "component": "{Module}Schema",
      "decision": "Used Pydantic V2 syntax",
      "rationale": "Following pydantic-v2-standard for modern validation",
      "alternatives_considered": ["Pydantic V1", "dataclasses"],
      "chosen": "Pydantic V2",
      "risk_level": "low"
    }
  ],
  "artifacts_created": [
    "app/schemas/{module}.py",
    "app/routers/{module}.py",
    "app/services/{module}_service.py",
    "tests/test_{module}.py"
  ],
  "test_results": {
    "unit_tests": "pending",
    "coverage": "pending"
  }
}
```

### 6. Generate PR Explainer

Create `docs/audit/PR-{module}/PR_EXPLAINER.md` following the template in `accountability-policy.md`:

- Summary of what was done
- Explanation of why this module was needed
- Instructions applied and verification
- Test results (to be updated after running tests)
- List of artifacts

## Instructions Applied

This command ensures compliance with:
- ✅ **async-standard** - All endpoints are async
- ✅ **pydantic-v2-standard** - Schema uses Pydantic V2
- ✅ **accountability-policy** - Decision log and PR_EXPLAINER generated

## Validation Checklist

Before completing this command, Amazon Q must verify:

- [ ] Schema uses Pydantic V2 syntax only
- [ ] No `class Config:` in schema files
- [ ] All router endpoints use `async def`
- [ ] No `time.sleep()` in code
- [ ] Service layer uses async methods
- [ ] Tests use `pytest.mark.asyncio`
- [ ] Decision log is complete and structured
- [ ] PR_EXPLAINER is generated
- [ ] All files follow project structure conventions

## Next Steps After Creation

1. Implement the business logic in `app/services/{module}_service.py`
2. Complete the test suite in `tests/test_{module}.py`
3. Run tests: Use the `/prepare-pr-audit` command
4. Verify all tests pass and coverage >80%
5. Review Decision Log and PR_EXPLAINER
6. Create a PR with the generated files

## Example Output

```
✅ Schema created: app/schemas/task.py
   - TaskCreate (Pydantic V2)
   - TaskUpdate (Pydantic V2)
   - TaskResponse (Pydantic V2)

✅ Router created: app/routers/task.py
   - All 5 endpoints are async
   - CRUD operations implemented
   - Proper dependency injection

✅ Service created: app/services/task_service.py
   - Async methods for business logic
   - Database operations with AsyncSession

✅ Tests created: tests/test_task.py
   - 10 test cases
   - Coverage framework configured

✅ Decision Log: docs/audit/decision-logs-task.json
   - 2 architectural decisions documented
   - Risk assessment completed

✅ PR Explainer: docs/audit/PR-task/PR_EXPLAINER.md
   - Summary generated
   - Ready for code review

All files follow governance instructions:
- ✅ async-standard: Verified
- ✅ pydantic-v2-standard: Verified
- ✅ accountability-policy: Verified

Next: Implement business logic and run tests with /prepare-pr-audit
```

## Tips for Amazon Q

- Use descriptive module names (singular, lowercase)
- Follow the exact folder structure
- Generate complete code, not just stubs
- Include comprehensive docstrings
- Add type hints for all function parameters
- Implement proper error handling
- Create meaningful test cases
- Document all decisions in Decision Log
