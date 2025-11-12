"""User Domain Events."""
from datetime import datetime
from typing import Any, Dict
from uuid import UUID


class DomainEvent:
    """Base Domain Event."""

    def __init__(self, event_type: str, data: Dict[str, Any]):
        self.event_type = event_type
        self.data = data
        self.timestamp = datetime.utcnow()


class UserRegisteredEvent(DomainEvent):
    """Event emitted when a user is registered."""

    def __init__(self, user_id: UUID, email: str, username: str, role: str):
        super().__init__(
            event_type="user.registered",
            data={
                "user_id": str(user_id),
                "email": email,
                "username": username,
                "role": role,
            },
        )


class UserVerifiedEvent(DomainEvent):
    """Event emitted when a user email is verified."""

    def __init__(self, user_id: UUID, email: str):
        super().__init__(
            event_type="user.verified",
            data={"user_id": str(user_id), "email": email},
        )

