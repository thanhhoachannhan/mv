"""User Repository Interface."""
from abc import ABC, abstractmethod
from typing import Optional
from uuid import UUID

from app.domain.entities.user import User
from app.domain.value_objects.email import Email


class IUserRepository(ABC):
    """
    User Repository Interface.

    Defines contract for user persistence operations.
    """

    @abstractmethod
    async def save(self, user: User) -> User:
        """
        Save or update user.

        Args:
            user: User entity to save

        Returns:
            User: Saved user entity with ID
        """
        pass

    @abstractmethod
    async def find_by_id(self, user_id: UUID) -> Optional[User]:
        """
        Find user by ID.

        Args:
            user_id: User UUID

        Returns:
            Optional[User]: User entity or None
        """
        pass

    @abstractmethod
    async def find_by_email(self, email: Email) -> Optional[User]:
        """
        Find user by email.

        Args:
            email: Email value object

        Returns:
            Optional[User]: User entity or None
        """
        pass

    @abstractmethod
    async def find_by_username(self, username: str) -> Optional[User]:
        """
        Find user by username.

        Args:
            username: Username string

        Returns:
            Optional[User]: User entity or None
        """
        pass

    @abstractmethod
    async def exists_by_email(self, email: Email) -> bool:
        """
        Check if user exists by email.

        Args:
            email: Email value object

        Returns:
            bool: True if exists, False otherwise
        """
        pass

    @abstractmethod
    async def exists_by_username(self, username: str) -> bool:
        """
        Check if user exists by username.

        Args:
            username: Username string

        Returns:
            bool: True if exists, False otherwise
        """
        pass

    @abstractmethod
    async def delete(self, user_id: UUID) -> None:
        """
        Delete user by ID.

        Args:
            user_id: User UUID
        """
        pass

