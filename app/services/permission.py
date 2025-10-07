from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.user import Permission
from app.schemas.permission import PermissionCreate

def create(db: Session, data: PermissionCreate) -> Permission:
    perm = Permission(code=data.code, description=data.description)
    db.add(perm)
    db.commit()
    db.refresh(perm)
    return perm

def list_permissions(db: Session):
    return db.scalars(select(Permission)).all()