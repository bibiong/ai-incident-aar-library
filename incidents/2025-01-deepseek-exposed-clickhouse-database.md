---
id: AAR-2025-001
slug: 2025-01-deepseek-exposed-clickhouse-database
title: DeepSeek left a production ClickHouse database open to the internet
operator: DeepSeek
system: DeepSeek internal logging infrastructure
modality: infrastructure
severity: SEV2
lifecycle_stage: deployment_configuration
detection_channel: external_security_researcher
confidence: high

date_start: 2025-01-06
date_detected: 2025-01-29
date_public: 2025-01-29
date_mitigated: 2025-01-29

failure_modes:
  - infrastructure_misconfiguration
  - credential_or_secret_exposure
harm_categories:
  - privacy_and_data_exposure
controls_failed:
  - access_control
  - least_privilege
  - logging_and_monitoring
controls_held:
  - incident_response_process
regulatory_response:
  - "Italy's Garante ordered DeepSeek's app blocked in Italy over separate data-protection concerns in the same period"

corrective_actions:
  - ref: CA-1
    action: Secured the exposed ClickHouse endpoints, removing unauthenticated public access
    type: config
    owner: DeepSeek
    status: verified_delivered
    verifiable: true
    note: "Confirmed by Wiz, who retested after disclosure; the ports are no longer open."
  - ref: CA-2
    action: Rotate every API key and internal credential that appeared in the exposed log_stream table
    type: process
    owner: DeepSeek
    status: unknown
    verifiable: false
    note: "No public statement. The exposure window makes rotation mandatory, not optional."
  - ref: CA-3
    action: Continuous external attack-surface monitoring across all owned subdomains
    type: monitoring
    owner: DeepSeek
    status: not_committed
    verifiable: false
    note: "Recommendation of this review. Wiz found the exposure by enumerating ~30 internet-facing subdomains — a scan the operator could run against itself."
  - ref: CA-4
    action: Treat plaintext prompt content in logs as regulated personal data and stop writing it unredacted
    type: code
    owner: DeepSeek
    status: not_committed
    verifiable: false

sources:
  - title: "Wiz Research Uncovers Exposed DeepSeek Database Leaking Sensitive Information, Including Chat History"
    publisher: Wiz Research
    url: https://www.wiz.io/blog/wiz-research-uncovers-exposed-deepseek-database-leak
    type: primary
    accessed: 2026-08-17
  - title: "Wiz researchers find sensitive DeepSeek data exposed to internet"
    publisher: CyberScoop
    url: https://cyberscoop.com/deepseek-ai-security-issues-wiz-research/
    type: secondary
    accessed: 2026-08-17
  - title: "DeepSeek Locked Down Public Database Access That Exposed Chat History"
    publisher: TechRepublic
    url: https://www.techrepublic.com/article/deepseek-wiz-research-database-leak/
    type: secondary
    accessed: 2026-08-17
  - title: "DeepSeek Exposed Database Leaks Sensitive Data"
    publisher: Infosecurity Magazine
    url: https://www.infosecurity-magazine.com/news/deepseek-database-leaks-sensitive/
    type: secondary
    accessed: 2026-08-17
---

# AAR AAR-2025-001: DeepSeek left a production ClickHouse database open to the internet

| | |
| --- | --- |
| **Operator** | DeepSeek |
| **System** | Internal logging infrastructure (ClickHouse) |
| **Severity** | SEV2 |
| **Detected by** | External security researcher (Wiz) |
| **Status** | Published |

---

## 1. Summary

During the week DeepSeek's assistant became the most-downloaded free app in the
US App Store, a routine external reconnaissance of its infrastructure found two
open ports leading to a ClickHouse database that required no authentication at
all. The database held more than a million log lines including user chat
messages in plaintext, API keys, and internal service metadata, and the access
granted was not read-only — an arbitrary visitor could run queries against it
and control database operations. Wiz Research disclosed it privately and
DeepSeek closed it the same day. There is no public evidence that anyone
malicious found it first, and no public evidence that anyone would have known
if they had.

---

## 2. Impact

| Dimension | Measure |
| --- | --- |
| Records exposed | Over 1,000,000 log lines in the `log_stream` table |
| Data classes | User prompt content in plaintext, API keys, backend service details, directory structures |
| Earliest log entry | 6 January 2025 |
| Exposure window (evidenced) | At least 23 days |
| Authentication required | None |
| Access level | Full query capability, not read-only |
| Users affected | Unknown and unknowable from public information |
| Confirmed malicious access | None reported |
| Time to remediate after disclosure | Same day |

The row that matters most is the one with no number in it. Because the service
was open without authentication and the operator's own monitoring did not
detect the researchers' access, DeepSeek cannot demonstrate that nobody else
reached it. Absence of evidence here is a property of the logging, not of the
attackers.

---

## 3. Timeline

| Date (UTC) | Event | Source |
| --- | --- | --- |
| 2025-01-06 | Earliest timestamp in the exposed log data | Wiz |
| 2025-01-20 | DeepSeek-R1 released; traffic and public attention rise sharply | Public record |
| 2025-01-29 | Wiz maps ~30 internet-facing DeepSeek subdomains; finds ports 8123 and 9000 open on `oauth2callback.deepseek.com` and `dev.deepseek.com` "within minutes" | Wiz |
| 2025-01-29 | Wiz reaches the ClickHouse HTTP interface at `/play`, enumerates tables, confirms plaintext chat history and secrets | Wiz |
| 2025-01-29 | Private disclosure to DeepSeek | Wiz |
| 2025-01-29 | DeepSeek secures the endpoints | Wiz, TechRepublic |
| 2025-01-29 | Wiz publishes | Wiz |

| Interval | Duration | What it measures |
| --- | --- | --- |
| Onset → detection | ≥23 days | Monitoring — nothing internal flagged an unauthenticated public database |
| Detection → public | 0 days | Disclosure was same-day, after remediation |
| Detection → mitigation | <1 day | Playbook — the fix itself was trivially available throughout |

The asymmetry between the last two rows and the first is the entire lesson.
Twenty-three days of exposure ended in under a day once someone knew. Nothing
about the fix was hard. The hard part was knowing.

---

## 4. Contributing factors

| # | Factor | Category | Evidence |
| --- | --- | --- | --- |
| 1 | A database service was deployed with authentication disabled and reachable from the public internet | Configuration | Wiz reached it unauthenticated |
| 2 | Prompt content was written to operational logs in plaintext, converting a logging system into a store of sensitive personal data | Design | `log_stream` contents |
| 3 | Secrets were present in log output, so a logging exposure became a credential exposure | Design | API keys in logs |
| 4 | No external attack-surface monitoring; the exposure was discoverable by anyone who looked, and only outsiders looked | Monitoring | Wiz found it "within minutes" of starting |
| 5 | Growth outpaced infrastructure governance — the company's user base expanded by orders of magnitude in weeks | Organisational | Public download data over January 2025 |

**What went right.** The response was fast and unambiguous. On receiving a
private disclosure the company remediated the same day rather than disputing
the finding or delaying, which is not universal. The researchers followed
coordinated disclosure and published only after the fix.

---

## 5. What made this worse than it needed to be

- **Plaintext prompts in logs.** A misconfigured internal database is a
  routine finding. This one mattered because of what had been written into it.
  Had prompt content been redacted or tokenised at the logging layer, the same
  misconfiguration would have exposed operational telemetry and little else.
- **Secrets in the same table as the logs.** The blast radius extended from
  "data disclosed" to "further access possible" for free.
- **No detection of the access itself.** The researchers queried a production
  database and nothing alerted. That means the incident's true duration and
  reach are permanently unknowable.

---

## 6. What would have prevented it

| Prevention | Feasible before the event | Would have prevented / only reduced |
| --- | --- | --- |
| Default-deny network policy on data-tier services | Yes — standard practice, no new technology | Prevented |
| Authentication mandatory on ClickHouse | Yes | Prevented |
| Redaction of prompt content at the logging layer | Yes | Reduced severity from SEV2 to SEV3 |
| Secret-scanning on log output | Yes | Reduced |
| Continuous external attack-surface scanning | Yes — the researchers used commodity technique | Reduced dwell from 23 days to hours |

Every row in this table is ordinary security engineering that predates
generative AI by a decade. That is the point of including this incident in a
library about AI safety: the first thing that went wrong at one of the fastest-
growing AI companies in the world was not an alignment problem.

---

## 7. Corrective actions

DeepSeek closed the exposure and said little else publicly. CA-1 is verified —
the ports are shut. CA-2, credential rotation, is the action that should
automatically follow a secrets exposure of this duration; no public statement
confirms it happened, which is why it is recorded as `unknown` rather than
assumed.

CA-3 and CA-4 are recommendations of this review rather than commitments by
the operator, and are marked accordingly. CA-3 is the cheap one: the
reconnaissance that found this took a researcher minutes using public
techniques, and an operator can run the same scan against itself on a schedule.

---

## 8. Lessons for the operating model

**Prompt logs are personal data.** Any team logging model inputs for debugging
is operating a store of user disclosures — medical questions, legal problems,
private correspondence — under a retention policy written for stack traces.
The classification should follow the content, not the system that holds it.

**AI-specific risk registers miss the ordinary failures.** An organisation
whose safety programme covers jailbreaks, evaluations and model behaviour, but
whose data-tier services are deployed without authentication, has a risk
register that does not describe its actual risk.

**Growth is a control event.** The gap between 6 and 29 January was the period
of steepest growth in the company's history. Scale-driven infrastructure change
should trigger a configuration review, because it is exactly when temporary
things become permanent.

---

## 9. Open questions

| Question | Why unresolved |
| --- | --- |
| How long was the database actually exposed? | 6 January is the earliest *log* entry, not necessarily the start of exposure |
| Did anyone else access it? | No public evidence either way; the absence of access logging makes this unanswerable |
| Were the exposed credentials rotated? | No public statement |
| How many distinct users' prompts were in the table? | Not disclosed |
