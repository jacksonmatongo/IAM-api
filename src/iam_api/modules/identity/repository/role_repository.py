from sqlalchemy import select
from sqlalchemy.orm import Session

from iam_api.modules.identity.models.role import Role


def get_role_by_name(db: Session, name: str) -> Role | None:
    statement = select(Role).where(Role.name == name)
    return db.scalar(statement)