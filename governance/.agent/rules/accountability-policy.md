# Rule: Accountability & Auditability

## Principio
Garantisce la tracciabilità completa delle azioni dell'agente attraverso Decision Logs e Artifacts strutturati. Nessun codice viene accettato nel repository senza documentazione del processo decisionale.

## Specifiche Tecniche

### Obbligo di Documentazione
- **PR_EXPLAINER.md:** L'agente DEVE generare un file di sintesi prima di chiudere un task
- **Decision Logs:** Ogni scelta architetturale deve essere registrata in `docs/audit/decision-logs.json`
- **Test Reports:** Ogni modifica deve includere i risultati dei test automatici

### Struttura dei Decision Logs
```json
{
  "task_id": "init-task-module-001",
  "timestamp": "2026-01-20T10:00:00Z",
  "agent": "Antigravity",
  "decisions": [
    {
      "component": "TaskRouter",
      "decision": "Usare async def per tutti gli endpoint",
      "rationale": "Conformità alla Rule async-standard per scalabilità",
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
- **Deroghe alle Rules:** Se presenti, spiegare il motivo e l'approvazione richiesta
- **Risultati dei Test:** Passaggio/fallimento di test unitari e di integrazione
- **Rischi Identificati:** Eventuali problemi o aree di attenzione per il revisore

### Attivazione
- **Tipo:** Model Decision
- **Trigger:** Quando l'agente completa un task significativo (creazione modulo, refactoring, ecc.)

## Benefici
- **Trasparenza:** Il Team Lead capisce il "perché" di ogni decisione
- **Tracciabilità:** Audit trail completo per conformità e debugging
- **Qualità:** Forza l'agente a riflettere e documentare il processo

## Workflow di Generazione
1. L'agente completa il task
2. Esegue il Workflow `/prepare-pr-audit`
3. Aggrega i Decision Logs dalla sessione
4. Genera `PR_EXPLAINER.md` in `docs/audit/PR-{task_id}/`
5. Crea un commit con il PR_EXPLAINER incluso

## Audit
Il Team Lead legge il PR_EXPLAINER PRIMA di leggere il codice, usando il documento come mappa per la code review.
