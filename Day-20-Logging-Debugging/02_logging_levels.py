# Day 20 - Python Logging Levels

import logging

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# DEBUG level
logging.debug("Debugging application details")

# INFO level
logging.info("User logged into the application")

# WARNING level
logging.warning("Disk space is running low")

# ERROR level
logging.error("Unable to connect to database")

# CRITICAL level
logging.critical("Application shutdown required")

# Example: Logging with variables
username = "James"

logging.info("User %s accessed the application", username)
