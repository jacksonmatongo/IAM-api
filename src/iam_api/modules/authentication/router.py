from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from iam_api.core.database import get_db
from iam_api.modules.authentication.schemas.register import (
    RegisterRequest,
    RegisterResponse,
)
from iam_api.modules.authentication.services.registration import (
    EmailAlreadyRegisteredError,
    register_user,
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

@router.post("/register",
             response_model=RegisterResponse,
             status_code=status.HTTP_201_CREATED,
             )
def register(
    data: RegisterRequest,
    db: Session = Depends(get_db),
):
    try:
        user = register_user(db, data)
        
    except EmailAlreadyRegisteredError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc
        
    return RegisterResponse(
        id=str(user.id),
        email=user.email,
        full_name=user.full_name,
        phone=user.phone,
        status=user.status.value,
    )