# 🔄 Comparazione Cross-IDE: Governance Agentica

Questo documento fornisce una comparazione completa dell'implementazione della Governance Agentica tra i tre principali IDE con supporto AI:

- **Cursor** (AI Code Editor)
- **Antigravity** (Windsurf/Codeium)
- **Amazon Q Developer** (AWS)

## 📊 Tabella di Mappatura

| Concetto | Antigravity | Cursor | Amazon Q Developer |
|----------|-------------|--------|-------------------|
| **Directory principale** | `.agent/` | `.cursor/` | `.amazonq/` |
| **Guardrail Passivi** | Rules | Rules | Instructions |
| **Procedure Orchestrate** | Workflows | Commands | Commands |
| **Capacità Specializzate** | Skills | Skills | Capabilities |
| **Formato Rules** | `.md` | `.mdc` (con frontmatter) | `.md` |
| **Attivazione Rules** | Always On / Glob / Model Decision | `alwaysApply` / `globs` | Context-based |
| **Formato Workflows** | Plain `.md` | Plain `.md` | Plain `.md` |
| **Formato Skills** | `SKILL.md` + scripts | `SKILL.md` + scripts + frontmatter | `CAPABILITY.md` + scripts |

## 🏗️ Struttura delle Directory

### Antigravity (Windsurf/Codeium)

```
.agent/
├── rules/                      # Guardrail Passivi
│   ├── async-standard.md
│   ├── pydantic-v2-standard.md
│   └── accountability-policy.md
├── workflows/                  # Procedure Orchestrate
│   ├── init-task-module.md
│   └── prepare-pr-audit.md
├── skills/                     # Capacità Specializzate
│   └── api-tester/
│       ├── SKILL.md
│       └── run_tests.py
└── README.md
```

### Cursor

```
.cursor/
├── rules/                      # Guardrail Passivi
│   ├── async-standard.mdc     # Con frontmatter YAML
│   ├── pydantic-v2-standard.mdc
│   └── accountability-policy.mdc
├── commands/                   # Procedure Orchestrate
│   ├── init-task-module.md
│   └── prepare-pr-audit.md
├── skills/                     # Capacità Specializzate
│   └── api-tester/
│       ├── SKILL.md           # Con frontmatter YAML
│       ├── scripts/
│       │   └── run_tests.py
│       └── references/
│           └── TESTING_GUIDE.md
└── README.md
```

### Amazon Q Developer

```
.amazonq/
├── instructions/               # Guardrail Passivi
│   ├── async-standard.md
│   ├── pydantic-v2-standard.md
│   └── accountability-policy.md
├── commands/                   # Procedure Orchestrate
│   ├── init-task-module.md
│   └── prepare-pr-audit.md
├── capabilities/               # Capacità Specializzate
│   └── api-tester/
│       ├── CAPABILITY.md
│       └── scripts/
│           └── run_tests.py
└── README.md
```

## 📝 Formato dei File

### Rules / Instructions

#### Antigravity
```markdown
# Rule: Async Standard per FastAPI

## Principio
Tutti gli endpoint devono essere async

## Attivazione
- **Tipo:** Always On
- **Applicazione:** Tutti i file in `app/routers/*.py`
```

#### Cursor
```markdown
---
description: "Async Standard - Tutti gli endpoint FastAPI devono essere async"
alwaysApply: true
globs: ["app/routers/*.py", "app/services/*.py"]
---

# Async Standard per FastAPI

## Principio
Tutti gli endpoint devono essere async
```

#### Amazon Q Developer
```markdown
# Async Standard per FastAPI

## Context
Amazon Q Developer deve applicare questa istruzione quando lavora su file in `app/routers/` e `app/services/`

## Principio
Tutti gli endpoint devono essere async

## Enforcement
Questa istruzione deve essere applicata **sempre** quando Amazon Q genera codice in:
- `app/routers/*.py`
- `app/services/*.py`
```

### Workflows / Commands

#### Antigravity
```markdown
# Workflow: /init-task-module

## Descrizione
Automatizza la creazione di un nuovo modulo FastAPI

## Invocazione
/init-task-module {module_name} {description}
```

#### Cursor
```markdown
# Init Task Module

Create a new FastAPI module with full governance compliance.

## Usage
/init-task-module <module_name> <description>
```

#### Amazon Q Developer
```markdown
# Command: Init Task Module

## Purpose
Create a new FastAPI module with full governance compliance

## Usage
@workspace /init-task-module <module_name> <description>
```

### Skills / Capabilities

#### Antigravity
```markdown
# Skill: API Tester

## Trigger Phrases
- "Esegui test unitari sugli endpoint"
- "Valida le API con pytest"

## Instructions
[Istruzioni dettagliate...]
```

#### Cursor
```markdown
---
name: api-tester
description: "Run tests and validate governance rules"
disable-model-invocation: false
---

# API Tester

## When to Use
- When testing code changes
- Before creating a pull request
```

#### Amazon Q Developer
```markdown
# Capability: API Tester

## Description
Advanced testing and governance validation capability

## When to Use
Use this capability when:
- Testing code changes
- Before creating a pull request

## Trigger Phrases
Amazon Q should activate this capability when users say:
- "Run tests"
- "Execute test suite"
```

## 🎯 Invocazione e Utilizzo

### Rules / Instructions

| IDE | Attivazione | Configurazione |
|-----|-------------|----------------|
| **Antigravity** | Automatica all'avvio | Legge tutti i `.md` in `.agent/rules/` |
| **Cursor** | Automatica in base a `alwaysApply` / `globs` | Settings → Rules |
| **Amazon Q** | Context-based | Configurazione workspace |

### Workflows / Commands

| IDE | Sintassi | Esempio |
|-----|----------|---------|
| **Antigravity** | `/command-name args` | `/init-task-module task "description"` |
| **Cursor** | `/command-name args` | `/init-task-module task "description"` |
| **Amazon Q** | `@workspace /command-name args` | `@workspace /init-task-module task "description"` |

### Skills / Capabilities

| IDE | Attivazione | Esempio |
|-----|-------------|---------|
| **Antigravity** | Trigger phrases automatico | "Esegui test unitari" |
| **Cursor** | Comando diretto o trigger phrases | `/api-tester` o "Run tests" |
| **Amazon Q** | Request esplicita | `@workspace Run the api-tester capability` |

## 🔧 Configurazione Specifica per IDE

### Antigravity (Windsurf)

**File di configurazione:** Non richiede configurazione aggiuntiva

**Caricamento:**
- Automatico dalla directory `.agent/`
- Rules sempre attive
- Workflows disponibili con `/`
- Skills attivate da trigger phrases

**Best Practice:**
- Usa nomi descrittivi per le Rules
- Documenta chiaramente i trigger phrases nelle Skills
- Mantieni i Workflows semplici e lineari

### Cursor

**File di configurazione:** Frontmatter YAML nei file `.mdc` e `SKILL.md`

**Caricamento:**
1. Settings → Rules
2. Verifica che le Rules siano caricate
3. Commands appaiono automaticamente con `/`
4. Skills caricate da `.cursor/skills/`

**Best Practice:**
- Usa `alwaysApply: true` per Rules critiche
- Usa `globs` per Rules specifiche per file
- Aggiungi `disable-model-invocation: false` nelle Skills
- Organizza references in sottodirectory

### Amazon Q Developer

**File di configurazione:** Configurazione workspace

**Caricamento:**
1. Aggiungi `.amazonq/` al workspace configuration
2. Instructions caricate automaticamente
3. Commands disponibili con `@workspace /`
4. Capabilities richieste esplicitamente

**Best Practice:**
- Usa sezioni "Context" e "Enforcement" nelle Instructions
- Specifica chiaramente quando Amazon Q deve applicare le rules
- Documenta i trigger phrases nelle Capabilities
- Fornisci esempi chiari di utilizzo

## 📊 Matrice di Confronto Funzionalità

| Funzionalità | Antigravity | Cursor | Amazon Q |
|--------------|-------------|--------|----------|
| **Rules automatiche** | ✅ Always On | ✅ alwaysApply | ✅ Context-based |
| **Rules condizionali** | ✅ Glob Pattern | ✅ globs | ✅ Enforcement section |
| **Commands slash** | ✅ `/command` | ✅ `/command` | ✅ `@workspace /command` |
| **Skills/Capabilities** | ✅ Trigger phrases | ✅ Frontmatter config | ✅ Explicit request |
| **Script execution** | ✅ Python/Bash | ✅ Python/Bash | ✅ Python/Bash |
| **Frontmatter YAML** | ❌ Non richiesto | ✅ Required | ❌ Non richiesto |
| **References folder** | ❌ Non standard | ✅ Standard | ❌ Non standard |
| **Workspace prefix** | ❌ Non richiesto | ❌ Non richiesto | ✅ `@workspace` |

## 🎨 Convenzioni di Naming

### Antigravity
- Rules: `{feature}-standard.md` (es. `async-standard.md`)
- Workflows: `{action}-{object}.md` (es. `init-task-module.md`)
- Skills: `{capability-name}/` (es. `api-tester/`)

### Cursor
- Rules: `{feature}-standard.mdc` (es. `async-standard.mdc`)
- Commands: `{action}-{object}.md` (es. `init-task-module.md`)
- Skills: `{capability-name}/` (es. `api-tester/`)

### Amazon Q Developer
- Instructions: `{feature}-standard.md` (es. `async-standard.md`)
- Commands: `{action}-{object}.md` (es. `init-task-module.md`)
- Capabilities: `{capability-name}/` (es. `api-tester/`)

## 🚀 Quick Start per IDE

### Antigravity (Windsurf)

```bash
# 1. La directory .agent/ è già presente
# 2. Antigravity carica automaticamente le Rules
# 3. Usa i Workflows
/init-task-module task "description"

# 4. Attiva Skills con trigger phrases
"Esegui test unitari sugli endpoint"
```

### Cursor

```bash
# 1. Verifica Rules in Settings → Rules
# 2. Usa i Commands
/init-task-module task "description"

# 3. Attiva Skills
/api-tester
# oppure
"Run tests and validate governance"
```

### Amazon Q Developer

```bash
# 1. Configura workspace con .amazonq/
# 2. Usa i Commands
@workspace /init-task-module task "description"

# 3. Attiva Capabilities
@workspace Run the api-tester capability
```

## 📈 Vantaggi della Struttura Unificata

### ✅ Portabilità
- **Stesso framework concettuale** su tutti e tre gli IDE
- **Facile migrazione** tra piattaforme
- **Team può usare diversi IDE** mantenendo la stessa governance

### ✅ Manutenibilità
- **Un'unica fonte di verità** per le regole di governance
- **Modifiche sincronizzate** tra gli IDE
- **Documentazione centralizzata**

### ✅ Onboarding
- **Curva di apprendimento ridotta** tra IDE diversi
- **Stesso mental model** per tutti gli sviluppatori
- **Best practices condivise**

### ✅ Audit e Compliance
- **Stessi artifacts** generati da tutti gli IDE
- **Tracciabilità uniforme**
- **PR_EXPLAINER consistente**

## 🔄 Sincronizzazione tra IDE

### Strategia Consigliata

1. **Repository Master di Governance**
   ```
   governance/
   ├── .agent/        # Antigravity
   ├── .cursor/       # Cursor
   └── .amazonq/      # Amazon Q
   ```

2. **Mantenimento Sincronizzato**
   - Quando modifichi una Rule, aggiornala in tutti e tre
   - Mantieni lo stesso contenuto, cambia solo il formato
   - Sincronizza Decision Logs e PR_EXPLAINER

3. **Script di Sincronizzazione** (opzionale)
   ```bash
   # sync-governance.sh
   # Copia e adatta le Rules tra gli IDE
   ```

## 📝 Esempio Completo: Creazione di un Modulo

### Antigravity

```
# Step 1: Crea modulo
/init-task-module task "Gestione task"

# Step 2: Implementa logica
[Antigravity genera il codice]

# Step 3: Valida
"Esegui test unitari sugli endpoint"

# Step 4: Prepara PR
/prepare-pr-audit
```

### Cursor

```
# Step 1: Crea modulo
/init-task-module task "Gestione task"

# Step 2: Implementa logica
[Cursor genera il codice]

# Step 3: Valida
/api-tester

# Step 4: Prepara PR
/prepare-pr-audit
```

### Amazon Q

```
# Step 1: Crea modulo
@workspace /init-task-module task "Gestione task"

# Step 2: Implementa logica
@workspace Implement the business logic in app/services/task_service.py

# Step 3: Valida
@workspace Run the api-tester capability

# Step 4: Prepara PR
@workspace /prepare-pr-audit
```

## 🎯 Risultato: Artifacts Identici

Indipendentemente dall'IDE usato, il risultato finale sarà:

```
app/
├── schemas/task.py         # Pydantic V2, identico
├── routers/task.py         # Async, identico
└── services/task_service.py # Async, identico

tests/
└── test_task.py            # Pytest, identico

docs/audit/
├── decision-logs-task.json # Formato identico
├── test-report-*.log       # Formato identico
├── htmlcov/                # Coverage identico
└── PR-task/
    └── PR_EXPLAINER.md     # Formato identico
```

## 📚 Risorse per IDE

### Antigravity (Windsurf)
- [Windsurf Documentation](https://codeium.com/windsurf)
- [Codeium Agent Documentation](https://codeium.com/docs)

### Cursor
- [Cursor Documentation](https://cursor.com/docs)
- [Cursor Rules Guide](https://cursor.com/docs/rules)

### Amazon Q Developer
- [Amazon Q Documentation](https://docs.aws.amazon.com/amazonq/)
- [Amazon Q Developer Guide](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/)

---

**Versione:** 1.0
**Data:** 2026-02-17
**Autore:** Governance Agentica Framework

## 🎉 Conclusione

Con questa struttura unificata, il tuo team può:

1. ✅ Usare **qualsiasi IDE** preferito
2. ✅ Mantenere la **stessa governance**
3. ✅ Generare **artifacts consistenti**
4. ✅ Facilitare **code review** e **audit**
5. ✅ Ridurre **onboarding time**
6. ✅ Garantire **qualità uniforme**

**Il framework è ora completo e pronto per l'adozione aziendale!** 🚀
