"""Category Entity."""
from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4


class Category:
    """
    Category Entity.

    Represents a product category with optional parent (nested categories).
    """

    def __init__(
        self,
        id: UUID,
        name: str,
        slug: str,
        description: Optional[str],
        parent_id: Optional[UUID],
        created_at: datetime,
        updated_at: datetime,
    ):
        self.id = id
        self.name = name
        self.slug = slug
        self.description = description
        self.parent_id = parent_id
        self.created_at = created_at
        self.updated_at = updated_at

    @classmethod
    def create(
        cls,
        name: str,
        slug: str,
        description: Optional[str] = None,
        parent_id: Optional[UUID] = None,
    ) -> "Category":
        """
        Factory method to create a new Category.

        Args:
            name: Category name
            slug: URL-friendly slug
            description: Category description (optional)
            parent_id: Parent category ID for nested categories (optional)

        Returns:
            Category: New category entity
        """
        now = datetime.utcnow()
        return cls(
            id=uuid4(),
            name=name,
            slug=slug,
            description=description,
            parent_id=parent_id,
            created_at=now,
            updated_at=now,
        )

    def update_details(
        self,
        name: Optional[str] = None,
        description: Optional[str] = None,
        parent_id: Optional[UUID] = None,
    ) -> None:
        """
        Update category details.

        Args:
            name: New name (optional)
            description: New description (optional)
            parent_id: New parent ID (optional)
        """
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if parent_id is not None:
            self.parent_id = parent_id
        
        self.updated_at = datetime.utcnow()

    def is_root_category(self) -> bool:
        """
        Check if category is root (no parent).

        Returns:
            bool: True if root category, False otherwise
        """
        return self.parent_id is None

    def __eq__(self, other) -> bool:
        """Equality based on ID."""
        if not isinstance(other, Category):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        """Hash based on ID."""
        return hash(self.id)

    def __repr__(self) -> str:
        """String representation."""
        return f"Category(id={self.id}, name={self.name}, slug={self.slug})"

