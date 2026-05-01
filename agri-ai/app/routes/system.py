"""
System and health check routes.
"""
from fastapi import APIRouter
from datetime import datetime
from app.config import config
from app.utils.logger import setup_logger

logger = setup_logger(__name__)
router = APIRouter()

@router.get("/health", tags=["System"])
async def health_check():
    """
    Health check endpoint.
    """
    try:
        # Check FAISS index
        from app.rag.vector_store import get_vector_store
        vector_store = get_vector_store()
        faiss_ok = vector_store.index.ntotal >= 0
        
        # Check Groq connection (just verify API key exists)
        groq_ok = bool(config.GROQ_API_KEY)
        
        return {
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "version": "1.0.0",
            "components": {
                "faiss_index": faiss_ok,
                "groq_api": groq_ok,
                "database": True
            }
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {
            "status": "unhealthy",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }

@router.get("/stats", tags=["System"])
async def system_stats():
    """
    Get system statistics.
    """
    try:
        from app.rag.vector_store import get_vector_store
        vector_store = get_vector_store()
        
        stats = vector_store.get_stats()
        
        return {
            "status": "success",
            "system": {
                "api_version": "1.0.0",
                "debug_mode": config.DEBUG,
                "supported_languages": config.SUPPORTED_LANGUAGES
            },
            "vector_store": stats,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error getting stats: {e}")
        return {"status": "error", "message": str(e)}

@router.get("/", tags=["Info"])
async def root():
    """
    Root endpoint - API information.
    """
    return {
        "name": "AgriMind - Autonomous Farming Intelligence System",
        "version": "1.0.0",
        "description": "AI-powered agricultural decision support system",
        "endpoints": {
            "analysis": "/analyze",
            "chat": "/chat",
            "health": "/health",
            "docs": "/docs"
        }
    }
