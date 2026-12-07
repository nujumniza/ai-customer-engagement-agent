
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import settings
from app.database import Base, engine
from app.models import Conversation, Message
from app.api.chat import router as chat_router

from app.api.knowledge import router as knowledge_router
from app.api.enquiries import router as enquiries_router
from app.api.agent import router as agent_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
)
app.include_router(chat_router)
app.include_router(knowledge_router)
app.include_router(enquiries_router)
app.include_router(agent_router)
@app.get("/")
async def root():
    return {
        "message": "Welcome to AI Customer Engagement Agent",
        "version": settings.app_version,
        "environment": settings.environment,
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "ai-customer-engagement-backend",
    }
