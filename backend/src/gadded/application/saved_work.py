"""Save, list, and reopen a user's own projects, assessments, and files."""
from __future__ import annotations

import json

from sqlalchemy import select
from sqlalchemy.orm import Session

from gadded.persistence.database import Assessment, Project, StoredFile, User, new_id
from gadded.persistence.storage import Storage
from gadded.reporting.pdf import render_pdf


class NotFound(LookupError):
    """The record does not exist or belongs to someone else; callers cannot tell which."""


def _owned_project(db: Session, user: User, project_id: str) -> Project:
    project = db.scalar(select(Project).where(Project.id == project_id, Project.owner_id == user.id))
    if project is None:
        raise NotFound("Project not found.")
    return project


def _unused_csv(db: Session, user: User, file_id: str) -> StoredFile:
    record = db.scalar(select(StoredFile).where(
        StoredFile.id == file_id, StoredFile.owner_id == user.id,
        StoredFile.kind == "consumption_csv", StoredFile.assessment_id.is_(None),
    ))
    if record is None:
        raise NotFound("Uploaded consumption file not found.")
    return record


def owned_assessment(db: Session, user: User, assessment_id: str) -> Assessment:
    assessment = db.scalar(
        select(Assessment).join(Project)
        .where(Assessment.id == assessment_id, Project.owner_id == user.id)
    )
    if assessment is None:
        raise NotFound("Assessment not found.")
    return assessment


def check_references(db: Session, user: User, project_id: str | None, csv_id: str | None) -> None:
    """Fail before the analysis runs if the request names something the user does not own."""
    if project_id:
        _owned_project(db, user, project_id)
    if csv_id:
        _unused_csv(db, user, csv_id)


def save_csv(db: Session, storage: Storage, user: User, content: bytes) -> str:
    """Store a validated consumption CSV and return its file ID."""
    file_id = new_id()
    key = f"users/{user.id}/uploads/{file_id}.csv"
    storage.put(key, content, "text/csv")
    db.add(StoredFile(id=file_id, owner_id=user.id, kind="consumption_csv",
                      object_key=key, content_type="text/csv"))
    db.commit()
    return file_id


def save_assessment(
    db: Session, storage: Storage, user: User, payload: dict, report_html: str,
    project_id: str | None = None, csv_id: str | None = None,
) -> Assessment:
    """Save one run with its PDF report and JSON snapshot. Files are written first, so a
    saved record never points to a missing file."""
    name = payload["input"]["projectName"].strip()
    if project_id:
        project = _owned_project(db, user, project_id)
        project.name = name
    else:
        project = Project(id=new_id(), owner_id=user.id, name=name)
        db.add(project)
    assessment = Assessment(
        id=new_id(), project_id=project.id, input=payload["input"], payload=payload,
    )
    folder = f"users/{user.id}/assessments/{assessment.id}"
    files = [
        ("report_pdf", f"{folder}/report.pdf", "application/pdf", render_pdf(report_html)),
        ("snapshot", f"{folder}/snapshot.json", "application/json",
         json.dumps(payload, ensure_ascii=False).encode()),
    ]
    for _kind, key, content_type, content in files:
        storage.put(key, content, content_type)
    db.add(assessment)
    db.flush()
    for kind, key, content_type, _content in files:
        db.add(StoredFile(owner_id=user.id, assessment_id=assessment.id, kind=kind,
                          object_key=key, content_type=content_type))
    if csv_id:
        _unused_csv(db, user, csv_id).assessment_id = assessment.id
    db.commit()
    return assessment


def list_projects(db: Session, user: User) -> list[dict]:
    """Projects with one comparable summary per saved run, newest first."""
    projects = db.scalars(
        select(Project).where(Project.owner_id == user.id).order_by(Project.created_at.desc())
    )
    return [
        {"id": p.id, "name": p.name, "createdAt": p.created_at.isoformat(),
         "assessments": [_summary(a) for a in p.assessments]}
        for p in projects
    ]


def _summary(assessment: Assessment) -> dict:
    result = assessment.payload["result"]
    return {
        "id": assessment.id, "generatedAt": assessment.payload["generatedAt"],
        "status": result["status"],
        "capacityKw": result["technical"]["recommendedCapacityKw"],
        "annualGenerationKwh": result["technical"]["annualGenerationKwh"],
        "yearOneSavingsEgp": result["financial"][0]["yearOneSavingsEgp"],
        "npvP10Egp": result["risk"]["npvP10Egp"], "npvP50Egp": result["risk"]["npvP50Egp"],
        "npvP90Egp": result["risk"]["npvP90Egp"],
        "paybackP50Years": result["risk"]["paybackP50Years"],
    }


def assessment_response(assessment: Assessment) -> dict:
    return {
        **assessment.payload, "assessmentId": assessment.id,
        "projectId": assessment.project_id, "explanation": assessment.explanation,
    }


def report_bytes(db: Session, storage: Storage, assessment: Assessment) -> bytes:
    """Return the PDF saved with the run; it is never regenerated."""
    key = db.scalar(select(StoredFile.object_key).where(
        StoredFile.assessment_id == assessment.id, StoredFile.kind == "report_pdf",
    ))
    if key is None:
        raise NotFound("Report not found.")
    return storage.get(key)
