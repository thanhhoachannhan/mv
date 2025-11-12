"""Inventory Value Object."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Inventory:
    """Inventory Value Object for stock management."""

    quantity: int
    track_quantity: bool = True

    def __post_init__(self):
        """Validate inventory on initialization."""
        if self.quantity < 0:
            raise ValueError("Inventory quantity cannot be negative")

    def is_available(self, requested_quantity: int) -> bool:
        """
        Check if requested quantity is available.

        Args:
            requested_quantity: Quantity requested

        Returns:
            bool: True if available, False otherwise
        """
        if not self.track_quantity:
            return True
        return self.quantity >= requested_quantity

    def decrease(self, quantity: int) -> "Inventory":
        """
        Decrease inventory quantity.

        Args:
            quantity: Quantity to decrease

        Returns:
            Inventory: New inventory with decreased quantity

        Raises:
            ValueError: If insufficient quantity
        """
        if self.track_quantity and quantity > self.quantity:
            raise ValueError(f"Insufficient inventory: {self.quantity} < {quantity}")
        
        new_quantity = max(0, self.quantity - quantity)
        return Inventory(new_quantity, self.track_quantity)

    def increase(self, quantity: int) -> "Inventory":
        """
        Increase inventory quantity.

        Args:
            quantity: Quantity to increase

        Returns:
            Inventory: New inventory with increased quantity
        """
        return Inventory(self.quantity + quantity, self.track_quantity)

    def is_out_of_stock(self) -> bool:
        """
        Check if inventory is out of stock.

        Returns:
            bool: True if out of stock, False otherwise
        """
        if not self.track_quantity:
            return False
        return self.quantity == 0

    def __str__(self) -> str:
        """String representation."""
        if self.track_quantity:
            return f"{self.quantity} in stock"
        return "Unlimited"

