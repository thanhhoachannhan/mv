"""Authentication API endpoints."""
import logging
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.schemas.auth_schema import (
    LoginRequest,
    LoginResponse,
    RegisterRequest,
    RegisterResponse,
)
from app.application.use_cases.authenticate_user import (
    AuthenticateUserCommand,
    AuthenticateUserUseCase,
)
from app.application.use_cases.register_user import (
    RegisterUserCommand,
    RegisterUserUseCase,
)
from app.domain.exceptions.user_exceptions import (
    InvalidCredentialsException,
    UserAlreadyExistsException,
)
from app.infrastructure.persistence.database import get_db
from app.infrastructure.persistence.repositories.user_repository_impl import (
    UserRepositoryImpl,
)
from app.infrastructure.security.jwt_service import JWTService

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/register", response_model=RegisterResponse, status_code=status.HTTP_201_CREATED)
async def register(
    request: RegisterRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Register a new user.

    Args:
        request: Registration request data
        db: Database session

    Returns:
        RegisterResponse: Created user data

    Raises:
        409: If email or username already exists
        400: If validation fails
    """
    try:
        # Create repository and use case
        repository = UserRepositoryImpl(db)
        use_case = RegisterUserUseCase(repository)

        # Create command
        command = RegisterUserCommand(
            email=request.email,
            username=request.username,
            password=request.password,
            first_name=request.first_name,
            last_name=request.last_name,
            role=request.role,
            phone=request.phone,
        )

        # Execute use case
        result = await use_case.execute(command)

        # Return response
        return RegisterResponse(
            id=str(result.user_id),
            email=result.email,
            username=result.username,
            role=result.role,
            full_name=result.full_name,
            created_at=datetime.utcnow(),
        )

    except UserAlreadyExistsException as e:
        logger.warning(f"Registration failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e),
        )
    except ValueError as e:
        logger.warning(f"Validation failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )
    except Exception as e:
        logger.error(f"Unexpected error during registration: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )


@router.post("/login", response_model=LoginResponse)
async def login(
    request: LoginRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Authenticate user and return JWT tokens.

    Args:
        request: Login credentials
        db: Database session

    Returns:
        LoginResponse: JWT tokens

    Raises:
        401: If credentials are invalid
    """
    try:
        # Create repository and use case
        repository = UserRepositoryImpl(db)
        use_case = AuthenticateUserUseCase(repository)

        # Create command
        command = AuthenticateUserCommand(
            username=request.username,
            password=request.password,
        )

        # Execute use case
        result = await use_case.execute(command)

        # Create JWT tokens
        token_data = {
            "sub": result.user_id,
            "username": result.username,
            "email": result.email,
            "role": result.role,
        }

        access_token = JWTService.create_access_token(token_data)
        refresh_token = JWTService.create_refresh_token({"sub": result.user_id})

        return LoginResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=1800,  # 30 minutes
        )

    except InvalidCredentialsException as e:
        logger.warning(f"Login failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )
    except Exception as e:
        logger.error(f"Unexpected error during login: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )


@router.post("/logout")
async def logout():
    """
    Logout user (client-side token deletion).

    Returns:
        dict: Success message
    """
    return {"message": "Successfully logged out"}

