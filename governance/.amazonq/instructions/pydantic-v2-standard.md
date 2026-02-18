# Pydantic V2 Standard

## Context
Amazon Q Developer deve applicare questa istruzione quando lavora su file in `app/schemas/`

## Principio

Tutti i modelli di dati devono utilizzare esclusivamente la sintassi di Pydantic V2 per garantire coerenza e sfruttare i miglioramenti di performance e validazione.

## Sintassi Obbligatoria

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
```

### Esempio Sbagliato (Pydantic V1)

```python
# ❌ NON usare questa sintassi
class TaskCreate(BaseModel):
    title: str

    class Config:
        str_strip_whitespace = True

    @validator('title')
    def title_must_not_be_empty(cls, v):
        ...
```

## Struttura dei Modelli

- **Request Models:** Suffisso `Create`, `Update` (es. `TaskCreate`, `TaskUpdate`)
- **Response Models:** Suffisso `Response` (es. `TaskResponse`)
- **Database Models:** Suffisso `Model` (es. `TaskModel`)

## Vietato

- ❌ `from pydantic.v1 import BaseModel`
- ❌ `parse_obj()` - usa `model_validate()`
- ❌ `dict()` - usa `model_dump()`
- ❌ `json()` - usa `model_dump_json()`
- ❌ `class Config:` - usa `model_config = ConfigDict(...)`
- ❌ `orm_mode = True` - usa `from_attributes=True`

## Benefici

- **Performance:** Validazione più veloce e ottimizzata
- **Type Safety:** Migliore integrazione con type checkers
- **Manutenibilità:** Sintassi moderna e coerente con l'ecosistema FastAPI

## Enforcement

Questa istruzione deve essere applicata quando Amazon Q genera o modifica:
- File in `app/schemas/*.py`
- Qualsiasi file che definisca modelli Pydantic
- Validazioni di dati nelle API
