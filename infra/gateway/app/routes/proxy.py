"""Proxy Routes to Backend Services."""
import logging
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import JSONResponse

from app.config import settings
from app.middleware.auth import require_role
from app.services.http_client import service_client

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1")

# Service mapping
SERVICE_MAP = {
    "user": settings.USER_SERVICE_URL,
    "product": settings.PRODUCT_SERVICE_URL,
    "order": settings.ORDER_SERVICE_URL,
}


async def proxy_request(
    service_name: str,
    path: str,
    request: Request,
) -> JSONResponse:
    """
    Proxy request to backend service.

    Args:
        service_name: Target service name
        path: API path
        request: Original request

    Returns:
        JSONResponse: Backend service response
    """
    service_url = SERVICE_MAP.get(service_name)
    if not service_url:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Service {service_name} not found")

    # Prepare headers
    headers = dict(request.headers)
    
    # Add user context headers if authenticated
    if hasattr(request.state, "user_id"):
        headers["X-User-ID"] = str(request.state.user_id)
        headers["X-User-Role"] = str(request.state.user_role)
        headers["X-User-Email"] = str(request.state.user_email)
    
    # Add request ID
    if hasattr(request.state, "request_id"):
        headers["X-Request-ID"] = request.state.request_id

    # Get request body
    body = None
    if request.method in ["POST", "PUT", "PATCH"]:
        try:
            body = await request.json()
        except:
            pass

    try:
        # Make request to backend service
        response = await service_client.request(
            method=request.method,
            service_name=service_name,
            service_url=service_url,
            path=path,
            headers=headers,
            json=body,
            params=dict(request.query_params),
        )

        return JSONResponse(
            content=response.json() if response.text else {},
            status_code=response.status_code,
            headers=dict(response.headers),
        )

    except Exception as e:
        logger.error(f"Proxy error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Service {service_name} is unavailable",
        )


# Auth & Users routes
@router.api_route("/auth/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_auth(path: str, request: Request):
    """Proxy to User Service auth endpoints."""
    return await proxy_request("user", f"/api/v1/auth/{path}", request)


@router.api_route("/users/{path:path}", methods=["GET", "PUT", "DELETE"])
async def proxy_users(path: str, request: Request):
    """Proxy to User Service user endpoints."""
    return await proxy_request("user", f"/api/v1/users/{path}", request)


# Products routes
@router.get("/products")
async def proxy_products_get(request: Request):
    """Proxy GET /products (public)."""
    return await proxy_request("product", "/api/v1/products", request)


@router.api_route("/products/{path:path}", methods=["POST", "PUT", "DELETE"])
async def proxy_products_modify(
    path: str,
    request: Request,
    _: Request = Depends(require_role("vendor", "admin")),
):
    """Proxy to Product Service (vendor/admin only)."""
    return await proxy_request("product", f"/api/v1/products/{path}", request)


# Orders routes
@router.api_route("/orders/{path:path}", methods=["GET", "POST", "PUT", "PATCH", "DELETE"])
async def proxy_orders(path: str, request: Request):
    """Proxy to Order Service."""
    return await proxy_request("order", f"/api/v1/orders/{path}", request)

