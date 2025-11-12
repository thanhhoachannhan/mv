"""User API endpoints."""
import logging
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import get_current_user
from app.api.schemas.user_schema import UpdateProfileRequest, UserResponse
from app.application.use_cases.update_profile import (
    UpdateProfileCommand,
    UpdateProfileUseCase,
)
from app.domain.exceptions.user_exceptions import UserNotFoundException
from app.infrastructure.persistence.database import get_db
from app.infrastructure.persistence.repositories.user_repository_impl import (
    UserRepositoryImpl,
)

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(
    current_user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    Get current authenticated user profile.

    Args:
        current_user: Current authenticated user from token
        db: Database session

    Returns:
        UserResponse: User profile data
    """
    try:
        repository = UserRepositoryImpl(db)
        user_id = UUID(current_user["sub"])
        user = await repository.find_by_id(user_id)

        if not user:
            raise UserNotFoundException(user_id=str(user_id))

        return UserResponse(
            id=str(user.id),
            email=str(user.email),
            username=user.username,
            first_name=user.first_name,
            last_name=user.last_name,
            phone=user.phone,
            role=str(user.role),
            is_active=user.is_active,
            is_verified=user.is_verified,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )

    except UserNotFoundException as e:
        logger.warning(str(e))
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )
    except Exception as e:
        logger.error(f"Error fetching user profile: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )


@router.put("/me", response_model=UserResponse)
async def update_current_user_profile(
    request: UpdateProfileRequest,
    current_user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    Update current authenticated user profile.

    Args:
        request: Profile update data
        current_user: Current authenticated user from token
        db: Database session

    Returns:
        UserResponse: Updated user profile
    """
    try:
        repository = UserRepositoryImpl(db)
        use_case = UpdateProfileUseCase(repository)

        user_id = UUID(current_user["sub"])

        command = UpdateProfileCommand(
            user_id=user_id,
            first_name=request.first_name,
            last_name=request.last_name,
            phone=request.phone,
        )

        result = await use_case.execute(command)

        # Fetch updated user
        user = await repository.find_by_id(user_id)

        return UserResponse(
            id=str(user.id),
            email=str(user.email),
            username=user.username,
            first_name=user.first_name,
            last_name=user.last_name,
            phone=user.phone,
            role=str(user.role),
            is_active=user.is_active,
            is_verified=user.is_verified,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )

    except UserNotFoundException as e:
        logger.warning(str(e))
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )
    except Exception as e:
        logger.error(f"Error updating profile: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )

