"""RabbitMQ Event Publisher."""
import json
import logging
from typing import Any, Dict

import pika
from pika.exceptions import AMQPConnectionError

from app.config import settings

logger = logging.getLogger(__name__)


class RabbitMQPublisher:
    """RabbitMQ event publisher."""

    def __init__(self):
        """Initialize RabbitMQ publisher."""
        self.exchange_name = "ecommerce.events"
        self.exchange_type = "topic"
        self.connection = None
        self.channel = None

    def connect(self):
        """Establish connection to RabbitMQ."""
        try:
            self.connection = pika.BlockingConnection(
                pika.URLParameters(settings.RABBITMQ_URL)
            )
            self.channel = self.connection.channel()

            # Declare exchange
            self.channel.exchange_declare(
                exchange=self.exchange_name,
                exchange_type=self.exchange_type,
                durable=True,
            )

            logger.info("Connected to RabbitMQ successfully")

        except AMQPConnectionError as e:
            logger.error(f"Failed to connect to RabbitMQ: {e}")
            raise

    def publish(self, routing_key: str, event: Dict[str, Any]):
        """
        Publish event to RabbitMQ.

        Args:
            routing_key: Routing key for event (e.g., "user.registered")
            event: Event data dictionary
        """
        if not self.channel:
            self.connect()

        try:
            message = json.dumps(event, default=str)

            self.channel.basic_publish(
                exchange=self.exchange_name,
                routing_key=routing_key,
                body=message,
                properties=pika.BasicProperties(
                    delivery_mode=2,  # Persistent
                    content_type="application/json",
                ),
            )

            logger.info(f"Published event: {routing_key}")

        except Exception as e:
            logger.error(f"Failed to publish event: {e}")
            # Reconnect and retry once
            try:
                self.connect()
                self.publish(routing_key, event)
            except Exception as retry_error:
                logger.error(f"Retry failed: {retry_error}")
                raise

    def close(self):
        """Close RabbitMQ connection."""
        if self.connection and not self.connection.is_closed:
            self.connection.close()
            logger.info("RabbitMQ connection closed")

