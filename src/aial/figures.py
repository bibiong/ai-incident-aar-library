"""Figure generation.

Six figures, each answering one question. Charts that answer no question are
decoration, and decoration in an incident report costs credibility rather than
building it.
"""

from __future__ import annotations

from pathlib import Path
from typing import List, Sequence

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

from . import analysis  # noqa: E402
from .model import Incident  # noqa: E402

INK = "#1f2933"
ACCENT = "#b45309"
MUTED = "#9aa5b1"
HELD = "#0f766e"

plt.rcParams.update(
    {
        "figure.dpi": 140,
        "savefig.dpi": 140,
        "font.size": 9,
        "axes.edgecolor": MUTED,
        "axes.labelcolor": INK,
        "text.color": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.autolayout": True,
    }
)


def _save(fig, out_dir: Path, name: str) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / name
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def _label(term: str) -> str:
    return term.replace("_", " ")


def _clip(text: str, limit: int) -> str:
    """Truncate at a word boundary rather than mid-word."""
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(",;:—-") + "…"


def fig_detection_channel(incidents: Sequence[Incident], out_dir: Path) -> Path:
    profile = analysis.detection_profile(incidents)
    data = profile["by_channel"]
    names = list(data)[::-1]
    values = [data[n] for n in names]
    colours = [HELD if n in profile["internal_channels"] else ACCENT for n in names]

    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    ax.barh([_label(n) for n in names], values, color=colours)
    for i, v in enumerate(values):
        ax.text(v + 0.08, i, str(v), va="center", fontsize=8)
    ax.set_xlabel("incidents")
    ax.set_title(
        f"Who found it first — {profile['n_external']} of {profile['n_incidents']} "
        "surfaced outside the operator",
        loc="left",
        fontsize=10,
        weight="bold",
    )
    ax.set_xlim(0, max(values) + 1)
    ax.set_xticks(range(0, max(values) + 2))
    return _save(fig, out_dir, "01_detection_channel.png")


def fig_failure_modes(incidents: Sequence[Incident], out_dir: Path) -> Path:
    counts = analysis.failure_mode_profile(incidents)["counts"]
    names = list(counts)[::-1]
    values = [counts[n] for n in names]

    fig, ax = plt.subplots(figsize=(7.2, max(3.2, 0.26 * len(names))))
    ax.barh([_label(n) for n in names], values, color=ACCENT)
    for i, v in enumerate(values):
        ax.text(v + 0.08, i, str(v), va="center", fontsize=8)
    ax.set_xlabel("incidents in which this mechanism appears")
    ax.set_title("Failure mechanisms across the library", loc="left", fontsize=10, weight="bold")
    ax.set_xlim(0, max(values) + 1)
    ax.set_xticks(range(0, max(values) + 2))
    return _save(fig, out_dir, "02_failure_modes.png")


def fig_controls(incidents: Sequence[Incident], out_dir: Path) -> Path:
    rows = analysis.control_profile(incidents)["controls"]
    rows = [r for r in rows if r["appearances"] > 0][::-1]
    names = [_label(r["control"]) for r in rows]
    failed = [r["failed"] for r in rows]
    held = [r["held"] for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, max(3.4, 0.28 * len(names))))
    ax.barh(names, failed, color=ACCENT, label="failed")
    ax.barh(names, held, left=failed, color=HELD, label="held")
    ax.set_xlabel("incidents")
    ax.set_title(
        "Control classes: where they failed, where they held", loc="left", fontsize=10, weight="bold"
    )
    ax.legend(frameon=False, loc="lower right", fontsize=8)
    return _save(fig, out_dir, "03_control_effectiveness.png")


def fig_dwell(incidents: Sequence[Incident], out_dir: Path) -> Path:
    known = [i for i in incidents if i.dwell_days is not None]
    known.sort(key=lambda i: i.dwell_days or 0)
    names = [f"{i.incident_id}  {i.operator}" for i in known]
    values = [i.dwell_days for i in known]
    colours = [ACCENT if i.externally_detected else HELD for i in known]

    fig, ax = plt.subplots(figsize=(7.6, max(3.2, 0.3 * len(names))))
    ax.barh(names, values, color=colours)
    for i, v in enumerate(values):
        ax.text(v + max(values) * 0.012, i, f"{v}d", va="center", fontsize=8)
    ax.set_xlabel("days from onset to first detection")
    ax.set_title(
        "Dwell time, where onset is publicly known\n"
        "orange = found externally, teal = found by the operator",
        loc="left",
        fontsize=10,
        weight="bold",
    )
    return _save(fig, out_dir, "04_dwell_time.png")


def fig_timeline(incidents: Sequence[Incident], out_dir: Path) -> Path:
    dated = [i for i in incidents if i.date_public]
    dated.sort(key=lambda i: i.date_public)

    fig, ax = plt.subplots(figsize=(8.0, max(3.4, 0.34 * len(dated))))
    for row, inc in enumerate(dated):
        start = inc.date_start or inc.date_detected or inc.date_public
        ax.plot(
            [start, inc.date_public],
            [row, row],
            color=MUTED,
            linewidth=1.4,
            zorder=1,
            solid_capstyle="round",
        )
        ax.scatter(
            [inc.date_public],
            [row],
            s=34,
            color=ACCENT if inc.externally_detected else HELD,
            zorder=2,
        )
    ax.set_yticks(range(len(dated)))
    ax.set_yticklabels([f"{i.incident_id}  {_clip(i.title, 46)}" for i in dated], fontsize=8)
    ax.invert_yaxis()
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    ax.set_title(
        "Onset to public disclosure\ndot = the day it became public",
        loc="left",
        fontsize=10,
        weight="bold",
    )
    ax.grid(axis="x", color=MUTED, alpha=0.25, linewidth=0.6)
    return _save(fig, out_dir, "05_timeline.png")


def fig_actions(incidents: Sequence[Incident], out_dir: Path) -> Path:
    profile = analysis.corrective_action_profile(incidents)
    by_type = profile["by_type"]
    names = list(by_type)[::-1]
    values = [by_type[n] for n in names]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.4))
    ax1.barh([_label(n) for n in names], values, color=ACCENT)
    ax1.set_xlabel("corrective actions")
    ax1.set_title("By type", loc="left", fontsize=10, weight="bold")

    verifiable = profile["n_verifiable"]
    other = profile["n_actions"] - verifiable
    ax2.bar(["externally\nverifiable", "announced\nonly"], [verifiable, other], color=[HELD, MUTED])
    for i, v in enumerate([verifiable, other]):
        ax2.text(i, v + 0.3, str(v), ha="center", fontsize=9)
    ax2.set_ylabel("corrective actions")
    ax2.set_title(
        f"{profile['verifiable_share']:.0%} can be checked from outside",
        loc="left",
        fontsize=10,
        weight="bold",
    )
    return _save(fig, out_dir, "06_corrective_actions.png")


def generate_all(incidents: Sequence[Incident], out_dir: Path) -> List[Path]:
    return [
        fig_detection_channel(incidents, out_dir),
        fig_failure_modes(incidents, out_dir),
        fig_controls(incidents, out_dir),
        fig_dwell(incidents, out_dir),
        fig_timeline(incidents, out_dir),
        fig_actions(incidents, out_dir),
    ]
