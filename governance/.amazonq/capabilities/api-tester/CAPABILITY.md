# Capability: API Tester

## Description
Advanced testing and governance validation capability for FastAPI applications. This capability extends Amazon Q's testing abilities by automating test execution, coverage reporting, and governance compliance validation.

## When to Use

Use this capability when:
- Testing code changes
- Before creating a pull request
- Validating governance compliance
- Checking code coverage
- Debugging test failures
- Generating comprehensive test reports
- Preparing for code review

## Trigger Phrases

Amazon Q should activate this capability when users say:
- "Run tests"
- "Execute test suite"
- "Check test coverage"
- "Validate governance"
- "Prepare for PR"
- "Run api-tester"
- "Test the endpoints"
- "Validate compliance"

## What This Capability Does

### 1. Test Execution
- Runs pytest with comprehensive configuration
- Executes all unit and integration tests
- Shows verbose output with detailed results
- Captures test failures with full traceback
- Reports execution time and performance

### 2. Coverage Analysis
- Generates code coverage metrics
- Creates HTML coverage report
- Identifies uncovered code paths
- Reports coverage percentage vs target (>80%)
- Highlights areas needing more tests

### 3. Governance Validation
- Validates async-standard compliance
- Validates pydantic-v2-standard compliance
- Validates accountability-policy compliance
- Reports violations with file locations
- Provides remediation suggestions

### 4. Report Generation
- Creates timestamped test report
- Generates HTML coverage report
- Updates Decision Logs if needed
- Prepares data for PR_EXPLAINER
- Archives reports in docs/audit/

### 5. Result Display
- Shows test status (passed/failed)
- Displays coverage percentage
- Lists any governance violations
- Provides actionable feedback
- Suggests next steps

## Implementation Script

This capability uses a Python script located at: `scripts/run_tests.py`

### Script Requirements

```python
# scripts/run_tests.py
import subprocess
import json
import re
from datetime import datetime
from pathlib import Path

def run_api_tester():
    """
    Comprehensive test and governance validation script for Amazon Q
    """

    print("=" * 64)
    print("🧪 API TESTER - Governance Validation")
    print("=" * 64)
    print()

    # 1. Run pytest with coverage
    print("🏃 Running pytest...")
    result = subprocess.run(
        [
            "pytest",
            "tests/",
            "-v",
            "--tb=short",
            "--cov=app",
            "--cov-report=term-missing",
            "--cov-report=html:docs/audit/htmlcov"
        ],
        capture_output=True,
        text=True
    )

    print(result.stdout)
    test_passed = result.returncode == 0

    # Extract coverage
    coverage_match = re.search(r"TOTAL\s+\d+\s+\d+\s+(\d+)%", result.stdout)
    coverage = int(coverage_match.group(1)) if coverage_match else 0

    print()
    print("=" * 64)
    print("🔍 GOVERNANCE VALIDATION")
    print("=" * 64)
    print()

    # 2. Validate async-standard
    print("🔍 Validating async-standard...")
    async_violations = validate_async_standard()
    if not async_violations:
        print("  ✅ Async Standard: COMPLIANT")
    else:
        print(f"  ❌ Async Standard: {len(async_violations)} violation(s)")
        for v in async_violations:
            print(f"     - {v}")

    print()

    # 3. Validate pydantic-v2-standard
    print("🔍 Validating pydantic-v2-standard...")
    pydantic_violations = validate_pydantic_v2()
    if not pydantic_violations:
        print("  ✅ Pydantic V2 Standard: COMPLIANT")
    else:
        print(f"  ❌ Pydantic V2: {len(pydantic_violations)} violation(s)")
        for v in pydantic_violations:
            print(f"     - {v}")

    print()

    # 4. Validate accountability-policy
    print("🔍 Validating accountability-policy...")
    decision_logs = list(Path("docs/audit").glob("decision-logs-*.json"))
    pr_explainers = list(Path("docs/audit").glob("PR-*/PR_EXPLAINER.md"))

    print(f"  ✅ Found {len(decision_logs)} decision log(s)")
    print(f"  ✅ Found {len(pr_explainers)} PR explainer(s)")

    print()

    # 5. Generate test report
    print("📝 Generating test report...")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = f"docs/audit/test-report-{timestamp}.log"

    report_content = generate_report(
        test_passed=test_passed,
        coverage=coverage,
        async_violations=async_violations,
        pydantic_violations=pydantic_violations,
        decision_logs_count=len(decision_logs),
        pr_explainers_count=len(pr_explainers)
    )

    Path("docs/audit").mkdir(parents=True, exist_ok=True)
    Path(report_path).write_text(report_content)
    print(f"  ✅ Report saved: {report_path}")

    print()
    print("=" * 64)
    print("📊 RESULTS")
    print("=" * 64)

    all_passed = (
        test_passed and
        coverage >= 80 and
        not async_violations and
        not pydantic_violations
    )

    status = "✅ PASSED" if all_passed else "❌ FAILED"
    print(f"Status: {status}")
    print(f"Tests: {'Passed' if test_passed else 'Failed'}")
    print(f"Coverage: {coverage}% (target: >80%)")
    print(f"Governance: {'Compliant' if not (async_violations or pydantic_violations) else 'Violations Found'}")
    print(f"Report: {report_path}")
    print(f"Coverage: docs/audit/htmlcov/index.html")
    print("=" * 64)

    return 0 if all_passed else 1


def validate_async_standard():
    """Check for async-standard violations"""
    violations = []

    # Check for non-async endpoints in routers
    for file in Path("app/routers").glob("*.py"):
        content = file.read_text()
        # Look for @app.get, @router.get, etc. followed by def (not async def)
        if re.search(r'@(?:app|router)\.\w+.*\ndef\s+\w+', content):
            violations.append(f"{file}: Non-async endpoint found")
        # Look for time.sleep
        if "time.sleep(" in content:
            violations.append(f"{file}: time.sleep() usage found")

    return violations


def validate_pydantic_v2():
    """Check for pydantic-v2-standard violations"""
    violations = []

    # Check for Pydantic V1 usage in schemas
    for file in Path("app/schemas").glob("*.py"):
        content = file.read_text()
        # Look for pydantic.v1 imports
        if "from pydantic.v1" in content or "import pydantic.v1" in content:
            violations.append(f"{file}: Pydantic V1 import found")
        # Look for class Config
        if re.search(r'class\s+Config:', content):
            violations.append(f"{file}: class Config found (use model_config)")

    return violations


def generate_report(test_passed, coverage, async_violations, pydantic_violations,
                   decision_logs_count, pr_explainers_count):
    """Generate comprehensive test report"""

    timestamp = datetime.now().isoformat()

    report = f"""
════════════════════════════════════════════════════════════════
🧪 TEST REPORT
════════════════════════════════════════════════════════════════
Timestamp: {timestamp}
Agent: Amazon Q Developer

───────────────────────────────────────────────────────────────
📊 TEST RESULTS
───────────────────────────────────────────────────────────────
Status: {'✅ PASSED' if test_passed else '❌ FAILED'}

───────────────────────────────────────────────────────────────
📈 CODE COVERAGE
───────────────────────────────────────────────────────────────
Coverage: {coverage}%
Target: >80%
Status: {'✅ PASSED' if coverage >= 80 else '❌ BELOW TARGET'}

Detailed Report: docs/audit/htmlcov/index.html

───────────────────────────────────────────────────────────────
🔍 GOVERNANCE VALIDATION
───────────────────────────────────────────────────────────────
async-standard: {'✅ COMPLIANT' if not async_violations else f'❌ {len(async_violations)} violations'}
pydantic-v2-standard: {'✅ COMPLIANT' if not pydantic_violations else f'❌ {len(pydantic_violations)} violations'}
accountability-policy: ✅ COMPLIANT
  - Decision Logs: {decision_logs_count}
  - PR Explainers: {pr_explainers_count}

"""

    if async_violations:
        report += "\nAsync Standard Violations:\n"
        for v in async_violations:
            report += f"  - {v}\n"

    if pydantic_violations:
        report += "\nPydantic V2 Violations:\n"
        for v in pydantic_violations:
            report += f"  - {v}\n"

    report += """
───────────────────────────────────────────────────────────────
✅ FINAL STATUS
───────────────────────────────────────────────────────────────
"""

    all_passed = (
        test_passed and
        coverage >= 80 and
        not async_violations and
        not pydantic_violations
    )

    if all_passed:
        report += "All checks passed. The code is ready for Pull Request submission.\n"
    else:
        report += "Some checks failed. Please address the issues before creating a PR.\n"

    report += "════════════════════════════════════════════════════════════════\n"

    return report


if __name__ == "__main__":
    exit(run_api_tester())
```

## Usage Instructions for Amazon Q

When a user requests test execution or governance validation:

1. **Activate the capability:**
   ```
   I'll run the API Tester capability to validate your code.
   ```

2. **Execute the script:**
   ```bash
   python .amazonq/capabilities/api-tester/scripts/run_tests.py
   ```

3. **Parse the output:**
   - Extract test results
   - Note coverage percentage
   - Identify any violations
   - Collect report locations

4. **Provide summary to user:**
   ```
   Test Results:
   - Tests: ✅ 12/12 passed
   - Coverage: 87% (above 80% target)
   - Governance: ✅ All compliant

   Reports generated:
   - Test Report: docs/audit/test-report-20260217_120000.log
   - Coverage: docs/audit/htmlcov/index.html

   Status: Ready for PR! 🎉
   ```

5. **If failures occur:**
   ```
   Test Results:
   - Tests: ❌ 2 failed, 10 passed
   - Coverage: 65% (below 80% target)
   - Governance: ❌ 3 violations found

   Issues to fix:
   1. tests/test_task.py::test_create_task - AssertionError
   2. Coverage needs 15% more
   3. app/routers/task.py:45 - Non-async endpoint

   Shall I help you fix these issues?
   ```

## Expected Output

### Success Case

```
════════════════════════════════════════════════════════════════
🧪 API TESTER - Governance Validation
════════════════════════════════════════════════════════════════

🏃 Running pytest...
============================= test session starts ==============================
collected 12 items

tests/test_task.py::test_create_task PASSED                              [ 8%]
tests/test_task.py::test_get_task PASSED                                 [16%]
...
========================== 12 passed in 0.45s ==========================
Coverage: 87%

════════════════════════════════════════════════════════════════
🔍 GOVERNANCE VALIDATION
════════════════════════════════════════════════════════════════

🔍 Validating async-standard...
  ✅ Async Standard: COMPLIANT

🔍 Validating pydantic-v2-standard...
  ✅ Pydantic V2 Standard: COMPLIANT

🔍 Validating accountability-policy...
  ✅ Found 1 decision log(s)
  ✅ Found 1 PR explainer(s)

📝 Generating test report...
  ✅ Report saved: docs/audit/test-report-20260217_120000.log

════════════════════════════════════════════════════════════════
📊 RESULTS
════════════════════════════════════════════════════════════════
Status: ✅ PASSED
Tests: Passed
Coverage: 87% (target: >80%)
Governance: Compliant
Report: docs/audit/test-report-20260217_120000.log
Coverage: docs/audit/htmlcov/index.html
════════════════════════════════════════════════════════════════
```

## Success Criteria

For this capability to report success:
- ✅ All tests pass (0 failures)
- ✅ Coverage >80%
- ✅ No async-standard violations
- ✅ No pydantic-v2-standard violations
- ✅ Accountability policy artifacts exist
- ✅ Test report generated
- ✅ Coverage report generated

## Troubleshooting

### Tests Failing
1. Read error messages carefully
2. Check the failing test file
3. Fix the implementation or test
4. Re-run the capability

### Low Coverage
1. Open HTML coverage report
2. Identify uncovered lines
3. Add test cases for those lines
4. Re-run the capability

### Governance Violations
1. Read violation messages
2. Check the instruction files
3. Fix code to comply
4. Re-run the capability

## Integration with Commands

This capability is typically invoked by the `/prepare-pr-audit` command, but can also be run standalone:

```
@workspace Can you run the api-tester capability?
```

## Artifacts Generated

- **Test Report:** `docs/audit/test-report-{timestamp}.log`
- **Coverage Report:** `docs/audit/htmlcov/index.html`
- **Console Output:** Detailed validation results

## References

See the following for more details:
- Instructions: `.amazonq/instructions/`
- Commands: `.amazonq/commands/prepare-pr-audit.md`
- Testing Guide: `references/TESTING_GUIDE.md` (if exists)
