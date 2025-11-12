"""Category Repository Interface."""
from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID

from app.domain.entities.category import Category


class ICategoryRepository(ABC):
    """
    Category Repository Interface.

    Defines contract for category persistence operations.
    """

    @abstractmethod
    async def save(self, category: Category) -> Category:
        """Save or update category."""
        pass

    @abstractmethod
    async def find_by_id(self, category_id: UUID) -> Optional[Category]:
        """Find category by ID."""
        pass

    @abstractmethod
    async def find_by_slug(self, slug: str) -> Optional[Category]:
        """Find category by slug."""
        pass

    @abstractmethod
    async def find_all(self) -> List[Category]:
        """Find all categories."""
        pass

    @abstractmethod
    async def find_by_parent(self, parent_id: Optional[UUID]) -> List[Category]:
        """Find categories by parent ID (None for root categories)."""
        pass

    @abstractmethod
    async def delete(self, category_id: UUID) -> None:
        """Delete category by ID."""
        pass

