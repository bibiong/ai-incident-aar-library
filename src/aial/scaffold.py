"""Scaffolding for new reviews, and the library index.

The weekly cadence this repository is built around only survives if starting a
new review costs nothing. ``aial new`` writes a stub with the front matter
already keyed, the nine sections already headed, and the taxonomy terms listed
in comments so the author is choosing from a vocabulary rather than inventing
one at 9pm on a Sunday.
"""

from __future__ import annotations

import datetime as _dt
import re
from pathlib import Path
from typing import Optional, Sequence

from .model import Incident, load_incidents

STUB = """---
id: {incident_id}
slug: {slug}
title: {title}
operator: TODO
system: TODO
modality: TODO            # text | image | agent | multimodal | infrastructure
severity: SEV2            # SEV1 | SEV2 | SEV3 — see docs/TAXONOMY.md
lifecycle_stage: TODO     # design | data_and_training | evaluation | release_decision |
                          # deployment_configuration | runtime_operation | third_party_integration
detection_channel: TODO   # internal_monitoring | internal_red_team | external_security_researcher |
                          # journalist | user_or_customer_report | academic_research |
                          # regulator_or_law_enforcement | litigation_or_legal_discovery
confidence: medium        # high | medium | low

date_start:               # onset of the condition, or blank if not public
date_detected:            # when someone who could act first knew
date_public:              # first public disclosure
date_mitigated:           # when impact stopped growing

failure_modes:
  - TODO                  # see docs/TAXONOMY.md
harm_categories:
  - TODO
controls_failed:
  - TODO
controls_held:
  - TODO                  # positive evidence only — silence is not success
regulatory_response: []

corrective_actions:
  - ref: CA-1
    action: TODO
    type: process         # code | config | doc | process | monitoring | training | governance | legal_or_regulatory
    owner: TODO
    status: announced     # announced | verified_delivered | partial | not_committed | unknown
    verifiable: false
    note: ""

sources:
  - title: TODO
    publisher: TODO
    url: https://
    type: primary         # primary | secondary | tertiary
    accessed: {today}
---

# AAR {incident_id}: {title}

| | |
| --- | --- |
| **Operator** | |
| **System** | |
| **Severity** | |
| **Detected by** | |
| **Status** | Draft |

---

## 1. Summary

*Three to five sentences. What happened, what the impact was, what stopped it.
Written so a reader who does not work in this field can follow it.*

---

## 2. Impact

*Quantified. "Significant" is not an impact statement. Where a number is not
public, say so rather than estimating silently.*

---

## 3. Timeline

| Time (UTC) | Event | Source |
| --- | --- | --- |
| | | |

| Interval | Duration | What it measures |
| --- | --- | --- |
| Onset → detection | | Monitoring |
| Detection → public | | Disclosure posture |
| Detection → mitigation | | Playbook |

---

## 4. Contributing factors

| # | Factor | Category | Evidence |
| --- | --- | --- | --- |
| 1 | | | |

**What went right:**

---

## 5. What made this worse than it needed to be

*The incident may have been unavoidable. The severity usually was not.*

---

## 6. What would have prevented it

| Prevention | Feasible before the event | Would have prevented / only reduced |
| --- | --- | --- |
| | | |

---

## 7. Corrective actions

*Narrative on the actions in the front matter: what the operator committed to,
what this review considers still outstanding, and how an outsider could check.*

---

## 8. Lessons for the operating model

*What a team running a comparable system should change on Monday.*

---

## 9. Open questions

| Question | Why unresolved |
| --- | --- |
| | |
"""


def _slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return re.sub(r"-{2,}", "-", slug)


def next_incident_id(incidents: Sequence[Incident], year: Optional[int] = None) -> str:
    """Allocate the next sequential id, per year."""
    year = year or _dt.date.today().year
    prefix = f"AAR-{year}-"
    used = [
        int(i.incident_id[len(prefix):])
        for i in incidents
        if i.incident_id.startswith(prefix) and i.incident_id[len(prefix):].isdigit()
    ]
    return f"{prefix}{max(used, default=0) + 1:03d}"


def new_incident(
    title: str,
    incidents_dir: Path,
    date: Optional[_dt.date] = None,
    slug: Optional[str] = None,
) -> Path:
    """Write a stub review and return its path."""
    incidents_dir = Path(incidents_dir)
    incidents_dir.mkdir(parents=True, exist_ok=True)
    date = date or _dt.date.today()
    existing = load_incidents(incidents_dir) if any(incidents_dir.glob("*.md")) else []

    slug = slug or f"{date:%Y-%m}-{_slugify(title)}"
    path = incidents_dir / f"{slug}.md"
    if path.exists():
        raise FileExistsError(f"{path} already exists")

    path.write_text(
        STUB.format(
            incident_id=next_incident_id(existing, date.year),
            slug=slug,
            title=title,
            today=date.isoformat(),
        ),
        encoding="utf-8",
    )
    return path


TAXONOMY_PREAMBLE = """# Taxonomy

*Generated by `aial taxonomy-doc` from `src/aial/taxonomy.py`, which is the
single source of truth. Do not edit this file by hand — edit the module and
regenerate, so that the documentation and the validator can never disagree.*

Every enumerated field in an after-action review's front matter is validated
against these vocabularies. They are closed: `aial validate` rejects any term
not listed here. Adding a term is a code change, reviewed alongside the incident
that motivated it, which keeps vocabulary drift visible in the git history
rather than accumulating silently.

Two vocabularies do the most work and are worth reading carefully. **Failure
modes** describe the mechanism — how the failure happened. **Harm categories**
describe the outcome — who was hurt and how. Keeping them apart is what lets
the analysis ask whether a given mechanism reliably produces a given harm.
"""

TAXONOMY_SECTIONS = [
    ("Severity", "severity", "Assigned by this library, not by the operator."),
    ("Lifecycle stage", "lifecycle_stage", "Where the failure was introduced."),
    ("Failure modes", "failure_modes", "The mechanism. Multiple per incident."),
    ("Harm categories", "harm_categories", "The outcome. Multiple per incident."),
    ("Detection channel", "detection_channel", "Who found it first. Exactly one per incident."),
    (
        "Control classes",
        "controls_failed",
        "Used for both `controls_failed` and `controls_held`. A control is "
        "recorded as held only on positive evidence that it functioned; silence "
        "is not success.",
    ),
    ("Corrective action types", "action_type", "How the action is delivered."),
    ("Corrective action status", "action_status", "What is publicly known about delivery."),
    ("Source types", "source_type", "See docs/SOURCING_STANDARDS.md."),
    ("Confidence", "confidence", "The library's confidence in its own account."),
]


def build_taxonomy_doc(path: Path) -> Path:
    """Regenerate docs/TAXONOMY.md from the taxonomy module."""
    from .taxonomy import VOCABULARIES

    lines = [TAXONOMY_PREAMBLE]
    for heading, key, note in TAXONOMY_SECTIONS:
        vocab = VOCABULARIES[key]
        lines += ["", f"## {heading}", "", note, "", "| Term | Definition |", "| --- | --- |"]
        for term, definition in vocab.items():
            lines.append(f"| `{term}` | {definition} |")
    lines += [
        "",
        "---",
        "",
        "## Verifiability",
        "",
        "Each corrective action also carries a boolean `verifiable`, which is not "
        "a vocabulary but is the field the ledger turns on. It is `true` only "
        "where a person outside the organisation could establish whether the "
        "action was taken. See "
        "[SOURCING_STANDARDS.md](SOURCING_STANDARDS.md).",
        "",
    ]
    path = Path(path)
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def build_json_schema(path: Path) -> Path:
    """Emit a JSON Schema for the front matter, generated from the taxonomy.

    The Python validator is the enforcing implementation. This file exists so
    that the contract is readable by tooling outside this repository — an
    editor, a CI step in another language, or anyone who wants to check a
    review without installing the package. It is generated rather than
    maintained so that it cannot drift from `taxonomy.py`.
    """
    import json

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

    def enum(vocab, description):
        return {"type": "string", "enum": sorted(vocab), "description": description}

    def enum_array(vocab, description, min_items=1):
        return {
            "type": "array",
            "minItems": min_items,
            "items": {"type": "string", "enum": sorted(vocab)},
            "description": description,
        }

    nullable_date = {
        "anyOf": [{"type": "string", "format": "date"}, {"type": "null"}],
        "description": "ISO date, or null where not publicly established. Never estimated.",
    }

    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "https://example.invalid/ai-incident-aar-library/incident.schema.json",
        "title": "AI incident after-action review",
        "description": (
            "Front matter of an after-action review. Generated from "
            "src/aial/taxonomy.py by `aial run-all`; do not edit by hand. The "
            "authoritative validator is `aial validate`, which additionally "
            "enforces the sourcing standard and timeline consistency."
        ),
        "type": "object",
        "additionalProperties": False,
        "required": [
            "id",
            "slug",
            "title",
            "operator",
            "system",
            "severity",
            "lifecycle_stage",
            "detection_channel",
            "confidence",
            "failure_modes",
            "harm_categories",
            "corrective_actions",
            "sources",
        ],
        "properties": {
            "id": {"type": "string", "pattern": r"^AAR-\d{4}-\d{3}$"},
            "slug": {"type": "string", "pattern": r"^[a-z0-9][a-z0-9-]*$"},
            "title": {"type": "string", "minLength": 10},
            "operator": {"type": "string"},
            "system": {"type": "string"},
            "modality": {"type": "string"},
            "severity": enum(SEVERITY, "Assigned by this library, not the operator."),
            "lifecycle_stage": enum(LIFECYCLE_STAGE, "Where the failure was introduced."),
            "detection_channel": enum(DETECTION_CHANNEL, "Who found it first."),
            "confidence": enum(CONFIDENCE, "This library's confidence in its own account."),
            "date_start": nullable_date,
            "date_detected": nullable_date,
            "date_public": nullable_date,
            "date_mitigated": nullable_date,
            "failure_modes": enum_array(FAILURE_MODE, "Mechanism, not outcome."),
            "harm_categories": enum_array(HARM_CATEGORY, "Outcome, not mechanism."),
            "controls_failed": enum_array(CONTROL, "Controls that did not hold.", min_items=0),
            "controls_held": enum_array(
                CONTROL, "Controls recorded as holding on positive evidence only.", min_items=0
            ),
            "regulatory_response": {"type": "array", "items": {"type": "string"}},
            "corrective_actions": {
                "type": "array",
                "minItems": 1,
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["ref", "action", "type", "owner", "status"],
                    "properties": {
                        "ref": {"type": "string"},
                        "action": {"type": "string"},
                        "type": enum(ACTION_TYPE, "How the action is delivered."),
                        "owner": {"type": "string", "minLength": 1},
                        "status": enum(ACTION_STATUS, "What is publicly known about delivery."),
                        "verifiable": {
                            "type": "boolean",
                            "description": (
                                "True only where someone outside the organisation "
                                "could establish whether the action was taken."
                            ),
                        },
                        "note": {"type": "string"},
                    },
                },
            },
            "sources": {
                "type": "array",
                "minItems": 3,
                "description": "Minimum three, of which at least one must be primary.",
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["title", "publisher", "url", "type"],
                    "properties": {
                        "title": {"type": "string"},
                        "publisher": {"type": "string", "minLength": 1},
                        "url": {"type": "string", "format": "uri", "pattern": "^https://"},
                        "type": enum(SOURCE_TYPE, "See docs/SOURCING_STANDARDS.md."),
                        "accessed": nullable_date,
                    },
                },
            },
        },
    }

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    return path


def build_index(incidents: Sequence[Incident], path: Path) -> Path:
    """Regenerate incidents/INDEX.md."""
    lines = [
        "# Incident Index",
        "",
        "*Generated by `aial index`. Do not edit by hand.*",
        "",
        f"{len(incidents)} after-action reviews.",
        "",
        "| ID | Date public | Incident | Operator | Severity | Found by |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for inc in incidents:
        lines.append(
            "| {id} | {date} | [{title}]({slug}.md) | {operator} | {sev} | {chan} |".format(
                id=inc.incident_id,
                date=inc.date_public.isoformat() if inc.date_public else "—",
                title=inc.title,
                slug=inc.slug,
                operator=inc.operator,
                sev=inc.severity,
                chan=inc.detection_channel.replace("_", " "),
            )
        )
    lines += [
        "",
        "Cross-incident analysis is in [`reports/`](../reports/00_EXECUTIVE_SUMMARY.md).",
        "",
    ]
    path = Path(path)
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
