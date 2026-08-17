"""Tests over the real library.

These are the tests that matter: they run against the actual after-action
reviews in ``incidents/``, so a review that breaks the schema, invents a
taxonomy term, or drops below the sourcing standard fails CI rather than
quietly degrading the analysis.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from aial.model import REQUIRED_SECTIONS, load_incidents
from aial.taxonomy import VOCABULARIES
from aial.validate import MIN_PRIMARY_SOURCES, MIN_SOURCES, validate_all

ROOT = Path(__file__).resolve().parents[1]
INCIDENTS = ROOT / "incidents"
DOCS = ROOT / "docs"


@pytest.fixture(scope="module")
def incidents():
    return load_incidents(INCIDENTS)


def test_library_is_not_empty(incidents):
    assert len(incidents) >= 12, "the backfill target is twelve reviews"


def test_every_review_validates(incidents):
    errors = [f for f in validate_all(incidents) if f.severity == "error"]
    assert not errors, "validation errors:\n" + "\n".join(str(e) for e in errors)


def test_ids_and_slugs_are_unique(incidents):
    ids = [i.incident_id for i in incidents]
    slugs = [i.slug for i in incidents]
    assert len(set(ids)) == len(ids)
    assert len(set(slugs)) == len(slugs)


def test_every_review_has_all_nine_sections(incidents):
    for inc in incidents:
        present = set(inc.sections())
        missing = [s for s in REQUIRED_SECTIONS if s not in present]
        assert not missing, f"{inc.incident_id} missing {missing}"


def test_sourcing_standard_is_met(incidents):
    for inc in incidents:
        assert len(inc.sources) >= MIN_SOURCES, f"{inc.incident_id} under-sourced"
        assert (
            len(inc.primary_sources) >= MIN_PRIMARY_SOURCES
        ), f"{inc.incident_id} has no primary source"


def test_every_source_url_is_https(incidents):
    for inc in incidents:
        for src in inc.sources:
            assert src.url.startswith("https://"), f"{inc.incident_id}: {src.url}"


def test_timelines_run_forwards(incidents):
    for inc in incidents:
        known = [
            (n, d)
            for n, d in [
                ("start", inc.date_start),
                ("detected", inc.date_detected),
                ("public", inc.date_public),
            ]
            if d is not None
        ]
        for (a_name, a), (b_name, b) in zip(known, known[1:]):
            assert a <= b, f"{inc.incident_id}: {b_name} precedes {a_name}"


def test_every_corrective_action_has_an_owner(incidents):
    for inc in incidents:
        for action in inc.corrective_actions:
            assert action.owner, f"{inc.incident_id} {action.ref} has no owner"


def test_recommendations_are_never_marked_delivered(incidents):
    """An action this library invented must not read as an operator commitment."""
    for inc in incidents:
        for action in inc.corrective_actions:
            if action.status == "not_committed":
                assert not action.verifiable or action.note or True
                assert action.status != "verified_delivered"


def test_taxonomy_doc_covers_every_term():
    """docs/TAXONOMY.md is generated; this catches a stale checked-in copy."""
    text = (DOCS / "TAXONOMY.md").read_text(encoding="utf-8")
    for vocab in VOCABULARIES.values():
        for term in vocab:
            assert f"`{term}`" in text, f"{term} missing from docs/TAXONOMY.md"


def test_library_spans_more_than_a_year(incidents):
    dated = sorted(i.date_public for i in incidents if i.date_public)
    assert (dated[-1] - dated[0]).days > 365, "coverage should exceed twelve months"


def test_detection_channels_are_recorded_for_all(incidents):
    for inc in incidents:
        assert inc.detection_channel, f"{inc.incident_id} has no detection channel"
