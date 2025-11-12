"""Repository Interfaces for Product Domain."""
from .product_repository import IProductRepository
from .category_repository import ICategoryRepository

__all__ = ["IProductRepository", "ICategoryRepository"]

