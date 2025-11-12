"""Product Entity - Rich Domain Model."""
from datetime import datetime
from typing import List, Optional
from uuid import UUID, uuid4

from app.domain.events.product_events import (
    ProductCreatedEvent,
    ProductDeletedEvent,
    ProductOutOfStockEvent,
    ProductUpdatedEvent,
)
from app.domain.exceptions.product_exceptions import (
    InsufficientInventoryException,
    InvalidProductStateException,
)
from app.domain.value_objects.inventory import Inventory
from app.domain.value_objects.money import Money
from app.domain.value_objects.sku import SKU


class Product:
    """
    Product Entity (Aggregate Root).

    Represents a product in the catalog with business logic.
    """

    def __init__(
        self,
        id: UUID,
        vendor_id: UUID,
        category_id: Optional[UUID],
        name: str,
        slug: str,
        description: Optional[str],
        price: Money,
        compare_price: Optional[Money],
        cost_per_item: Optional[Money],
        sku: SKU,
        barcode: Optional[str],
        inventory: Inventory,
        is_active: bool,
        weight: Optional[float],
        dimensions: Optional[dict],
        created_at: datetime,
        updated_at: datetime,
    ):
        self.id = id
        self.vendor_id = vendor_id
        self.category_id = category_id
        self.name = name
        self.slug = slug
        self.description = description
        self.price = price
        self.compare_price = compare_price
        self.cost_per_item = cost_per_item
        self.sku = sku
        self.barcode = barcode
        self.inventory = inventory
        self.is_active = is_active
        self.weight = weight
        self.dimensions = dimensions
        self.created_at = created_at
        self.updated_at = updated_at
        self._events: List = []

    @classmethod
    def create(
        cls,
        vendor_id: UUID,
        name: str,
        slug: str,
        price: float,
        sku: str,
        quantity: int = 0,
        description: Optional[str] = None,
        category_id: Optional[UUID] = None,
        compare_price: Optional[float] = None,
        cost_per_item: Optional[float] = None,
        barcode: Optional[str] = None,
        track_quantity: bool = True,
        weight: Optional[float] = None,
        dimensions: Optional[dict] = None,
    ) -> "Product":
        """
        Factory method to create a new Product.

        Args:
            vendor_id: Vendor who owns the product
            name: Product name
            slug: URL-friendly slug
            price: Product price
            sku: Stock keeping unit
            quantity: Initial quantity
            description: Product description (optional)
            category_id: Category ID (optional)
            compare_price: Original price for discount (optional)
            cost_per_item: Cost per item (optional)
            barcode: Product barcode (optional)
            track_quantity: Whether to track inventory (optional)
            weight: Product weight in kg (optional)
            dimensions: Product dimensions dict (optional)

        Returns:
            Product: New product entity
        """
        # Create value objects
        price_vo = Money(price)
        sku_vo = SKU(sku)
        inventory_vo = Inventory(quantity, track_quantity)

        compare_price_vo = Money(compare_price) if compare_price else None
        cost_per_item_vo = Money(cost_per_item) if cost_per_item else None

        now = datetime.utcnow()
        product = cls(
            id=uuid4(),
            vendor_id=vendor_id,
            category_id=category_id,
            name=name,
            slug=slug,
            description=description,
            price=price_vo,
            compare_price=compare_price_vo,
            cost_per_item=cost_per_item_vo,
            sku=sku_vo,
            barcode=barcode,
            inventory=inventory_vo,
            is_active=True,
            weight=weight,
            dimensions=dimensions,
            created_at=now,
            updated_at=now,
        )

        # Emit domain event
        product._add_event(
            ProductCreatedEvent(
                product_id=product.id,
                name=product.name,
                sku=str(product.sku),
                vendor_id=product.vendor_id,
                price=float(product.price.amount),
            )
        )

        return product

    def update_details(
        self,
        name: Optional[str] = None,
        description: Optional[str] = None,
        price: Optional[float] = None,
        compare_price: Optional[float] = None,
        category_id: Optional[UUID] = None,
        weight: Optional[float] = None,
        dimensions: Optional[dict] = None,
    ) -> None:
        """
        Update product details.

        Args:
            name: New product name (optional)
            description: New description (optional)
            price: New price (optional)
            compare_price: New compare price (optional)
            category_id: New category ID (optional)
            weight: New weight (optional)
            dimensions: New dimensions (optional)
        """
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if price is not None:
            self.price = Money(price)
        if compare_price is not None:
            self.compare_price = Money(compare_price)
        if category_id is not None:
            self.category_id = category_id
        if weight is not None:
            self.weight = weight
        if dimensions is not None:
            self.dimensions = dimensions

        self.updated_at = datetime.utcnow()

        # Emit event
        self._add_event(
            ProductUpdatedEvent(
                product_id=self.id,
                name=self.name,
                price=float(self.price.amount),
            )
        )

    def update_inventory(self, quantity: int, track_quantity: bool = True) -> None:
        """
        Update inventory quantity.

        Args:
            quantity: New quantity
            track_quantity: Whether to track quantity
        """
        old_quantity = self.inventory.quantity
        self.inventory = Inventory(quantity, track_quantity)
        self.updated_at = datetime.utcnow()

        # Emit out of stock event if applicable
        if old_quantity > 0 and self.inventory.is_out_of_stock():
            self._add_event(
                ProductOutOfStockEvent(
                    product_id=self.id,
                    sku=str(self.sku),
                    name=self.name,
                )
            )

    def decrease_inventory(self, quantity: int) -> None:
        """
        Decrease inventory by quantity.

        Args:
            quantity: Quantity to decrease

        Raises:
            InsufficientInventoryException: If insufficient quantity
        """
        try:
            self.inventory = self.inventory.decrease(quantity)
            self.updated_at = datetime.utcnow()

            # Check if out of stock
            if self.inventory.is_out_of_stock():
                self._add_event(
                    ProductOutOfStockEvent(
                        product_id=self.id,
                        sku=str(self.sku),
                        name=self.name,
                    )
                )
        except ValueError as e:
            raise InsufficientInventoryException(
                product_id=str(self.id),
                requested=quantity,
                available=self.inventory.quantity,
            )

    def increase_inventory(self, quantity: int) -> None:
        """
        Increase inventory by quantity.

        Args:
            quantity: Quantity to increase
        """
        self.inventory = self.inventory.increase(quantity)
        self.updated_at = datetime.utcnow()

    def activate(self) -> None:
        """
        Activate product for sale.

        Raises:
            InvalidProductStateException: If already active
        """
        if self.is_active:
            raise InvalidProductStateException("Product is already active")
        
        self.is_active = True
        self.updated_at = datetime.utcnow()

    def deactivate(self) -> None:
        """
        Deactivate product from sale.

        Raises:
            InvalidProductStateException: If already inactive
        """
        if not self.is_active:
            raise InvalidProductStateException("Product is already inactive")
        
        self.is_active = False
        self.updated_at = datetime.utcnow()

    def mark_as_deleted(self) -> None:
        """
        Mark product as deleted (soft delete).
        """
        self.is_active = False
        self.updated_at = datetime.utcnow()

        # Emit event
        self._add_event(
            ProductDeletedEvent(
                product_id=self.id,
                sku=str(self.sku),
            )
        )

    def is_available_for_purchase(self, quantity: int = 1) -> bool:
        """
        Check if product is available for purchase.

        Args:
            quantity: Requested quantity

        Returns:
            bool: True if available, False otherwise
        """
        return self.is_active and self.inventory.is_available(quantity)

    def calculate_discount_percentage(self) -> Optional[float]:
        """
        Calculate discount percentage if compare_price exists.

        Returns:
            Optional[float]: Discount percentage or None
        """
        if not self.compare_price or self.compare_price.amount == 0:
            return None
        
        discount = (self.compare_price.amount - self.price.amount) / self.compare_price.amount
        return float(discount * 100)

    def _add_event(self, event) -> None:
        """Add domain event to internal list."""
        self._events.append(event)

    def clear_events(self) -> List:
        """Get and clear all domain events."""
        events = self._events.copy()
        self._events.clear()
        return events

    def __eq__(self, other) -> bool:
        """Equality based on ID."""
        if not isinstance(other, Product):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        """Hash based on ID."""
        return hash(self.id)

    def __repr__(self) -> str:
        """String representation."""
        return f"Product(id={self.id}, name={self.name}, sku={self.sku}, price={self.price})"

