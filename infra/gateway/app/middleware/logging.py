"""Logging Middleware for API Gateway."""
import logging
import time
import uuid
from typing import Callable

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    """Middleware for request/response logging with correlation IDs."""

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """Log requests and responses."""
        # Generate correlation ID
        request_id = str(uuid.uuid4())
        request.state.request_id = request_id

        # Log request
        logger.info(
            f"Request: {request.method} {request.url.path}",
            extra={
                "request_id": request_id,
                "method": request.method,
                "path": request.url.path,
                "client_ip": request.client.host,
            },
        )

        # Process request
        start_time = time.time()
        response = await call_next(request)
        duration = (time.time() - start_time) * 1000  # ms

        # Log response
        logger.info(
            f"Response: {response.status_code} in {duration:.2f}ms",
            extra={
                "request_id": request_id,
                "status_code": response.status_code,
                "duration_ms": duration,
            },
        )

        # Add correlation ID to response header
        response.headers["X-Request-ID"] = request_id

        return response

