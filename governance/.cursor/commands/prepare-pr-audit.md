# Prepare PR Audit

Run tests and validate governance rules for your Pull Request.

## Usage

/prepare-pr-audit

## What This Command Does

This command:
1. Runs pytest on all tests
2. Generates coverage report
3. Validates governance rules
4. Displays results

## Steps

### 1. Setup Environment

- Create virtual environment if needed
- Activate virtual environment
- Install dependencies: pytest, pytest-asyncio, httpx

### 2. Run Tests

Execute: `pytest tests/ -v --tb=short --cov=app --cov-report=term-missing`

This will:
- Run all tests in `tests/` directory
- Show verbose output
- Display short tracebacks on failures
- Generate coverage report
- Show missing lines in coverage

### 3. Generate Report

Create `docs/audit/test-report-{timestamp}.log` with:
- Test results
- Coverage statistics
- Any failures or errors

### 4. Validate Governance Rules

#### Async Standard

Check that:
- ✅ No synchronous endpoints in `app/routers/`
- ✅ No `time.sleep()` in code
- ✅ All I/O operations use async/await

#### Pydantic V2 Standard

Check that:
- ✅ No imports from `pydantic.v1`
- ✅ No `class Config:` in schemas
- ✅ Using `model_validate()`, `model_dump()`, etc.

#### Accountability Policy

Check that:
- ✅ Decision logs exist for each module
- ✅ PR_EXPLAINER files exist
- ✅ Test reports are generated

### 5. Display Results

```
════════════════════════════════════════════════════════════════
TEST RESULTS
════════════════════════════════════════════════════════════════
Status: ✅ PASSED
Report: docs/audit/test-report-20260126_120000.log
Coverage: docs/audit/htmlcov/index.html
════════════════════════════════════════════════════════════════
```

## Expected Output

```
============================= test session starts ==============================
platform linux -- Python 3.11.0, pytest-8.0.0, pluggy-1.1.1
collected 12 items

tests/test_task.py::test_create_task PASSED                              [ 8%]
tests/test_task.py::test_get_task PASSED                                 [16%]
tests/test_task.py::test_list_tasks PASSED                               [25%]
...
========================== 12 passed in 0.45s ==========================
Coverage: 87%
```

## Success Criteria

All of the following must be true:
- ✅ All tests pass (0 failures)
- ✅ Coverage >80%
- ✅ No governance rule violations
- ✅ No linting errors
- ✅ Test report generated

## If Tests Fail

1. Read the error message carefully
2. Check the failing test in `tests/`
3. Fix the issue in the implementation
4. Re-run `/prepare-pr-audit`
5. Repeat until all tests pass

## If Coverage is Low

1. Identify which functions/lines are not covered
2. Add test cases for uncovered code
3. Re-run `/prepare-pr-audit`
4. Target: >80% coverage

## Tips

- Run tests frequently during development
- Don't commit code with failing tests
- Don't commit code with <80% coverage
- Use the test report to identify issues
- Governance rules are there to help you
