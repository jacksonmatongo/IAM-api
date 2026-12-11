from sqlalchemy.orm import Session

from iam_api.modules.authentication.services.password import verify_password
from iam_api.modules.authentication.services.token import create_access_token
from iam_api.modules.identity.models.user import UserStatus
from iam_api.modules.identity.repository.user_repository import get_user_by_email


class InvalidCredentialsError(Exception):
    pass

class InactiveAccountError(Exception):
    pass

def authenticate_user(db: Session, email: str, password: str) -> str:
    normalized_email = email.strip().lower()
    
    user = get_user_by_email(db, normalized_email)
    
    if user is None:
        raise InvalidCredentialsError("Invalid email or password")
    
    password_is_valid = verify_password(
        password,
        user.password_hash,
    )
    
    if not password_is_valid:
        raise InvalidCredentialsError(
            "Invalid email or password"
        )
        
    if user.status != UserStatus.ACTIVE:
        raise InactiveAccountError(
            "Your account is not ACTIVE."
        )
        
    access_token = create_access_token(user.id)
    
    return access_token
