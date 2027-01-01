"""Thin HTTP routes for running, saving, and reopening assessments."""
import json
import logging

from fastapi import APIRouter, HTTPException, Response, UploadFile

from gadded.api.dependencies import CurrentUser, Database, Files
from gadded.api.schemas import AssessmentRequest
from gadded.application import saved_work
from gadded.application.assessment import run_assessment
from gadded.application.consumption_csv import MAX_CSV_BYTES, parse_consumption_csv
from gadded.application.explanation import ExplanationUnavailable, explain_assessment
from gadded.core.config import get_settings

router = APIRouter(tags=["assessments"])
logger = logging.getLogger(__name__)


@router.get("/defaults")
def defaults() -> dict:
    """Return the committed golden input using the configured data directory."""
    return json.loads((get_settings().data_dir / "golden_case.json").read_text(encoding="utf-8"))


@router.post("/consumption-files", status_code=201)
def upload_consumption(file: UploadFile, user: CurrentUser, db: Database, files: Files) -> dict:
    """Validate and store a 12-month CSV; return its values for the intake form."""
    content = file.file.read(MAX_CSV_BYTES + 1)
    try:
        values = parse_consumption_csv(content)
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc
    return {"fileId": saved_work.save_csv(db, files, user, content), "monthlyConsumptionKwh": values}


@router.post("/assessments", status_code=201)
def assess(request: AssessmentRequest, user: CurrentUser, db: Database, files: Files) -> dict:
    """Validate supported demo scope, run the engine, and save the completed run."""
    ai = request.assessment
    if abs(ai.location.latitude - 30.3203) > 0.1 or abs(ai.location.longitude - 31.7466) > 0.1:
        raise HTTPException(422, "This demo uses cached weather for 10th of Ramadan City. Choose a nearby site (within 0.1°).")
    if not ai.projectName.strip() or len(ai.projectName) > 200:
        raise HTTPException(422, "Project name must contain 1–200 characters.")
    if ai.site.availableRoofAreaM2 > 30000:
        raise HTTPException(422, "Demo roof area is limited to 30,000 m².")
    saved_work.check_references(db, user, request.projectId, request.consumptionFileId)
    try:
        payload = run_assessment(ai, request.runLlm)
        report_html = payload.pop("reportHtml")
        assessment = saved_work.save_assessment(
            db, files, user, payload, report_html, request.projectId, request.consumptionFileId,
        )
    except Exception as exc:
        logger.exception("Assessment failed")
        raise HTTPException(500, "Assessment could not be completed. Your inputs are preserved; retry or check the API logs.") from exc
    return saved_work.assessment_response(assessment)


@router.get("/projects")
def projects(user: CurrentUser, db: Database) -> list[dict]:
    return saved_work.list_projects(db, user)


@router.get("/assessments/{assessment_id}")
def reopen(assessment_id: str, user: CurrentUser, db: Database) -> dict:
    return saved_work.assessment_response(saved_work.owned_assessment(db, user, assessment_id))


@router.get("/assessments/{assessment_id}/report.pdf")
def report(assessment_id: str, user: CurrentUser, db: Database, files: Files) -> Response:
    assessment = saved_work.owned_assessment(db, user, assessment_id)
    return Response(
        saved_work.report_bytes(db, files, assessment), media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="gadded-{assessment.id}.pdf"'},
    )


@router.post("/assessments/{assessment_id}/explanation")
def explain(assessment_id: str, user: CurrentUser, db: Database) -> dict:
    """Generate the bilingual explanation once, save it, and return the saved copy afterwards."""
    assessment = saved_work.owned_assessment(db, user, assessment_id)
    if assessment.explanation is None:
        try:
            assessment.explanation = explain_assessment(assessment.payload)
        except ExplanationUnavailable as exc:
            raise HTTPException(503, "The AI explanation is unavailable right now. Your assessment is not affected.") from exc
        db.commit()
    return assessment.explanation
