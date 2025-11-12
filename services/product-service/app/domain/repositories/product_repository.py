"""Product Repository Interface."""
from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID

from app.domain.entities.product import Product
from app.domain.value_objects.sku import SKU


class IProductRepository(ABC):
    """
    Product Repository Interface.

    Defines contract for product persistence operations.
    """

    @abstractmethod
    async def save(self, product: Product) -> Product:
        """Save or update product."""
        pass

    @abstractmethod
    async def find_by_id(self, product_id: UUID) -> Optional[Product]:
        """Find product by ID."""
        pass

    @abstractmethod
    async def find_by_sku(self, sku: SKU) -> Optional[Product]:
        """Find product by SKU."""
        pass

    @abstractmethod
    async def find_by_slug(self, slug: str) -> Optional[Product]:
        """Find product by slug."""
        pass

    @abstractmethod
    async def find_by_vendor(
        self, vendor_id: UUID, skip: int = 0, limit: int = 20
    ) -> List[Product]:
        """Find products by vendor ID."""
        pass

    @abstractmethod
    async def find_by_category(
        self, category_id: UUID, skip: int = 0, limit: int = 20
    ) -> List[Product]:
        """Find products by category ID."""
        pass

    @abstractmethod
    async def find_all(
        self, skip: int = 0, limit: int = 20, is_active: Optional[bool] = None
    ) -> List[Product]:
        """Find all products with pagination."""
        pass

    @abstractmethod
    async def exists_by_sku(self, sku: SKU) -> bool:
        """Check if product exists by SKU."""
        pass

    @abstractmethod
    async def exists_by_slug(self, slug: str) -> bool:
        """Check if product exists by slug."""
        pass

    @abstractmethod
    async def delete(self, product_id: UUID) -> None:
        """Delete product by ID."""
        pass

    @abstractmethod
    async def count_total(self, is_active: Optional[bool] = None) -> int:
        """Count total products."""
        pass

