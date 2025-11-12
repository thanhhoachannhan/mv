"""API Gateway Service - FastAPI Application."""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.middleware.auth import AuthMiddleware
from app.middleware.logging import LoggingMiddleware
from app.routes import proxy

logging.basicConfig(level=logging.INFO if not settings.DEBUG else logging.DEBUG)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting API Gateway Service...")
    logger.info(f"User Service: {settings.USER_SERVICE_URL}")
    logger.info(f"Product Service: {settings.PRODUCT_SERVICE_URL}")
    logger.info(f"Order Service: {settings.ORDER_SERVICE_URL}")
    yield
    logger.info("Shutting down API Gateway...")


app = FastAPI(
    title="API Gateway",
    description="2-Tier API Gateway - Layer 2 (Auth, Routing, Circuit Breaker)",
    version=settings.VERSION,
    lifespan=lifespan,
)

# Add CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add custom middleware
app.add_middleware(LoggingMiddleware)
app.add_middleware(AuthMiddleware)

# Include routers
app.include_router(proxy.router)


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "api-gateway", "version": settings.VERSION}


@app.get("/metrics")
async def metrics():
    return {"metrics": "placeholder"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

