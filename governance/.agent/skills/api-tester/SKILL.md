# Skill: API Tester

## Descrizione
Esegue test unitari e di integrazione sugli endpoint FastAPI, validando la conformità alle Rules e producendo report di audit.

## Trigger Phrases
- "Esegui test unitari sugli endpoint"
- "Valida le API con pytest"
- "Controlla la correttezza delle rotte"
- "Genera un report di test"

## Instructions

### Step 1: Preparazione
- Assicurati che l'ambiente virtuale Python sia attivo
- Installa le dipendenze: `pip install pytest pytest-asyncio httpx`
- Verifica che il file `tests/test_api.py` esista

### Step 2: Esecuzione dei Test
```bash
pytest tests/ -v --tb=short --cov=app --cov-report=term-missing
```

### Step 3: Analisi dei Risultati
- Identifica i test falliti e le loro cause
- Verifica la copertura del codice (target: >80%)
- Controlla che nessun endpoint sia sincrono (Rule: async-standard)

### Step 4: Generazione del Report
- Salva l'output in `docs/audit/test-report-{timestamp}.log`
- Includi nel report:
  - Numero di test passati/falliti
  - Tempo di esecuzione totale
  - Copertura del codice
  - Eventuali warning o errori

## Artifacts
- **Test Report:** `docs/audit/test-report-{timestamp}.log`
- **Coverage Report:** `docs/audit/coverage-{timestamp}.html`

## Esempio di Output
```
============================= test session starts ==============================
platform linux -- Python 3.11.0, pytest-8.0.0, pluggy-1.1.1
collected 12 items

tests/test_api.py::test_create_task PASSED                              [ 8%]
tests/test_api.py::test_get_task PASSED                                 [16%]
tests/test_api.py::test_list_tasks PASSED                               [25%]
...
========================== 12 passed in 0.45s ==========================
Coverage: 85%
```

## Validazioni Automatiche
- ✅ Tutti gli endpoint sono async
- ✅ Nessun `time.sleep()` nel codice
- ✅ Tutti i modelli usano Pydantic V2
- ✅ Copertura di test > 80%

## Fallback
Se i test falliscono:
1. Leggi il messaggio di errore nel report
2. Identifica la causa (es. endpoint sincrono, validazione Pydantic)
3. Genera un Decision Log spiegando il problema
4. Proponi una correzione conforme alle Rules
