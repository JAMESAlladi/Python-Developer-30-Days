# Day 20 - Python Logging Basics

import logging

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s: %(message)s"
)

# Different logging levels
logging.debug("This is a debug message")

logging.info("Application started successfully")

logging.warning("This is a warning message")

logging.error("An error occurred")

logging.critical("Critical problem detected")

print("Logging practice completed!")
