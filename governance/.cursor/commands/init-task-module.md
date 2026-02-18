# Init Task Module

Create a new FastAPI module with full governance agentica compliance.

## Usage

/init-task-module <module_name> <description>

Example:
/init-task-module task "Gestione dei task per il project manager"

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
- All using Pydantic V2 syntax

### 2. Create Router (Async)

Generate `app/routers/{module}.py` with:
- `GET /{module}s` - List all
- `POST /{module}s` - Create new
- `GET /{module}s/{id}` - Get by ID
- `PUT /{module}s/{id}` - Update
- `DELETE /{module}s/{id}` - Delete
- All using `async def`

### 3. Create Service Layer

Generate `app/services/{module}_service.py` with:
- `list_all()` - Async method to list all
- `create()` - Async method to create
- `get()` - Async method to get by ID
- `update()` - Async method to update
- `delete()` - Async method to delete

### 4. Create Tests

Generate `tests/test_{module}.py` with:
- Test for each endpoint
- Async test functions using pytest-asyncio
- Target coverage >80%

### 5. Generate Decision Log

Create `docs/audit/decision-logs-{module}.json` with:
- Timestamp of decision
- Rationale for creating this module
- Rules applied (async-standard, pydantic-v2-standard, accountability-policy)
- List of artifacts created

### 6. Generate PR Explainer

Create `docs/audit/PR-{module}/PR_EXPLAINER.md` with:
- Summary of what was done
- Explanation of why this module was needed
- Rules applied and verification
- Test results
- List of artifacts

## Rules Applied

This command ensures compliance with:
- ✅ **async-standard** - All endpoints are async
- ✅ **pydantic-v2-standard** - Schema uses Pydantic V2
- ✅ **accountability-policy** - Decision log and PR_EXPLAINER generated

## Next Steps After Creation

1. Implement the business logic in `app/services/{module}_service.py`
2. Complete the test suite in `tests/test_{module}.py`
3. Run tests: `/prepare-pr-audit`
4. Verify all tests pass and coverage >80%
5. Create a PR with the generated files

## Example Output

```
✅ Schema created: app/schemas/task.py
✅ Router created: app/routers/task.py
✅ Service created: app/services/task_service.py
✅ Tests created: tests/test_task.py
✅ Decision Log: docs/audit/decision-logs-task.json
✅ PR Explainer: docs/audit/PR-task/PR_EXPLAINER.md

All files follow governance rules:
- ✅ async-standard: All endpoints are async
- ✅ pydantic-v2-standard: Schema uses Pydantic V2
- ✅ accountability-policy: Fully documented
```

## Tips

- Use descriptive module names (singular, lowercase)
- Provide clear description of the module's purpose
- The command generates all boilerplate code
- You only need to implement the business logic
- Run tests frequently to catch issues early
