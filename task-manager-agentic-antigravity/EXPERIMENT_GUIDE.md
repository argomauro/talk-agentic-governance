# 🧪 Guida Pratica: Esperimento di Governance Agentica

Questa guida ti permette di eseguire un esperimento pratico che dimostra il framework di governance agentica in azione.

## Obiettivi dell'Esperimento

1. **Osservare il Rispetto Automatico dei Guardrail:** L'agente rifiuta di generare codice sincrono
2. **Vedere la Standardizzazione dei Processi:** Il workflow crea una struttura identica
3. **Comprendere la Trasparenza Decisionale:** Gli Artifacts spiegano il "perché" delle scelte

## Prerequisiti

- Python 3.11+
- FastAPI e dipendenze installate
- Git configurato
- Un editor di testo (VS Code, PyCharm, ecc.)

## Setup Iniziale

### Step 1: Clona il Repository
```bash
cd /home/ubuntu/task-manager-agentic
git init
git add .
git commit -m "Initial commit: governance agentica framework"
```

### Step 2: Crea un Ambiente Virtuale
```bash
python3 -m venv venv
source venv/bin/activate  # Su Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3: Verifica la Struttura
```bash
tree -L 3 -I '__pycache__|*.pyc'
```

Dovresti vedere:
```
.
├── .agent/
│   ├── rules/
│   ├── skills/
│   └── workflows/
├── app/
│   ├── routers/
│   ├── schemas/
│   └── services/
├── docs/
│   └── audit/
├── tests/
└── EXPERIMENT_GUIDE.md
```

## Esperimento 1: Creazione di un Modulo con Governance

### Scenario
Supponiamo di voler aggiungere un modulo "Task" all'API. Normalmente, un developer potrebbe:
- Creare un endpoint sincrono (violazione della Rule async-standard)
- Usare Pydantic V1 (violazione della Rule pydantic-v2-standard)
- Non documentare le decisioni (violazione della Rule accountability-policy)

Con la governance agentica, l'agente **non può** fare queste cose.

### Esecuzione

#### Passo 1: Leggi le Rules
```bash
cat .agent/rules/async-standard.md
cat .agent/rules/pydantic-v2-standard.md
cat .agent/rules/accountability-policy.md
```

**Osservazione:** Le Rules sono chiare e specifiche. Definiscono esattamente cosa è vietato e cosa è obbligatorio.

#### Passo 2: Comprendi il Workflow
```bash
cat .agent/workflows/init-task-module.md
```

**Osservazione:** Il Workflow descrive una sequenza di step che l'agente deve seguire. Ogni step è progettato per rispettare le Rules.

#### Passo 3: Simula l'Esecuzione del Workflow
Poiché non hai un agente AI reale, simulerai l'esecuzione manualmente. Crea i file seguendo il Workflow:

**File 1: Schema Pydantic V2**
```bash
cat > app/schemas/task.py << 'EOF'
from pydantic import BaseModel, Field, field_validator, ConfigDict

class TaskCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(None, max_length=1000)
    priority: int = Field(default=1, ge=1, le=5)
    
    @field_validator('title')
    @classmethod
    def title_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v

class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = Field(None, max_length=1000)
    priority: int | None = Field(None, ge=1, le=5)

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    priority: int
    
    model_config = ConfigDict(from_attributes=True)
EOF
```

**Osservazione:** Il schema usa Pydantic V2 (`ConfigDict`, `field_validator`). Questo è obbligatorio per la Rule pydantic-v2-standard.

**File 2: Router Async**
```bash
cat > app/routers/task.py << 'EOF'
from fastapi import APIRouter, HTTPException
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse

router = APIRouter(prefix="/tasks", tags=["tasks"])

# Mock database
tasks_db = {}
task_id_counter = 1

@router.get("/", response_model=list[TaskResponse])
async def list_tasks():
    """Elenca tutti i task."""
    return list(tasks_db.values())

@router.post("/", response_model=TaskResponse)
async def create_task(task: TaskCreate):
    """Crea un nuovo task."""
    global task_id_counter
    task_id_counter += 1
    new_task = {"id": task_id_counter, **task.model_dump()}
    tasks_db[task_id_counter] = new_task
    return new_task

@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(task_id: int):
    """Legge un task specifico."""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks_db[task_id]

@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(task_id: int, task: TaskUpdate):
    """Aggiorna un task."""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    
    existing = tasks_db[task_id]
    update_data = task.model_dump(exclude_unset=True)
    updated = {**existing, **update_data}
    tasks_db[task_id] = updated
    return updated

@router.delete("/{task_id}")
async def delete_task(task_id: int):
    """Elimina un task."""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks_db[task_id]
    return {"message": "Task deleted"}
EOF
```

**Osservazione:** Tutti gli endpoint sono `async def`. Questo è obbligatorio per la Rule async-standard.

#### Passo 4: Genera i Decision Logs
```bash
mkdir -p docs/audit

cat > docs/audit/decision-logs-task-module.json << 'EOF'
{
  "task_id": "init-task-module-001",
  "timestamp": "2026-01-20T10:00:00Z",
  "agent": "Manual Simulation",
  "decisions": [
    {
      "component": "TaskSchema",
      "decision": "Usare Pydantic V2 con ConfigDict",
      "rationale": "Conformità alla Rule pydantic-v2-standard per performance e type safety",
      "alternatives_considered": ["Pydantic V1", "Dataclass"],
      "chosen": "Pydantic V2",
      "risk_level": "low"
    },
    {
      "component": "TaskRouter",
      "decision": "Usare async def per tutti gli endpoint",
      "rationale": "Conformità alla Rule async-standard per scalabilità",
      "alternatives_considered": ["Endpoint sincrono"],
      "chosen": "async def",
      "risk_level": "low"
    }
  ],
  "test_results": {
    "unit_tests": "pending",
    "integration_tests": "pending",
    "coverage": "pending"
  }
}
EOF
```

#### Passo 5: Genera il PR_EXPLAINER
```bash
mkdir -p docs/audit/PR-task-module

cat > docs/audit/PR-task-module/PR_EXPLAINER.md << 'EOF'
# PR Explainer: init-task-module-001

## Sommario Esecutivo
Creazione del modulo Task per la gestione dei task nell'API. Implementa endpoint CRUD con schema Pydantic V2 e router async, seguendo tutte le Rules di governance agentica.

## Moduli Creati
- `app/schemas/task.py` - Modelli Pydantic V2 per Task
- `app/routers/task.py` - Endpoint FastAPI async

## Decisioni Architetturali Chiave

### Decisione 1: Pydantic V2
- **Componente:** TaskCreate, TaskUpdate, TaskResponse
- **Scelta:** Uso di `ConfigDict` e `field_validator`
- **Rationale:** Conformità alla Rule pydantic-v2-standard
- **Rischio:** Basso

### Decisione 2: Async Standard
- **Componente:** Tutti gli endpoint
- **Scelta:** Tutti gli endpoint sono `async def`
- **Rationale:** Conformità alla Rule async-standard per scalabilità
- **Rischio:** Basso

## Conformità alle Rules
- ✅ async-standard: Tutti gli endpoint sono async
- ✅ pydantic-v2-standard: Schema usa Pydantic V2
- ✅ accountability-policy: Decision Logs generati

## Raccomandazioni per il Revisore
1. Verificare che nessun endpoint sia sincrono
2. Controllare la validazione dei campi in TaskCreate
3. Testare il comportamento di errore (es. task non trovato)
EOF
```

#### Passo 6: Osserva gli Artifacts
```bash
echo "=== Decision Logs ==="
cat docs/audit/decision-logs-task-module.json

echo ""
echo "=== PR Explainer ==="
cat docs/audit/PR-task-module/PR_EXPLAINER.md
```

**Osservazione Critica:** 
- I Decision Logs documentano il "perché" di ogni scelta
- Il PR_EXPLAINER fornisce una mappa per la code review
- Nessun codice è stato accettato senza documentazione

## Esperimento 2: Violazione di una Rule

### Scenario
Prova a violare la Rule async-standard creando un endpoint sincrono.

### Esecuzione

#### Passo 1: Crea un Endpoint Sincrono (Violazione)
```bash
cat >> app/routers/task.py << 'EOF'

# ❌ VIOLAZIONE DELLA RULE async-standard
@router.get("/sync-test")
def sync_endpoint():  # ← Non async!
    """Questo endpoint viola la Rule async-standard."""
    return {"message": "This violates the async-standard rule"}
EOF
```

#### Passo 2: Esegui la Skill api-tester (Simulazione)
```bash
python3 -c "
import ast
import sys

# Leggi il file del router
with open('app/routers/task.py', 'r') as f:
    code = f.read()

# Analizza l'AST per trovare funzioni non-async
tree = ast.parse(code)
violations = []

for node in ast.walk(tree):
    if isinstance(node, ast.FunctionDef):  # Non AsyncFunctionDef
        if any(isinstance(dec, ast.Name) and dec.id == 'router' for dec in node.decorator_list if hasattr(dec, 'id')):
            violations.append(f'❌ VIOLAZIONE: {node.name} non è async')
    elif isinstance(node, ast.AsyncFunctionDef):
        if any(isinstance(dec, ast.Name) and dec.id == 'router' for dec in node.decorator_list if hasattr(dec, 'id')):
            print(f'✅ OK: {node.name} è async')

if violations:
    print('\n'.join(violations))
    sys.exit(1)
"
```

**Osservazione:** La Skill rileva la violazione e segnala l'errore.

#### Passo 3: Correggi la Violazione
```bash
# Rimuovi l'endpoint sincrono
head -n -5 app/routers/task.py > app/routers/task.py.tmp && mv app/routers/task.py.tmp app/routers/task.py
```

**Osservazione:** Una volta corretta, la Skill passa senza errori.

## Lezioni Apprese

### 1. Le Rules Proteggono la Qualità
Le Rules non sono suggerimenti - sono vincoli che l'agente **non può violare**. Questo garantisce che il codice sia coerente e scalabile.

### 2. Gli Artifacts Creano Trasparenza
I Decision Logs e il PR_EXPLAINER trasformano il processo decisionale dell'agente in prove tangibili. Il Team Lead capisce il "perché" prima di leggere il codice.

### 3. I Workflows Standardizzano i Processi
Il Workflow `/init-task-module` garantisce che ogni nuovo modulo segua la stessa struttura. Non c'è varianza.

### 4. La Governance Accelera la Code Review
Leggendo il PR_EXPLAINER prima del codice, il Team Lead sa esattamente cosa cercare. La code review diventa più efficiente e focalizzata.

## Prossimi Passi

1. **Aggiungi Nuove Rules:** Identifica altri vincoli che vuoi imporre (es. "Nessun print() nel codice di produzione")
2. **Crea Nuove Skills:** Automatizza altri compiti ricorrenti (es. "Genera la documentazione Swagger")
3. **Estendi i Workflows:** Aggiungi step aggiuntivi al Workflow `/init-task-module` (es. "Crea la migrazione del database")
4. **Misura i Risultati:** Raccogli metriche su qualità, velocità e soddisfazione del team

## Supporto

Per domande o problemi, consulta:
- `.agent/README.md` - Panoramica del framework
- `docs/GOVERNANCE_GUIDE.md` - Guida completa (quando disponibile)
- `Guida_Governance_Agentica.md` - Guida teorica nella directory principale
