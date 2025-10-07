from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.services import user as user_services
from app.models.user import User
from app.schemas.user import UserCreate, UserOut
from app.api.deps import require_permissions

router = APIRouter(prefix="/users", tags=["Users"])

P_USER_CREATE = "user:create"
P_USER_DELETE = "user:delete"
P_USER_LIST   = "user:list"
P_ROLE_MANAGE = "role:manage"

@router.post("/", response_model=UserOut)
def create_user(
    payload: UserCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_permissions(P_USER_CREATE))
):
    if user_services.get_by_username(db, payload.username):
        raise HTTPException(400, "Username already exists")
    user = user_services.create(db, payload)
    return UserOut(id=user.id, username=user.username, is_active=user.is_active,
                   roles=[r.name for r in user.roles])

@router.get("/", response_model=List[UserOut])
def list_users(
    skip: int = 0, limit: int = 100,
    db: Session = Depends(get_db),
    _: User = Depends(require_permissions(P_USER_LIST))
):
    items = user_services.list_users(db, skip, limit)
    return [UserOut(id=u.id, username=u.username, is_active=u.is_active, roles=[r.name for r in u.roles]) for u in items]

@router.delete("/{user_id}")
def delete_user(
    user_id: str,
    db: Session = Depends(get_db),
    _: User = Depends(require_permissions(P_USER_DELETE))
):
    ok = user_services.delete(db, user_id)
    if not ok:
        raise HTTPException(404, "User not found")
    return {"ok": True}

@router.post("/{user_id}/roles/{role_name}", response_model=UserOut)
def assign_role_to_user(
    user_id: str,
    role_name: str,
    db: Session = Depends(get_db),
    _: User = Depends(require_permissions(P_ROLE_MANAGE)),
):
    user = user_services.assign_role(db, user_id, role_name)
    if user is None:
        # On ne sait pas ici si c'est l'user ou le role qui manque -> renvoyer 404 générique
        raise HTTPException(404, "User or role not found")
    return UserOut(id=user.id, username=user.username, is_active=user.is_active,
                   roles=[r.name for r in user.roles])

# ---------- NOUVEAU : désassigner un rôle ----------
@router.delete("/{user_id}/roles/{role_name}", response_model=UserOut)
def unassign_role_from_user(
    user_id: str,
    role_name: str,
    db: Session = Depends(get_db),
    _: User = Depends(require_permissions(P_ROLE_MANAGE)),
):
    user = user_services.unassign_role(db, user_id, role_name)
    if user is None:
        raise HTTPException(404, "User or role not found")
    return UserOut(id=user.id, username=user.username, is_active=user.is_active,
                   roles=[r.name for r in user.roles])
