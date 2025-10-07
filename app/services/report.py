from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.report import Report
from app.schemas.report import ReportCreate, ReportUpdate

def create(db: Session, owner_id: str, data: ReportCreate) -> Report:
    r = Report(title=data.title, body=data.body, owner_id=owner_id)
    db.add(r)
    db.commit()
    db.refresh(r)
    return r

def get(db: Session, report_id: str) -> Report | None:
    return db.get(Report, report_id)

def list_reports(db: Session, skip=0, limit=100):
    return db.scalars(select(Report).offset(skip).limit(limit)).all()

def update(db: Session, report: Report, data: ReportUpdate) -> Report:
    if data.title is not None:
        report.title = data.title
    if data.body is not None:
        report.body = data.body
    db.commit()
    db.refresh(report)
    return report

def delete(db: Session, report: Report) -> None:
    db.delete(report)
    db.commit()