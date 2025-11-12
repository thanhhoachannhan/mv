"""Product API Schemas."""
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class CategoryResponse(BaseModel):
    id: str
    name: str
    slug: str
    description: Optional[str]


class ProductImageResponse(BaseModel):
    id: str
    url: str
    alt_text: Optional[str]
    position: int


class ProductResponse(BaseModel):
    id: str
    name: str
    slug: str
    description: Optional[str]
    price: float
    compare_price: Optional[float]
    sku: Optional[str]
    quantity: int
    is_active: bool
    category: Optional[CategoryResponse]
    images: List[ProductImageResponse]
    vendor_id: str
    created_at: datetime


class ProductListResponse(BaseModel):
    items: List[ProductResponse]
    total: int
    page: int
    limit: int
    pages: int


class CreateProductRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    price: float = Field(..., gt=0)
    compare_price: Optional[float] = None
    category_id: Optional[str] = None
    quantity: int = Field(default=0, ge=0)
    sku: Optional[str] = None
    weight: Optional[float] = None


class UpdateProductRequest(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    compare_price: Optional[float] = None
    quantity: Optional[int] = Field(None, ge=0)
    is_active: Optional[bool] = None

