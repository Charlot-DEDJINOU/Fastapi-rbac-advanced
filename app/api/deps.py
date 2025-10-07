from typing import Annotated, Set, List
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError

from app.core.config import settings
from app.db.session import get_db
from app.models.user import User, Role, Permission

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

# ----- user courant à partir du JWT -----
async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)],
                           db: Session = Depends(get_db)) -> User:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        username: str = payload.get("sub")
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    user = db.query(User).filter(User.username == username).first()
    if not user or not user.is_active:
        raise HTTPException(status_code=401, detail="Inactive or missing user")
    return user

# ----- utilitaires RBAC -----
def user_permissions(user: User) -> Set[str]:
    perms: Set[str] = set()
    for role in user.roles:
        for p in role.permissions:
            perms.add(p.code)
    return perms

def require_permissions(*required_codes: str):
    req = set(required_codes)
    async def checker(user: Annotated[User, Depends(get_current_user)]) -> User:
        perms = user_permissions(user)
        if not req.issubset(perms):
            missing = sorted(req - perms)
            raise HTTPException(status_code=403, detail={"missing_permissions": missing})
        return user
    return checker

# ----- ABAC simple (ownership sur report) -----
def require_owner_or_perms(get_obj, owner_attr: str, *perms: str):
    async def checker(user: Annotated[User, Depends(get_current_user)], obj_id: str, db: Session = Depends(get_db)):
        obj = get_obj(db, obj_id)
        if not obj:
            raise HTTPException(404, "Not found")
        if getattr(obj, owner_attr) == user.id:
            return user, obj
        # si pas owner, exiger perms
        perm_checker = require_permissions(*perms)
        await perm_checker(user)  # lève 403 si manquant
        return user, obj
    return checker