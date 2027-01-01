"""Login, ownership, saved runs, files, and explanation failure through the real API."""
import io
import json

import pytest

from gadded.application import explanation as explanation_module
from gadded.api.routes import assessments as routes
from gadded.persistence.storage import StorageError, get_storage

CSV = "month,kwh\n" + "\n".join(f"{m},{100000 + m * 1000}" for m in range(1, 13))


@pytest.fixture(scope="module")
def owner(app_client):
    return app_client("Owner@Example.com")


@pytest.fixture(scope="module")
def other(app_client):
    return app_client("other@example.com")


@pytest.fixture(scope="module")
def saved(owner) -> dict:
    """One run created from an uploaded CSV."""
    upload = owner.post("/api/consumption-files", files={"file": ("bills.csv", CSV, "text/csv")})
    assert upload.status_code == 201, upload.text
    body = owner.get("/api/defaults").json()
    body["factory"]["monthlyConsumptionKwh"] = upload.json()["monthlyConsumptionKwh"]
    request = {"assessment": body, "consumptionFileId": upload.json()["fileId"]}
    response = owner.post("/api/assessments", json=request)
    assert response.status_code == 201, response.text
    return {**response.json(), "request": request}


def test_everything_private_requires_login(app_client, saved) -> None:
    anonymous = app_client()
    run = f"/api/assessments/{saved['assessmentId']}"
    for method, path in [("get", "/api/projects"), ("get", run), ("get", f"{run}/report.pdf"),
                         ("post", f"{run}/explanation"), ("get", "/api/auth/me")]:
        assert getattr(anonymous, method)(path).status_code == 401, path
    assert anonymous.post("/api/assessments", json=saved["request"]).status_code == 401
    assert anonymous.post("/api/consumption-files", files={"file": ("a.csv", CSV)}).status_code == 401


def test_login_logout_and_duplicate_accounts(app_client, owner) -> None:
    client = app_client()
    account = {"email": "OWNER@example.com", "password": "correct horse"}
    assert client.post("/api/auth/register", json=account).status_code == 409
    assert client.post("/api/auth/login", json={**account, "password": "wrong password"}).status_code == 401
    assert client.post("/api/auth/login", json={**account, "email": "none@example.com"}).status_code == 401
    response = client.post("/api/auth/login", json=account)
    assert response.status_code == 200
    assert "httponly" in response.headers["set-cookie"].lower()
    token = client.cookies["gadded_session"]
    assert client.get("/api/auth/me").json() == {"email": "owner@example.com"}
    assert client.post("/api/auth/logout").status_code == 204
    # The old token must stop working on the server, not just disappear from the browser.
    assert client.get("/api/auth/me", headers={"Cookie": f"gadded_session={token}"}).status_code == 401


def test_users_cannot_reach_each_others_work(owner, other, saved) -> None:
    run = f"/api/assessments/{saved['assessmentId']}"
    assert other.get("/api/projects").json() == []
    assert other.get(run).status_code == 404
    assert other.get(f"{run}/report.pdf").status_code == 404
    assert other.post(f"{run}/explanation").status_code == 404
    body = saved["request"]["assessment"]
    assert other.post("/api/assessments", json={"assessment": body, "projectId": saved["projectId"]}).status_code == 404
    upload = owner.post("/api/consumption-files", files={"file": ("b.csv", CSV)}).json()
    assert other.post("/api/assessments", json={"assessment": body, "consumptionFileId": upload["fileId"]}).status_code == 404


def test_reopen_returns_the_same_run_report_and_snapshot(owner, saved) -> None:
    reopened = owner.get(f"/api/assessments/{saved['assessmentId']}").json()
    assert reopened == {k: v for k, v in saved.items() if k != "request"}
    first = owner.get(f"/api/assessments/{saved['assessmentId']}/report.pdf")
    second = owner.get(f"/api/assessments/{saved['assessmentId']}/report.pdf")
    assert first.headers["content-type"] == "application/pdf"
    assert first.content.startswith(b"%PDF") and first.content == second.content
    root = get_storage().root
    snapshot = json.loads(next(root.rglob("snapshot.json")).read_text(encoding="utf-8"))
    assert snapshot["result"] == saved["result"]
    assert next(root.rglob("uploads/*.csv")).read_text() == CSV


def test_second_run_joins_the_project_for_comparison(owner, saved) -> None:
    body = json.loads(json.dumps(saved["request"]["assessment"]))
    body["site"]["availableRoofAreaM2"] = 1500
    response = owner.post("/api/assessments", json={"assessment": body, "projectId": saved["projectId"]})
    assert response.status_code == 201, response.text
    [project] = owner.get("/api/projects").json()
    assert [a["id"] for a in project["assessments"]] == [response.json()["assessmentId"], saved["assessmentId"]]
    newest, first = project["assessments"]
    assert newest["capacityKw"] < first["capacityKw"]
    assert first["npvP50Egp"] == saved["result"]["risk"]["npvP50Egp"]


def test_used_csv_cannot_be_attached_twice(owner, saved) -> None:
    assert owner.post("/api/assessments", json=saved["request"]).status_code == 404


def test_explanation_failure_leaves_the_assessment_usable(owner, saved, monkeypatch) -> None:
    path = f"/api/assessments/{saved['assessmentId']}"
    assert owner.post(f"{path}/explanation").status_code == 503
    assert owner.get(path).json()["result"] == saved["result"]
    calls = []
    text = {"summary": "s", "constraints": "c", "nextSteps": ["n"]}

    def fake(payload):
        calls.append(payload)
        return {"en": text, "ar": text, "model": "fake", "promptVersion": explanation_module.EXPLANATION_PROMPT_VERSION}

    monkeypatch.setattr(routes, "explain_assessment", fake)
    created = owner.post(f"{path}/explanation").json()
    assert owner.post(f"{path}/explanation").json() == created
    assert len(calls) == 1
    reopened = owner.get(path).json()
    assert reopened["explanation"] == created and reopened["result"] == saved["result"]


def test_bad_csv_is_rejected_and_not_stored(owner) -> None:
    before = len(list(get_storage().root.rglob("*.csv")))
    response = owner.post("/api/consumption-files", files={"file": ("x.csv", io.BytesIO(b"\xff\xfe\x00"))})
    assert response.status_code == 422
    assert len(list(get_storage().root.rglob("*.csv"))) == before


def test_storage_outage_saves_no_record(owner, saved, monkeypatch) -> None:
    before = owner.get("/api/projects").json()

    def broken(*_args):
        raise StorageError("down")

    monkeypatch.setattr(type(get_storage()), "put", broken)
    assert owner.post("/api/consumption-files", files={"file": ("c.csv", CSV)}).status_code == 503
    assert owner.post("/api/assessments", json={"assessment": saved["request"]["assessment"]}).status_code == 500
    assert owner.get("/api/projects").json() == before
