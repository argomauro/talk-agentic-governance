# Cursor Governance Configuration

This directory contains the Cursor configuration for governance agentica compliance in FastAPI projects.

## Structure

```
.cursor/
├── rules/                          # System-level instructions
│   ├── async-standard.mdc         # All endpoints must be async
│   ├── pydantic-v2-standard.mdc   # All schemas use Pydantic V2
│   └── accountability-policy.mdc  # All decisions must be documented
├── commands/                       # Reusable workflows
│   ├── init-task-module.md        # Create new FastAPI module
│   └── prepare-pr-audit.md        # Run tests and validate governance
└── skills/                         # Executable capabilities
    └── api-tester/
        ├── SKILL.md               # Skill definition with frontmatter
        ├── scripts/
        │   └── run_tests.py       # Test execution script
        └── references/
            └── TESTING_GUIDE.md   # Detailed testing guide
```

## Rules

### async-standard.mdc
**Activation:** Always Apply  
**Scope:** `app/routers/*.py`, `app/services/*.py`

Ensures all endpoints and I/O operations are asynchronous for scalability and performance.

- All FastAPI endpoints must use `async def`
- All database operations must use AsyncSession
- All HTTP calls must use httpx.AsyncClient
- No blocking operations (time.sleep, etc.)

### pydantic-v2-standard.mdc
**Activation:** Apply Intelligently  
**Scope:** `app/schemas/*.py`

Ensures all data validation models use Pydantic V2 syntax.

- Use `model_config = ConfigDict(...)` instead of `class Config`
- Use `field_validator` instead of `@validator`
- Use `model_validate()` instead of `parse_obj()`
- Use `model_dump()` instead of `dict()`

### accountability-policy.mdc
**Activation:** Apply Intelligently  
**Scope:** `app/**/*.py`, `tests/**/*.py`, `docs/**/*.md`

Ensures all decisions are documented and traceable.

- Generate Decision Logs for architectural decisions
- Generate PR_EXPLAINER for code reviews
- Generate Test Reports for validation
- Maintain audit trail in `docs/audit/`

## Commands

### /init-task-module

Create a new FastAPI module with full governance compliance.

**Usage:**
```
/init-task-module <module_name> <description>
```

**Example:**
```
/init-task-module task "Gestione dei task per il project manager"
```

**Creates:**
- Schema (Pydantic V2): `app/schemas/{module}.py`
- Router (Async): `app/routers/{module}.py`
- Service Layer: `app/services/{module}_service.py`
- Tests: `tests/test_{module}.py`
- Decision Log: `docs/audit/decision-logs-{module}.json`
- PR Explainer: `docs/audit/PR-{module}/PR_EXPLAINER.md`

### /prepare-pr-audit

Run tests and validate governance rules for your Pull Request.

**Usage:**
```
/prepare-pr-audit
```

**Does:**
1. Runs pytest with coverage
2. Validates async standard compliance
3. Validates Pydantic V2 compliance
4. Validates accountability policy
5. Generates test report
6. Generates coverage report

**Success Criteria:**
- ✅ All tests pass
- ✅ Coverage >80%
- ✅ No governance violations
- ✅ All artifacts generated

## Skills

### api-tester

Advanced testing and governance validation skill.

**When to Use:**
- When testing code changes
- Before creating a pull request
- To validate governance compliance
- When checking code coverage

**What It Does:**
1. Runs pytest on all tests
2. Generates coverage report
3. Validates governance rules
4. Displays results

**Usage:**
```
/api-tester
```

Or run the script directly:
```bash
python .cursor/skills/api-tester/scripts/run_tests.py
```

## Quick Start

### 1. Create a New Module

```
/init-task-module user "Gestione degli utenti"
```

This creates:
- Schema with Create/Update/Response models
- Router with CRUD endpoints (all async)
- Service layer with business logic
- Test suite with >80% coverage
- Decision log and PR explainer

### 2. Implement Business Logic

Edit `app/services/user_service.py` and implement the methods.

### 3. Run Tests and Validate

```
/prepare-pr-audit
```

This will:
- Run all tests
- Generate coverage report
- Validate governance rules
- Create audit report

### 4. Create Pull Request

If all tests pass and governance is validated:
1. Review the PR_EXPLAINER
2. Create a PR with the generated files
3. Request code review

## Governance Rules

### Async Standard

All endpoints must be async:

```python
# ✅ Correct
@app.get("/users/{user_id}")
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.id == user_id))
    return result.scalar_one_or_none()

# ❌ Wrong
@app.get("/users/{user_id}")
def get_user(user_id: int):  # Not async!
    return db.query(User).filter(User.id == user_id).first()
```

### Pydantic V2 Standard

All schemas must use Pydantic V2:

```python
# ✅ Correct
from pydantic import BaseModel, Field, ConfigDict

class UserCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    email: str = Field(..., min_length=1)

# ❌ Wrong
class UserCreate(BaseModel):
    email: str
    
    class Config:
        str_strip_whitespace = True
```

### Accountability Policy

All decisions must be documented:

```
docs/audit/
├── decision-logs-{timestamp}.json    # What was decided and why
├── test-report-{timestamp}.log       # Test results
└── PR-{task_id}/
    └── PR_EXPLAINER.md               # Summary for code review
```

## Troubleshooting

### Rule Not Being Applied

1. Check the rule file is in `.cursor/rules/`
2. Verify the filename ends with `.mdc`
3. Check frontmatter YAML syntax
4. Restart Cursor

### Command Not Appearing

1. Check the command file is in `.cursor/commands/`
2. Verify the filename ends with `.md`
3. Type `/` in chat to trigger command palette
4. Search for the command name

### Skill Not Running

1. Check the skill folder is in `.cursor/skills/`
2. Verify `SKILL.md` exists with frontmatter
3. Check `scripts/` directory exists
4. Verify script is executable: `chmod +x scripts/run_tests.py`

## References

- [Cursor Documentation](https://cursor.com/docs)
- [Agent Skills Standard](https://agentskills.io)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Pydantic V2 Documentation](https://docs.pydantic.dev/latest/)

## Support

For issues or questions:
1. Check the relevant documentation
2. Review the skill references
3. Run `/prepare-pr-audit` to validate
4. Check test reports in `docs/audit/`
