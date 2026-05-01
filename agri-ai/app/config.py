"""
Configuration management for AgriMind system.
"""
import os
from dotenv import load_dotenv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env", override=True)

class Config:
    # API Configuration
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", 8000))
    
    # Groq Configuration
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
    
    # HuggingFace Configuration
    HUGGINGFACE_MODEL = os.getenv("HUGGINGFACE_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

    # Weather API Configuration
    WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
    
    # FAISS Configuration
    FAISS_INDEX_PATH = os.getenv("FAISS_INDEX_PATH", "./data/faiss_index.index")
    DOCUMENTS_PATH = os.getenv("DOCUMENTS_PATH", "./data/documents")
    
    # Agent Configuration
    AGENT_MEMORY_SIZE = int(os.getenv("AGENT_MEMORY_SIZE", 10))
    AGENT_TIMEOUT = int(os.getenv("AGENT_TIMEOUT", 300))
    
    # Multilingual Support
    SUPPORTED_LANGUAGES = os.getenv("SUPPORTED_LANGUAGES", "en,hi").split(",")
    
    @staticmethod
    def validate():
        """Validate required configuration."""
        if not Config.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY environment variable not set")
        return True

# Global config instance
config = Config()
