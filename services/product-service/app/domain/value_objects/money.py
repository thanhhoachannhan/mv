"""Money Value Object."""
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Money:
    """Money Value Object with currency support."""

    amount: Decimal
    currency: str = "USD"

    def __post_init__(self):
        """Validate money on initialization."""
        if self.amount < 0:
            raise ValueError("Money amount cannot be negative")
        
        if not isinstance(self.amount, Decimal):
            object.__setattr__(self, "amount", Decimal(str(self.amount)))

    def add(self, other: "Money") -> "Money":
        """
        Add two Money values.

        Args:
            other: Money to add

        Returns:
            Money: Sum of two money values

        Raises:
            ValueError: If currencies don't match
        """
        if self.currency != other.currency:
            raise ValueError(f"Cannot add different currencies: {self.currency} and {other.currency}")
        
        return Money(self.amount + other.amount, self.currency)

    def subtract(self, other: "Money") -> "Money":
        """
        Subtract two Money values.

        Args:
            other: Money to subtract

        Returns:
            Money: Difference of two money values

        Raises:
            ValueError: If currencies don't match or result is negative
        """
        if self.currency != other.currency:
            raise ValueError(f"Cannot subtract different currencies: {self.currency} and {other.currency}")
        
        result = self.amount - other.amount
        if result < 0:
            raise ValueError("Subtraction result cannot be negative")
        
        return Money(result, self.currency)

    def multiply(self, factor: int) -> "Money":
        """
        Multiply money by integer factor.

        Args:
            factor: Integer multiplier

        Returns:
            Money: Multiplied money value
        """
        return Money(self.amount * Decimal(factor), self.currency)

    def __str__(self) -> str:
        """String representation."""
        return f"{self.currency} {self.amount:.2f}"

    def __eq__(self, other) -> bool:
        """Equality comparison."""
        if not isinstance(other, Money):
            return False
        return self.amount == other.amount and self.currency == other.currency

    def __lt__(self, other: "Money") -> bool:
        """Less than comparison."""
        if self.currency != other.currency:
            raise ValueError("Cannot compare different currencies")
        return self.amount < other.amount

    def __le__(self, other: "Money") -> bool:
        """Less than or equal comparison."""
        if self.currency != other.currency:
            raise ValueError("Cannot compare different currencies")
        return self.amount <= other.amount

    def __gt__(self, other: "Money") -> bool:
        """Greater than comparison."""
        if self.currency != other.currency:
            raise ValueError("Cannot compare different currencies")
        return self.amount > other.amount

    def __ge__(self, other: "Money") -> bool:
        """Greater than or equal comparison."""
        if self.currency != other.currency:
            raise ValueError("Cannot compare different currencies")
        return self.amount >= other.amount

