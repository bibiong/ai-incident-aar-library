"""Cross-incident analysis.

A single after-action review tells you about one failure. The reason to keep
them in a structured library is that the twelfth review lets you ask questions
the first eleven could not answer: which control fails most often, how long
these things run before anyone notices, and whether the organisations involved
find their own problems.

Every function here takes the list of incidents and returns plain data. The
reporting layer does the prose; nothing in this module writes an opinion.
"""

from __future__ import annotations

import statistics
from collections import Counter
from itertools import combinations
from typing import Any, Dict, List, Optional, Sequence

import pandas as pd

from .model import Incident
from .taxonomy import INTERNAL_CHANNELS


def to_frame(incidents: Sequence[Incident]) -> pd.DataFrame:
    """One row per incident."""
    return pd.DataFrame([i.to_row() for i in incidents])


def _counts(incidents: Sequence[Incident], attr: str) -> Counter:
    c: Counter = Counter()
    for inc in incidents:
        value = getattr(inc, attr)
        if isinstance(value, list):
            c.update(value)
        else:
            c[value] += 1
    return c


def _summarise(values: Sequence[Optional[int]]) -> Dict[str, Any]:
    """Descriptive stats over an interval, tolerant of unknown dates.

    ``n_known`` is reported alongside every statistic because the denominator
    is doing real work here: several of these incidents have no public start
    date, and a median computed over four of twelve values should not be
    presented as though it were computed over twelve.
    """
    known = [v for v in values if v is not None]
    if not known:
        return {"n_known": 0, "median": None, "mean": None, "min": None, "max": None}
    return {
        "n_known": len(known),
        "median": float(statistics.median(known)),
        "mean": round(float(statistics.mean(known)), 1),
        "min": min(known),
        "max": max(known),
    }


# --------------------------------------------------------------------------
# Detection
# --------------------------------------------------------------------------


def detection_profile(incidents: Sequence[Incident]) -> Dict[str, Any]:
    """Who found these failures, and how long they ran first."""
    channels = _counts(incidents, "detection_channel")
    external = [i for i in incidents if i.externally_detected]
    internal = [i for i in incidents if not i.externally_detected]

    return {
        "n_incidents": len(incidents),
        "by_channel": dict(channels.most_common()),
        "n_external": len(external),
        "n_internal": len(internal),
        "external_share": round(len(external) / len(incidents), 3) if incidents else None,
        "internal_channels": sorted(INTERNAL_CHANNELS),
        "dwell_days_all": _summarise([i.dwell_days for i in incidents]),
        "dwell_days_external": _summarise([i.dwell_days for i in external]),
        "dwell_days_internal": _summarise([i.dwell_days for i in internal]),
        "disclosure_lag_days": _summarise([i.disclosure_lag_days for i in incidents]),
        "mitigation_days": _summarise([i.mitigation_days for i in incidents]),
        "mitigation_days_external": _summarise([i.mitigation_days for i in external]),
        "mitigation_days_internal": _summarise([i.mitigation_days for i in internal]),
    }


# --------------------------------------------------------------------------
# Failure modes and controls
# --------------------------------------------------------------------------


def failure_mode_profile(incidents: Sequence[Incident]) -> Dict[str, Any]:
    counts = _counts(incidents, "failure_modes")
    return {
        "counts": dict(counts.most_common()),
        "n_distinct": len(counts),
        "mean_modes_per_incident": round(
            sum(len(i.failure_modes) for i in incidents) / len(incidents), 2
        )
        if incidents
        else None,
        "singletons": sorted(m for m, n in counts.items() if n == 1),
    }


def failure_mode_cooccurrence(incidents: Sequence[Incident], min_count: int = 2) -> List[Dict[str, Any]]:
    """Pairs of failure modes that appear together.

    Co-occurrence is more useful than frequency for prioritising controls: a
    mode that only ever appears alongside another is usually downstream of it,
    and fixing the upstream one is the cheaper intervention.
    """
    pairs: Counter = Counter()
    for inc in incidents:
        for a, b in combinations(sorted(set(inc.failure_modes)), 2):
            pairs[(a, b)] += 1
    return [
        {"mode_a": a, "mode_b": b, "n": n, "incidents": _incidents_with_both(incidents, a, b)}
        for (a, b), n in pairs.most_common()
        if n >= min_count
    ]


def _incidents_with_both(incidents: Sequence[Incident], a: str, b: str) -> List[str]:
    return [i.incident_id for i in incidents if a in i.failure_modes and b in i.failure_modes]


def control_profile(incidents: Sequence[Incident]) -> Dict[str, Any]:
    """How often each control class failed, versus how often it held.

    The ratio is the interesting column. A control that appears only in the
    failed list across the whole library is either genuinely weak everywhere or
    — more often — a control nobody has actually implemented, being blamed as
    though it existed.
    """
    failed = _counts(incidents, "controls_failed")
    held = _counts(incidents, "controls_held")
    rows = []
    for control in sorted(set(failed) | set(held)):
        f, h = failed.get(control, 0), held.get(control, 0)
        rows.append(
            {
                "control": control,
                "failed": f,
                "held": h,
                "appearances": f + h,
                "failure_rate": round(f / (f + h), 3) if (f + h) else None,
            }
        )
    rows.sort(key=lambda r: (-r["failed"], r["control"]))
    return {"controls": rows, "n_distinct": len(rows)}


# --------------------------------------------------------------------------
# Harm, severity, lifecycle
# --------------------------------------------------------------------------


def harm_profile(incidents: Sequence[Incident]) -> Dict[str, Any]:
    return {
        "harm_categories": dict(_counts(incidents, "harm_categories").most_common()),
        "severity": dict(_counts(incidents, "severity").most_common()),
        "lifecycle_stage": dict(_counts(incidents, "lifecycle_stage").most_common()),
        "modality": dict(_counts(incidents, "modality").most_common()),
        "operators": dict(_counts(incidents, "operator").most_common()),
    }


# --------------------------------------------------------------------------
# Corrective actions
# --------------------------------------------------------------------------


def corrective_action_profile(incidents: Sequence[Incident]) -> Dict[str, Any]:
    """The ledger view: what was promised, and how much of it is checkable.

    ``verifiable`` is the field that matters. An operator can announce a
    "strengthened review process" and nobody outside can ever tell whether it
    happened; an operator that publishes its system prompts to a public
    repository has made a commitment a stranger can audit. Counting the two
    separately is the only way to distinguish a corrective action from a press
    release.
    """
    by_type: Counter = Counter()
    by_status: Counter = Counter()
    total = 0
    verifiable = 0
    for inc in incidents:
        for action in inc.corrective_actions:
            total += 1
            by_type[action.action_type] += 1
            by_status[action.status] += 1
            if action.verifiable:
                verifiable += 1
    return {
        "n_actions": total,
        "n_verifiable": verifiable,
        "verifiable_share": round(verifiable / total, 3) if total else None,
        "mean_actions_per_incident": round(total / len(incidents), 2) if incidents else None,
        "by_type": dict(by_type.most_common()),
        "by_status": dict(by_status.most_common()),
    }


def action_ledger(incidents: Sequence[Incident]) -> pd.DataFrame:
    """Every corrective action across the library, one per row."""
    rows = []
    for inc in incidents:
        for action in inc.corrective_actions:
            rows.append(
                {
                    "incident_id": inc.incident_id,
                    "incident": inc.title,
                    "operator": inc.operator,
                    "ref": action.ref,
                    "action": action.action,
                    "type": action.action_type,
                    "owner": action.owner,
                    "status": action.status,
                    "verifiable": action.verifiable,
                    "note": action.note,
                }
            )
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# Evidence quality — the library auditing itself
# --------------------------------------------------------------------------


def evidence_profile(incidents: Sequence[Incident]) -> Dict[str, Any]:
    total = sum(len(i.sources) for i in incidents)
    primary = sum(len(i.primary_sources) for i in incidents)
    return {
        "n_sources": total,
        "n_primary": primary,
        "primary_share": round(primary / total, 3) if total else None,
        "mean_sources_per_incident": round(total / len(incidents), 2) if incidents else None,
        "confidence": dict(_counts(incidents, "confidence").most_common()),
        "incidents_without_primary": [
            i.incident_id for i in incidents if not i.primary_sources
        ],
    }


# --------------------------------------------------------------------------
# Assembly
# --------------------------------------------------------------------------


def findings(incidents: Sequence[Incident]) -> Dict[str, Any]:
    """The complete machine-readable analysis, written to reports/findings.json."""
    return {
        "library": {
            "n_incidents": len(incidents),
            "coverage_start": min((i.year_month for i in incidents), default=None),
            "coverage_end": max((i.year_month for i in incidents), default=None),
            "incident_ids": [i.incident_id for i in incidents],
        },
        "detection": detection_profile(incidents),
        "failure_modes": failure_mode_profile(incidents),
        "failure_mode_cooccurrence": failure_mode_cooccurrence(incidents),
        "controls": control_profile(incidents),
        "harm": harm_profile(incidents),
        "corrective_actions": corrective_action_profile(incidents),
        "evidence": evidence_profile(incidents),
    }
