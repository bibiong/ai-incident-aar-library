# Methodology

How an incident gets into this library, what the review is required to contain,
and what the analysis layer can and cannot tell you.

---

## 1. What counts as an incident

An entry is created where **all** of the following hold:

- An AI system was a proximate contributor to the outcome, not merely present.
- The outcome is documented in public primary sources meeting
  [SOURCING_STANDARDS.md](SOURCING_STANDARDS.md).
- There is a control question worth asking — something an operator could
  plausibly have done differently.

Excluded: model capability demonstrations with no deployed harm; research
findings without a production system; incidents where AI involvement is claimed
but unevidenced; and anything whose only support is aggregator content.

Deliberately included: incidents where nothing bad actually happened. The Amazon
Q wiper prompt (AAR-2025-006) did not execute, and the EchoLeak vulnerability
(AAR-2025-004) has no confirmed exploitation. Both are in the library because a
review process that only examines realised harm learns at the rate at which
harm occurs, which is slow, expensive, and always retrospective. Near-misses are
the cheap lessons.

## 2. Selection and its bias

The twelve backfilled incidents were selected for **documentation quality and
failure-mode diversity**, not sampled at random. That is a defensible choice for
a library whose purpose is to teach control design, and an indefensible one for
any claim about frequency. The consequences are set out in
[LIMITATIONS.md](LIMITATIONS.md) and should be read before any number here is
cited.

Diversity was managed against three axes: mechanism (security, model behaviour,
agentic action, policy, misuse), lifecycle stage, and detection channel. Where
two candidate incidents shared all three, the better-documented one was taken.

## 3. The review format

Nine sections, in a fixed order, checked by the validator. The order is not
cosmetic — each section is written before the next, so that analysis cannot be
retrofitted to a conclusion.

| § | Section | Purpose |
| --- | --- | --- |
| 1 | Summary | Legible to someone outside the field |
| 2 | Impact | Quantified, with unknowns stated as unknowns |
| 3 | Timeline | Including the gaps, which are the informative part |
| 4 | Contributing factors | Plural, with what went right recorded explicitly |
| 5 | What made this worse than it needed to be | Severity is usually more avoidable than occurrence |
| 6 | What would have prevented it | Honest about feasibility and cost |
| 7 | Corrective actions | With owners and verifiability |
| 8 | Lessons for the operating model | What a comparable team changes on Monday |
| 9 | Open questions | Recorded rather than resolved |

Sections 4 and 5 are separated on purpose. Whether an incident happened and how
bad it got are different questions with different controls, and merging them
produces reviews that identify a cause and stop.

Section 4 requires **what went right**. Controls that fired correctly are the
ones somebody proposes cutting next quarter, and a review that never names them
supplies the ammunition. Where nothing is recorded — as in AAR-2025-007 and
AAR-2026-001 — the emptiness is itself the finding, and the validator raises a
warning to make sure a human looked at it.

## 4. Blameless, and what that actually constrains

The reviews ask what made an outcome likely, not who was on shift. Where an
individual's action is a documented fact — AAR-2025-003 involves an
unauthorised change by an employee — the review records the action and then
asks the only useful question: why was the action *possible*? A named individual
as a root cause is a sign the analysis stopped early.

## 5. Structured front matter

Each review carries YAML front matter with the fields the analysis layer reads.
This is written by hand, not extracted from the prose, which is a deliberate
cost: choosing a failure mode from a closed vocabulary forces a judgement that
prose lets you avoid.

Controlled vocabularies are in [TAXONOMY.md](TAXONOMY.md) and are the single
source of truth in `src/aial/taxonomy.py`. Adding a term is a code change,
reviewed alongside the incident that motivated it.

## 6. Severity

Assigned by this review against the definitions in
[TAXONOMY.md](TAXONOMY.md), not taken from the operator. Operators rarely
publish severity ratings, and where they do the scales are not comparable
between organisations. A consistent, stated, arguable scale is more useful than
a mixture of incomparable internal ones.

## 7. Dates and derived intervals

Four dates are recorded where public: onset, detection, public disclosure,
mitigation. Three intervals are derived:

| Interval | Measures |
| --- | --- |
| Onset → detection | Monitoring coverage |
| Detection → public | Disclosure posture |
| Detection → mitigation | Playbook quality |

Unknown dates are left blank and every statistic reports its own denominator.
Where a date is known only to the month, the review says so in the timeline and
the interval carries a stated tolerance.

## 8. Analysis

`src/aial/analysis.py` computes only descriptive statistics: frequencies,
co-occurrence, medians and ranges with explicit `n`. Nothing in this library
supports inferential claims, and no function attempts one. With twelve
incidents, the honest analytical output is a well-organised description.

## 9. Regeneration

Reports and figures are generated from the reviews on every change, so a
document can never disagree with the data behind it:

```bash
make reports
```

CI runs the test suite and a full validation pass on every push.
