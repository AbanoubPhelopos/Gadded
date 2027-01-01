"""Transport-specific request shapes composed from canonical domain contracts."""
from pydantic import BaseModel, Field, field_validator

from gadded.contracts import AssessmentInput


class AssessmentRequest(BaseModel):
    """Canonical input, optional vendor search, and where to save the run."""

    assessment: AssessmentInput
    runLlm: bool = False
    projectId: str | None = None
    consumptionFileId: str | None = None


class Credentials(BaseModel):
    email: str = Field(max_length=254, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    password: str = Field(min_length=8, max_length=128)

    @field_validator("email")
    @classmethod
    def _lowercase(cls, value: str) -> str:
        return value.lower()
