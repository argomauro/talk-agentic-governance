# 🤖 Governance Agentica per Amazon Q Developer

Questa cartella contiene il framework di governance agentica per standardizzare e controllare lo sviluppo assistito da AI utilizzando Amazon Q Developer.

## 📁 Struttura

```
.amazonq/
├── instructions/                 # Instructions (≈ Rules in Cursor/Antigravity)
│   ├── async-standard.md        # Tutti gli endpoint devono essere async
│   ├── pydantic-v2-standard.md  # Validazione con Pydantic V2
│   └── accountability-policy.md # Tracciabilità delle decisioni
├── commands/                     # Commands (≈ Workflows in Antigravity)
│   ├── init-task-module.md      # Crea nuovo modulo FastAPI
│   └── prepare-pr-audit.md      # Esegui test e valida governance
├── capabilities/                 # Capabilities (≈ Skills in Cursor/Antigravity)
│   └── api-tester/
│       ├── CAPABILITY.md        # Documentazione della capability
│       └── scripts/
│           └── run_tests.py     # Script di esecuzione test
└── README.md                    # Questo file
```

## 🚀 Quick Start

### 1. Configura Amazon Q Developer

In Amazon Q Developer:
1. Apri le impostazioni del progetto
2. Aggiungi il path `.amazonq/` alla configurazione del workspace
3. Amazon Q caricherà automaticamente le instructions

### 2. Usa le Instructions

Le instructions sono sempre attive e guidano Amazon Q durante la generazione del codice:

- **async-standard:** Garantisce che tutti gli endpoint siano async
- **pydantic-v2-standard:** Assicura l'uso di Pydantic V2
- **accountability-policy:** Forza la generazione di Decision Logs e PR_EXPLAINER

### 3. Esegui un Command

Nel chat di Amazon Q Developer:
```
@workspace /init-task-module task "Gestione dei task"
```

Oppure:
```
@workspace /prepare-pr-audit
```

### 4. Attiva una Capability

Nel chat di Amazon Q Developer:
```
@workspace Run the api-tester capability
```

## 📖 Componenti

### Instructions (Guardrail Passivi)

Le instructions definiscono i vincoli e gli obblighi per il codice che Amazon Q genera.

#### 1. Async Standard (`async-standard.md`)
- **Cosa:** Tutti gli endpoint e le operazioni I/O devono essere asincrone
- **Perché:** Scalabilità e performance
- **Come:** Usa `async def`, `await`, `AsyncSession`
- **Applica a:** `app/routers/*.py`, `app/services/*.py`

#### 2. Pydantic V2 Standard (`pydantic-v2-standard.md`)
- **Cosa:** Tutti i modelli devono usare Pydantic V2
- **Perché:** Modernità e ultime funzionalità
- **Come:** Usa `model_config = ConfigDict(...)`, `field_validator`, `model_validate()`
- **Applica a:** `app/schemas/*.py`

#### 3. Accountability Policy (`accountability-policy.md`)
- **Cosa:** Tutte le decisioni devono essere tracciabili
- **Perché:** Trasparenza e compliance
- **Come:** Genera Decision Logs e PR_EXPLAINER
- **Applica a:** Tutti i task significativi

### Commands (Procedure Orchestrate)

I commands automatizzano i workflow comuni e garantiscono coerenza.

#### `/init-task-module`

Crea un nuovo modulo FastAPI con governance completa.

**Usage:**
```
@workspace /init-task-module <module_name> <description>
```

**Example:**
```
@workspace /init-task-module task "Gestione dei task per il project manager"
```

**Genera:**
- Schema (Pydantic V2): `app/schemas/{module}.py`
- Router (Async): `app/routers/{module}.py`
- Service Layer: `app/services/{module}_service.py`
- Tests: `tests/test_{module}.py`
- Decision Log: `docs/audit/decision-logs-{module}.json`
- PR Explainer: `docs/audit/PR-{module}/PR_EXPLAINER.md`

#### `/prepare-pr-audit`

Esegui test e valida le governance instructions.

**Usage:**
```
@workspace /prepare-pr-audit
```

**Esegue:**
1. Pytest con coverage
2. Validazione async-standard
3. Validazione pydantic-v2-standard
4. Validazione accountability-policy
5. Generazione test report
6. Generazione coverage report
7. Aggiornamento PR_EXPLAINER

**Criteri di successo:**
- ✅ Tutti i test passano
- ✅ Coverage >80%
- ✅ Nessuna violazione di governance
- ✅ Tutti gli artifacts generati

### Capabilities (Capacità Specializzate)

Le capabilities estendono le funzionalità di Amazon Q con script eseguibili.

#### api-tester

Capability specializzata per test e validazione governance.

**Quando usarla:**
- Testing delle modifiche al codice
- Prima di creare una pull request
- Validazione della conformità alla governance
- Controllo della copertura del codice

**Cosa fa:**
1. Esegue pytest con coverage
2. Valida async-standard
3. Valida pydantic-v2-standard
4. Valida accountability-policy
5. Genera report di test
6. Genera report di coverage

**Usage:**
```
@workspace Run the api-tester capability
```

Oppure esegui direttamente:
```bash
python .amazonq/capabilities/api-tester/scripts/run_tests.py
```

## 📋 Workflow: Crea Nuovo Modulo

### Step 1: Crea il Modulo

```
@workspace /init-task-module user "Gestione degli utenti"
```

Amazon Q creerà:
- ✅ Schema con modelli Pydantic V2
- ✅ Router con endpoint async
- ✅ Service layer con logica di business
- ✅ Test suite con >80% coverage
- ✅ Decision Log
- ✅ PR_EXPLAINER

### Step 2: Implementa la Logica

Chiedi ad Amazon Q di implementare la business logic:
```
@workspace Implement the business logic in app/services/user_service.py
```

### Step 3: Esegui Test e Valida

```
@workspace /prepare-pr-audit
```

Amazon Q:
- ✅ Esegue tutti i test
- ✅ Genera coverage report
- ✅ Valida governance
- ✅ Aggiorna PR_EXPLAINER

### Step 4: Crea Pull Request

Se tutto passa:
1. Rivedi il PR_EXPLAINER
2. Crea una PR con i file generati
3. Richiedi code review

## ✅ Checklist per Ogni Modulo

- [ ] Schema Pydantic V2 creato
- [ ] Router async creato
- [ ] Service layer creato
- [ ] Test suite creato
- [ ] Tutti i test passano
- [ ] Coverage > 80%
- [ ] Decision Log generato
- [ ] PR_EXPLAINER generato
- [ ] `/prepare-pr-audit` eseguito con successo
- [ ] Nessuna violazione di governance
- [ ] PR creato con tutti i file

## 🔗 Integrazione con Git

Dopo aver creato un modulo:

```bash
# Aggiungi i file
git add app/schemas/{module}.py app/routers/{module}.py app/services/{module}_service.py tests/test_{module}.py docs/audit/

# Commit
git commit -m "feat: add {module} module with governance artifacts

- Implemented async CRUD endpoints
- Added Pydantic V2 schemas
- Created comprehensive test suite (87% coverage)
- Generated governance artifacts

Artifacts:
- Decision Log: docs/audit/decision-logs-{module}.json
- PR Explainer: docs/audit/PR-{module}/PR_EXPLAINER.md"

# Push
git push origin feature/{module}

# Crea PR
# Includi il link al PR_EXPLAINER nella descrizione della PR
```

## 💡 Best Practices

### 1. Sempre esegui i test
Prima di fare una PR:
```
@workspace /prepare-pr-audit
```

### 2. Leggi il PR_EXPLAINER
Prima di fare una code review:
```bash
cat docs/audit/PR-{module}/PR_EXPLAINER.md
```

### 3. Verifica il Decision Log
Per capire il "perché":
```bash
cat docs/audit/decision-logs-{module}.json
```

### 4. Mantieni coverage > 80%
Per ogni modulo, assicurati che la copertura sia adeguata.

### 5. Segui le instructions
Sono lì per garantire qualità e coerenza.

## 🚫 Anti-Pattern da Evitare

### ❌ Endpoint sincrono
```python
@app.get("/tasks")
def get_tasks():  # NON async!
    return db.query(Task).all()
```

### ✅ Endpoint async
```python
@app.get("/tasks")
async def get_tasks(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Task))
    return result.scalars().all()
```

### ❌ Pydantic V1
```python
from pydantic.v1 import BaseModel

class Task(BaseModel):
    class Config:
        orm_mode = True
```

### ✅ Pydantic V2
```python
from pydantic import BaseModel, ConfigDict

class Task(BaseModel):
    model_config = ConfigDict(from_attributes=True)
```

### ❌ Operazioni bloccanti
```python
import time
time.sleep(1)  # NON usare!

import requests
requests.get("http://api.example.com")  # NON usare!
```

### ✅ Operazioni async
```python
import asyncio
await asyncio.sleep(1)  # Corretto

import httpx
async with httpx.AsyncClient() as client:
    response = await client.get("http://api.example.com")
```

### ❌ Nessuna tracciabilità
```python
# Crea modulo senza Decision Log o PR_EXPLAINER
```

### ✅ Tracciabilità completa
```python
# Usa sempre /init-task-module e /prepare-pr-audit
# per garantire tracciabilità
```

## 🔧 Troubleshooting

### Instruction Non Applicata

**Problema:** Amazon Q non sembra seguire una instruction

**Soluzione:**
1. Verifica che il file sia in `.amazonq/instructions/`
2. Controlla che il file abbia estensione `.md`
3. Menziona esplicitamente l'instruction nel prompt:
   ```
   @workspace Create a new endpoint following the async-standard instruction
   ```

### Command Non Riconosciuto

**Problema:** Amazon Q non riconosce un command

**Soluzione:**
1. Verifica che il file sia in `.amazonq/commands/`
2. Usa il prefisso `@workspace`:
   ```
   @workspace /init-task-module task "description"
   ```
3. Controlla la sintassi del command nel file `.md`

### Capability Non Eseguita

**Problema:** La capability non viene eseguita

**Soluzione:**
1. Verifica che lo script Python sia eseguibile:
   ```bash
   chmod +x .amazonq/capabilities/api-tester/scripts/run_tests.py
   ```
2. Controlla che le dipendenze siano installate:
   ```bash
   pip install pytest pytest-asyncio httpx
   ```
3. Esegui manualmente per vedere errori:
   ```bash
   python .amazonq/capabilities/api-tester/scripts/run_tests.py
   ```

### Test Falliti

**Problema:** I test non passano

**Soluzione:**
1. Leggi attentamente il messaggio di errore
2. Controlla il file di test
3. Correggi l'implementazione o il test
4. Ri-esegui `/prepare-pr-audit`

### Coverage Basso

**Problema:** Coverage < 80%

**Soluzione:**
1. Apri il report HTML:
   ```bash
   open docs/audit/htmlcov/index.html
   ```
2. Identifica le righe non coperte
3. Aggiungi test case per quelle righe
4. Ri-esegui `/prepare-pr-audit`

### Violazioni di Governance

**Problema:** Trovate violazioni durante la validazione

**Soluzione:**
1. Leggi il messaggio di violazione
2. Consulta l'instruction corrispondente in `.amazonq/instructions/`
3. Correggi il codice per essere conforme
4. Ri-esegui `/prepare-pr-audit`

## 📞 Supporto

### Domande sulla Governance?
- Leggi `.amazonq/instructions/` per le instructions specifiche
- Leggi `.amazonq/commands/` per i commands disponibili
- Leggi `.amazonq/capabilities/` per le capabilities disponibili

### Errori nei Test?
```bash
# Esegui test con output verboso
pytest tests/ -vv

# Visualizza coverage report
open docs/audit/htmlcov/index.html

# Leggi il test report
cat docs/audit/test-report-*.log
```

## 🔄 Prossimi Step

1. **Configura Amazon Q** con il path `.amazonq/`
2. **Crea il tuo primo modulo** con `@workspace /init-task-module`
3. **Esegui i test** con `@workspace /prepare-pr-audit`
4. **Leggi il PR_EXPLAINER** in `docs/audit/PR-*/PR_EXPLAINER.md`
5. **Crea una PR** con i file generati

## 🔑 Mappatura tra IDE

| Antigravity | Cursor | Amazon Q Developer | Significato |
|-------------|--------|-------------------|-------------|
| **Rules** | **Rules** | **Instructions** | Guardrail passivi |
| **Workflows** | **Commands** | **Commands** | Procedure orchestrate |
| **Skills** | **Skills** | **Capabilities** | Capacità specializzate (test/reportistica) |

**Risultato:** Struttura completamente speculare e coerente tra le tre piattaforme!

## 🎯 Obiettivi della Governance

| Aspetto | Obiettivo | Metrica |
|---------|-----------|---------|
| **Qualità** | Ridurre varianza nel codice | 60-70% riduzione |
| **Velocità** | Aumentare throughput | 30-40% aumento |
| **Trasparenza** | Tracciabilità decisioni | 100% tracciabilità |
| **Sicurezza** | Zero incidenti | Zero esfiltrazione dati |
| **Onboarding** | Ridurre tempo | 50% tempo ridotto |
| **Code Review** | Accelerare review | 40% tempo ridotto |

---

**Versione:** 1.0
**Data:** 2026-02-17
**Framework:** Governance Agentica per Amazon Q Developer
**Compatibilità:** Amazon Q Developer, CodeWhisperer

## 📚 Riferimenti

- [Guida Governance Agentica](../../Guida alla Governance Agentica per l_Adozione Aziendale di Strumenti di Sviluppo AI.md)
- [Amazon Q Developer Documentation](https://docs.aws.amazon.com/amazonq/)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Pydantic V2 Documentation](https://docs.pydantic.dev/latest/)
