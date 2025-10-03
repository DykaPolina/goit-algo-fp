"""
Logging utilities for CLI application.
"""

import logging
import sys
from typing import Optional

from ..core.config import Config


def setup_logger(
    name: str,
    level: str = "INFO",
    format_string: Optional[str] = None,
    log_file: Optional[str] = None
) -> logging.Logger:
    """
    Setup a logger with specified configuration.
    
    Args:
        name: Logger name
        level: Logging level
        format_string: Log format string
        log_file: Optional log file path
        
    Returns:
        logging.Logger: Configured logger
    """
    logger = logging.getLogger(name)
    
    # Avoid duplicate handlers
    if logger.handlers:
        return logger
    
    # Set level
    logger.setLevel(getattr(logging, level.upper()))
    
    # Create formatter
    if format_string is None:
        format_string = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    formatter = logging.Formatter(format_string)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler (if specified)
    if log_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger


def get_logger(name: str, config: Optional[Config] = None) -> logging.Logger:
    """
    Get a logger with application configuration.
    
    Args:
        name: Logger name
        config: Configuration instance
        
    Returns:
        logging.Logger: Configured logger
    """
    if config is None:
        config = Config()
    
    return setup_logger(
        name=name,
        level=config.LOG_LEVEL,
        format_string=config.LOG_FORMAT,
        log_file=config.LOG_FILE
    )
