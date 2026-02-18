---
name: api-tester
description: "Run tests and validate governance rules. Use when testing code, validating compliance, or before creating a PR."
disable-model-invocation: false
---

# API Tester

Advanced testing and governance validation skill for FastAPI applications.

## When to Use

- When testing code changes
- Before creating a pull request
- To validate governance compliance
- When checking code coverage
- When debugging test failures
- To generate comprehensive test reports

## Instructions

### Quick Start

Run the audit script: `scripts/run_tests.py`

This skill extends testing capabilities by:

1. **Running Tests**
   - Executes pytest with coverage
   - Shows verbose output
   - Generates HTML coverage report

2. **Validating Governance Rules**
   - Checks async standard compliance
   - Checks Pydantic V2 standard compliance
   - Checks accountability policy compliance

3. **Generating Reports**
   - Creates test report with timestamp
   - Generates HTML coverage report
   - Logs all validation results

4. **Displaying Results**
   - Shows test status (passed/failed)
   - Shows coverage percentage
   - Shows any violations
   - Provides actionable feedback

### Expected Output

```
════════════════════════════════════════════════════════════════
🧪 PREPARE PR AUDIT
════════════════════════════════════════════════════════════════

🏃 Esecuzione pytest...
============================= test session starts ==============================
collected 12 items

tests/test_task.py::test_create_task PASSED                              [ 8%]
tests/test_task.py::test_get_task PASSED                                 [16%]
...
========================== 12 passed in 0.45s ==========================
Coverage: 87%

════════════════════════════════════════════════════════════════
🔍 VALIDAZIONE REGOLE DI GOVERNANCE
════════════════════════════════════════════════════════════════

🔍 Validazione async-standard...
  ✅ Async Standard: OK

🔍 Validazione pydantic-v2-standard...
  ✅ Pydantic V2 Standard: OK

🔍 Validazione accountability-policy...
  ✅ Found 1 decision log(s)
  ✅ Found 1 PR explainer(s)

📝 Generazione report...
   ✅ Report generato: docs/audit/test-report-20260126_120000.log

════════════════════════════════════════════════════════════════
📊 RISULTATI
════════════════════════════════════════════════════════════════
Status: ✅ PASSED
Report: docs/audit/test-report-20260126_120000.log
Coverage: docs/audit/htmlcov/index.html
════════════════════════════════════════════════════════════════
```

## Success Criteria

All of these must be true:
- ✅ All tests pass (0 failures)
- ✅ Coverage >80%
- ✅ No async standard violations
- ✅ No Pydantic V2 violations
- ✅ Accountability policy followed
- ✅ Test report generated
- ✅ Coverage report generated

## Governance Validations

### Async Standard

Validates that:
- No synchronous endpoints in `app/routers/`
- No `time.sleep()` in code
- All I/O operations use async/await

### Pydantic V2 Standard

Validates that:
- No imports from `pydantic.v1`
- No `class Config:` in schemas
- Using `model_validate()`, `model_dump()`, etc.

### Accountability Policy

Validates that:
- Decision logs exist for each module
- PR_EXPLAINER files exist
- Test reports are generated

## Troubleshooting

### Tests are failing

1. Read the error message carefully
2. Check the failing test file
3. Fix the implementation
4. Re-run the script

### Coverage is low (<80%)

1. Open `docs/audit/htmlcov/index.html` in browser
2. Identify uncovered lines
3. Add test cases for those lines
4. Re-run the script

### Governance violations

1. Read the violation message
2. Fix the code to comply with the rule
3. Re-run the script

## Reports Generated

The skill generates:
- **Test Report:** `docs/audit/test-report-{timestamp}.log`
- **Coverage Report:** `docs/audit/htmlcov/index.html`
- **Console Output:** Detailed validation results

## References

See `references/TESTING_GUIDE.md` for detailed testing guidelines.
