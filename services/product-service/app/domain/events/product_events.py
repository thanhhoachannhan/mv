"""Product Domain Events."""
from datetime import datetime
from typing import Any, Dict
from uuid import UUID


class DomainEvent:
    """Base Domain Event."""

    def __init__(self, event_type: str, data: Dict[str, Any]):
        self.event_type = event_type
        self.data = data
        self.timestamp = datetime.utcnow()


class ProductCreatedEvent(DomainEvent):
    """Event emitted when a product is created."""

    def __init__(self, product_id: UUID, name: str, sku: str, vendor_id: UUID, price: float):
        super().__init__(
            event_type="product.created",
            data={
                "product_id": str(product_id),
                "name": name,
                "sku": sku,
                "vendor_id": str(vendor_id),
                "price": price,
            },
        )


class ProductUpdatedEvent(DomainEvent):
    """Event emitted when a product is updated."""

    def __init__(self, product_id: UUID, name: str, price: float):
        super().__init__(
            event_type="product.updated",
            data={
                "product_id": str(product_id),
                "name": name,
                "price": price,
            },
        )


class ProductDeletedEvent(DomainEvent):
    """Event emitted when a product is deleted."""

    def __init__(self, product_id: UUID, sku: str):
        super().__init__(
            event_type="product.deleted",
            data={
                "product_id": str(product_id),
                "sku": sku,
            },
        )


class ProductOutOfStockEvent(DomainEvent):
    """Event emitted when a product is out of stock."""

    def __init__(self, product_id: UUID, sku: str, name: str):
        super().__init__(
            event_type="product.out_of_stock",
            data={
                "product_id": str(product_id),
                "sku": sku,
                "name": name,
            },
        )

