"""Command line interface.

    aial validate     check every review against the schema, taxonomy and sourcing rules
    aial stats        one-screen summary of the library
    aial index        regenerate incidents/INDEX.md
    aial figures      regenerate the figures
    aial reports      regenerate the reports, findings.json and the CSV extracts
    aial new          scaffold a new review
    aial run-all      validate, then regenerate everything
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import sys
from pathlib import Path
from typing import List, Optional, Sequence

from . import analysis, figures, reports, scaffold
from .model import load_incidents
from .validate import has_errors, validate_all

ROOT = Path(__file__).resolve().parents[2]
INCIDENTS = ROOT / "incidents"
REPORTS = ROOT / "reports"


def _load(args) -> List:
    return load_incidents(args.incidents)


def cmd_validate(args) -> int:
    incidents = _load(args)
    findings = validate_all(incidents)
    errors = [f for f in findings if f.severity == "error"]
    warnings = [f for f in findings if f.severity == "warning"]

    for finding in findings:
        print(finding)

    print(
        f"\n{len(incidents)} reviews checked — "
        f"{len(errors)} error(s), {len(warnings)} warning(s)"
    )
    if errors:
        return 1
    print("All reviews conform to the schema, taxonomy and sourcing standard.")
    return 0


def cmd_stats(args) -> int:
    incidents = _load(args)
    data = analysis.findings(incidents)
    det = data["detection"]
    acts = data["corrective_actions"]
    ev = data["evidence"]

    print(f"Incidents            {len(incidents)}")
    print(f"Coverage             {data['library']['coverage_start']} to {data['library']['coverage_end']}")
    print(
        f"Externally detected  {det['n_external']}/{len(incidents)}"
        f"  ({det['external_share']:.0%})"
    )
    dwell = det["dwell_days_all"]
    if dwell["n_known"]:
        print(
            f"Dwell (median)       {dwell['median']:.0f} days "
            f"(known for {dwell['n_known']}/{len(incidents)})"
        )
    print(f"Corrective actions   {acts['n_actions']} ({acts['verifiable_share']:.0%} verifiable)")
    print(f"Sources              {ev['n_sources']} ({ev['primary_share']:.0%} primary)")
    print("\nTop failure mechanisms")
    for mode, count in list(data["failure_modes"]["counts"].items())[:6]:
        print(f"  {count:>2}  {mode.replace('_', ' ')}")
    print("\nMost-failed controls")
    for row in data["controls"]["controls"][:6]:
        print(f"  {row['failed']:>2}  {row['control'].replace('_', ' ')}")
    return 0


def cmd_index(args) -> int:
    incidents = _load(args)
    path = scaffold.build_index(incidents, Path(args.incidents) / "INDEX.md")
    print(f"wrote {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}")
    return 0


def cmd_taxonomy_doc(args) -> int:
    path = scaffold.build_taxonomy_doc(ROOT / "docs" / "TAXONOMY.md")
    print(f"wrote {path}")
    return 0


def cmd_figures(args) -> int:
    incidents = _load(args)
    for path in figures.generate_all(incidents, Path(args.reports) / "figures"):
        print(f"wrote {path.name}")
    return 0


def cmd_reports(args) -> int:
    incidents = _load(args)
    for path in reports.generate_all(incidents, Path(args.reports)):
        print(f"wrote {path.name}")
    return 0


def cmd_new(args) -> int:
    date = _dt.date.fromisoformat(args.date) if args.date else None
    path = scaffold.new_incident(args.title, Path(args.incidents), date=date, slug=args.slug)
    print(f"created {path}")
    print("\nNext: fill the front matter, then run `make validate`.")
    print("Sourcing rules: docs/SOURCING_STANDARDS.md")
    return 0


def cmd_run_all(args) -> int:
    incidents = _load(args)
    findings = validate_all(incidents)
    for finding in findings:
        print(finding)
    if has_errors(findings):
        print("\nValidation failed — reports not regenerated.")
        return 1
    print(f"\n{len(incidents)} reviews validated.\n")

    scaffold.build_index(incidents, Path(args.incidents) / "INDEX.md")
    print("wrote incidents/INDEX.md")
    scaffold.build_taxonomy_doc(ROOT / "docs" / "TAXONOMY.md")
    print("wrote docs/TAXONOMY.md")
    scaffold.build_json_schema(ROOT / "schema" / "incident.schema.json")
    print("wrote schema/incident.schema.json")
    for path in figures.generate_all(incidents, Path(args.reports) / "figures"):
        print(f"wrote reports/figures/{path.name}")
    for path in reports.generate_all(incidents, Path(args.reports)):
        rel = path.relative_to(Path(args.reports))
        print(f"wrote reports/{rel}")
    print("\nDone.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aial",
        description="AI Incident After-Action Library",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--incidents", default=str(INCIDENTS), help="incident directory")
    parser.add_argument("--reports", default=str(REPORTS), help="report output directory")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("validate", help="check every review").set_defaults(func=cmd_validate)
    sub.add_parser("stats", help="summarise the library").set_defaults(func=cmd_stats)
    sub.add_parser("index", help="regenerate the incident index").set_defaults(func=cmd_index)
    sub.add_parser("taxonomy-doc", help="regenerate docs/TAXONOMY.md").set_defaults(
        func=cmd_taxonomy_doc
    )
    sub.add_parser("figures", help="regenerate figures").set_defaults(func=cmd_figures)
    sub.add_parser("reports", help="regenerate reports").set_defaults(func=cmd_reports)
    sub.add_parser("run-all", help="validate then regenerate everything").set_defaults(func=cmd_run_all)

    new = sub.add_parser("new", help="scaffold a new review")
    new.add_argument("title", help="incident title")
    new.add_argument("--date", help="incident date (YYYY-MM-DD), defaults to today")
    new.add_argument("--slug", help="override the generated slug")
    new.set_defaults(func=cmd_new)

    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
