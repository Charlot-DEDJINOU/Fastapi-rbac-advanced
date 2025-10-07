from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.services import role as role_services
from app.schemas.role import RoleCreate, RoleOut
from app.api.deps import require_permissions, get_current_user
from app.models.user import Role, Permission, User

router = APIRouter(prefix="/roles", tags=["Roles"])

P_ROLE_MANAGE = "role:manage"

@router.post("/", response_model=RoleOut)
def create_role(
    payload: RoleCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_permissions(P_ROLE_MANAGE))
):
    role = role_services.create(db, payload)
    return RoleOut(id=role.id, name=role.name, description=role.description,
                   permissions=[p.code for p in role.permissions])

@router.get("/", response_model=List[RoleOut])
def list_roles(
    db: Session = Depends(get_db),
    _: User = Depends(require_permissions(P_ROLE_MANAGE))
):
    roles = role_services.list_roles(db)
    return [RoleOut(id=r.id, name=r.name, description=r.description,
                    permissions=[p.code for p in r.permissions]) for r in roles]
