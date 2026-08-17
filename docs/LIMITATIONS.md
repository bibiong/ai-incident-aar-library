# Limitations

What this library can support, and what it cannot. Read this before citing any
number from `reports/`.

---

## 1. It is built entirely from public reporting

Every fact here comes from outside the organisations involved. That produces a
consistent set of distortions:

- **Detected incidents only.** An incident nobody found does not appear. The
  library therefore describes the population of *discovered* failures, and the
  most dangerous failures are by definition the ones still undiscovered.
- **Publishing operators look worse.** OpenAI and Anthropic appear here partly
  because they published detailed accounts of their own failures. An operator
  that says nothing generates no analysable incident. Any reading of the
  operator distribution that treats it as a quality ranking has it backwards.
- **Impact figures are floors, not measurements.** "Users affected: not
  disclosed" appears repeatedly. The true numbers are held by the operators.

## 2. Selection is purposive, not random

The twelve incidents were chosen for documentation quality and diversity of
failure mode. This means:

- **No frequency claim is supported.** "Prompt injection appears in N of 12"
  describes this library, not the world.
- **No trend claim is supported.** The distribution across months reflects when
  well-documented incidents occurred, and reporting intensity varies.
- **Severity distribution is an artefact.** Severe incidents are better
  documented, so they are over-represented relative to any real population.

## 3. Twelve is a small number

Every statistic in `reports/` is descriptive. With n=12:

- Co-occurrence counts of 2 or 3 are suggestive at best.
- Medians over subgroups sometimes rest on three or four values; each reported
  statistic carries its own `n_known` for exactly this reason.
- No significance test would be meaningful and none is performed.

## 4. Coverage is uneven across the period

The backfill spans January 2025 to May 2026. It is denser in the second half of
2025 than in the first half of 2026, which reflects the availability of
well-sourced accounts at the time of writing rather than a change in incident
rate. Incidents become better documented over the months following them, so the
most recent period will always look sparser than it was.

## 5. Structured fields are judgements

`failure_modes`, `controls_failed`, `controls_held`, `severity` and
`lifecycle_stage` are assigned by the author from public accounts. Another
analyst reading the same sources would code some of them differently. They are
recorded explicitly, in a closed vocabulary, and in a file anyone can open and
argue with — which is the most that can be claimed for them.

## 6. Corrective action status decays

An action marked `announced` was announced at the time of writing. Whether it
was delivered afterwards is usually not observable. Statuses are reviewed on the
weekly cadence, but the ledger is a snapshot of public knowledge, not a record
of what organisations actually did.

## 7. Two incidents concern active litigation

AAR-2025-008 and AAR-2026-002 involve contested claims before courts. Both
record allegations as allegations and neither assesses causation. Findings in
those matters may change the record, and the reviews will be revised if so.

## 8. What the library *does* support

- **Structural claims about mechanism.** Where a review describes how a failure
  worked, that description rests on primary sources and is reusable.
- **Control design.** "Untrusted retrieved content reached a privileged
  interpreter" is a transferable lesson regardless of base rates.
- **Comparative reading of disclosure practice.** Which operators published
  postmortems, and what they contained, is directly observable.
- **A worked example of the review discipline itself** — which is, honestly, the
  main thing a library of twelve incidents is for.
