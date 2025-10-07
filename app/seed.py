# seed.py
from app.db.session import SessionLocal
from app.models.user import Permission, Role, User
from app.core.security import hash_password
from app.core.config import settings

BASE_PERMS = [
    "user:create","user:delete","user:list",
    "role:manage","permission:manage",
    "report:create","report:view","report:update","report:delete",
]

db = SessionLocal()
try:
    perms = []
    for code in BASE_PERMS:
        p = db.query(Permission).filter_by(code=code).first() or Permission(code=code, description=code)
        db.add(p); perms.append(p)
    db.commit()
    admin = db.query(Role).filter_by(name="admin").first()
    if not admin:
        admin = Role(name="admin", description="Superuser")
        admin.permissions = perms
        db.add(admin); db.commit(); db.refresh(admin)
    # créer un superuser
    if not db.query(User).filter_by(username=settings.SU_NAME).first():
        su = User(username=settings.SU_NAME, hashed_password=hash_password(settings.SU_PASSWORD))
        su.roles = [admin]
        db.add(su); db.commit()
finally:
    db.close()
