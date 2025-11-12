"""Circuit Breaker Pattern Implementation."""
import time
from enum import Enum
from typing import Dict

from app.config import settings


class CircuitState(str, Enum):
    """Circuit breaker states."""
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Failing, reject requests
    HALF_OPEN = "half_open"  # Testing recovery


class CircuitBreaker:
    """Circuit Breaker for fault tolerance."""

    def __init__(self):
        self._circuits: Dict[str, Dict] = {}

    def can_request(self, service_name: str) -> bool:
        """
        Check if request can proceed.

        Args:
            service_name: Name of the service

        Returns:
            bool: True if can proceed, False if circuit is open
        """
        circuit = self._get_circuit(service_name)
        state = circuit["state"]

        if state == CircuitState.CLOSED:
            return True

        if state == CircuitState.OPEN:
            # Check if timeout elapsed
            if time.time() - circuit["opened_at"] >= settings.CIRCUIT_BREAKER_TIMEOUT:
                # Move to HALF_OPEN
                circuit["state"] = CircuitState.HALF_OPEN
                return True
            return False

        if state == CircuitState.HALF_OPEN:
            return True

        return True

    def record_success(self, service_name: str):
        """
        Record successful request.

        Args:
            service_name: Name of the service
        """
        circuit = self._get_circuit(service_name)

        if circuit["state"] == CircuitState.HALF_OPEN:
            # Recovery successful, close circuit
            circuit["state"] = CircuitState.CLOSED
            circuit["failure_count"] = 0

    def record_failure(self, service_name: str):
        """
        Record failed request.

        Args:
            service_name: Name of the service
        """
        circuit = self._get_circuit(service_name)
        circuit["failure_count"] += 1

        if circuit["failure_count"] >= settings.CIRCUIT_BREAKER_THRESHOLD:
            # Open circuit
            circuit["state"] = CircuitState.OPEN
            circuit["opened_at"] = time.time()

    def _get_circuit(self, service_name: str) -> Dict:
        """Get or create circuit for service."""
        if service_name not in self._circuits:
            self._circuits[service_name] = {
                "state": CircuitState.CLOSED,
                "failure_count": 0,
                "opened_at": 0,
            }
        return self._circuits[service_name]

    def get_state(self, service_name: str) -> CircuitState:
        """Get current circuit state."""
        return self._get_circuit(service_name)["state"]


# Global circuit breaker instance
circuit_breaker = CircuitBreaker()

