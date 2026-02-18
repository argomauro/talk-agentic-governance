"""
Task Manager API - Governance Agentica
Un'applicazione FastAPI che dimostra il framework di governance agentica
con Rules, Skills, Workflows e Artifacts.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Crea l'applicazione FastAPI
app = FastAPI(
    title="Task Manager API",
    description="API per la gestione dei task con governance agentica",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Configura CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
async def root():
    """Endpoint radice dell'API."""
    return {
        "message": "Task Manager API - Governance Agentica",
        "docs": "/docs",
        "governance": ".agent/README.md",
        "experiment": "EXPERIMENT_GUIDE.md",
    }

# Health check endpoint
@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy", "version": "1.0.0"}

# Governance info endpoint
@app.get("/governance")
async def governance_info():
    """Informazioni sul framework di governance agentica."""
    return {
        "framework": "Governance Agentica",
        "rules": [
            "async-standard",
            "pydantic-v2-standard",
            "accountability-policy",
        ],
        "skills": [
            "api-tester",
        ],
        "workflows": [
            "/init-task-module",
            "/prepare-pr-audit",
        ],
        "docs": ".agent/README.md",
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
