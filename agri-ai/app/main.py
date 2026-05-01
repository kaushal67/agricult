"""
FastAPI main application for AgriMind.
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    # Allow `python main.py` from inside `app/` by exposing the project root.
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.config import config
from app.utils.logger import setup_logger
from app.routes import analysis, system

logger = setup_logger(__name__)

# Verify configuration on startup
try:
    config.validate()
except ValueError as e:
    logger.error(f"Configuration error: {e}")
    raise

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan management.
    """
    # Startup
    logger.info("Starting AgriMind application")
    logger.info(f"Debug mode: {config.DEBUG}")
    logger.info(f"LLM Model: {config.GROQ_MODEL}")
    
    # Initialize vector store
    from app.rag.vector_store import get_vector_store
    try:
        vector_store = get_vector_store()
        logger.info(f"Vector store initialized: {vector_store.get_stats()}")
    except Exception as e:
        logger.error(f"Error initializing vector store: {e}")
    
    yield
    
    # Shutdown
    logger.info("Shutting down AgriMind application")

# Create FastAPI app
app = FastAPI(
    title="AgriMind - Autonomous Farming Intelligence System",
    description="AI-powered agricultural decision support system using CrewAI + Groq + FAISS",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(system.router)
app.include_router(analysis.router)

# Additional middleware for logging
@app.middleware("http")
async def log_requests(request, call_next):
    """Log all HTTP requests."""
    logger.debug(f"{request.method} {request.url.path}")
    response = await call_next(request)
    logger.debug(f"Response status: {response.status_code}")
    return response

if __name__ == "__main__":
    import uvicorn
    logger.info(f"Starting server on {config.API_HOST}:{config.API_PORT}")
    uvicorn.run(
        "app.main:app",
        host=config.API_HOST,
        port=config.API_PORT,
        reload=config.DEBUG
    )
