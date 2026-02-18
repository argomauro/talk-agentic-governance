# Workflow: /prepare-pr-audit

## Descrizione
Sintetizza i micro-output della sessione di sviluppo in un report di audit completo per la Pull Request. Trasforma i Decision Logs grezzi in un documento leggibile per il Team Lead.

## Invocazione
```
/prepare-pr-audit {task_id} {branch_name}
```

### Parametri
- `task_id`: Identificativo del task (es. "init-task-module-001")
- `branch_name`: Nome del branch Git (es. "feature/task-module")

## Sequenza di Esecuzione

### Step 1: Raccolta dei Decision Logs
- Legge tutti i file `docs/audit/decision-logs-*.json` della sessione
- Aggrega i dati in una struttura unificata
- Identifica i Decision Log rilevanti per il task

### Step 2: Sintesi Critica
- Analizza i Decision Logs per identificare:
  - **Scelte Architetturali:** Decisioni significative sul design
  - **Deroghe alle Rules:** Eventuali violazioni delle regole con giustificazione
  - **Rischi Identificati:** Problemi o aree di attenzione
  - **Risultati dei Test:** Passaggio/fallimento di test

### Step 3: Generazione del PR_EXPLAINER.md
Crea un documento strutturato in `docs/audit/PR-{task_id}/PR_EXPLAINER.md`:

```markdown
# PR Explainer: {task_id}

## Sommario Esecutivo
[Sintesi dell'attività svolta]

## Risultati dei Test
- ✅ Test Unitari: PASSED
- ✅ Copertura: % ([Report HTML](coverage/index.html))
- ✅ Governance Audit: PASSED
```

### Step 4: Generazione della Matrice di Conformità
Crea `docs/audit/PR-{task_id}/compliance-matrix.json`.

### Step 5: Creazione del Commit Message
Genera un messaggio di commit in `docs/audit/PR-{task_id}/commit-message.txt`.

### Step 6: Consolidamento e Pulizia (Governance Standard)
- **Consolidamento:** Sposta l'ultima cartella `coverage-*` utile in `docs/audit/PR-{task_id}/coverage/`.
- **Pulizia:** Elimina tutti i file intermedi dalla radice di `docs/audit/`:
  - `test-report-*.log`
  - `decision-logs-*.json`
  - Cartelle `coverage-*` residue
- Questo garantisce che `docs/audit/` contenga solo le cartelle dei PR completati.

## Artifacts Generati
```
docs/audit/PR-{task_id}/
├── PR_EXPLAINER.md           # Sintesi per il revisore
├── compliance-matrix.json    # Matrice di conformità
├── decision-logs-summary.json # Aggregazione dei log
├── commit-message.txt        # Messaggio di commit suggerito
└── coverage/                 # Report HTML di copertura consolidato
```

## Validazioni Applicate
- ✅ Tutti i Decision Logs sono presenti
- ✅ Nessuna violazione delle Rules non documentata
- ✅ Cartella `docs/audit/` ripulita da file temporanei

## Output Finale
```
✅ PR Audit consolidato in: docs/audit/PR-{task_id}/
✅ Report di copertura integrato: docs/audit/PR-{task_id}/coverage/index.html
✅ Workspace ripulito dai log intermedi.
```
