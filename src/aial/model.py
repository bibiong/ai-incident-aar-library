"""Parsing and the in-memory representation of an after-action review.

An AAR on disk is a single Markdown file with a YAML front-matter block. The
front matter carries everything the analysis layer needs; the prose carries
everything a human needs. Neither is derived from the other, which is a
deliberate cost: the structured fields must be written, not inferred, and that
act of writing is where most of the analytical work actually happens.
"""

from __future__ import annotations

import datetime as _dt
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml

FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", re.DOTALL)

# The nine sections every AAR carries, in order. Checked by the validator so
# that a review cannot quietly omit the sections people are tempted to skip —
# which are, reliably, 5, 6 and 9.
REQUIRED_SECTIONS = [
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


class ParseError(ValueError):
    """Raised when a file cannot be read as an AAR at all."""


def _as_date(value: Any) -> Optional[_dt.date]:
    """Coerce a front-matter value to a date, tolerating nulls and strings."""
    if value in (None, "", "unknown"):
        return None
    if isinstance(value, _dt.datetime):
        return value.date()
    if isinstance(value, _dt.date):
        return value
    if isinstance(value, str):
        return _dt.date.fromisoformat(value.strip())
    raise ParseError(f"cannot read {value!r} as a date")


@dataclass(frozen=True)
class Source:
    title: str
    publisher: str
    url: str
    source_type: str
    accessed: Optional[_dt.date] = None

    @classmethod
    def from_dict(cls, raw: Dict[str, Any]) -> "Source":
        return cls(
            title=str(raw.get("title", "")).strip(),
            publisher=str(raw.get("publisher", "")).strip(),
            url=str(raw.get("url", "")).strip(),
            source_type=str(raw.get("type", "")).strip(),
            accessed=_as_date(raw.get("accessed")),
        )


@dataclass(frozen=True)
class CorrectiveAction:
    ref: str
    action: str
    action_type: str
    owner: str
    status: str
    verifiable: bool
    note: str = ""

    @classmethod
    def from_dict(cls, raw: Dict[str, Any]) -> "CorrectiveAction":
        return cls(
            ref=str(raw.get("ref", "")).strip(),
            action=str(raw.get("action", "")).strip(),
            action_type=str(raw.get("type", "")).strip(),
            owner=str(raw.get("owner", "")).strip(),
            status=str(raw.get("status", "")).strip(),
            verifiable=bool(raw.get("verifiable", False)),
            note=str(raw.get("note", "")).strip(),
        )


@dataclass
class Incident:
    """One after-action review."""

    incident_id: str
    slug: str
    title: str
    path: Path
    operator: str
    system: str
    modality: str
    severity: str
    lifecycle_stage: str
    detection_channel: str
    confidence: str
    date_start: Optional[_dt.date]
    date_detected: Optional[_dt.date]
    date_public: Optional[_dt.date]
    date_mitigated: Optional[_dt.date]
    failure_modes: List[str] = field(default_factory=list)
    harm_categories: List[str] = field(default_factory=list)
    controls_failed: List[str] = field(default_factory=list)
    controls_held: List[str] = field(default_factory=list)
    regulatory_response: List[str] = field(default_factory=list)
    corrective_actions: List[CorrectiveAction] = field(default_factory=list)
    sources: List[Source] = field(default_factory=list)
    body: str = ""

    # -- derived intervals ------------------------------------------------
    #
    # Each of these measures a different control, which is why they are kept
    # apart rather than collapsed into a single "time to fix".

    @staticmethod
    def _delta(later: Optional[_dt.date], earlier: Optional[_dt.date]) -> Optional[int]:
        if later is None or earlier is None:
            return None
        return (later - earlier).days

    @property
    def dwell_days(self) -> Optional[int]:
        """Start to detection. Measures monitoring."""
        return self._delta(self.date_detected, self.date_start)

    @property
    def disclosure_lag_days(self) -> Optional[int]:
        """Detection to public disclosure. Measures transparency posture."""
        return self._delta(self.date_public, self.date_detected)

    @property
    def mitigation_days(self) -> Optional[int]:
        """Detection to mitigation. Measures playbook quality."""
        return self._delta(self.date_mitigated, self.date_detected)

    @property
    def externally_detected(self) -> bool:
        from .taxonomy import INTERNAL_CHANNELS

        return self.detection_channel not in INTERNAL_CHANNELS

    @property
    def year_month(self) -> str:
        anchor = self.date_start or self.date_detected or self.date_public
        return anchor.strftime("%Y-%m") if anchor else "unknown"

    @property
    def primary_sources(self) -> List[Source]:
        return [s for s in self.sources if s.source_type == "primary"]

    def sections(self) -> Dict[str, str]:
        """Split the prose body into its numbered sections."""
        out: Dict[str, str] = {}
        current: Optional[str] = None
        buf: List[str] = []
        for line in self.body.splitlines():
            if line.startswith("## "):
                if current is not None:
                    out[current] = "\n".join(buf).strip()
                current = line[3:].strip()
                buf = []
            elif current is not None:
                buf.append(line)
        if current is not None:
            out[current] = "\n".join(buf).strip()
        return out

    def to_row(self) -> Dict[str, Any]:
        """Flatten to one record for tabular analysis."""
        return {
            "incident_id": self.incident_id,
            "slug": self.slug,
            "title": self.title,
            "operator": self.operator,
            "system": self.system,
            "modality": self.modality,
            "severity": self.severity,
            "lifecycle_stage": self.lifecycle_stage,
            "detection_channel": self.detection_channel,
            "externally_detected": self.externally_detected,
            "confidence": self.confidence,
            "date_start": self.date_start,
            "date_detected": self.date_detected,
            "date_public": self.date_public,
            "date_mitigated": self.date_mitigated,
            "dwell_days": self.dwell_days,
            "disclosure_lag_days": self.disclosure_lag_days,
            "mitigation_days": self.mitigation_days,
            "n_failure_modes": len(self.failure_modes),
            "n_harm_categories": len(self.harm_categories),
            "n_controls_failed": len(self.controls_failed),
            "n_controls_held": len(self.controls_held),
            "n_corrective_actions": len(self.corrective_actions),
            "n_verifiable_actions": sum(1 for a in self.corrective_actions if a.verifiable),
            "n_sources": len(self.sources),
            "n_primary_sources": len(self.primary_sources),
            "regulatory_response": bool(self.regulatory_response),
        }


def parse_incident(path: Path) -> Incident:
    """Read one AAR file into an :class:`Incident`."""
    text = Path(path).read_text(encoding="utf-8")
    match = FRONT_MATTER_RE.match(text)
    if not match:
        raise ParseError(f"{path}: no YAML front-matter block found")

    try:
        meta = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError as exc:  # pragma: no cover - depends on malformed input
        raise ParseError(f"{path}: front matter is not valid YAML: {exc}") from exc
    if not isinstance(meta, dict):
        raise ParseError(f"{path}: front matter must be a mapping")

    def lst(key: str) -> List[str]:
        value = meta.get(key) or []
        if isinstance(value, str):
            return [value]
        return [str(v).strip() for v in value]

    return Incident(
        incident_id=str(meta.get("id", "")).strip(),
        slug=str(meta.get("slug", "")).strip(),
        title=str(meta.get("title", "")).strip(),
        path=Path(path),
        operator=str(meta.get("operator", "")).strip(),
        system=str(meta.get("system", "")).strip(),
        modality=str(meta.get("modality", "")).strip(),
        severity=str(meta.get("severity", "")).strip(),
        lifecycle_stage=str(meta.get("lifecycle_stage", "")).strip(),
        detection_channel=str(meta.get("detection_channel", "")).strip(),
        confidence=str(meta.get("confidence", "")).strip(),
        date_start=_as_date(meta.get("date_start")),
        date_detected=_as_date(meta.get("date_detected")),
        date_public=_as_date(meta.get("date_public")),
        date_mitigated=_as_date(meta.get("date_mitigated")),
        failure_modes=lst("failure_modes"),
        harm_categories=lst("harm_categories"),
        controls_failed=lst("controls_failed"),
        controls_held=lst("controls_held"),
        regulatory_response=lst("regulatory_response"),
        corrective_actions=[
            CorrectiveAction.from_dict(a) for a in (meta.get("corrective_actions") or [])
        ],
        sources=[Source.from_dict(s) for s in (meta.get("sources") or [])],
        body=match.group(2),
    )


# Files in incidents/ that are not reviews: the generated index and the
# rejection log. Anything else starting with an underscore is also skipped.
NON_INCIDENT_FILES = {"INDEX.md", "README.md"}


def load_incidents(directory: Path) -> List[Incident]:
    """Load every AAR in ``directory``, sorted by incident id."""
    directory = Path(directory)
    files = sorted(
        p
        for p in directory.glob("*.md")
        if not p.name.startswith("_") and p.name not in NON_INCIDENT_FILES
    )
    incidents = [parse_incident(p) for p in files]
    return sorted(incidents, key=lambda i: i.incident_id)
