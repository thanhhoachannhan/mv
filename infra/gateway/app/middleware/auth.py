"""Authentication Middleware for API Gateway."""
import logging
from typing import Callable

import jwt
from fastapi import HTTPException, Request, Response, status
from starlette.middleware.base import BaseHTTPMiddleware

from app.config import settings

logger = logging.getLogger(__name__)

# Public paths (no authentication required)
PUBLIC_PATHS = [
    "/health",
    "/metrics",
    "/docs",
    "/openapi.json",
    "/api/v1/auth/login",
    "/api/v1/auth/register",
]


class AuthMiddleware(BaseHTTPMiddleware):
    """Middleware to validate JWT tokens."""

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """Process request and validate authentication."""
        path = request.url.path

        # Skip auth for public paths
        if any(path.startswith(p) for p in PUBLIC_PATHS):
            return await call_next(request)

        # Allow GET /api/v1/products (public product browsing)
        if path.startswith("/api/v1/products") and request.method == "GET":
            return await call_next(request)

        # Extract token
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Missing or invalid authorization header",
            )

        token = auth_header.split(" ")[1]

        try:
            # Validate JWT
            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=[settings.JWT_ALGORITHM],
            )

            # Add user context to request state
            request.state.user_id = payload.get("sub")
            request.state.user_role = payload.get("role")
            request.state.user_email = payload.get("email")
            request.state.username = payload.get("username")

            return await call_next(request)

        except jwt.ExpiredSignatureError:
            logger.warning("Token expired")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token has expired",
            )
        except jwt.JWTError as e:
            logger.warning(f"Invalid token: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication credentials",
            )


def require_role(*allowed_roles: str):
    """
    Dependency to check if user has required role.

    Args:
        *allowed_roles: Allowed role names

    Returns:
        Dependency function
    """

    def role_checker(request: Request) -> Request:
        user_role = getattr(request.state, "user_role", None)

        if not user_role or user_role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )

        return request

    return role_checker

