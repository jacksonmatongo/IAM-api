from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import jwt

from iam_api.core.config import get_settings


def create_access_token(user_id: UUID) -> str:
    now = datetime.now(UTC)
    
    expires_at = now + timedelta(
        minutes=get_settings().access_token_expire_minutes
    )
    
    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": expires_at,
        "jti": str(uuid4()),
        "type": "access",
    }
    
    token = jwt.encode(
        payload,
        get_settings().jwt_secret_key,
        algorithm=get_settings().jwt_algorithm,
    )
    
    return token