# 🤖 Governance Agentica: Framework di Sviluppo AI-Assistito

Questa cartella contiene il framework di governance agentica per standardizzare e controllare lo sviluppo assistito da AI nel progetto Task Manager API.

## Struttura

```
.agent/
├── rules/                    # Guardrail Passivi
│   ├── async-standard.md     # Tutti gli endpoint devono essere async
│   ├── pydantic-v2-standard.md  # Validazione con Pydantic V2
│   └── accountability-policy.md # Tracciabilità delle decisioni
├── skills/                   # Capacità Attive (Script Eseguibili)
│   └── api-tester/
│       ├── SKILL.md          # Documentazione della Skill
│       └── run_tests.py      # Script di esecuzione
└── workflows/                # Procedure Orchestrate (Comandi /)
    ├── init-task-module.md   # /init-task-module - Crea nuovo modulo
    └── prepare-pr-audit.md   # /prepare-pr-audit - Prepara audit PR
```

## Come Funziona

### 1. Rules (Guardrail Passivi)
Le Rules sono vincoli persistenti iniettati nel system prompt dell'agente. Definiscono **cosa è vietato** e **cosa è obbligatorio**.

**Esempio:** La Rule `async-standard.md` vieta di creare endpoint sincroni e obbliga l'uso di `async def`.

**Attivazione:** Automatica - l'agente le legge all'inizio di ogni sessione.

### 2. Skills (Capacità Attive)
Le Skills sono script Python che l'agente può eseguire per automatizzare compiti ricorrenti.

**Esempio:** La Skill `api-tester` esegue pytest e genera report di audit.

**Attivazione:** L'agente le invoca quando necessario (es. "Esegui test unitari sugli endpoint").

### 3. Workflows (Procedure Orchestrate)
I Workflows sono sequenze di comandi predefiniti attivabili con `/` per standardizzare processi complessi.

**Esempio:** Il Workflow `/init-task-module` crea un nuovo modulo FastAPI seguendo tutte le Rules.

**Attivazione:** L'utente invoca con `/init-task-module {module_name}`.

## Accountability & Artifacts

Ogni azione dell'agente genera **Artifacts** (prove tangibili):

- **Decision Logs** (`docs/audit/decision-logs-*.json`): Registrano il "perché" di ogni scelta
- **Test Reports** (`docs/audit/test-report-*.log`): Provano che il codice funziona
- **PR_EXPLAINER.md** (`docs/audit/PR-{task_id}/PR_EXPLAINER.md`): Sintesi critica per il revisore

## Workflow Tipico

```
1. Utente: "/init-task-module task"
   ↓
2. Agente legge le Rules (async-standard, pydantic-v2-standard, accountability-policy)
   ↓
3. Agente crea schema, router, service, test
   ↓
4. Agente esegue la Skill api-tester
   ↓
5. Agente genera Decision Logs e PR_EXPLAINER.md
   ↓
6. Utente legge il PR_EXPLAINER prima di leggere il codice
   ↓
7. Code review efficiente e focalizzata
```

## Benefici

| Aspetto | Beneficio |
|---------|-----------|
| **Qualità** | 60-70% riduzione della varianza nel codice |
| **Velocità** | 30-40% aumento del throughput |
| **Trasparenza** | 100% tracciabilità delle decisioni |
| **Sicurezza** | Zero incidenti di esfiltrazione dati |
| **Onboarding** | 50% tempo ridotto per nuovi developer |
| **Code Review** | 40% tempo ridotto grazie al PR_EXPLAINER |

## Prossimi Passi

1. **Leggi le Rules:** Comprendi i vincoli e gli obblighi
2. **Esplora le Skills:** Vedi cosa l'agente può fare automaticamente
3. **Prova i Workflows:** Invoca `/init-task-module` per creare il primo modulo
4. **Osserva gli Artifacts:** Leggi i Decision Logs e il PR_EXPLAINER
5. **Itera:** Aggiungi nuove Rules, Skills e Workflows man mano che il progetto evolve

## Supporto

Per domande o suggerimenti sulla governance agentica, consulta la guida principale in `docs/GOVERNANCE_GUIDE.md`.
