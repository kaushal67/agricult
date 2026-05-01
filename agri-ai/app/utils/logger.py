"""
Logging configuration for AgriMind system.
"""
import logging
import sys
from app.config import config

def _configure_console_streams() -> None:
    """Prefer UTF-8 console output when the current stream supports it."""
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass

def setup_logger(name: str) -> logging.Logger:
    """
    Configure logger with appropriate handlers and formatters.
    
    Args:
        name: Logger name (usually __name__)
    
    Returns:
        Configured logger instance
    """
    _configure_console_streams()
    logger = logging.getLogger(name)
    
    # Set log level
    log_level = getattr(logging, config.LOG_LEVEL.upper(), logging.INFO)
    logger.setLevel(log_level)
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)
    
    # File handler
    file_handler = logging.FileHandler('agrimind.log', encoding='utf-8')
    file_handler.setLevel(log_level)
    file_handler.setFormatter(formatter)
    
    # Add handlers
    if not logger.handlers:  # Prevent duplicate handlers
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
    
    return logger

# Create root logger
logger = setup_logger("agrimind")
