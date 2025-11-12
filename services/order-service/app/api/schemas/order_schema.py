"""Order API Schemas."""
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


class OrderItemRequest(BaseModel):
    product_id: str
    quantity: int


class CreateOrderRequest(BaseModel):
    items: List[OrderItemRequest]
    shipping_address: dict
    payment_method: str = "cod"
    notes: Optional[str] = None


class OrderItemResponse(BaseModel):
    id: str
    product_id: str
    product_name: str
    quantity: int
    unit_price: float
    total_price: float


class OrderResponse(BaseModel):
    id: str
    order_number: str
    status: str
    total_amount: float
    subtotal: float
    tax_amount: float
    shipping_amount: float
    payment_method: str
    payment_status: str
    items: List[OrderItemResponse]
    shipping_address: dict
    created_at: datetime


class OrderListResponse(BaseModel):
    items: List[OrderResponse]
    total: int
    page: int
    limit: int

