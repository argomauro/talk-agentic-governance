# Accountability Policy

## Context
Amazon Q Developer deve applicare questa policy per tutte le modifiche significative al codice

## Principio

Garantisce la tracciabilità completa delle azioni di Amazon Q attraverso Decision Logs e Artifacts strutturati. Nessun codice viene accettato nel repository senza documentazione del processo decisionale.

## Specifiche Tecniche

### Obbligo di Documentazione

- **PR_EXPLAINER.md:** Amazon Q DEVE generare un file di sintesi prima di completare un task
- **Decision Logs:** Ogni scelta architetturale deve essere registrata in `docs/audit/decision-logs.json`
- **Test Reports:** Ogni modifica deve includere i risultati dei test automatici

### Struttura dei Decision Logs

```json
{
  "task_id": "init-task-module-001",
  "timestamp": "2026-02-17T10:00:00Z",
  "agent": "Amazon Q Developer",
  "decisions": [
    {
      "component": "TaskRouter",
      "decision": "Usare async def per tutti gli endpoint",
      "rationale": "Conformità alla Instruction async-standard per scalabilità",
      "alternatives_considered": ["Endpoint sincrono", "Middleware async"],
      "chosen": "async def",
      "risk_level": "low"
    }
  ],
  "test_results": {
    "unit_tests": "passed",
    "integration_tests": "passed",
    "coverage": "85%"
  }
}
```

### Contenuto del PR_EXPLAINER.md

- **Sommario Esecutivo:** Cosa è stato fatto in 2-3 frasi
- **Decisioni Chiave:** Elenco delle scelte architetturali con razionale
- **Deroghe alle Instructions:** Se presenti, spiegare il motivo e l'approvazione richiesta
- **Risultati dei Test:** Passaggio/fallimento di test unitari e di integrazione
- **Rischi Identificati:** Eventuali problemi o aree di attenzione per il revisore

### Workflow di Generazione

1. Amazon Q completa il task
2. Esegue il Command `/prepare-pr-audit` (o equivalente)
3. Aggrega i Decision Logs dalla sessione
4. Genera `PR_EXPLAINER.md` in `docs/audit/PR-{task_id}/`
5. Suggerisce un commit con il PR_EXPLAINER incluso

## Template PR_EXPLAINER.md

```markdown
# PR Explainer: [Nome del Task]

## Sommario Esecutivo
[2-3 frasi che spiegano cosa è stato fatto]

## Decisioni Chiave

### 1. [Nome Decisione]
- **Scelta:** [Cosa è stato scelto]
- **Razionale:** [Perché è stato scelto]
- **Alternative considerate:** [Altre opzioni valutate]
- **Livello di rischio:** [low/medium/high]

## Conformità alle Instructions

- ✅ **async-standard:** Tutti gli endpoint sono async
- ✅ **pydantic-v2-standard:** Tutti i modelli usano Pydantic V2
- ✅ **accountability-policy:** Decision logs e test reports generati

## Risultati dei Test

- **Unit Tests:** 12/12 passed
- **Coverage:** 87%
- **Integration Tests:** 3/3 passed

## Rischi e Aree di Attenzione

[Eventuali problemi o aree che richiedono particolare attenzione del revisore]

## Artifacts Generati

- `app/schemas/task.py`
- `app/routers/task.py`
- `app/services/task_service.py`
- `tests/test_task.py`
- `docs/audit/decision-logs-task.json`
```

## Benefici

- **Trasparenza:** Il Team Lead capisce il "perché" di ogni decisione
- **Tracciabilità:** Audit trail completo per conformità e debugging
- **Qualità:** Forza Amazon Q a riflettere e documentare il processo

## Enforcement

Quando Amazon Q completa un task che coinvolge:
- Creazione di nuovi moduli
- Modifiche architetturali significative
- Refactoring di componenti esistenti
- Implementazione di nuove feature

DEVE sempre generare:
1. Decision Logs strutturati
2. PR_EXPLAINER.md completo
3. Test Reports con risultati

## Audit

Il Team Lead legge il PR_EXPLAINER PRIMA di leggere il codice, usando il documento come mappa per la code review.
