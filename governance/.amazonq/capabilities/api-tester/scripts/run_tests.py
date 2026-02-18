#!/usr/bin/env python3
"""
API Tester - Comprehensive testing and governance validation script for Amazon Q

This script performs:
1. Test execution with pytest
2. Code coverage analysis
3. Governance compliance validation
4. Report generation
"""

import subprocess
import json
import re
import sys
from datetime import datetime
from pathlib import Path


def run_api_tester():
    """
    Main function to run comprehensive tests and validations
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
    if result.stderr:
        print(result.stderr)

    test_passed = result.returncode == 0

    # Extract coverage
    coverage_match = re.search(r"TOTAL\s+\d+\s+\d+\s+(\d+)%", result.stdout)
    coverage = int(coverage_match.group(1)) if coverage_match else 0

    # Extract test counts
    passed_match = re.search(r"(\d+) passed", result.stdout)
    failed_match = re.search(r"(\d+) failed", result.stdout)

    tests_passed = int(passed_match.group(1)) if passed_match else 0
    tests_failed = int(failed_match.group(1)) if failed_match else 0
    tests_total = tests_passed + tests_failed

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
    audit_dir = Path("docs/audit")
    if audit_dir.exists():
        decision_logs = list(audit_dir.glob("decision-logs-*.json"))
        pr_explainers = list(audit_dir.glob("PR-*/PR_EXPLAINER.md"))
    else:
        decision_logs = []
        pr_explainers = []

    print(f"  ✅ Found {len(decision_logs)} decision log(s)")
    print(f"  ✅ Found {len(pr_explainers)} PR explainer(s)")

    if decision_logs or pr_explainers:
        print("  ✅ Accountability Policy: COMPLIANT")
    else:
        print("  ⚠️  Accountability Policy: No artifacts found (may need generation)")

    print()

    # 5. Generate test report
    print("📝 Generating test report...")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Ensure audit directory exists
    audit_dir = Path("docs/audit")
    audit_dir.mkdir(parents=True, exist_ok=True)

    report_path = audit_dir / f"test-report-{timestamp}.log"

    report_content = generate_report(
        test_passed=test_passed,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
        tests_total=tests_total,
        coverage=coverage,
        async_violations=async_violations,
        pydantic_violations=pydantic_violations,
        decision_logs_count=len(decision_logs),
        pr_explainers_count=len(pr_explainers)
    )

    report_path.write_text(report_content)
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
    print(f"Tests: {tests_passed}/{tests_total} passed" + (f" ({tests_failed} failed)" if tests_failed > 0 else ""))
    print(f"Coverage: {coverage}% (target: >80%)")

    governance_status = "Compliant" if not (async_violations or pydantic_violations) else "Violations Found"
    print(f"Governance: {governance_status}")
    print(f"Report: {report_path}")
    print(f"Coverage: docs/audit/htmlcov/index.html")
    print("=" * 64)

    if not all_passed:
        print()
        print("⚠️  Issues found. Please address them before creating a PR.")

        if tests_failed > 0:
            print(f"   - Fix {tests_failed} failing test(s)")

        if coverage < 80:
            print(f"   - Increase coverage by {80 - coverage}%")

        if async_violations:
            print(f"   - Fix {len(async_violations)} async-standard violation(s)")

        if pydantic_violations:
            print(f"   - Fix {len(pydantic_violations)} pydantic-v2-standard violation(s)")
    else:
        print()
        print("✅ All checks passed! Ready to create Pull Request.")

    print("=" * 64)

    return 0 if all_passed else 1


def validate_async_standard():
    """Check for async-standard violations"""
    violations = []

    routers_dir = Path("app/routers")
    if not routers_dir.exists():
        return violations

    # Check for non-async endpoints in routers
    for file in routers_dir.glob("*.py"):
        content = file.read_text()

        # Look for @app.get, @router.get, etc. followed by def (not async def)
        # This pattern looks for decorators followed by a non-async function definition
        pattern = r'@(?:app|router)\.\w+\([^)]*\)\s*\n\s*def\s+\w+'
        if re.search(pattern, content):
            violations.append(f"{file}: Non-async endpoint found")

        # Look for time.sleep
        if "time.sleep(" in content:
            violations.append(f"{file}: time.sleep() usage found (use asyncio.sleep)")

        # Look for synchronous requests library
        if "import requests" in content or "from requests" in content:
            violations.append(f"{file}: synchronous 'requests' library found (use httpx.AsyncClient)")

    return violations


def validate_pydantic_v2():
    """Check for pydantic-v2-standard violations"""
    violations = []

    schemas_dir = Path("app/schemas")
    if not schemas_dir.exists():
        return violations

    # Check for Pydantic V1 usage in schemas
    for file in schemas_dir.glob("*.py"):
        content = file.read_text()

        # Look for pydantic.v1 imports
        if "from pydantic.v1" in content or "import pydantic.v1" in content:
            violations.append(f"{file}: Pydantic V1 import found (use Pydantic V2)")

        # Look for class Config
        if re.search(r'class\s+Config\s*:', content):
            violations.append(f"{file}: 'class Config' found (use model_config = ConfigDict(...))")

        # Look for deprecated decorators
        if "@validator(" in content:
            violations.append(f"{file}: @validator decorator found (use @field_validator)")

        # Look for deprecated methods
        if ".parse_obj(" in content:
            violations.append(f"{file}: .parse_obj() found (use .model_validate())")

        if ".dict(" in content:
            violations.append(f"{file}: .dict() found (use .model_dump())")

        if ".json(" in content:
            violations.append(f"{file}: .json() found (use .model_dump_json())")

    return violations


def generate_report(test_passed, tests_passed, tests_failed, tests_total, coverage,
                   async_violations, pydantic_violations,
                   decision_logs_count, pr_explainers_count):
    """Generate comprehensive test report"""

    timestamp = datetime.now().isoformat()

    report = f"""════════════════════════════════════════════════════════════════
🧪 TEST REPORT
════════════════════════════════════════════════════════════════
Timestamp: {timestamp}
Agent: Amazon Q Developer

───────────────────────────────────────────────────────────────
📊 TEST RESULTS
───────────────────────────────────────────────────────────────
Total Tests: {tests_total}
Passed: {tests_passed}
Failed: {tests_failed}
Status: {'✅ ALL PASSED' if test_passed else '❌ SOME FAILED'}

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
accountability-policy: {'✅ COMPLIANT' if (decision_logs_count > 0 or pr_explainers_count > 0) else '⚠️  NO ARTIFACTS'}
  - Decision Logs: {decision_logs_count}
  - PR Explainers: {pr_explainers_count}

"""

    if async_violations:
        report += "\nAsync Standard Violations:\n"
        for v in async_violations:
            report += f"  - {v}\n"
        report += "\nRemediation: See .amazonq/instructions/async-standard.md\n"

    if pydantic_violations:
        report += "\nPydantic V2 Violations:\n"
        for v in pydantic_violations:
            report += f"  - {v}\n"
        report += "\nRemediation: See .amazonq/instructions/pydantic-v2-standard.md\n"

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
        report += """All checks passed. The code is ready for Pull Request submission.

Next Steps:
1. Review PR_EXPLAINER: docs/audit/PR-*/PR_EXPLAINER.md
2. Review coverage report: docs/audit/htmlcov/index.html
3. Create Pull Request with all artifacts
4. Include PR_EXPLAINER link in PR description
"""
    else:
        report += "Some checks failed. Please address the issues before creating a PR.\n\n"
        report += "Issues to address:\n"

        if tests_failed > 0:
            report += f"  - Fix {tests_failed} failing test(s)\n"

        if coverage < 80:
            report += f"  - Increase coverage by {80 - coverage}%\n"

        if async_violations:
            report += f"  - Fix {len(async_violations)} async-standard violation(s)\n"

        if pydantic_violations:
            report += f"  - Fix {len(pydantic_violations)} pydantic-v2-standard violation(s)\n"

    report += "════════════════════════════════════════════════════════════════\n"

    return report


if __name__ == "__main__":
    sys.exit(run_api_tester())
