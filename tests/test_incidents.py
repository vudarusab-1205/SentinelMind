from datetime import datetime, timezone

import pytest
from pydantic import ValidationError

from app.schemas.incidents import (
    FeedbackCreate,
    IncidentCreate,
    Indicator,
    Recommendation,
    Severity,
)


def test_valid_incident_strips_whitespace() -> None:
    incident = IncidentCreate.model_validate(
        {
            "title": "  Suspicious login  ",
            "narrative": "  Repeated failures from a new country.  ",
            "source": "  demo  ",
            "observed_at": "2026-12-17T12:00:00Z",
        }
    )

    assert incident.title == "Suspicious login"
    assert incident.narrative == "Repeated failures from a new country."
    assert incident.source == "demo"
    assert incident.observed_at == datetime(2026, 12, 17, 12, 0, tzinfo=timezone.utc)


def test_blank_narrative_is_rejected() -> None:
    with pytest.raises(ValidationError):
        IncidentCreate(title="Phishing report", narrative="   ")


def test_missing_title_is_rejected() -> None:
    with pytest.raises(ValidationError):
        IncidentCreate.model_validate({"narrative": "A user reported a suspicious link."})


def test_unknown_field_is_rejected() -> None:
    with pytest.raises(ValidationError):
        IncidentCreate.model_validate(
            {
                "title": "Beacon",
                "narrative": "Host called an unusual domain.",
                "executed": True,
            }
        )


def test_invalid_observed_at_is_rejected() -> None:
    with pytest.raises(ValidationError):
        IncidentCreate.model_validate(
            {
                "title": "Beacon",
                "narrative": "Host called an unusual domain.",
                "observed_at": "yesterday",
            }
        )


def test_empty_source_becomes_none() -> None:
    incident = IncidentCreate(title="Beacon", narrative="Host called an unusual domain.", source="  ")

    assert incident.source is None


def test_severity_rejects_unknown_value() -> None:
    with pytest.raises(ValueError):
        Severity("urgent")


def test_indicator_requires_type_and_value() -> None:
    with pytest.raises(ValidationError):
        Indicator(type="domain", value="  ")


def test_recommendation_defaults_memory_ids_to_empty() -> None:
    step = Recommendation(title="Check the mailbox rule", rationale="Similar phishing cases used a forwarding rule.")

    assert step.memory_ids == []


def test_feedback_requires_resolution() -> None:
    with pytest.raises(ValidationError):
        FeedbackCreate.model_validate({"helpful": True, "notes": "Matched a prior case."})
