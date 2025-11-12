"""User Role Value Object."""
from enum import Enum


class UserRole(str, Enum):
    """User Role Enumeration."""

    CUSTOMER = "customer"
    VENDOR = "vendor"
    ADMIN = "admin"

    def is_vendor(self) -> bool:
        """Check if role is vendor."""
        return self == UserRole.VENDOR

    def is_admin(self) -> bool:
        """Check if role is admin."""
        return self == UserRole.ADMIN

    def is_customer(self) -> bool:
        """Check if role is customer."""
        return self == UserRole.CUSTOMER

    def __str__(self) -> str:
        """String representation."""
        return self.value

