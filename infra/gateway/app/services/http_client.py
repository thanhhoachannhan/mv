"""HTTP Client with Retry Logic."""
import asyncio
import logging
from typing import Any, Dict, Optional

import httpx

from app.config import settings
from app.services.circuit_breaker import circuit_breaker

logger = logging.getLogger(__name__)


class ServiceClient:
    """HTTP Client for backend services with retry and circuit breaker."""

    def __init__(self):
        self.timeout = httpx.Timeout(10.0, connect=5.0)

    async def request(
        self,
        method: str,
        service_name: str,
        service_url: str,
        path: str,
        headers: Optional[Dict] = None,
        json: Optional[Dict] = None,
        params: Optional[Dict] = None,
    ) -> httpx.Response:
        """
        Make HTTP request with retry and circuit breaker.

        Args:
            method: HTTP method
            service_name: Service name for circuit breaker
            service_url: Base service URL
            path: API path
            headers: Request headers
            json: JSON body
            params: Query parameters

        Returns:
            httpx.Response: HTTP response

        Raises:
            Exception: If all retries fail or circuit is open
        """
        # Check circuit breaker
        if not circuit_breaker.can_request(service_name):
            logger.error(f"Circuit breaker OPEN for {service_name}")
            raise Exception(f"Service {service_name} is unavailable (circuit breaker open)")

        url = f"{service_url}{path}"
        last_error = None

        # Retry logic
        for attempt in range(settings.MAX_RETRIES):
            try:
                async with httpx.AsyncClient(timeout=self.timeout) as client:
                    response = await client.request(
                        method=method,
                        url=url,
                        headers=headers,
                        json=json,
                        params=params,
                    )

                    # Record success
                    circuit_breaker.record_success(service_name)
                    return response

            except (httpx.TimeoutException, httpx.ConnectError) as e:
                last_error = e
                logger.warning(
                    f"Request to {service_name} failed (attempt {attempt + 1}/{settings.MAX_RETRIES}): {str(e)}"
                )

                # Record failure
                circuit_breaker.record_failure(service_name)

                # Exponential backoff
                if attempt < settings.MAX_RETRIES - 1:
                    backoff = settings.RETRY_BACKOFF * (2 ** attempt)
                    await asyncio.sleep(backoff)

        # All retries failed
        logger.error(f"All retries failed for {service_name}")
        raise Exception(f"Service {service_name} unavailable after {settings.MAX_RETRIES} retries: {str(last_error)}")


# Global service client instance
service_client = ServiceClient()

