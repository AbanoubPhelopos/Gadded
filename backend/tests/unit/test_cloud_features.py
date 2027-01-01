"""CSV parsing, OBS adapter, and explanation grounding, all without network access."""
import json
from types import SimpleNamespace

import pytest

from gadded.application.assessment import run_assessment
from gadded.application.consumption_csv import parse_consumption_csv
from gadded.application.explanation import ExplanationUnavailable, build_facts, explain_assessment
from gadded.contracts import load_assessment_input
from gadded.core.config import get_settings
from gadded.core.security import hash_password, verify_password
from gadded.persistence.storage import ObsStorage, StorageError

ROWS = [f"{m},{m * 1000}" for m in range(1, 13)]


def test_csv_accepts_excel_bom_and_any_month_order() -> None:
    content = "\ufeffMonth, kWh \n" + "\n".join(reversed(ROWS))
    assert parse_consumption_csv(content.encode()) == [m * 1000.0 for m in range(1, 13)]


@pytest.mark.parametrize("text", [
    "", "a,b\n1,2", "month,kwh\n" + "\n".join(ROWS[:11]), "month,kwh\n" + "\n".join([*ROWS, "1,5"]),
    "month,kwh\n" + "\n".join([*ROWS[:11], "12,-4"]), "month,kwh\n" + "\n".join([*ROWS[:11], "12,nan"]),
    "month,kwh\n" + "\n".join([*ROWS[:11], "12"]), "month,kwh\n" + "\n".join([*ROWS[:11], "13,4"]),
    "month,kwh\n" + "x" * 70000,
])
def test_csv_rejects_incomplete_or_invalid_data(text: str) -> None:
    with pytest.raises(ValueError):
        parse_consumption_csv(text.encode())


def test_password_hash_is_salted_and_verifiable() -> None:
    first, second = hash_password("secret pass"), hash_password("secret pass")
    assert first != second and "secret" not in first
    assert verify_password("secret pass", first) and not verify_password("other pass", first)


def test_obs_adapter_uploads_downloads_and_reports_errors() -> None:
    class FakeObs:
        def __init__(self) -> None:
            self.objects: dict = {}

        def putContent(self, bucket, key, content, headers):  # noqa: N802 - SDK name
            self.objects[bucket, key] = (content, headers.contentType)
            return SimpleNamespace(status=200)

        def getObject(self, bucket, key, loadStreamInMemory):  # noqa: N802, N803 - SDK names
            assert loadStreamInMemory
            if (bucket, key) not in self.objects:
                return SimpleNamespace(status=404, errorCode="NoSuchKey")
            return SimpleNamespace(status=200, body=SimpleNamespace(buffer=self.objects[bucket, key][0]))

    client = FakeObs()
    storage = ObsStorage(client, "private-bucket")
    storage.put("a/report.pdf", b"%PDF", "application/pdf")
    assert client.objects["private-bucket", "a/report.pdf"] == (b"%PDF", "application/pdf")
    assert storage.get("a/report.pdf") == b"%PDF"
    with pytest.raises(StorageError, match="NoSuchKey"):
        storage.get("missing")


@pytest.fixture(scope="module")
def payload() -> dict:
    return run_assessment(load_assessment_input(get_settings().data_dir / "golden_case.json"))


class FakeModel:
    def __init__(self, *replies: str) -> None:
        self.replies, self.requests = list(replies), []
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    def _create(self, **request):
        self.requests.append(request)
        content = self.replies.pop(0)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=content))])


def _reply(en: str, ar: str) -> str:
    def part(text: str) -> dict:
        return {"summary": text, "constraints": "Check the cited source.", "nextSteps": ["Collect interval data"]}
    return json.dumps({"en": part(en), "ar": part(ar)}, ensure_ascii=False)


def test_explanation_accepts_only_numbers_from_the_assessment(payload: dict) -> None:
    capacity = build_facts(payload)["recommendedCapacity"].split()[0]
    arabic = capacity.translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩"))
    good = "```json\n" + _reply(f"Install {capacity} kW.", f"القدرة {arabic} كيلوواط.") + "\n```"
    model = FakeModel(_reply("Install 987654 kW.", "مناسب."), good)
    result = explain_assessment(payload, model, "test-model")
    assert len(model.requests) == 2  # the invented number was rejected, then retried
    assert capacity in result["en"]["summary"] and result["model"] == "test-model"
    assert payload["result"]["status"].replace("_", " ") in model.requests[0]["messages"][1]["content"]


@pytest.mark.parametrize("reply", ["not json", "{}", '{"en": {}, "ar": {}}'])
def test_explanation_failure_is_reported_not_invented(payload: dict, reply: str) -> None:
    with pytest.raises(ExplanationUnavailable):
        explain_assessment(payload, FakeModel(reply, reply), "test-model")


def test_explanation_requires_configuration(payload: dict, monkeypatch) -> None:
    monkeypatch.delenv("MAAS_API_KEY", raising=False)
    with pytest.raises(ExplanationUnavailable, match="not configured"):
        explain_assessment(payload)
