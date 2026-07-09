"""
FastAPI application entrypoint.

Run with:
    uvicorn app.main:app --reload --port 8000
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import Base, engine
from app.routers import hcp, interactions, ai_agent

# Create tables if they don't exist yet (for local/dev use;
# use Alembic migrations in a real production rollout).
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-First CRM · HCP Module API",
    description="Backend for the HCP Log Interaction screen with a LangGraph AI assistant.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(hcp.router)
app.include_router(interactions.router)
app.include_router(ai_agent.router)


@app.get("/api/health", tags=["Health"])
def health_check():
    return {"status": "ok"}
