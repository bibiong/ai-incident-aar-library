"""Unit tests for the validator, the parser and the analysis layer.

These use synthetic reviews rather than the real library, so that a change in
the incident set cannot mask a regression in the code that reads it.
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path

import pytest

from aial import analysis, scaffold
from aial.model import ParseError, load_incidents, parse_incident
from aial.validate import validate_all, validate_incident

GOOD = """\
---
id: AAR-2025-900
slug: test-incident
title: A test incident
operator: TestCorp
system: Test system
modality: text
severity: SEV2
lifecycle_stage: evaluation
detection_channel: external_security_researcher
confidence: high
date_start: 2025-01-01
date_detected: 2025-01-11
date_public: 2025-01-15
date_mitigated: 2025-01-12
failure_modes:
  - evaluation_gap
  - excessive_agency
harm_categories:
  - privacy_and_data_exposure
controls_failed:
  - pre_deployment_evaluation
controls_held:
  - incident_response_process
regulatory_response: []
corrective_actions:
  - ref: CA-1
    action: Did a thing
    type: code
    owner: TestCorp
    status: verified_delivered
    verifiable: true
sources:
  - title: A primary source
    publisher: TestCorp
    url: https://example.com/a
    type: primary
    accessed: 2026-08-17
  - title: A secondary source
    publisher: A Newsroom
    url: https://example.com/b
    type: secondary
  - title: Another secondary source
    publisher: Another Newsroom
    url: https://example.com/c
    type: secondary
---

{sections}
"""

SECTIONS = "\n\n".join(
    f"## {s}\n\nplaceholder"
    for s in [
        "1. Summary",
        "2. Impact",
        "3. Timeline",
        "4. Contributing factors",
        "5. What made this worse than it needed to be",
        "6. What would have prevented it",
        "7. Corrective actions",
        "8. Lessons for the operating model",
        "9. Open questions",
    ]
)


def write(tmp_path: Path, body: str, name: str = "test-incident.md") -> Path:
    path = tmp_path / name
    path.write_text(body, encoding="utf-8")
    return path


@pytest.fixture
def good_file(tmp_path):
    return write(tmp_path, GOOD.format(sections=SECTIONS))


# -- parsing ---------------------------------------------------------------


def test_parses_front_matter_and_body(good_file):
    inc = parse_incident(good_file)
    assert inc.incident_id == "AAR-2025-900"
    assert inc.date_start == dt.date(2025, 1, 1)
    assert inc.failure_modes == ["evaluation_gap", "excessive_agency"]
    assert len(inc.sections()) == 9


def test_missing_front_matter_raises(tmp_path):
    path = write(tmp_path, "# Just a heading\n")
    with pytest.raises(ParseError):
        parse_incident(path)


def test_derived_intervals(good_file):
    inc = parse_incident(good_file)
    assert inc.dwell_days == 10
    assert inc.disclosure_lag_days == 4
    assert inc.mitigation_days == 1
    assert inc.externally_detected is True


def test_internal_detection_is_not_external(tmp_path):
    body = GOOD.format(sections=SECTIONS).replace(
        "detection_channel: external_security_researcher",
        "detection_channel: internal_monitoring",
    )
    inc = parse_incident(write(tmp_path, body))
    assert inc.externally_detected is False


def test_unknown_dates_yield_none(tmp_path):
    body = GOOD.format(sections=SECTIONS).replace("date_start: 2025-01-01", "date_start:")
    inc = parse_incident(write(tmp_path, body))
    assert inc.date_start is None
    assert inc.dwell_days is None


# -- validation ------------------------------------------------------------


def test_good_incident_has_no_errors(good_file):
    findings = validate_incident(parse_incident(good_file))
    assert not [f for f in findings if f.severity == "error"]


def test_unknown_taxonomy_term_is_an_error(tmp_path):
    body = GOOD.format(sections=SECTIONS).replace("- evaluation_gap", "- made_up_mode")
    findings = validate_incident(parse_incident(write(tmp_path, body)))
    assert any(f.rule == "vocabulary" and f.severity == "error" for f in findings)


def test_too_few_sources_is_an_error(tmp_path):
    body = GOOD.format(sections=SECTIONS)
    body = body.split("  - title: A secondary source")[0] + "---\n\n" + SECTIONS
    findings = validate_incident(parse_incident(write(tmp_path, body)))
    assert any(f.rule == "sourcing" and f.severity == "error" for f in findings)


def test_no_primary_source_is_an_error(tmp_path):
    body = GOOD.format(sections=SECTIONS).replace("    type: primary", "    type: secondary")
    findings = validate_incident(parse_incident(write(tmp_path, body)))
    assert any("primary" in f.message for f in findings if f.severity == "error")


def test_missing_section_is_an_error(tmp_path):
    trimmed = SECTIONS.replace("## 5. What made this worse than it needed to be\n\nplaceholder", "")
    findings = validate_incident(parse_incident(write(tmp_path, GOOD.format(sections=trimmed))))
    assert any(f.rule == "section" for f in findings)


def test_backwards_timeline_is_an_error(tmp_path):
    body = GOOD.format(sections=SECTIONS).replace("date_public: 2025-01-15", "date_public: 2025-01-02")
    findings = validate_incident(parse_incident(write(tmp_path, body)))
    assert any(f.rule == "timeline" and f.severity == "error" for f in findings)


def test_slug_must_match_filename(tmp_path):
    path = write(tmp_path, GOOD.format(sections=SECTIONS), name="wrong-name.md")
    findings = validate_incident(parse_incident(path))
    assert any(f.rule == "filename" for f in findings)


def test_empty_controls_held_warns_but_does_not_error(tmp_path):
    body = GOOD.format(sections=SECTIONS).replace(
        "controls_held:\n  - incident_response_process", "controls_held: []"
    )
    findings = validate_incident(parse_incident(write(tmp_path, body)))
    assert any(f.rule == "controls-held" and f.severity == "warning" for f in findings)
    assert not [f for f in findings if f.severity == "error"]


def test_duplicate_ids_are_caught(tmp_path):
    write(tmp_path, GOOD.format(sections=SECTIONS))
    dup = GOOD.format(sections=SECTIONS).replace("slug: test-incident", "slug: test-incident-2")
    write(tmp_path, dup, name="test-incident-2.md")
    findings = validate_all(load_incidents(tmp_path))
    assert any(f.rule == "uniqueness" for f in findings)


# -- analysis --------------------------------------------------------------


@pytest.fixture
def two_incidents(tmp_path):
    write(tmp_path, GOOD.format(sections=SECTIONS))
    second = (
        GOOD.format(sections=SECTIONS)
        .replace("id: AAR-2025-900", "id: AAR-2025-901")
        .replace("slug: test-incident", "slug: second-incident")
        .replace("detection_channel: external_security_researcher", "detection_channel: internal_monitoring")
    )
    write(tmp_path, second, name="second-incident.md")
    return load_incidents(tmp_path)


def test_detection_profile_counts_external_correctly(two_incidents):
    profile = analysis.detection_profile(two_incidents)
    assert profile["n_incidents"] == 2
    assert profile["n_external"] == 1
    assert profile["n_internal"] == 1
    assert profile["external_share"] == 0.5


def test_summarise_reports_its_own_denominator(two_incidents):
    stats = analysis.detection_profile(two_incidents)["dwell_days_all"]
    assert stats["n_known"] == 2
    assert stats["median"] == 10


def test_cooccurrence_finds_the_pair(two_incidents):
    pairs = analysis.failure_mode_cooccurrence(two_incidents, min_count=2)
    assert pairs and pairs[0]["n"] == 2
    assert {pairs[0]["mode_a"], pairs[0]["mode_b"]} == {"evaluation_gap", "excessive_agency"}


def test_control_profile_separates_failed_from_held(two_incidents):
    rows = {r["control"]: r for r in analysis.control_profile(two_incidents)["controls"]}
    assert rows["pre_deployment_evaluation"]["failed"] == 2
    assert rows["pre_deployment_evaluation"]["held"] == 0
    assert rows["incident_response_process"]["held"] == 2


def test_action_ledger_is_flat(two_incidents):
    ledger = analysis.action_ledger(two_incidents)
    assert len(ledger) == 2
    assert set(ledger["incident_id"]) == {"AAR-2025-900", "AAR-2025-901"}


def test_findings_payload_is_json_serialisable(two_incidents):
    import json

    json.dumps(analysis.findings(two_incidents), default=str)


# -- scaffolding -----------------------------------------------------------


def test_new_incident_scaffold_parses(tmp_path):
    path = scaffold.new_incident("A brand new incident", tmp_path, date=dt.date(2026, 8, 17))
    inc = parse_incident(path)
    assert inc.incident_id == "AAR-2026-001"
    assert inc.slug == path.stem
    assert len(inc.sections()) == 9


def test_new_incident_increments_ids(tmp_path):
    scaffold.new_incident("First", tmp_path, date=dt.date(2026, 8, 17))
    second = scaffold.new_incident("Second", tmp_path, date=dt.date(2026, 8, 17))
    assert parse_incident(second).incident_id == "AAR-2026-002"


def test_new_incident_refuses_to_overwrite(tmp_path):
    scaffold.new_incident("First", tmp_path, date=dt.date(2026, 8, 17))
    with pytest.raises(FileExistsError):
        scaffold.new_incident("First", tmp_path, date=dt.date(2026, 8, 17))


def test_scaffold_stub_does_not_validate_clean(tmp_path):
    """A stub must fail validation — otherwise TODOs could reach the library."""
    path = scaffold.new_incident("Stub", tmp_path, date=dt.date(2026, 8, 17))
    findings = validate_incident(parse_incident(path))
    assert [f for f in findings if f.severity == "error"]


def test_taxonomy_doc_generation(tmp_path):
    path = scaffold.build_taxonomy_doc(tmp_path / "TAXONOMY.md")
    text = path.read_text(encoding="utf-8")
    assert "`indirect_prompt_injection`" in text
    assert "`verified_delivered`" in text


def test_json_schema_matches_taxonomy(tmp_path):
    """The generated schema must carry the same vocabulary as the validator."""
    import json

    from aial.taxonomy import FAILURE_MODE, SEVERITY

    path = scaffold.build_json_schema(tmp_path / "incident.schema.json")
    schema = json.loads(path.read_text(encoding="utf-8"))
    props = schema["properties"]
    assert set(props["severity"]["enum"]) == set(SEVERITY)
    assert set(props["failure_modes"]["items"]["enum"]) == set(FAILURE_MODE)
    assert props["sources"]["minItems"] == 3
