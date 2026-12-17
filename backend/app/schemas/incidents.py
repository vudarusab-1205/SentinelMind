from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator


class Severity(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"


class IncidentCreate(BaseModel):
    """Analyst-submitted incident. Analysis is added later; this only validates the report."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200)
    narrative: str = Field(min_length=1, max_length=20_000)
    source: str | None = Field(default=None, max_length=200)
    observed_at: datetime | None = None

    @field_validator("source")
    @classmethod
    def blank_source_is_missing(cls, value: str | None) -> str | None:
        if value is None or value == "":
            return None
        return value


class Indicator(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    type: str = Field(min_length=1, max_length=64)
    value: str = Field(min_length=1, max_length=512)


class Recommendation(BaseModel):
    """A suggested investigation step. It is never an action the system has taken."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200)
    rationale: str = Field(min_length=1, max_length=4_000)
    memory_ids: list[str] = Field(default_factory=list)


class FeedbackCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    helpful: bool
    notes: str = Field(min_length=1, max_length=5_000)
    confirmed_resolution: str = Field(min_length=1, max_length=10_000)
