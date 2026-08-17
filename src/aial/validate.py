"""Validation rules for after-action reviews.

The validator is the quality control on the library. It enforces three
different kinds of rule, and the distinction matters:

* **Structural** — the file parses, the required fields exist, the nine
  sections are present.
* **Vocabulary** — every enumerated value is a term the taxonomy knows about.
* **Evidential** — the claims are sourced to the standard set out in
  ``docs/SOURCING_STANDARDS.md``, and the timeline is internally consistent.

The third class is the one that earns its keep. Writing incident reviews from
public reporting means the failure mode of the *library itself* is confident
narration of things that did not happen, and the countermeasure is a machine
check that refuses to accept an incident with no primary source behind it.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Sequence

from .model import REQUIRED_SECTIONS, Incident
from .taxonomy import (
    ACTION_STATUS,
    ACTION_TYPE,
    CONFIDENCE,
    CONTROL,
    DETECTION_CHANNEL,
    FAILURE_MODE,
    HARM_CATEGORY,
    LIFECYCLE_STAGE,
    SEVERITY,
    SOURCE_TYPE,
)

# An incident carried by fewer than this many sources is not well enough
# established to publish, whatever the author believes about it.
MIN_SOURCES = 3
MIN_PRIMARY_SOURCES = 1


@dataclass(frozen=True)
class Finding:
    incident_id: str
    rule: str
    message: str
    severity: str  # "error" blocks the build; "warning" is advisory

    def __str__(self) -> str:
        return f"[{self.severity.upper():7}] {self.incident_id or '?':<12} {self.rule}: {self.message}"


def _check_vocab(
    inc: Incident, field_name: str, values: Sequence[str], allowed: Iterable[str]
) -> List[Finding]:
    allowed = set(allowed)
    return [
        Finding(inc.incident_id, "vocabulary", f"{field_name}: unknown term {v!r}", "error")
        for v in values
        if v not in allowed
    ]


def validate_incident(inc: Incident) -> List[Finding]:
    """Return every finding for a single incident. Empty means clean."""
    out: List[Finding] = []
    ident = inc.incident_id or str(inc.path.name)

    # -- structural -------------------------------------------------------
    for field_name, value in [
        ("id", inc.incident_id),
        ("slug", inc.slug),
        ("title", inc.title),
        ("operator", inc.operator),
        ("system", inc.system),
        ("severity", inc.severity),
        ("lifecycle_stage", inc.lifecycle_stage),
        ("detection_channel", inc.detection_channel),
        ("confidence", inc.confidence),
    ]:
        if not value:
            out.append(Finding(ident, "required-field", f"{field_name} is empty", "error"))

    if inc.slug and inc.path.stem != inc.slug:
        out.append(
            Finding(
                ident,
                "filename",
                f"filename {inc.path.stem!r} does not match slug {inc.slug!r}",
                "error",
            )
        )

    present = set(inc.sections())
    for section in REQUIRED_SECTIONS:
        if section not in present:
            out.append(Finding(ident, "section", f"missing section '{section}'", "error"))

    # -- vocabulary -------------------------------------------------------
    out += _check_vocab(inc, "severity", [inc.severity], SEVERITY)
    out += _check_vocab(inc, "lifecycle_stage", [inc.lifecycle_stage], LIFECYCLE_STAGE)
    out += _check_vocab(inc, "detection_channel", [inc.detection_channel], DETECTION_CHANNEL)
    out += _check_vocab(inc, "confidence", [inc.confidence], CONFIDENCE)
    out += _check_vocab(inc, "failure_modes", inc.failure_modes, FAILURE_MODE)
    out += _check_vocab(inc, "harm_categories", inc.harm_categories, HARM_CATEGORY)
    out += _check_vocab(inc, "controls_failed", inc.controls_failed, CONTROL)
    out += _check_vocab(inc, "controls_held", inc.controls_held, CONTROL)

    if not inc.failure_modes:
        out.append(Finding(ident, "required-field", "no failure_modes recorded", "error"))
    if not inc.harm_categories:
        out.append(Finding(ident, "required-field", "no harm_categories recorded", "error"))

    # A review that records only what broke, and never what held, is not an
    # analysis — it is a complaint. The controls that worked are the ones
    # somebody will propose removing next quarter.
    if not inc.controls_held:
        out.append(
            Finding(ident, "controls-held", "no controls_held recorded — did nothing work?", "warning")
        )

    # -- corrective actions ----------------------------------------------
    for action in inc.corrective_actions:
        if action.action_type not in ACTION_TYPE:
            out.append(
                Finding(ident, "vocabulary", f"action {action.ref}: unknown type {action.action_type!r}", "error")
            )
        if action.status not in ACTION_STATUS:
            out.append(
                Finding(ident, "vocabulary", f"action {action.ref}: unknown status {action.status!r}", "error")
            )
        if not action.owner:
            out.append(
                Finding(ident, "action-owner", f"action {action.ref} has no owner", "error")
            )
    if not inc.corrective_actions:
        out.append(Finding(ident, "required-field", "no corrective_actions recorded", "error"))

    # -- evidence ---------------------------------------------------------
    if len(inc.sources) < MIN_SOURCES:
        out.append(
            Finding(
                ident,
                "sourcing",
                f"{len(inc.sources)} sources, minimum is {MIN_SOURCES}",
                "error",
            )
        )
    if len(inc.primary_sources) < MIN_PRIMARY_SOURCES:
        out.append(
            Finding(
                ident,
                "sourcing",
                f"{len(inc.primary_sources)} primary sources, minimum is {MIN_PRIMARY_SOURCES}",
                "error",
            )
        )
    for src in inc.sources:
        if src.source_type not in SOURCE_TYPE:
            out.append(
                Finding(ident, "vocabulary", f"source {src.url!r}: unknown type {src.source_type!r}", "error")
            )
        if not src.url.startswith("http"):
            out.append(Finding(ident, "sourcing", f"source {src.title!r} has no usable URL", "error"))
        if not src.publisher:
            out.append(Finding(ident, "sourcing", f"source {src.title!r} has no publisher", "error"))

    # -- timeline consistency ---------------------------------------------
    # Ordering is checked rather than assumed, because a timeline that runs
    # backwards is the most common symptom of a date copied from a summary
    # article rather than read off a primary record.
    ordered = [
        ("date_start", inc.date_start),
        ("date_detected", inc.date_detected),
        ("date_public", inc.date_public),
    ]
    known = [(name, d) for name, d in ordered if d is not None]
    for (a_name, a), (b_name, b) in zip(known, known[1:]):
        if b < a:
            out.append(
                Finding(ident, "timeline", f"{b_name} ({b}) precedes {a_name} ({a})", "error")
            )
    if inc.date_mitigated and inc.date_detected and inc.date_mitigated < inc.date_detected:
        out.append(
            Finding(
                ident,
                "timeline",
                f"date_mitigated ({inc.date_mitigated}) precedes date_detected ({inc.date_detected})",
                "warning",
            )
        )

    # A "low confidence" incident that reads as settled fact is worse than no
    # incident at all, so it is flagged for a human to re-read the prose.
    if inc.confidence == "low":
        out.append(
            Finding(ident, "confidence", "low confidence — check prose attributes rather than asserts", "warning")
        )

    return out


def validate_all(incidents: Sequence[Incident]) -> List[Finding]:
    """Validate each incident, plus the cross-incident invariants."""
    out: List[Finding] = []
    for inc in incidents:
        out += validate_incident(inc)

    seen_ids: dict = {}
    seen_slugs: dict = {}
    for inc in incidents:
        if inc.incident_id in seen_ids:
            out.append(
                Finding(inc.incident_id, "uniqueness", f"duplicate id, also used by {seen_ids[inc.incident_id]}", "error")
            )
        seen_ids[inc.incident_id] = inc.path.name
        if inc.slug in seen_slugs:
            out.append(
                Finding(inc.incident_id, "uniqueness", f"duplicate slug {inc.slug!r}", "error")
            )
        seen_slugs[inc.slug] = inc.path.name

    return out


def has_errors(findings: Sequence[Finding]) -> bool:
    return any(f.severity == "error" for f in findings)


def validate_directory(directory: Path) -> List[Finding]:
    from .model import load_incidents

    return validate_all(load_incidents(directory))
