# Day 20 - Logging to a File

import logging

# Configure logging to save messages in a file
logging.basicConfig(
    filename="application.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Application events
logging.debug("Debugging information")

logging.info("Application started successfully")

logging.warning("Low memory warning")

logging.error("Database connection failed")

logging.critical("Critical application failure")

print("Logging messages saved to application.log")
