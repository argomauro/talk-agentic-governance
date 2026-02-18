# Rule: Pydantic V2 Standard

## Principio
Tutti i modelli di dati devono utilizzare esclusivamente la sintassi di Pydantic V2 per garantire coerenza e sfruttare i miglioramenti di performance e validazione.

## Specifiche Tecniche

### Sintassi Obbligatoria
- **Field Validation:** Usa `Field()` con `validation_alias` per i campi con alias
- **Model Config:** Usa `model_config = ConfigDict(...)` al posto di `class Config`
- **Validatori:** Usa `field_validator` e `model_validator` (non `@validator`)

### Esempio Corretto
```python
from pydantic import BaseModel, Field, field_validator, ConfigDict

class TaskCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(None, max_length=1000)
    priority: int = Field(default=1, ge=1, le=5)
    
    @field_validator('title')
    @classmethod
    def title_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v

# ❌ Sbagliato (Pydantic V1)
class TaskCreate(BaseModel):
    title: str
    
    class Config:
        str_strip_whitespace = True
    
    @validator('title')
    def title_must_not_be_empty(cls, v):
        ...
```

### Struttura dei Modelli
- **Request Models:** Suffisso `Create`, `Update` (es. `TaskCreate`, `TaskUpdate`)
- **Response Models:** Suffisso `Response` (es. `TaskResponse`)
- **Database Models:** Suffisso `Model` (es. `TaskModel`)

## Attivazione
- **Tipo:** Glob Pattern
- **Scope:** `app/schemas/*.py`
- **Applicazione:** Tutti i file di schema Pydantic

## Benefici
- Performance: Validazione più veloce e ottimizzata
- Type Safety: Migliore integrazione con type checkers
- Manutenibilità: Sintassi moderna e coerente con l'ecosistema FastAPI

## Audit
La Skill `schema-validator` analizza i file di schema per verificare la conformità a Pydantic V2.
