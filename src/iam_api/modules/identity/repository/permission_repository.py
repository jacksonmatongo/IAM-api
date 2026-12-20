from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from iam_api.modules.identity.models import Permission, RolePermission, UserRole


def get_user_permissions(
    db: Session,
    user_id: UUID,
    ) -> set[str]:
    """
    Retrieve the permissions associated with a specific user.

    Args:
        db (Session): The SQLAlchemy database session.
        user_id (UUID): The unique identifier of the user.

    Returns:
        set[str]: A set of permission strings associated with the user.
    """
    # Query to get permissions for the given user
    statement = (
        select(Permission.name)
        .join(
            RolePermission,
            RolePermission.permission_id == Permission.id,
        )
        .join(
            UserRole,
            UserRole.role_id == RolePermission.role_id,
        )
        .where(UserRole.user_id == user_id).distinct()
    )

    permissions = db.scalars(statement).all()
    
    return set(permissions)