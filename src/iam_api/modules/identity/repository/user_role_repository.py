from sqlalchemy.orm import Session

from iam_api.modules.identity.models.user_role import UserRole


def assign_role_to_user(
    db: Session,
    *,
    user_id,
    role_id,
) -> UserRole:
    assignment = UserRole(
        user_id=user_id,
        role_id=role_id,
    )

    db.add(assignment)
    db.flush()

    return assignment