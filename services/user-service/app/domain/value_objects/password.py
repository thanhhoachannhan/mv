"""Password Value Object with hashing."""
import re
from dataclasses import dataclass
from typing import ClassVar

import bcrypt


@dataclass(frozen=True)
class Password:
    """Password Value Object with bcrypt hashing."""

    hashed_value: str

    # Password validation pattern
    MIN_LENGTH: ClassVar[int] = 8
    PASSWORD_PATTERN: ClassVar[re.Pattern] = re.compile(
        r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$"
    )

    @classmethod
    def create(cls, plain_password: str) -> "Password":
        """
        Create Password from plain text.

        Args:
            plain_password: Plain text password

        Returns:
            Password: Password value object with hashed value

        Raises:
            ValueError: If password doesn't meet requirements
        """
        cls._validate(plain_password)
        hashed = cls._hash_password(plain_password)
        return cls(hashed_value=hashed)

    @classmethod
    def from_hash(cls, hashed: str) -> "Password":
        """
        Create Password from existing hash.

        Args:
            hashed: Bcrypt hashed password

        Returns:
            Password: Password value object
        """
        return cls(hashed_value=hashed)

    def verify(self, plain_password: str) -> bool:
        """
        Verify plain password against hashed value.

        Args:
            plain_password: Plain text password to verify

        Returns:
            bool: True if password matches, False otherwise
        """
        return bcrypt.checkpw(
            plain_password.encode("utf-8"), self.hashed_value.encode("utf-8")
        )

    @classmethod
    def _validate(cls, password: str) -> None:
        """
        Validate password strength.

        Args:
            password: Plain text password

        Raises:
            ValueError: If password doesn't meet requirements
        """
        if not password or not isinstance(password, str):
            raise ValueError("Password cannot be empty")

        if len(password) < cls.MIN_LENGTH:
            raise ValueError(f"Password must be at least {cls.MIN_LENGTH} characters")

        if not cls.PASSWORD_PATTERN.match(password):
            raise ValueError(
                "Password must contain at least one uppercase letter, "
                "one lowercase letter, and one number"
            )

    @staticmethod
    def _hash_password(plain_password: str) -> str:
        """
        Hash password using bcrypt.

        Args:
            plain_password: Plain text password

        Returns:
            str: Bcrypt hashed password
        """
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(plain_password.encode("utf-8"), salt)
        return hashed.decode("utf-8")

    def __str__(self) -> str:
        """String representation (never expose hash)."""
        return "********"

    def __repr__(self) -> str:
        """Representation (never expose hash)."""
        return "Password(hashed)"

