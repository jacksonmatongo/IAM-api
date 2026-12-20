from uuid import UUID

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from iam_api.core.database import get_db
from iam_api.modules.authentication.services.token import decode_access_token
from iam_api.modules.identity.models import User, UserStatus
from iam_api.modules.identity.repository.user_repository import get_user_by_id

bearer_scheme = HTTPBearer(
    auto_error=False,
)

bearer_credentials_dependency = Depends(bearer_scheme)
database_dependency = Depends(get_db)

def get_bearer_token(
    credentials: HTTPAuthorizationCredentials | None = bearer_credentials_dependency,
) -> str:
    
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication credentials are required.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return credentials.credentials

def get_current_user(
    token: str = Depends(get_bearer_token),
    db: Session = database_dependency,
) -> User:
    
    # Verify and decode the JWT
    try:
        payload = decode_access_token(token)
        
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Extract the user ID
    user_id = UUID(payload["sub"])
    
    # Retrieve the user from the database
    user = get_user_by_id(db, user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User associated with the token no longer exists.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Verify the account status
    if user.status != UserStatus.ACTIVE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is not active.",
        )
        
    return user