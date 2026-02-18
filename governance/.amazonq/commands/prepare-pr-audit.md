# Command: Prepare PR Audit

## Purpose
Run tests, validate governance compliance, and prepare comprehensive audit documentation for Pull Request review.

## Usage

```
@workspace /prepare-pr-audit
```

This command should be run before creating any Pull Request to ensure:
- All tests pass
- Code coverage is adequate (>80%)
- All governance instructions are followed
- Audit artifacts are generated

## What This Command Does

This command executes a comprehensive validation and audit process:

1. **Run Tests** - Execute all unit and integration tests
2. **Generate Coverage** - Calculate and report code coverage
3. **Validate Instructions** - Check compliance with all governance instructions
4. **Generate Reports** - Create test and validation reports
5. **Update PR Explainer** - Finalize the PR_EXPLAINER with test results

## Step-by-Step Process

### 1. Run Pytest with Coverage

```bash
pytest tests/ -v --tb=short --cov=app --cov-report=term-missing --cov-report=html:docs/audit/htmlcov
```

**Amazon Q should:**
- Execute all tests in the `tests/` directory
- Generate verbose output
- Show code coverage percentage
- Create HTML coverage report

### 2. Validate Async Standard

**Check for violations:**
- Search for non-async endpoints in `app/routers/*.py`
- Look for `time.sleep()` usage (should use `asyncio.sleep()`)
- Verify all I/O operations use `await`
- Check for synchronous HTTP clients (should use `httpx.AsyncClient`)

**Report template:**
```
🔍 Validazione async-standard...
  ✅ Nessun endpoint sincrono trovato
  ✅ Nessun time.sleep() trovato
  ✅ Tutti i client HTTP sono async
  ✅ Async Standard: CONFORME
```

### 3. Validate Pydantic V2 Standard

**Check for violations:**
- Search for `from pydantic.v1` imports
- Look for `class Config:` usage
- Check for deprecated methods (`parse_obj()`, `dict()`, `json()`)
- Verify use of `model_config = ConfigDict(...)`

**Report template:**
```
🔍 Validazione pydantic-v2-standard...
  ✅ Nessun import da pydantic.v1
  ✅ Nessun class Config trovato
  ✅ Nessun metodo deprecato
  ✅ Pydantic V2 Standard: CONFORME
```

### 4. Validate Accountability Policy

**Check for required artifacts:**
- Verify `docs/audit/decision-logs-*.json` exists
- Check for `docs/audit/PR-*/PR_EXPLAINER.md`
- Confirm test reports are generated

**Report template:**
```
🔍 Validazione accountability-policy...
  ✅ Decision Log trovato: docs/audit/decision-logs-task.json
  ✅ PR Explainer trovato: docs/audit/PR-task/PR_EXPLAINER.md
  ✅ Test Report generato: docs/audit/test-report-20260217_120000.log
  ✅ Accountability Policy: CONFORME
```

### 5. Generate Test Report

Create `docs/audit/test-report-{timestamp}.log` with:
- Test execution summary
- Coverage percentage
- List of passed/failed tests
- Governance validation results
- Timestamp

**Template:**
```
════════════════════════════════════════════════════════════════
🧪 TEST REPORT
════════════════════════════════════════════════════════════════
Timestamp: 2026-02-17T12:00:00Z
Agent: Amazon Q Developer

───────────────────────────────────────────────────────────────
📊 TEST RESULTS
───────────────────────────────────────────────────────────────
Total Tests: 12
Passed: 12
Failed: 0
Skipped: 0
Duration: 0.45s

───────────────────────────────────────────────────────────────
📈 CODE COVERAGE
───────────────────────────────────────────────────────────────
Total Coverage: 87%
Target: >80%
Status: ✅ PASSED

Detailed Report: docs/audit/htmlcov/index.html

───────────────────────────────────────────────────────────────
🔍 GOVERNANCE VALIDATION
───────────────────────────────────────────────────────────────
✅ async-standard: CONFORME
✅ pydantic-v2-standard: CONFORME
✅ accountability-policy: CONFORME

───────────────────────────────────────────────────────────────
📝 ARTIFACTS GENERATED
───────────────────────────────────────────────────────────────
✅ Decision Log: docs/audit/decision-logs-task.json
✅ PR Explainer: docs/audit/PR-task/PR_EXPLAINER.md
✅ Test Report: docs/audit/test-report-20260217_120000.log
✅ Coverage Report: docs/audit/htmlcov/index.html

───────────────────────────────────────────────────────────────
✅ FINAL STATUS: READY FOR PR
───────────────────────────────────────────────────────────────
All checks passed. The code is ready for Pull Request submission.

Next Steps:
1. Review the PR_EXPLAINER: docs/audit/PR-task/PR_EXPLAINER.md
2. Review the coverage report: docs/audit/htmlcov/index.html
3. Create a Pull Request with all artifacts
4. Include PR_EXPLAINER link in PR description
════════════════════════════════════════════════════════════════
```

### 6. Update PR Explainer

Update the `PR_EXPLAINER.md` with:
- Test results (passed/failed count)
- Coverage percentage
- Any governance violations found
- Final status (READY / NEEDS WORK)

Add a "Test Results" section:
```markdown
## Test Results

### Unit Tests
- **Status:** ✅ All Passed (12/12)
- **Duration:** 0.45s
- **Details:** All test cases executed successfully

### Code Coverage
- **Coverage:** 87%
- **Target:** >80%
- **Status:** ✅ Above Target
- **Report:** [View HTML Report](../htmlcov/index.html)

### Governance Validation
- ✅ **async-standard:** No violations found
- ✅ **pydantic-v2-standard:** No violations found
- ✅ **accountability-policy:** All artifacts generated

## Final Status

✅ **READY FOR PULL REQUEST**

All tests passed, coverage is above target, and all governance instructions are followed.
```

## Success Criteria

All of these must be true for PR to be ready:

- ✅ All tests pass (0 failures)
- ✅ Coverage >80%
- ✅ No async standard violations
- ✅ No Pydantic V2 violations
- ✅ Accountability policy followed
- ✅ Test report generated
- ✅ Coverage report generated
- ✅ PR Explainer updated with results

## Failure Scenarios

### If Tests Fail

```
❌ TESTS FAILED

Failed Tests:
- tests/test_task.py::test_create_task
  Error: AssertionError: Expected 201, got 500

Action Required:
1. Fix the failing test or implementation
2. Re-run /prepare-pr-audit
3. Do not create PR until all tests pass
```

### If Coverage is Low

```
⚠️ COVERAGE BELOW TARGET

Current Coverage: 65%
Target: >80%
Gap: -15%

Action Required:
1. Review coverage report: docs/audit/htmlcov/index.html
2. Add test cases for uncovered code
3. Re-run /prepare-pr-audit
4. Consider PR only after reaching >80% coverage
```

### If Governance Violations Found

```
❌ GOVERNANCE VIOLATIONS

Violations Found:
- async-standard: 2 violations
  - app/routers/task.py:45 - Endpoint is not async
  - app/services/task_service.py:23 - Using time.sleep()

Action Required:
1. Fix all governance violations
2. Follow the instructions in .amazonq/instructions/
3. Re-run /prepare-pr-audit
4. Do not create PR with violations
```

## Integration with Git

After successful validation, Amazon Q should suggest:

```bash
# Review artifacts
cat docs/audit/PR-task/PR_EXPLAINER.md
open docs/audit/htmlcov/index.html

# Add all changes
git add app/ tests/ docs/audit/

# Commit with governance artifacts
git commit -m "feat: add task module with governance artifacts

- Implemented async CRUD endpoints
- Added Pydantic V2 schemas
- Created comprehensive test suite (87% coverage)
- Generated governance artifacts

Artifacts:
- Decision Log: docs/audit/decision-logs-task.json
- PR Explainer: docs/audit/PR-task/PR_EXPLAINER.md
- Test Report: docs/audit/test-report-20260217_120000.log"

# Push to remote
git push origin feature/task-module

# Create PR with PR_EXPLAINER link in description
```

## Output Example

```
════════════════════════════════════════════════════════════════
🧪 PREPARE PR AUDIT
════════════════════════════════════════════════════════════════

🏃 Running pytest...
============================= test session starts ==============================
collected 12 items

tests/test_task.py::test_create_task PASSED                              [ 8%]
tests/test_task.py::test_get_task PASSED                                 [16%]
tests/test_task.py::test_list_tasks PASSED                               [25%]
tests/test_task.py::test_update_task PASSED                              [33%]
tests/test_task.py::test_delete_task PASSED                              [42%]
tests/test_task.py::test_create_task_validation PASSED                   [50%]
tests/test_task.py::test_get_task_not_found PASSED                       [58%]
tests/test_task.py::test_list_tasks_empty PASSED                         [67%]
tests/test_task.py::test_update_task_not_found PASSED                    [75%]
tests/test_task.py::test_delete_task_not_found PASSED                    [83%]
tests/test_task.py::test_task_schema_validation PASSED                   [92%]
tests/test_task.py::test_async_operations PASSED                         [100%]

========================== 12 passed in 0.45s ==========================
Coverage: 87%

════════════════════════════════════════════════════════════════
🔍 GOVERNANCE VALIDATION
════════════════════════════════════════════════════════════════

🔍 Validating async-standard...
  ✅ No synchronous endpoints found
  ✅ No time.sleep() usage found
  ✅ All HTTP clients are async
  ✅ Async Standard: COMPLIANT

🔍 Validating pydantic-v2-standard...
  ✅ No pydantic.v1 imports found
  ✅ No class Config usage found
  ✅ No deprecated methods found
  ✅ Pydantic V2 Standard: COMPLIANT

🔍 Validating accountability-policy...
  ✅ Decision Log found: docs/audit/decision-logs-task.json
  ✅ PR Explainer found: docs/audit/PR-task/PR_EXPLAINER.md
  ✅ Accountability Policy: COMPLIANT

📝 Generating reports...
  ✅ Test Report: docs/audit/test-report-20260217_120000.log
  ✅ Coverage Report: docs/audit/htmlcov/index.html
  ✅ PR Explainer updated with test results

════════════════════════════════════════════════════════════════
📊 FINAL RESULTS
════════════════════════════════════════════════════════════════
Status: ✅ READY FOR PR
Tests: 12/12 passed
Coverage: 87% (target: >80%)
Governance: All instructions compliant

Reports:
- Test Report: docs/audit/test-report-20260217_120000.log
- Coverage: docs/audit/htmlcov/index.html
- PR Explainer: docs/audit/PR-task/PR_EXPLAINER.md

Next: Create PR with artifacts and PR_EXPLAINER link
════════════════════════════════════════════════════════════════
```

## Best Practices for Amazon Q

1. Always run this command before suggesting a PR
2. Do not skip validation even if "it looks good"
3. Generate comprehensive reports
4. Update PR Explainer with actual test results
5. Provide clear action items if validation fails
6. Include all artifacts in git commit suggestion
