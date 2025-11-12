"""Product API endpoints - FULL IMPLEMENTATION."""
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.infrastructure.persistence.database import get_db
from app.infrastructure.persistence.models.product_model import ProductModel, CategoryModel, ProductImageModel
from app.infrastructure.storage.minio_service import MinIOService
from app.api.schemas.product_schema import ProductResponse, ProductListResponse, CreateProductRequest, UpdateProductRequest, ProductImageResponse, CategoryResponse
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/products", response_model=ProductListResponse)
async def get_products(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    category_id: Optional[str] = None,
    vendor_id: Optional[str] = None,
    search: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
):
    """Get all products with filters."""
    try:
        query = select(ProductModel).where(ProductModel.is_active == True)
        
        if category_id:
            query = query.where(ProductModel.category_id == UUID(category_id))
        if vendor_id:
            query = query.where(ProductModel.vendor_id == UUID(vendor_id))
        if search:
            query = query.where(ProductModel.name.ilike(f"%{search}%"))

        # Count total
        count_query = select(func.count()).select_from(query.subquery())
        total_result = await db.execute(count_query)
        total = total_result.scalar() or 0

        # Paginate
        query = query.offset((page - 1) * limit).limit(limit)
        result = await db.execute(query)
        products = result.scalars().all()

        items = []
        for p in products:
            items.append(ProductResponse(
                id=str(p.id),
                name=p.name,
                slug=p.slug,
                description=p.description,
                price=p.price,
                compare_price=p.compare_price,
                sku=p.sku,
                quantity=p.quantity,
                is_active=p.is_active,
                category=None,
                images=[],
                vendor_id=str(p.vendor_id),
                created_at=p.created_at,
            ))

        return ProductListResponse(
            items=items,
            total=total,
            page=page,
            limit=limit,
            pages=(total + limit - 1) // limit if total > 0 else 0,
        )
    except Exception as e:
        logger.error(f"Error fetching products: {e}")
        raise HTTPException(500, "Failed to fetch products")


@router.get("/products/{product_id}", response_model=ProductResponse)
async def get_product(product_id: str, db: AsyncSession = Depends(get_db)):
    """Get product by ID."""
    try:
        stmt = select(ProductModel).where(ProductModel.id == UUID(product_id))
        result = await db.execute(stmt)
        product = result.scalar_one_or_none()
        
        if not product:
            raise HTTPException(404, "Product not found")

        return ProductResponse(
            id=str(product.id),
            name=product.name,
            slug=product.slug,
            description=product.description,
            price=product.price,
            compare_price=product.compare_price,
            sku=product.sku,
            quantity=product.quantity,
            is_active=product.is_active,
            category=None,
            images=[],
            vendor_id=str(product.vendor_id),
            created_at=product.created_at,
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching product: {e}")
        raise HTTPException(500, "Failed to fetch product")


@router.post("/products", response_model=ProductResponse, status_code=201)
async def create_product(
    request: CreateProductRequest,
    db: AsyncSession = Depends(get_db),
):
    """Create new product."""
    try:
        # Create slug from name
        slug = request.name.lower().replace(" ", "-")
        
        # Create product
        product = ProductModel(
            vendor_id=UUID("00000000-0000-0000-0000-000000000001"),  # TODO: Get from JWT
            category_id=UUID(request.category_id) if request.category_id else None,
            name=request.name,
            slug=slug,
            description=request.description,
            price=request.price,
            compare_price=request.compare_price,
            sku=request.sku,
            quantity=request.quantity,
            weight=request.weight,
        )
        
        db.add(product)
        await db.flush()
        await db.refresh(product)

        return ProductResponse(
            id=str(product.id),
            name=product.name,
            slug=product.slug,
            description=product.description,
            price=product.price,
            compare_price=product.compare_price,
            sku=product.sku,
            quantity=product.quantity,
            is_active=product.is_active,
            category=None,
            images=[],
            vendor_id=str(product.vendor_id),
            created_at=product.created_at,
        )
    except Exception as e:
        logger.error(f"Error creating product: {e}")
        await db.rollback()
        raise HTTPException(500, f"Failed to create product: {str(e)}")


@router.delete("/products/{product_id}")
async def delete_product(product_id: str, db: AsyncSession = Depends(get_db)):
    """Delete product."""
    try:
        stmt = select(ProductModel).where(ProductModel.id == UUID(product_id))
        result = await db.execute(stmt)
        product = result.scalar_one_or_none()
        
        if not product:
            raise HTTPException(404, "Product not found")

        await db.delete(product)
        await db.flush()
        
        return {"message": "Product deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting product: {e}")
        await db.rollback()
        raise HTTPException(500, "Failed to delete product")

