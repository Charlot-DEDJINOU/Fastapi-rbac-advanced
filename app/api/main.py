from fastapi import FastAPI
from app.core.config import settings
from app.api.routers import auth, users, roles, permissions, reports

tags_metadata = [
    {"name": "Auth", "description": "OAuth2 password flow & JWT."},
    {"name": "Users", "description": "Gestion des utilisateurs (admin)."},
    {"name": "Roles", "description": "Gestion des rôles (admin)."},
    {"name": "Permissions", "description": "Gestion des permissions (admin)."},
    {"name": "Reports", "description": "CRUD de rapports avec RBAC + ABAC."},
]

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="Projet FastAPI avec RBAC avancé (UUID + SQLite + Swagger).",
    openapi_tags=tags_metadata
)

# Prefixe API v1
app.include_router(auth.router,     prefix=f"{settings.API_STR}/auth")
app.include_router(users.router,    prefix=f"{settings.API_STR}")
app.include_router(roles.router,    prefix=f"{settings.API_STR}")
app.include_router(permissions.router, prefix=f"{settings.API_STR}")
app.include_router(reports.router,  prefix=f"{settings.API_STR}")