from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.services import report as report_services
from app.schemas.report import ReportCreate, ReportUpdate, ReportOut
from app.api.deps import get_current_user, require_permissions, require_owner_or_perms
from app.models.report import Report
from app.models.user import User

router = APIRouter(prefix="/reports", tags=["Reports"])

# Permissions pour reports
P_REPORT_CREATE = "report:create"
P_REPORT_VIEW   = "report:view"
P_REPORT_UPDATE = "report:update"
P_REPORT_DELETE = "report:delete"

@router.post("/", response_model=ReportOut)
def create_report(
    payload: ReportCreate,
    db: Session = Depends(get_db),
    user: User = Depends(require_permissions(P_REPORT_CREATE))
):
    r = report_services.create(db, owner_id=user.id, data=payload)
    return ReportOut.model_validate(r)

@router.get("/", response_model=List[ReportOut])
def list_all_reports(
    skip: int = 0, limit: int = 100,
    db: Session = Depends(get_db),
    _: User = Depends(require_permissions(P_REPORT_VIEW))
):
    items = report_services.list_reports(db, skip, limit)
    return [ReportOut.model_validate(i) for i in items]

# ABAC: owner OU perm globale
get_report_or_forbid = require_owner_or_perms(report_services.get, "owner_id", P_REPORT_VIEW)

@router.get("/{report_id}", response_model=ReportOut)
def get_report(
    report_id: str,
    ctx = Depends(get_report_or_forbid)
):
    user, report = ctx
    return ReportOut.model_validate(report)

@router.patch("/{report_id}", response_model=ReportOut)
def update_report(
    report_id: str,
    payload: ReportUpdate,
    db: Session = Depends(get_db),
    ctx = Depends(require_owner_or_perms(report_services.get, "owner_id", P_REPORT_UPDATE))
):
    user, report = ctx
    updated = report_services.update(db, report, payload)
    return ReportOut.model_validate(updated)

@router.delete("/{report_id}")
def delete_report(
    report_id: str,
    db: Session = Depends(get_db),
    _: User = Depends(require_permissions(P_REPORT_DELETE))
):
    report = report_services.get(db, report_id)
    if not report:
        raise HTTPException(404, "Not found")
    report_services.delete(db, report)
    return {"ok": True}