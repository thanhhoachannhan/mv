"""Authenticate User Use Case."""
from dataclasses import dataclass
from typing import Optional

from app.domain.exceptions.user_exceptions import InvalidCredentialsException
from app.domain.repositories.user_repository import IUserRepository


@dataclass
class AuthenticateUserCommand:
    """Command to authenticate user."""

    username: str
    password: str


@dataclass
class AuthenticateUserResult:
    """Result of authentication."""

    user_id: str
    email: str
    username: str
    role: str
    is_active: bool
    is_verified: bool


class AuthenticateUserUseCase:
    """
    Use Case: Authenticate user with credentials.

    Business Rules:
    1. User must exist
    2. Password must match
    3. User must be active
    4. Return user data for JWT creation
    """

    def __init__(self, user_repository: IUserRepository):
        """
        Initialize use case.

        Args:
            user_repository: User repository implementation
        """
        self.user_repository = user_repository

    async def execute(
        self, command: AuthenticateUserCommand
    ) -> AuthenticateUserResult:
        """
        Execute user authentication.

        Args:
            command: AuthenticateUserCommand with credentials

        Returns:
            AuthenticateUserResult: User data for token generation

        Raises:
            InvalidCredentialsException: If credentials are invalid
        """
        # Find user by username
        user = await self.user_repository.find_by_username(command.username)

        if not user:
            raise InvalidCredentialsException("Invalid username or password")

        # Verify password
        if not user.password.verify(command.password):
            raise InvalidCredentialsException("Invalid username or password")

        # Check if user is active
        if not user.is_active:
            raise InvalidCredentialsException("User account is deactivated")

        # Return user data for JWT
        return AuthenticateUserResult(
            user_id=str(user.id),
            email=str(user.email),
            username=user.username,
            role=str(user.role),
            is_active=user.is_active,
            is_verified=user.is_verified,
        )

