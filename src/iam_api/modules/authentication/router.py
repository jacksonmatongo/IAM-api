from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from iam_api.core.database import get_db
from iam_api.modules.authentication.schemas.login import (
    LoginRequest,
    LoginResponse,
)
from iam_api.modules.authentication.schemas.register import (
    RegisterRequest,
    RegisterResponse,
)
from iam_api.modules.authentication.services.login import (
    InactiveAccountError,
    InvalidCredentialsError,
    authenticate_user,
)
from iam_api.modules.authentication.services.registration import (
    EmailAlreadyRegisteredError,
    register_user,
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

_db_dependency = Depends(get_db)

@router.post("/register",
             response_model=RegisterResponse,
             status_code=status.HTTP_201_CREATED,
             )
def register(
    data: RegisterRequest,
    db: Session = _db_dependency,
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
    
@router.post(
    "/login",
    response_model=LoginResponse,
)
def login(
    data: LoginRequest,
    db: Session = _db_dependency,
):
    try:
        access_token = authenticate_user(
            db=db,
            email=str(data.email),
            password=data.password,
        )

    except InvalidCredentialsError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
            headers={"WWW-Authenticate": "Bearer"},
        ) from exc

    except InactiveAccountError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        ) from exc

    return LoginResponse(
        access_token=access_token,
        token_type="bearer",
    )