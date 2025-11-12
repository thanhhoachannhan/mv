"""RabbitMQ Event Consumer."""
import json
import logging
import pika
from app.config import settings
from app.services.email_service import EmailService

logger = logging.getLogger(__name__)


class EventConsumer:
    """RabbitMQ event consumer for notifications."""

    def __init__(self):
        self.exchange_name = "ecommerce.events"
        self.queue_name = "notification.queue"
        self.email_service = EmailService()

    def start_consuming(self):
        """Start consuming events from RabbitMQ."""
        try:
            connection = pika.BlockingConnection(pika.URLParameters(settings.RABBITMQ_URL))
            channel = connection.channel()

            # Declare exchange
            channel.exchange_declare(exchange=self.exchange_name, exchange_type='topic', durable=True)

            # Declare queue
            channel.queue_declare(queue=self.queue_name, durable=True)

            # Bind to routing keys
            channel.queue_bind(exchange=self.exchange_name, queue=self.queue_name, routing_key='order.*')
            channel.queue_bind(exchange=self.exchange_name, queue=self.queue_name, routing_key='user.*')

            # Start consuming
            channel.basic_consume(queue=self.queue_name, on_message_callback=self.on_message, auto_ack=False)

            logger.info(f"Started consuming events from {self.queue_name}")
            channel.start_consuming()

        except Exception as e:
            logger.error(f"Error in consumer: {e}")

    def on_message(self, ch, method, properties, body):
        """Handle incoming message."""
        try:
            event = json.loads(body)
            event_type = event.get('event_type') or method.routing_key

            logger.info(f"Received event: {event_type}")

            # Handle different event types
            if event_type == 'order.created':
                asyncio.run(self.email_service.send_order_confirmation(event.get('data', {})))
            elif event_type == 'user.registered':
                logger.info(f"User registered: {event.get('data', {}).get('email')}")

            ch.basic_ack(delivery_tag=method.delivery_tag)

        except Exception as e:
            logger.error(f"Error processing event: {e}")
            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

import asyncio

