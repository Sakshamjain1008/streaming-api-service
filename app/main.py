
from fastapi import FastAPI

from app.api.routes import router
from app.core.logging import setup_logging
from app.core.config import settings

from app.core.database import Base, engine
from app.models.generation import Generation

# Create database tables
Base.metadata.create_all(bind=engine)

setup_logging(settings.log_level)

app = FastAPI(
    title=settings.app_name,
    description="A production-style backend API",
    version="1.0.0",
    debug=settings.debug
)


@app.get("/")
async def home():
    return {
        "message": f"Welcome to {settings.app_name}",
        "environment": settings.environment
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }


app.include_router(router)
