from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.services import permission as perm_services
from app.schemas.permission import PermissionCreate, PermissionOut
from app.api.deps import require_permissions
from app.models.user import User

router = APIRouter(prefix="/permissions", tags=["Permissions"])

P_PERM_MANAGE = "permission:manage"

@router.post("/", response_model=PermissionOut)
def create_permission(
    payload: PermissionCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_permissions(P_PERM_MANAGE))
):
    p = perm_services.create(db, payload)
    return PermissionOut.model_validate(p)

@router.get("/", response_model=List[PermissionOut])
def list_permissions(
    db: Session = Depends(get_db),
    _: User = Depends(require_permissions(P_PERM_MANAGE))
):
    items = perm_services.list_permissions(db)
    return [PermissionOut.model_validate(i) for i in items]