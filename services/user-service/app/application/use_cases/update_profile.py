"""Update Profile Use Case."""
from dataclasses import dataclass
from typing import Optional
from uuid import UUID

from app.domain.exceptions.user_exceptions import UserNotFoundException
from app.domain.repositories.user_repository import IUserRepository


@dataclass
class UpdateProfileCommand:
    """Command to update user profile."""

    user_id: UUID
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None


@dataclass
class UpdateProfileResult:
    """Result of profile update."""

    user_id: str
    email: str
    username: str
    first_name: str
    last_name: str
    phone: Optional[str]
    full_name: str


class UpdateProfileUseCase:
    """
    Use Case: Update user profile.

    Business Rules:
    1. User must exist
    2. Only provided fields are updated
    3. Update timestamp is modified
    """

    def __init__(self, user_repository: IUserRepository):
        """
        Initialize use case.

        Args:
            user_repository: User repository implementation
        """
        self.user_repository = user_repository

    async def execute(self, command: UpdateProfileCommand) -> UpdateProfileResult:
        """
        Execute profile update.

        Args:
            command: UpdateProfileCommand with updated data

        Returns:
            UpdateProfileResult: Updated user data

        Raises:
            UserNotFoundException: If user doesn't exist
        """
        # Find user
        user = await self.user_repository.find_by_id(command.user_id)

        if not user:
            raise UserNotFoundException(user_id=str(command.user_id))

        # Update profile (business logic in entity)
        user.update_profile(
            first_name=command.first_name,
            last_name=command.last_name,
            phone=command.phone,
        )

        # Persist changes
        updated_user = await self.user_repository.save(user)

        # Return result
        return UpdateProfileResult(
            user_id=str(updated_user.id),
            email=str(updated_user.email),
            username=updated_user.username,
            first_name=updated_user.first_name,
            last_name=updated_user.last_name,
            phone=updated_user.phone,
            full_name=updated_user.full_name,
        )

