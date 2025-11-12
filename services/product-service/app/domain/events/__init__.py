"""Domain Events for Product Service."""
from .product_events import (
    ProductCreatedEvent,
    ProductUpdatedEvent,
    ProductDeletedEvent,
    ProductOutOfStockEvent,
)

__all__ = [
    "ProductCreatedEvent",
    "ProductUpdatedEvent",
    "ProductDeletedEvent",
    "ProductOutOfStockEvent",
]

