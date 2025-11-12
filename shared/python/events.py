"""Shared event schemas for event-driven communication."""
from datetime import datetime
from typing import Any, Dict
from uuid import UUID, uuid4
from pydantic import BaseModel, Field


class DomainEvent(BaseModel):
    """Base class for all domain events."""

    event_id: UUID = Field(default_factory=uuid4)
    event_type: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    service: str
    data: Dict[str, Any]

    class Config:
        json_encoders = {
            UUID: str,
            datetime: lambda v: v.isoformat(),
        }


class UserRegisteredEvent(DomainEvent):
    """Event emitted when a new user is registered."""

    event_type: str = "user.registered"
    service: str = "user-service"


class UserVerifiedEvent(DomainEvent):
    """Event emitted when a user email is verified."""

    event_type: str = "user.verified"
    service: str = "user-service"


class ProductCreatedEvent(DomainEvent):
    """Event emitted when a product is created."""

    event_type: str = "product.created"
    service: str = "product-service"


class ProductUpdatedEvent(DomainEvent):
    """Event emitted when a product is updated."""

    event_type: str = "product.updated"
    service: str = "product-service"


class ProductDeletedEvent(DomainEvent):
    """Event emitted when a product is deleted."""

    event_type: str = "product.deleted"
    service: str = "product-service"


class ProductOutOfStockEvent(DomainEvent):
    """Event emitted when a product is out of stock."""

    event_type: str = "product.out_of_stock"
    service: str = "product-service"


class OrderCreatedEvent(DomainEvent):
    """Event emitted when an order is created."""

    event_type: str = "order.created"
    service: str = "order-service"


class OrderConfirmedEvent(DomainEvent):
    """Event emitted when an order is confirmed."""

    event_type: str = "order.confirmed"
    service: str = "order-service"


class OrderShippedEvent(DomainEvent):
    """Event emitted when an order is shipped."""

    event_type: str = "order.shipped"
    service: str = "order-service"


class OrderDeliveredEvent(DomainEvent):
    """Event emitted when an order is delivered."""

    event_type: str = "order.delivered"
    service: str = "order-service"


class OrderCancelledEvent(DomainEvent):
    """Event emitted when an order is cancelled."""

    event_type: str = "order.cancelled"
    service: str = "order-service"


class PaymentCompletedEvent(DomainEvent):
    """Event emitted when a payment is completed."""

    event_type: str = "payment.completed"
    service: str = "order-service"


class PaymentFailedEvent(DomainEvent):
    """Event emitted when a payment fails."""

    event_type: str = "payment.failed"
    service: str = "order-service"

