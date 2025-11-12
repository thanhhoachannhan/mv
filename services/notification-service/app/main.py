"""Notification Service - Event Consumer."""
import logging
from app.config import settings

logging.basicConfig(level=logging.INFO if not settings.DEBUG else logging.DEBUG)
logger = logging.getLogger(__name__)

def main():
    logger.info("Starting Notification Service...")
    logger.info(f"SMTP Host: {settings.SMTP_HOST}")
    logger.info("Notification Service started (placeholder - RabbitMQ consumer to be implemented)")
    
    # Keep running
    import time
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        logger.info("Shutting down...")

if __name__ == "__main__":
    main()

