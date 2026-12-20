from iam_api.core.database import SessionLocal
from iam_api.modules.identity.repository.permission_repository import (
    get_user_permissions,
)
from iam_api.modules.identity.repository.user_repository import get_user_by_email

db = SessionLocal()

try:
    user = get_user_by_email(db, "jackson@gmail.com")
    
    if user is None:
        raise RuntimeError("Test user not found.")
    
    permissions = get_user_permissions(db, user.id)
    
    print(f"User: {user.email}")
    print("Permissions:")
    
    for permission in permissions:
        print(f"- {permission}")
        
finally:
    db.close()