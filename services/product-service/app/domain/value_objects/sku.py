"""SKU (Stock Keeping Unit) Value Object."""
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class SKU:
    """SKU Value Object with validation."""

    value: str

    # SKU pattern: alphanumeric with hyphens, 3-50 chars
    SKU_PATTERN = re.compile(r"^[A-Z0-9\-]{3,50}$")

    def __post_init__(self):
        """Validate SKU on initialization."""
        if not self.is_valid():
            raise ValueError(f"Invalid SKU format: {self.value}")

    def is_valid(self) -> bool:
        """
        Check if SKU format is valid.

        Returns:
            bool: True if valid, False otherwise
        """
        if not self.value or not isinstance(self.value, str):
            return False
        return bool(self.SKU_PATTERN.match(self.value.upper()))

    def __str__(self) -> str:
        """String representation."""
        return self.value.upper()

    def __eq__(self, other) -> bool:
        """Equality comparison (case-insensitive)."""
        if not isinstance(other, SKU):
            return False
        return self.value.upper() == other.value.upper()

    def __hash__(self) -> int:
        """Hash for use in sets/dicts."""
        return hash(self.value.upper())

