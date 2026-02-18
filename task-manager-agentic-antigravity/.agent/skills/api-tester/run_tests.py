#!/usr/bin/env python3
"""
Script di esecuzione dei test per la Skill api-tester.
Esegue pytest e genera un report di audit.
"""

import subprocess
import sys
import json
import ast
from datetime import datetime
from pathlib import Path

def check_async_violations(router_path: Path) -> list[str]:
    """Check for sync endpoints in a FastAPI router file."""
    violations = []
    try:
        with open(router_path, "r") as f:
            code = f.read()
        
        tree = ast.parse(code)
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                # Check for FastAPI decorators
                is_route = False
                for dec in node.decorator_list:
                    # Check for expressions like @router.get, @router.post, etc.
                    # This covers both @router.get("/") and @router.get(...)
                    if (isinstance(dec, ast.Attribute) and 
                        hasattr(dec.value, 'id') and dec.value.id == 'router'):
                        is_route = True
                    elif (isinstance(dec, ast.Call) and 
                          isinstance(dec.func, ast.Attribute) and 
                          hasattr(dec.func.value, 'id') and dec.func.value.id == 'router'):
                        is_route = True
                    
                    if is_route:
                        violations.append(f"❌ VIOLAZIONE: L'endpoint '{node.name}' in {router_path.name}:{node.lineno} non è asincrono.")
                        break
    except Exception as e:
        violations.append(f"⚠️ Errore durante l'analisi di {router_path.name}: {str(e)}")
    
    return violations

def run_tests():
    """Esegue i test e genera il report di audit."""
    
    # Crea la directory audit se non esiste
    audit_dir = Path("docs/audit")
    audit_dir.mkdir(parents=True, exist_ok=True)
    
    # Timestamp per il nome del file
    timestamp = datetime.now().isoformat().replace(":", "-")
    report_file = audit_dir / f"test-report-{timestamp}.log"
    
    print(f"🧪 Esecuzione dei test e audit di governance...")
    
    # 1. Esegui pytest
    result = subprocess.run(
        [
            sys.executable, "-m", "pytest",
            "tests/", "-v", "--tb=short",
            "--cov=app", "--cov-report=term-missing",
            f"--cov-report=html:{audit_dir}/coverage-{timestamp}"
        ],
        capture_output=True,
        text=True
    )
    
    # 2. Esegui controllo Rules (Static Analysis)
    all_violations = []
    router_dir = Path("app/routers")
    if router_dir.exists():
        for py_file in router_dir.glob("*.py"):
            all_violations.extend(check_async_violations(py_file))
    
    # Determina lo stato finale
    tests_passed = result.returncode == 0
    rules_compliant = len(all_violations) == 0
    final_status = "passed" if tests_passed and rules_compliant else "failed"
    
    # Salva il report
    with open(report_file, "w") as f:
        f.write("=" * 80 + "\n")
        f.write(f"TEST & GOVERNANCE AUDIT REPORT - {datetime.now().isoformat()}\n")
        f.write("=" * 80 + "\n\n")
        
        f.write("--- GOVERNANCE RULES CHECK ---\n")
        if rules_compliant:
            f.write("✅ Tutti gli endpoint sono conformi alla Rule async-standard.\n")
        else:
            f.write("\n".join(all_violations) + "\n")
        f.write("\n")
        
        f.write("--- UNIT TESTS ---\n")
        f.write(result.stdout)
        if result.stderr:
            f.write("\n--- STDERR ---\n")
            f.write(result.stderr)
    
    # Genera il Decision Log
    decision_log = {
        "task_id": "api-tester-skill",
        "timestamp": datetime.now().isoformat(),
        "skill": "api-tester",
        "status": final_status,
        "results": {
            "tests": "passed" if tests_passed else "failed",
            "governance_rules": "compliant" if rules_compliant else "non-compliant",
            "violations": all_violations
        },
        "report_file": str(report_file),
        "exit_code": 0 if final_status == "passed" else 1
    }
    
    decision_log_file = audit_dir / f"decision-logs-{timestamp}.json"
    with open(decision_log_file, "w") as f:
        json.dump(decision_log, f, indent=2)
    
    print(f"📝 Report salvato in: {report_file}")
    if not tests_passed:
        print(f"❌ I test sono falliti.")
    if not rules_compliant:
        print(f"❌ Sono state rilevate violazioni alle Rules.")
    
    if final_status == "passed":
        print(f"✅ Audit completato con successo.")
    else:
        print(f"🛑 Audit fallito.")
        
    return 0 if final_status == "passed" else 1

if __name__ == "__main__":
    sys.exit(run_tests())
