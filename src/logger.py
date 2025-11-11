# src/logger.py
import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logger(name, log_file='bot.log', level=logging.INFO):
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler = RotatingFileHandler(log_file, maxBytes=500000, backupCount=3)
    handler.setFormatter(formatter)

    logger.setLevel(level)
    logger.addHandler(handler)

    # Optional: stream handler for console
    stream = logging.StreamHandler()
    stream.setFormatter(formatter)
    logger.addHandler(stream)

    return logger
