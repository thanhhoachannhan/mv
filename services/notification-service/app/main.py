"""Notification Service - Event Consumer."""
import logging
from app.config import settings
from app.events.consumer import EventConsumer

logging.basicConfig(level=logging.INFO if not settings.DEBUG else logging.DEBUG)
logger = logging.getLogger(__name__)

def main():
    logger.info("Starting Notification Service...")
    logger.info(f"SMTP Host: {settings.SMTP_HOST}")
    logger.info(f"RabbitMQ: {settings.RABBITMQ_URL}")
    
    try:
        consumer = EventConsumer()
        logger.info("Event consumer initialized, starting to consume...")
        consumer.start_consuming()
    except KeyboardInterrupt:
        logger.info("Shutting down...")
    except Exception as e:
        logger.error(f"Error: {e}")

if __name__ == "__main__":
    main()

