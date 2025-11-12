"""Register User Use Case."""
from dataclasses import dataclass
from typing import Optional
from uuid import UUID

from app.domain.entities.user import User
from app.domain.exceptions.user_exceptions import UserAlreadyExistsException
from app.domain.repositories.user_repository import IUserRepository
from app.domain.value_objects.email import Email


@dataclass
class RegisterUserCommand:
    """Command to register a new user."""

    email: str
    username: str
    password: str
    first_name: str
    last_name: str
    role: str = "customer"
    phone: Optional[str] = None


@dataclass
class RegisterUserResult:
    """Result of user registration."""

    user_id: UUID
    email: str
    username: str
    role: str
    full_name: str


class RegisterUserUseCase:
    """
    Use Case: Register a new user.

    Business Rules:
    1. Email must be unique
    2. Username must be unique
    3. Password must meet requirements
    4. User starts as unverified
    5. Emit UserRegisteredEvent
    """

    def __init__(self, user_repository: IUserRepository):
        """
        Initialize use case.

        Args:
            user_repository: User repository implementation
        """
        self.user_repository = user_repository

    async def execute(self, command: RegisterUserCommand) -> RegisterUserResult:
        """
        Execute user registration.

        Args:
            command: RegisterUserCommand with user data

        Returns:
            RegisterUserResult: Registration result

        Raises:
            UserAlreadyExistsException: If email or username exists
            ValueError: If validation fails
        """
        # Check email uniqueness
        email_vo = Email(command.email)
        if await self.user_repository.exists_by_email(email_vo):
            raise UserAlreadyExistsException(email=command.email)

        # Check username uniqueness
        if await self.user_repository.exists_by_username(command.username):
            raise UserAlreadyExistsException(username=command.username)

        # Create user entity (validation happens in entity)
        user = User.create(
            email=command.email,
            username=command.username,
            password=command.password,
            first_name=command.first_name,
            last_name=command.last_name,
            role=command.role,
            phone=command.phone,
        )

        # Persist user
        saved_user = await self.user_repository.save(user)

        # Domain events will be published by infrastructure layer

        # Return result
        return RegisterUserResult(
            user_id=saved_user.id,
            email=str(saved_user.email),
            username=saved_user.username,
            role=str(saved_user.role),
            full_name=saved_user.full_name,
        )

