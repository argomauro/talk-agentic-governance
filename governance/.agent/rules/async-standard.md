# Rule: Async Standard per FastAPI

## Principio
Tutti gli endpoint e le operazioni I/O devono essere asincrone per garantire la scalabilità e la performance dell'applicazione.

## Specifiche Tecniche

### Endpoint FastAPI
- **Firma:** Usa sempre `async def` per le rotte FastAPI
- **Vietato:** `def` (sincrono) per endpoint che eseguono operazioni I/O
- **Eccezione:** Solo funzioni di utility pure (calcoli, trasformazioni senza I/O) possono essere sincrone

### Operazioni I/O
- **Database:** Usa driver async (es. `asyncpg`, `motor` per MongoDB)
- **HTTP Client:** Usa `httpx.AsyncClient` al posto di `requests`
- **File System:** Usa `aiofiles` per operazioni asincrone su file
- **Vietato:** `time.sleep()` - usa `asyncio.sleep()` al suo posto

### Esempio Corretto
```python
# ✅ Corretto
@app.get("/tasks/{task_id}")
async def get_task(task_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Task).where(Task.id == task_id))
    return result.scalar_one_or_none()

# ❌ Sbagliato
@app.get("/tasks/{task_id}")
def get_task(task_id: int):  # Non async!
    return db.query(Task).filter(Task.id == task_id).first()
```

## Attivazione
- **Tipo:** Always On
- **Applicazione:** Tutti i file in `app/routers/*.py` e `app/services/*.py`

## Benefici
- Scalabilità: Gestione efficiente di migliaia di connessioni concorrenti
- Performance: Non blocca il thread durante operazioni I/O
- Coerenza: Standardizza il pattern asincrono in tutta l'applicazione

## Audit
Questa Rule viene validata dalla Skill `api-tester` che esegue test di carico e verifica che nessun endpoint blocchi il loop di eventi.
