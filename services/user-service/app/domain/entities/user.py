"""User Entity - Rich Domain Model."""
from datetime import datetime
from typing import List, Optional
from uuid import UUID, uuid4

from app.domain.events.user_events import UserRegisteredEvent, UserVerifiedEvent
from app.domain.exceptions.user_exceptions import InvalidUserStateException
from app.domain.value_objects.email import Email
from app.domain.value_objects.password import Password
from app.domain.value_objects.role import UserRole


class User:
    """
    User Entity (Aggregate Root).

    Represents a user in the system with business logic.
    """

    def __init__(
        self,
        id: UUID,
        email: Email,
        username: str,
        password: Password,
        first_name: str,
        last_name: str,
        phone: Optional[str],
        role: UserRole,
        is_active: bool,
        is_verified: bool,
        created_at: datetime,
        updated_at: datetime,
    ):
        self.id = id
        self.email = email
        self.username = username
        self.password = password
        self.first_name = first_name
        self.last_name = last_name
        self.phone = phone
        self.role = role
        self.is_active = is_active
        self.is_verified = is_verified
        self.created_at = created_at
        self.updated_at = updated_at
        self._events: List = []

    @classmethod
    def create(
        cls,
        email: str,
        username: str,
        password: str,
        first_name: str,
        last_name: str,
        role: str = "customer",
        phone: Optional[str] = None,
    ) -> "User":
        """
        Factory method to create a new User.

        Args:
            email: User email address
            username: Unique username
            password: Plain text password (will be hashed)
            first_name: First name
            last_name: Last name
            role: User role (customer/vendor/admin)
            phone: Phone number (optional)

        Returns:
            User: New user entity

        Raises:
            ValueError: If validation fails
        """
        # Create value objects (validation happens here)
        email_vo = Email(email)
        password_vo = Password.create(password)
        role_vo = UserRole(role)

        now = datetime.utcnow()
        user = cls(
            id=uuid4(),
            email=email_vo,
            username=username,
            password=password_vo,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            role=role_vo,
            is_active=True,
            is_verified=False,
            created_at=now,
            updated_at=now,
        )

        # Emit domain event
        user._add_event(
            UserRegisteredEvent(
                user_id=user.id,
                email=str(user.email),
                username=user.username,
                role=str(user.role),
            )
        )

        return user

    def verify_email(self) -> None:
        """
        Verify user email.

        Raises:
            InvalidUserStateException: If already verified
        """
        if self.is_verified:
            raise InvalidUserStateException("User email is already verified")

        self.is_verified = True
        self.updated_at = datetime.utcnow()

        # Emit event
        self._add_event(UserVerifiedEvent(user_id=self.id, email=str(self.email)))

    def deactivate(self) -> None:
        """
        Deactivate user account.

        Raises:
            InvalidUserStateException: If already deactivated
        """
        if not self.is_active:
            raise InvalidUserStateException("User is already deactivated")

        self.is_active = False
        self.updated_at = datetime.utcnow()

    def activate(self) -> None:
        """
        Activate user account.

        Raises:
            InvalidUserStateException: If already active
        """
        if self.is_active:
            raise InvalidUserStateException("User is already active")

        self.is_active = True
        self.updated_at = datetime.utcnow()

    def update_profile(
        self,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
        phone: Optional[str] = None,
    ) -> None:
        """
        Update user profile information.

        Args:
            first_name: New first name (optional)
            last_name: New last name (optional)
            phone: New phone number (optional)
        """
        if first_name is not None:
            self.first_name = first_name
        if last_name is not None:
            self.last_name = last_name
        if phone is not None:
            self.phone = phone

        self.updated_at = datetime.utcnow()

    def change_password(self, new_password: str) -> None:
        """
        Change user password.

        Args:
            new_password: New plain text password

        Raises:
            ValueError: If password doesn't meet requirements
        """
        self.password = Password.create(new_password)
        self.updated_at = datetime.utcnow()

    @property
    def full_name(self) -> str:
        """Get user full name."""
        return f"{self.first_name} {self.last_name}"

    def _add_event(self, event) -> None:
        """Add domain event to internal list."""
        self._events.append(event)

    def clear_events(self) -> List:
        """Get and clear all domain events."""
        events = self._events.copy()
        self._events.clear()
        return events

    def __eq__(self, other) -> bool:
        """Equality based on ID."""
        if not isinstance(other, User):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        """Hash based on ID."""
        return hash(self.id)

    def __repr__(self) -> str:
        """String representation."""
        return f"User(id={self.id}, email={self.email}, username={self.username}, role={self.role})"

