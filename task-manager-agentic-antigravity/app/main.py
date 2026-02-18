from fastapi import FastAPI
from app.routers import task

app = FastAPI(title="Task Manager API")

app.include_router(task.router)

@app.get("/")
async def root():
    return {"message": "Welcome to Task Manager API"}
