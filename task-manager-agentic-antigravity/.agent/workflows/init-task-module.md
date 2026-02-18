# Workflow: /init-task-module

## Descrizione
Automatizza la creazione di un nuovo modulo FastAPI seguendo le Rules di governance agentica. Genera schema Pydantic, router, service e test unitari.

## Invocazione
```
/init-task-module {module_name} {description}
```

### Parametri
- `module_name`: Nome del modulo (es. "task", "user", "project")
- `description`: Descrizione breve della funzionalità

## Sequenza di Esecuzione

### Step 1: Creazione dello Schema (Pydantic V2)
- Crea `app/schemas/{module_name}.py`
- Definisce modelli: `{Module}Create`, `{Module}Update`, `{Module}Response`
- Applica la Rule `pydantic-v2-standard`
- Genera un Decision Log: "Modello Pydantic V2 creato per {module_name}"

### Step 2: Creazione del Router (Async Standard)
- Crea `app/routers/{module_name}.py`
- Implementa endpoint CRUD:
  - `GET /{module_name}s` - Elenca tutti
  - `POST /{module_name}s` - Crea nuovo
  - `GET /{module_name}s/{{id}}` - Leggi uno
  - `PUT /{module_name}s/{{id}}` - Aggiorna
  - `DELETE /{module_name}s/{{id}}` - Elimina
- Tutti gli endpoint sono `async def` (Rule: async-standard)
- Genera un Decision Log: "Router async creato per {module_name}"

### Step 3: Creazione del Service
- Crea `app/services/{module_name}_service.py`
- Implementa la logica di business
- Usa async/await per operazioni I/O
- Genera un Decision Log: "Service layer creato per {module_name}"

### Step 4: Creazione dei Test
- Crea `tests/test_{module_name}.py`
- Implementa test unitari per ogni endpoint
- Usa `pytest-asyncio` per test async
- Target: Coverage > 80%
- Genera un Decision Log: "Test suite creato per {module_name}"

### Step 5: Validazione con Skill api-tester
- Esegue la Skill `api-tester`
- Verifica che tutti gli endpoint siano async
- Verifica la copertura dei test
- Genera il report di test in `docs/audit/`

### Step 6: Generazione del PR_EXPLAINER
- Aggrega tutti i Decision Logs della sessione
- Crea `docs/audit/PR-{module_name}/PR_EXPLAINER.md`
- Documenta:
  - Moduli creati
  - Endpoint implementati
  - Regole applicate
  - Risultati dei test
  - Eventuali deroghe

## Artifacts Generati
```
app/schemas/{module_name}.py          # Modelli Pydantic V2
app/routers/{module_name}.py          # Endpoint async
app/services/{module_name}_service.py # Logica di business
tests/test_{module_name}.py           # Test suite
docs/audit/decision-logs-*.json       # Decision Logs
docs/audit/test-report-*.log          # Report di test
docs/audit/PR-{module_name}/PR_EXPLAINER.md  # Sintesi PR
```

## Validazioni Applicate
- ✅ Tutti gli endpoint sono `async def`
- ✅ Nessun `time.sleep()` nel codice
- ✅ Tutti i modelli usano Pydantic V2
- ✅ Copertura di test > 80%
- ✅ Nessun errore di linting

## Esempio di Utilizzo
```
/init-task-module task "Gestione dei task per il project manager"

Risultato:
✅ Schema Pydantic V2 creato: app/schemas/task.py
✅ Router async creato: app/routers/task.py
✅ Service layer creato: app/services/task_service.py
✅ Test suite creato: tests/test_task.py
✅ Tutti i test passati (12/12)
✅ Copertura: 87%
✅ PR_EXPLAINER generato: docs/audit/PR-task/PR_EXPLAINER.md
```

## Fallback
Se uno step fallisce:
1. Il workflow si ferma e riporta l'errore
2. Genera un Decision Log con il problema
3. Propone una correzione
4. Chiede conferma prima di proseguire

## Integrazione con Git
Dopo il completamento, il workflow suggerisce:
```bash
git add app/schemas/{module_name}.py app/routers/{module_name}.py app/services/{module_name}_service.py tests/test_{module_name}.py docs/audit/
git commit -m "feat: add {module_name} module with governance artifacts"
```
