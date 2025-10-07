from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.user import Role, Permission
from app.schemas.role import RoleCreate

def create(db: Session, data: RoleCreate) -> Role:
    role = Role(name=data.name, description=data.description)
    if data.permissions:
        perms = db.scalars(select(Permission).where(Permission.code.in_(data.permissions))).all()
        role.permissions = list(perms)
    db.add(role)
    db.commit()
    db.refresh(role)
    return role

def list_roles(db: Session):
    return db.scalars(select(Role)).all()