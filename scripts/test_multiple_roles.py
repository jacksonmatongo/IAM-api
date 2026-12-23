from iam_api.core.database import SessionLocal
from iam_api.modules.identity.models.user_role import UserRole
from iam_api.modules.identity.repository.permission_repository import (
    get_user_permissions,
)
from iam_api.modules.identity.repository.role_repository import (
    get_role_by_name,
)
from iam_api.modules.identity.repository.user_repository import (
    get_user_by_email,
)

db = SessionLocal()

try:
    user = get_user_by_email(db, "jackson@gmail.com")
    owner_role = get_role_by_name(db, "OWNER")

    if user is None or owner_role is None:
        raise RuntimeError("Test user or OWNER role not found.")

    # Temporarily assign OWNER to the user.
    assignment = UserRole(
        user_id=user.id,
        role_id=owner_role.id,
    )

    db.add(assignment)
    db.flush()

    # Retrieve combined permissions.
    permissions = get_user_permissions(db, user.id)

    print("User:", user.email)
    print("Combined permissions:")

    for permission in sorted(permissions):
        print("-", permission)

    assert "property:read" in permissions
    assert "property:create" in permissions
    assert "property:update" in permissions

    print("\nMultiple-role authorization test passed!")

finally:
    # Undo the temporary role assignment.
    db.rollback()
    db.close()
