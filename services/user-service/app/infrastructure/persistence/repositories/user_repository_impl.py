"""User Repository Implementation."""
from typing import Optional
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.user import User
from app.domain.repositories.user_repository import IUserRepository
from app.domain.value_objects.email import Email
from app.domain.value_objects.password import Password
from app.domain.value_objects.role import UserRole
from app.infrastructure.persistence.models.user_model import UserModel


class UserRepositoryImpl(IUserRepository):
    """
    User Repository Implementation.

    Maps between User Entity (domain) and UserModel (ORM).
    """

    def __init__(self, session: AsyncSession):
        """
        Initialize repository.

        Args:
            session: SQLAlchemy async session
        """
        self.session = session

    async def save(self, user: User) -> User:
        """
        Save or update user.

        Args:
            user: User entity

        Returns:
            User: Saved user entity
        """
        # Check if user exists
        stmt = select(UserModel).where(UserModel.id == user.id)
        result = await self.session.execute(stmt)
        existing_model = result.scalar_one_or_none()

        if existing_model:
            # Update existing
            self._update_model_from_entity(existing_model, user)
        else:
            # Create new
            existing_model = self._entity_to_model(user)
            self.session.add(existing_model)

        await self.session.flush()
        await self.session.refresh(existing_model)

        return self._model_to_entity(existing_model)

    async def find_by_id(self, user_id: UUID) -> Optional[User]:
        """Find user by ID."""
        stmt = select(UserModel).where(UserModel.id == user_id)
        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()

        if not model:
            return None

        return self._model_to_entity(model)

    async def find_by_email(self, email: Email) -> Optional[User]:
        """Find user by email."""
        stmt = select(UserModel).where(UserModel.email == str(email))
        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()

        if not model:
            return None

        return self._model_to_entity(model)

    async def find_by_username(self, username: str) -> Optional[User]:
        """Find user by username."""
        stmt = select(UserModel).where(UserModel.username == username)
        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()

        if not model:
            return None

        return self._model_to_entity(model)

    async def exists_by_email(self, email: Email) -> bool:
        """Check if user exists by email."""
        stmt = select(UserModel).where(UserModel.email == str(email))
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none() is not None

    async def exists_by_username(self, username: str) -> bool:
        """Check if user exists by username."""
        stmt = select(UserModel).where(UserModel.username == username)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none() is not None

    async def delete(self, user_id: UUID) -> None:
        """Delete user by ID."""
        stmt = select(UserModel).where(UserModel.id == user_id)
        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()

        if model:
            await self.session.delete(model)
            await self.session.flush()

    def _entity_to_model(self, user: User) -> UserModel:
        """
        Convert User entity to UserModel ORM.

        Args:
            user: User entity

        Returns:
            UserModel: ORM model
        """
        return UserModel(
            id=user.id,
            email=str(user.email),
            username=user.username,
            password_hash=user.password.hashed_value,
            first_name=user.first_name,
            last_name=user.last_name,
            phone=user.phone,
            role=str(user.role),
            is_active=user.is_active,
            is_verified=user.is_verified,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )

    def _update_model_from_entity(self, model: UserModel, user: User) -> None:
        """
        Update ORM model from entity.

        Args:
            model: Existing UserModel
            user: User entity with updated data
        """
        model.email = str(user.email)
        model.username = user.username
        model.password_hash = user.password.hashed_value
        model.first_name = user.first_name
        model.last_name = user.last_name
        model.phone = user.phone
        model.role = str(user.role)
        model.is_active = user.is_active
        model.is_verified = user.is_verified
        model.updated_at = user.updated_at

    def _model_to_entity(self, model: UserModel) -> User:
        """
        Convert UserModel ORM to User entity.

        Args:
            model: ORM model

        Returns:
            User: Domain entity
        """
        return User(
            id=model.id,
            email=Email(model.email),
            username=model.username,
            password=Password.from_hash(model.password_hash),
            first_name=model.first_name,
            last_name=model.last_name,
            phone=model.phone,
            role=UserRole(model.role),
            is_active=model.is_active,
            is_verified=model.is_verified,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

