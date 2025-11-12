"""Email Value Object."""
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Email:
    """Email Value Object with validation."""

    value: str

    # Email regex pattern
    EMAIL_PATTERN = re.compile(
        r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    )

    def __post_init__(self):
        """Validate email format on initialization."""
        if not self.is_valid():
            raise ValueError(f"Invalid email format: {self.value}")

    def is_valid(self) -> bool:
        """
        Check if email format is valid.

        Returns:
            bool: True if valid, False otherwise
        """
        if not self.value or not isinstance(self.value, str):
            return False
        return bool(self.EMAIL_PATTERN.match(self.value))

    def __str__(self) -> str:
        """String representation."""
        return self.value

    def __eq__(self, other) -> bool:
        """Equality comparison."""
        if not isinstance(other, Email):
            return False
        return self.value.lower() == other.value.lower()

    def __hash__(self) -> int:
        """Hash for use in sets/dicts."""
        return hash(self.value.lower())

