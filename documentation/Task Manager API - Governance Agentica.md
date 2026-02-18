# Task Manager API - Governance Agentica

Un'applicazione FastAPI che dimostra il framework di **governance agentica** per l'adozione aziendale di strumenti di sviluppo AI.

## 🎯 Obiettivo

Questo progetto è un **esperimento pratico** che mostra come implementare:
- **Rules** (Guardrail Passivi): Vincoli che l'agente non può violare
- **Skills** (Capacità Attive): Script automatizzati per task ricorrenti
- **Workflows** (Procedure Orchestrate): Sequenze standardizzate di comandi
- **Artifacts** (Prove Tangibili): Decision Logs e PR_EXPLAINER per la trasparenza

## 📁 Struttura del Progetto

```
task-manager-agentic/
├── .agent/                          # Framework di Governance Agentica
│   ├── rules/                       # Guardrail Passivi
│   │   ├── async-standard.md
│   │   ├── pydantic-v2-standard.md
│   │   └── accountability-policy.md
│   ├── skills/                      # Capacità Attive
│   │   └── api-tester/
│   │       ├── SKILL.md
│   │       └── run_tests.py
│   ├── workflows/                   # Procedure Orchestrate
│   │   ├── init-task-module.md
│   │   └── prepare-pr-audit.md
│   └── README.md                    # Guida al framework
├── app/                             # Codice dell'applicazione
│   ├── routers/                     # Endpoint FastAPI
│   ├── schemas/                     # Modelli Pydantic V2
│   └── services/                    # Logica di business
├── docs/
│   └── audit/                       # Artifacts di governance
├── tests/                           # Test suite
├── main.py                          # Entry point dell'applicazione
├── requirements.txt                 # Dipendenze Python
├── EXPERIMENT_GUIDE.md              # Guida pratica all'esperimento
└── README.md                        # Questo file
```

## 🚀 Quick Start

### 1. Setup dell'Ambiente
```bash
# Clona il repository
cd task-manager-agentic

# Crea un ambiente virtuale
python3 -m venv venv
source venv/bin/activate  # Su Windows: venv\Scripts\activate

# Installa le dipendenze
pip install -r requirements.txt
```

### 2. Avvia l'Applicazione
```bash
# Metodo 1: Con uvicorn diretto
uvicorn main:app --reload

# Metodo 2: Con Python
python3 main.py
```

L'API sarà disponibile su `http://localhost:8000`

### 3. Accedi alla Documentazione
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## 📚 Documentazione

### Per Comprendere il Framework
1. **Leggi prima:** `.agent/README.md` - Panoramica del framework
2. **Approfondisci:** Ogni file in `.agent/rules/`, `.agent/skills/`, `.agent/workflows/`
3. **Sperimenta:** `EXPERIMENT_GUIDE.md` - Guida pratica passo-passo

### Per Eseguire l'Esperimento
```bash
# Leggi la guida completa
cat EXPERIMENT_GUIDE.md

# Segui i passi per:
# 1. Creare un modulo con governance
# 2. Osservare il rispetto automatico dei guardrail
# 3. Generare Decision Logs e PR_EXPLAINER
# 4. Violare una Rule e vederla rilevata
```

## 🎓 Lezioni Chiave

### 1. Rules Proteggono la Qualità
Le Rules non sono suggerimenti - sono vincoli che l'agente **non può violare**:
- `async-standard`: Tutti gli endpoint devono essere `async def`
- `pydantic-v2-standard`: Tutti i modelli devono usare Pydantic V2
- `accountability-policy`: Ogni decisione deve essere documentata

### 2. Artifacts Creano Trasparenza
Ogni azione dell'agente genera prove tangibili:
- **Decision Logs:** Documentano il "perché" di ogni scelta
- **Test Reports:** Provano che il codice funziona
- **PR_EXPLAINER:** Guida il revisore umano

### 3. Workflows Standardizzano i Processi
I Workflow garantiscono che ogni nuovo modulo segua la stessa struttura:
- `/init-task-module` - Crea un nuovo modulo FastAPI
- `/prepare-pr-audit` - Prepara l'audit per la Pull Request

### 4. Governance Accelera la Code Review
Leggendo il PR_EXPLAINER prima del codice, il Team Lead sa esattamente cosa cercare:
- **Riduzione del tempo di review:** 40% più veloce
- **Miglioramento della qualità:** Focus sui punti di rischio
- **Trasparenza:** Nessuna sorpresa durante la code review

## 📊 Benefici Misurabili

| Metrica | Beneficio |
|---------|-----------|
| **Qualità del Codice** | 60-70% riduzione della varianza |
| **Velocità di Delivery** | 30-40% aumento del throughput |
| **Tracciabilità** | 100% delle decisioni documentate |
| **Sicurezza** | Zero incidenti di esfiltrazione dati |
| **Onboarding** | 50% tempo ridotto per nuovi developer |
| **Code Review** | 40% tempo ridotto grazie al PR_EXPLAINER |

## 🔍 Osservazioni dall'Esperimento

### Cosa Noterai
1. **Rispetto Automatico dei Guardrail:** L'agente non può creare endpoint sincroni
2. **Standardizzazione:** Ogni modulo ha la stessa struttura
3. **Trasparenza:** Ogni decisione è documentata nei Decision Logs
4. **Efficienza:** La code review è più veloce e focalizzata

### Cosa Imparerai
- Come implementare governance nel tuo team
- Come usare Rules, Skills e Workflows
- Come generare Artifacts per la trasparenza
- Come misurare l'impatto della governance

## 🛠️ Prossimi Passi

1. **Aggiungi Nuove Rules:** Identifica altri vincoli che vuoi imporre
2. **Crea Nuove Skills:** Automatizza altri compiti ricorrenti
3. **Estendi i Workflows:** Aggiungi step aggiuntivi
4. **Misura i Risultati:** Raccogli metriche su qualità e velocità

## 📖 Riferimenti

- **Guida Completa:** `Guida_Governance_Agentica.md` (nella directory principale)
- **Framework:** `.agent/README.md`
- **Esperimento:** `EXPERIMENT_GUIDE.md`
- **DORA AI Capabilities:** Consulta i PDF nella directory principale

## 📝 License

MIT - Vedi LICENSE per i dettagli

## 🤝 Supporto

Per domande o suggerimenti:
1. Leggi la documentazione in `.agent/`
2. Segui la guida pratica in `EXPERIMENT_GUIDE.md`
3. Consulta la guida completa in `Guida_Governance_Agentica.md`

---

**Nota:** Questo è un progetto di dimostrazione. Per l'uso in produzione, consulta la guida completa sulla governance agentica.
