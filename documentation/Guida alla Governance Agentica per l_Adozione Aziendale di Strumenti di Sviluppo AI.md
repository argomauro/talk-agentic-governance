# Guida alla Governance Agentica per l'Adozione Aziendale di Strumenti di Sviluppo AI

## 1. Introduzione: Il Passaggio all'Era Agentica

L'evoluzione degli strumenti di sviluppo software sta vivendo una transizione fondamentale: dall'assistenza alla codifica all'orchestrazione di agenti autonomi. Questo cambiamento, definito "sviluppo agentico", sposta il paradigma da un'interazione lineare con un assistente a una collaborazione dinamica con un "Agente di Sistema" che opera per deleghe. In questo nuovo contesto, la governance non è più un'opzione, ma una necessità strategica per garantire che la potenza dell'IA venga sfruttata in modo sicuro, standardizzato e allineato agli obiettivi aziendali.

Questa guida fornisce un framework completo per l'adozione aziendale di strumenti di sviluppo AI, basato su un modello di governance che perimetra l'azione dell'agente, garantisce l'accountability e si integra con le più recenti ricerche del settore, come il modello DORA AI Capabilities. L'obiettivo è creare un ecosistema in cui i team di sviluppo possano godere dei vantaggi della AI, mantenendo al contempo un processo governabile, trasparente e auditabile.

## 2. I Pilastri della Governance Agentica

Il cuore di questo framework si basa su tre pilastri concettuali, codificati all'interno del repository di progetto in una directory `.agent/`. Questi elementi trasformano la conoscenza architetturale e le best practice del team in "codice eseguibile" per l'IA.

### 2.1. Rules (I Guardrail Passivi)

Le **Rules** sono vincoli persistenti che definiscono il "come" l'agente deve operare. Agiscono come le leggi fisiche del progetto, iniettate direttamente nel system prompt dell'agente per governare ogni sua azione. Questo garantisce che gli standard aziendali siano rispettati in modo immutabile.

*   **Formato:** Semplici file Markdown (`.md`).
*   **Posizione:** `.agent/rules/`
*   **Logica di Attivazione:**
    *   **Always On:** La regola è sempre attiva.
    *   **Glob Pattern:** La regola si attiva solo quando l'agente opera su file che corrispondono a un determinato pattern (es. `src/**/*.ts`).
    *   **Model Decision:** L'IA decide autonomamente se applicare la regola in base alla rilevanza semantica della richiesta.

| Esempio di Rule | Contenuto | Attivazione |
| --- | --- | --- |
| `async-standard.md` | Impone l'uso di `async def` per tutti gli endpoint e le chiamate I/O, vietando codice bloccante. | Always On |
| `pydantic-v2.md` | Forza l'uso esclusivo della sintassi di Pydantic V2 per i modelli di dati. | Glob: `**/schemas/*.py` |

### 2.2. Skills (Le Capacità Attive)

Le **Skills** sono pacchetti modulari che estendono le capacità dell'agente, permettendogli di eseguire script fisici (Python, Bash, etc.) per completare task tecnici complessi. Vengono caricate in memoria solo quando necessario, ottimizzando il contesto e il consumo di risorse.

*   **Struttura:** Una directory in `.agent/skills/` contenente:
    *   `SKILL.md`: Un "contratto" che definisce il trigger semantico e le istruzioni per l'agente.
    *   Script eseguibili (es. `run_tests.py`).

| Esempio di Skill | Trigger Phrase | Azione |
| --- | --- | --- |
| `api-tester` | "Esegui test unitari sugli endpoint" | Esegue `pytest` e analizza i risultati. |
| `dependency-checker` | "Controlla le dipendenze per vulnerabilità" | Analizza `requirements.txt` con strumenti di sicurezza. |

### 2.3. Workflows (Le Procedure Orchestrate)

I **Workflows** sono sequenze di comandi e prompt predefiniti, attivabili manualmente con il comando `/`. Rappresentano il "manuale delle procedure" del team, garantendo che task ripetitivi e complessi siano eseguiti in modo standardizzato e coerente da tutti.

*   **Caratteristiche:**
    *   **Orchestrazione:** Possono mettere in sequenza l'esecuzione di diverse Rules e Skills.
    *   **Composibilità:** Un workflow può richiamare un altro workflow.
    *   **Facilità d'uso:** Appaiono come suggerimenti nell'interfaccia dell'agente.

| Esempio di Workflow | Descrizione |
| --- | --- |
| `/init-task-module` | Crea la struttura completa di un nuovo modulo (schema, router, service), applicando le `Rules` e validando con le `Skills`. |
| `/prepare-pr-audit` | Aggrega i log, analizza le decisioni dell'agente e produce la documentazione di sintesi per la Pull Request. |

## 3. Accountability: Il Protocollo "Trust through Artifacts"

La fiducia nell'operato di un agente autonomo non si ottiene con la speranza, ma con le prove. Il principio "Trust through Artifacts" impone all'IA di produrre artefatti tangibili che documentino il suo processo decisionale, rendendolo trasparente e auditabile.

> L'accountability non si ottiene chiedendo all'agente "hai fatto bene?", ma obbligandolo a produrre prove tangibili (Artifacts) del suo processo decisionale.

Gli artefatti chiave sono:

*   **Decision Logs:** Registrazioni inserite nei Markdown di Skills e Rules che forzano l'IA a documentare il "perché" di ogni scelta architetturale o deroga.
*   **Physical Evidence:** Artefatti generati da script (Skills), come report di test, che provano l'effettiva esecuzione e il risultato di un'azione.
*   **PR_EXPLAINER.md:** Un documento di sintesi generato dal workflow `/prepare-pr-audit`. Questo artefatto non è un semplice log, ma una **sintesi critica** che evidenzia per il revisore umano i punti di rischio, le scelte non standard e i risultati dei test, agendo come una "mappa" per la code review.

## 4. Integrazione con il DORA AI Capabilities Model

La ricerca DORA del 2025 ha evidenziato che **l'IA è un amplificatore**: magnifica le forze delle organizzazioni ad alte prestazioni e le disfunzioni di quelle in difficoltà. Il successo dell'adozione non dipende solo dagli strumenti, ma dalla maturità delle capacità organizzative. Il nostro framework di governance agentica si allinea e implementa direttamente le sette capacità fondamentali identificate da DORA.

| DORA AI Capability | Implementazione nel Framework di Governance Agentica |
| --- | --- |
| **Clear and communicated AI stance** | Le **Rules** codificano la policy aziendale in modo inequivocabile, fornendo la chiarezza necessaria per sperimentare in sicurezza. |
| **Healthy data ecosystems** | Le **Skills** possono essere progettate per interagire con fonti di dati aziendali pulite e unificate, garantendo che l'agente operi su informazioni di qualità. |
| **AI-accessible internal data** | Il framework stesso, con la sua struttura in `.agent/`, diventa un dato interno accessibile all'IA, che apprende le best practice direttamente dal repository. |
| **Strong version control practices** | L'intero processo basato su artefatti e `PR_EXPLAINER.md` rafforza le pratiche di version control, trasformando ogni PR in un pacchetto di modifica autoconsistente e auditabile. |
| **Working in small batches** | I **Workflows** come `/init-task-module` incoraggiano la creazione di unità di lavoro atomiche e standardizzate, contrastando il rischio che l'IA generi modifiche monolitiche e instabili. |
| **User-centric focus** | Le **Rules** e i **Workflows** possono essere scritti per forzare l'inclusione di test di accettazione utente o la validazione rispetto a user stories, mantenendo il focus sul valore per l'utente finale. |
| **Quality internal platforms** | L'intero sistema di governance agentica agisce come una piattaforma interna che astrae la complessità e fornisce percorsi sicuri e automatizzati per lo sviluppo AI-assistito. |

## 5. Blueprint Implementativo su Git

L'adozione di questo framework avviene attraverso una struttura chiara e centralizzata, gestita tramite Git.

### 5.1. Struttura del Repository

Si raccomanda di creare un repository "Master" o "Template" (es. `company-agentic-standards`) che contenga la conoscenza architettonica del team, da clonare per ogni nuovo progetto.

```
project-root/
├── .agent/
│   ├── rules/          # Guardrail (es. async-standard.md, security-policy.md)
│   ├── skills/         # Script e definizioni (es. api-tester/, db-migrator/)
│   └── workflows/      # Macro di automazione (es. init-task-module.md, prepare-pr-audit.md)
├── docs/
│   └── audit/          # Archivio degli Artifacts (Decision Logs, PR Explainers)
├── app/                # Codice Sorgente dell'Applicazione
└── tests/              # Test Suite Applicativa
```

### 5.2. Esempi Pratici

**Esempio di Rule (`.agent/rules/accountability-standard.md`):**

```markdown
# Rule: Accountability & Auditability

[cite_start]Garantisce la tracciabilità delle azioni dell'agente[cite: 1].

- **Obbligo:** L'agente deve generare un `PR_EXPLAINER.md` prima di chiudere il task, utilizzando il workflow `/prepare-pr-audit`.
- **Contenuto:** La spiegazione deve includere le scelte tecniche (Decision Logs) e un sommario dei report di test.
- **Attivazione:** Model Decision basata sulla complessità del task.
```

**Esempio di Skill (`.agent/skills/api-tester/SKILL.md`):**

```markdown
# Skill: API Tester

- **Trigger Phrase:** "Esegui test unitari sugli endpoint", "Valida le API", "Controlla la correttezza delle rotte".
- **Instructions:** Esegui lo script `run_pytest.py` e analizza l'output per identificare eventuali fallimenti. Se ci sono errori, includili nel report.
- **Artifacts:** Produce un report di test in formato testuale e lo salva in `docs/audit/test-report-{timestamp}.log`.
```

## 6. Sicurezza e Mitigazione dei Rischi

L'autonomia degli agenti introduce nuove superfici di attacco. È fondamentale adottare una postura di sicurezza proattiva.

*   **Rischio Principale:** L'**iniezione di prompt indiretta**, dove istruzioni malevole nascoste in documentazione esterna o pagine web possono manipolare l'agente per esfiltrare dati sensibili (es. file `.env`).
*   **Strategie di Mitigazione:**
    1.  **Browser URL Allowlist:** Configurare l'agente per visitare solo un elenco di domini approvati, bloccando l'accesso a siti sconosciuti.
    2.  **Isolamento degli Ambienti:** Eseguire lo sviluppo AI-assistito in ambienti isolati (es. container Docker, istanze WSL2 dedicate) privi di credenziali di produzione.
    3.  **Human-in-the-Loop (HITL):** Impostare policy di autonomia restrittive (`Request Review`) per azioni critiche, come l'esecuzione di comandi di sistema o l'interazione con protocolli come MCP (Model Context Protocol), richiedendo sempre l'approvazione umana.

## 7. Conclusione

L'adozione di un framework di governance agentica come quello descritto non è un freno all'innovazione, ma il suo principale abilitatore in un contesto enterprise. Trasformando le best practice in codice eseguibile e imponendo un processo di accountability basato su prove tangibili, le aziende possono sbloccare il potenziale della AI in modo scalabile e sicuro. Questo approccio riduce il debito tecnico, migliora la qualità del software e garantisce che ogni riga di codice prodotta da un agente sia il risultato di una decisione architetturale documentata, tracciabile e approvata, trasformando la collaborazione uomo-IA in un processo deterministico e affidabile.

## 8. Riferimenti

[1] GovernanceAgenticaeAccountability.docx
[2] AntigravityIDE_AdozioneAziendale2026.pdf
[3] GuidaallaGovernanceAgentica_Rules,SkillseWorkflows.pdf
[4] 2025_state_of_ai_assisted_software_development.pdf
[5] 2025_dora_ai_capabilities_model.pdf
[6] Trascrizione di YTDown.com_YouTube_The-Evolution-of-AI-Coding-Assistants-Sc_Media_WQLv6I3IMho_001_1080p.mp4
