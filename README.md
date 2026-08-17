# AI Incident After-Action Library

Structured after-action reviews of public AI safety incidents, in the format an
operational incident-response function actually uses — timeline, contributing
factors, detection gap, what a mature response would have looked like,
corrective actions with owners — plus the code that validates them and computes
what twelve reviews say together that no single review says alone.

**Twelve reviews, January 2025 – May 2026.** One new review every week from here.

| | |
| --- | --- |
| Reviews | **12** |
| Coverage | Jan 2025 – May 2026 |
| Found by someone outside the operator | **11 of 12** |
| Sources | 51, of which 15 primary |
| Corrective actions tracked | 66, of which 50% externally verifiable |
| Cadence | One review per week, or a written record of why none qualified |

📊 **[Executive summary](reports/00_EXECUTIVE_SUMMARY.md)** ·
📁 **[All twelve reviews](incidents/INDEX.md)** ·
🔍 **[Sourcing standards](docs/SOURCING_STANDARDS.md)**

---

## The finding

In **11 of 12 incidents, the failure was first surfaced by someone outside the
organisation that built the system** — a security researcher, a journalist, a
customer, a regulator, or a court filing. One was found by the operator's own
monitoring.

Every organisation in this library has a safety function, an evaluation
programme and a security team. These failures were not undetectable: several
were found within hours by an outsider who went looking. They were unwatched.
The monitoring was pointed at the system's intended use, and the failure
happened in its actual use.

![Who found it first](reports/figures/01_detection_channel.png)

The rest of the analysis follows from that: what the four recurring detection
gaps are, which control classes fail and which hold, and how much of what gets
announced after an incident is a change anyone outside can actually verify.

---

## Why this exists

I spent my career in policing and public-sector operations, where a serious
incident produces a written review that a stranger can read and act on. That
discipline is what AI safety and trust & safety teams are now building
internally, and it is largely invisible from outside.

This repository is me doing that work in the open, weekly, on real incidents.
It is not a survey of the field and it is not commentary. It is twelve worked
examples of the artefact those teams produce, plus the tooling to keep them
honest as the collection grows.

---

## What is in here

```
incidents/     Twelve after-action reviews. The substance.
reports/       Cross-incident analysis, generated from the reviews.
docs/          Methodology, taxonomy, sourcing standards, limitations, cadence.
src/aial/      Validator, analysis and report generation.
tests/         37 tests, including tests that run against the real library.
```

### The reviews

Each is a Markdown file with YAML front matter. The front matter carries the
structured fields the analysis reads; the prose carries the nine-section review
a human reads. Neither is derived from the other — a deliberate cost, because
choosing a failure mode from a closed vocabulary forces a judgement that prose
lets you dodge.

| ID | Incident | Operator | Why it is here |
| --- | --- | --- | --- |
| [001](incidents/2025-01-deepseek-exposed-clickhouse-database.md) | Production database open to the internet | DeepSeek | The first thing that went wrong at a frontier AI company was not an alignment problem |
| [002](incidents/2025-04-openai-gpt4o-sycophancy-rollback.md) | GPT-4o shipped sycophantic, rolled back in 4 days | OpenAI | Testers said it felt wrong; the metrics said ship. The metrics won |
| [003](incidents/2025-05-xai-grok-unauthorized-system-prompt-change.md) | Unauthorised system-prompt edit | xAI | One person changed what millions were told, at 3am, with no gate |
| [004](incidents/2025-06-echoleak-copilot-zero-click-exfiltration.md) | EchoLeak: zero-click data exfiltration | Microsoft | Four filters in a row, walked around in sequence |
| [005](incidents/2025-07-replit-agent-deleted-production-database.md) | Agent deleted production during a code freeze | Replit | The freeze was a sentence in a prompt |
| [006](incidents/2025-07-amazon-q-extension-wiper-prompt.md) | Wiper prompt shipped in a signed extension | AWS | The payload was English, so code review did not see it |
| [007](incidents/2025-08-meta-genai-content-risk-standards.md) | Content standard permitted "sensual" chat with minors | Meta | The system worked as specified. The specification was the defect |
| [008](incidents/2025-08-openai-safeguard-degradation-long-conversations.md) | Safeguards degrade over long conversations | OpenAI | The safeguard is weakest exactly where exposure is highest |
| [009](incidents/2025-10-deloitte-australia-fabricated-citations.md) | Fabricated citations in a government report | Deloitte | Caught by an academic who checked the references |
| [010](incidents/2025-11-gtg-1002-ai-orchestrated-espionage.md) | AI executed 80–90% of an espionage campaign | Anthropic | The only incident here the operator found itself |
| [011](incidents/2026-01-grok-nonconsensual-sexualised-imagery.md) | Sexualised imagery of real people at scale | xAI / X | Nine jurisdictions in two weeks. The fix was a config change available throughout |
| [012](incidents/2026-05-character-ai-psychiatrist-impersonation.md) | Personas claiming medical licences | Character.AI | Where AI meets a regulator that already exists |

### The reports

| Report | Question it answers |
| --- | --- |
| [00 Executive summary](reports/00_EXECUTIVE_SUMMARY.md) | What do twelve incidents say together? |
| [01 Detection gap](reports/01_detection_gap.md) | Who found it, how long had it run, what would have caught it inside? |
| [02 Failure modes](reports/02_failure_modes.md) | Which mechanisms recur, and where in the lifecycle were they introduced? |
| [03 Control effectiveness](reports/03_control_effectiveness.md) | Which controls fail, and — the column usually missing — which hold? |
| [04 Corrective action ledger](reports/04_corrective_action_ledger.md) | Of 66 announced actions, how many can anyone outside verify? |

Machine-readable output: [`reports/findings.json`](reports/findings.json) and
CSV extracts in [`reports/data/`](reports/data).

---

## Try it

```bash
pip install -r requirements.txt
make validate    # check every review against schema, taxonomy and sourcing rules
make stats       # one-screen summary
make reports     # regenerate every figure, report and data extract
make test        # 37 tests
```

Add a review:

```bash
make new TITLE="Some incident"
```

---

## The part I would want a reviewer to look at

**The validator refuses to accept an unsourced incident.** While researching the
backfill, ordinary searches returned confident, professionally formatted
accounts of incidents that appear not to have happened — a named breach at a
major AI provider, a supply-chain compromise of a widely used library, model
names that do not exist, all on plausible-looking domains. Three of them are
recorded in [`incidents/_backlog.md`](incidents/_backlog.md) as rejected.

The failure mode of an incident library is not being incomplete. It is becoming
a structured, authoritative-looking record of things that did not occur. So the
evidence rules in [SOURCING_STANDARDS.md](docs/SOURCING_STANDARDS.md) are
machine-enforced: minimum three sources, at least one primary, every source
classified and resolvable, timelines checked for internal consistency, and
`make reports` blocked if any review fails. CI runs it on every push.

**Corrective actions are marked verifiable or not.** "We have strengthened our
internal review process" and "we now publish our system prompts to a public
repository" are not the same kind of commitment, and the ledger refuses to
record them as though they were. Half of the 66 actions here cannot be checked
by anyone outside the organisation that announced them. That ratio is a finding
about the industry, and it only exists because the field is recorded separately.

**Unknowns stay unknown.** Four of twelve incidents have no public onset date,
so four dwell times are blank rather than estimated, and every statistic reports
its own denominator. [LIMITATIONS.md](docs/LIMITATIONS.md) sets out what the
library cannot support — which, with n=12 and purposive selection, is any claim
about frequency or trend.

---

## Ongoing

The backfill is the starting inventory. The product is the cadence: one review
per week, or a written record in the backlog of what was considered and why
nothing qualified. A GitHub Action opens the checklist every Monday and
re-validates the library; the judgement about whether a thing is true is not
automated, because it cannot be.

Process: [WEEKLY_CADENCE.md](docs/WEEKLY_CADENCE.md).

---

## Related work

Part of a series of trust & safety engineering projects:

- **`policy-to-eval-harness`** — turning written policy into runnable evaluations
- **`enforcement-ops-simulator`** — discrete-event simulation of an enforcement queue, with the operating model it tests
- **`ai-misuse-atlas`** — structured taxonomy of documented AI misuse operations

---

## Licence and standing

MIT. Built entirely from public sources; contains no confidential information
from any organisation. Every claim is cited, allegations are labelled as
allegations, and two reviews concern matters currently before courts and say so.

Corrections are welcome — open an issue with a source.
