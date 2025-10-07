from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.user import User, Role
from app.schemas.user import UserCreate
from app.core.security import hash_password

def get_by_username(db: Session, username: str) -> User | None:
    return db.scalar(select(User).where(User.username == username))

def get(db: Session, user_id: str) -> User | None:
    return db.get(User, user_id)

def create(db: Session, data: UserCreate) -> User:
    user = User(username=data.username, hashed_password=hash_password(data.password))
    if data.roles:
        roles = db.scalars(select(Role).where(Role.name.in_(data.roles))).all()
        user.roles = list(roles)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def list_users(db: Session, skip=0, limit=100):
    return db.scalars(select(User).offset(skip).limit(limit)).all()

def delete(db: Session, user_id: str) -> bool:
    user = db.get(User, user_id)
    if not user:
        return False
    db.delete(user)
    db.commit()
    return True

def assign_role(db: Session, user_id: str, role_name: str) -> User | None:
    user = db.get(User, user_id)
    if not user:
        return None
    role = db.scalar(select(Role).where(Role.name == role_name))
    if not role:
        return None  # l’API renverra 404 selon le router
    if role not in user.roles:
        user.roles.append(role)
        db.commit()
        db.refresh(user)
    return user

def unassign_role(db: Session, user_id: str, role_name: str) -> User | None:
    user = db.get(User, user_id)
    if not user:
        return None
    role = db.scalar(select(Role).where(Role.name == role_name))
    if not role:
        return None
    if role in user.roles:
        user.roles.remove(role)
        db.commit()
        db.refresh(user)
    return user