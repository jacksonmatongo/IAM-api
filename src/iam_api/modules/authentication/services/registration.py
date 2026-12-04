from sqlalchemy.orm import Session

from iam_api.modules.authentication.schemas.register import RegisterRequest
from iam_api.modules.authentication.services.password import hash_password
from iam_api.modules.identity.repository.role_repository import get_role_by_name
from iam_api.modules.identity.repository.user_repository import (
    create_user,
    get_user_by_email,
)
from iam_api.modules.identity.repository.user_role_repository import assign_role_to_user


class EmailAlreadyRegisteredError(Exception):
    pass


class DefaultRoleNotFoundError(Exception):
    pass


def register_user(db: Session, data: RegisterRequest):
    with db.begin():
        # 1. Normalize email
        email = str(data.email).strip().lower()

        # 2. Check for existing user
        existing_user = get_user_by_email(db, email)

        if existing_user:
            raise EmailAlreadyRegisteredError(
                "An account with this email already exists."
            )

        # 3. Retrieve the default role
        client_role = get_role_by_name(db, "CLIENT")

        if client_role is None:
            raise DefaultRoleNotFoundError(
                "The default CLIENT role has not been configured."
            )

        # 4. Hash the password
        hashed_password = hash_password(data.password)

        # 5. Create user
        user = create_user(
            db,
            email=email,
            hashed_password=hashed_password,
            full_name=data.full_name,
            phone=data.phone,
        )

        # 6. Assign CLIENT role
        assign_role_to_user(
            db,
            user_id=user.id,
            role_id=client_role.id,
        )

    return user