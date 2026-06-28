import logging
import sys
from datetime import datetime

class CustomFormatter(logging.Formatter):
    """Custom log formatter to inject clean timestamps and structured tags."""
    
    # Text colors for better visibility in production terminals/containers
    grey = "\x1b[38;20m"
    yellow = "\x1b[33;20m"
    red = "\x1b[31;20m"
    bold_red = "\x1b[31;1m"
    reset = "\x1b[0m"
    
    log_format = "[%(asctime)s] [%(levelname)s] (%(filename)s:%(lineno)d) -> %(message)s"

    FORMATS = {
        logging.DEBUG: grey + log_format + reset,
        logging.INFO: grey + log_format + reset,
        logging.WARNING: yellow + log_format + reset,
        logging.ERROR: red + log_format + reset,
        logging.CRITICAL: bold_red + log_format + reset
    }

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt, datefmt="%Y-%m-%d %H:%M:%S")
        return formatter.format(record)


def setup_production_logger() -> logging.Logger:
    """Configures and returns a unified enterprise logger instance."""
    logger = logging.getLogger("ProductionAgentLogger")
    
    # Prevent duplicate handlers if loggers are called multiple times
    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)

    # Console Handler for streaming logs to stdout/containers
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(CustomFormatter())

    logger.addHandler(console_handler)
    return logger

# Globally accessible logger instance
logger = setup_production_logger()