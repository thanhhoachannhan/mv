"""Product Domain Exceptions."""


class ProductDomainException(Exception):
    """Base exception for Product domain."""
    pass


class ProductNotFoundException(ProductDomainException):
    """Exception raised when product is not found."""

    def __init__(self, product_id: str = None, sku: str = None):
        if product_id:
            message = f"Product with ID {product_id} not found"
        elif sku:
            message = f"Product with SKU {sku} not found"
        else:
            message = "Product not found"
        super().__init__(message)


class ProductAlreadyExistsException(ProductDomainException):
    """Exception raised when product already exists."""

    def __init__(self, sku: str = None, slug: str = None):
        if sku:
            message = f"Product with SKU {sku} already exists"
        elif slug:
            message = f"Product with slug {slug} already exists"
        else:
            message = "Product already exists"
        super().__init__(message)


class InvalidProductStateException(ProductDomainException):
    """Exception raised when product state is invalid for operation."""

    def __init__(self, message: str = "Invalid product state"):
        super().__init__(message)


class CategoryNotFoundException(ProductDomainException):
    """Exception raised when category is not found."""

    def __init__(self, category_id: str = None, slug: str = None):
        if category_id:
            message = f"Category with ID {category_id} not found"
        elif slug:
            message = f"Category with slug {slug} not found"
        else:
            message = "Category not found"
        super().__init__(message)


class InsufficientInventoryException(ProductDomainException):
    """Exception raised when inventory is insufficient."""

    def __init__(self, product_id: str, requested: int, available: int):
        message = f"Insufficient inventory for product {product_id}: requested {requested}, available {available}"
        super().__init__(message)

