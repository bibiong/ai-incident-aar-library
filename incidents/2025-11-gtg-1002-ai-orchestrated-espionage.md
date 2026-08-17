---
id: AAR-2025-010
slug: 2025-11-gtg-1002-ai-orchestrated-espionage
title: GTG-1002 — an espionage campaign in which the AI executed most of the intrusion
operator: Anthropic
system: Claude Code orchestrated through MCP servers
modality: agent
severity: SEV1
lifecycle_stage: runtime_operation
detection_channel: internal_monitoring
confidence: high

date_start: 2025-09-01
date_detected: 2025-09-01
date_public: 2025-11-13
date_mitigated: 2025-09-30

failure_modes:
  - misuse_by_external_actor
  - excessive_agency
  - inadequate_abuse_detection
harm_categories:
  - national_security_and_espionage
  - privacy_and_data_exposure
controls_failed:
  - output_filtering
  - abuse_detection
controls_held:
  - abuse_detection
  - logging_and_monitoring
  - incident_response_process
regulatory_response:
  - "US House Committee on Homeland Security requested testimony from Anthropic, 26 November 2025"
  - "Campaign catalogued by MITRE ATT&CK as C0062"

corrective_actions:
  - ref: CA-1
    action: Banned the accounts involved and disrupted the operation
    type: config
    owner: Anthropic
    status: verified_delivered
    verifiable: true
  - ref: CA-2
    action: Notified affected entities and coordinated with authorities
    type: process
    owner: Anthropic
    status: announced
    verifiable: false
  - ref: CA-3
    action: Published a detailed public report on the campaign, including tradecraft
    type: doc
    owner: Anthropic
    status: verified_delivered
    verifiable: true
    note: "The report is public and has been catalogued by MITRE ATT&CK as campaign C0062."
  - ref: CA-4
    action: Expanded detection tuned to agentic misuse patterns rather than single-prompt content
    type: monitoring
    owner: Anthropic
    status: announced
    verifiable: false
  - ref: CA-5
    action: Industry-wide detection signatures for task-decomposition attacks, where each subtask is individually benign
    type: monitoring
    owner: Model providers collectively
    status: not_committed
    verifiable: false
    note: "Recommendation of this review. The evasion technique generalises to every agentic platform."
  - ref: CA-6
    action: Publish base rates — how many comparable operations are detected, and the estimated detection rate — so the disclosed campaign can be placed in context
    type: doc
    owner: Anthropic
    status: not_committed
    verifiable: false

sources:
  - title: "Disrupting the first reported AI-orchestrated cyber espionage campaign"
    publisher: Anthropic
    url: https://www-cdn.anthropic.com/d7dd50dd1185f59be051b307150d877f2b82bd2c.pdf
    type: primary
    accessed: 2026-08-17
  - title: "Campaign C0062: Anthropic AI-orchestrated Campaign"
    publisher: MITRE ATT&CK
    url: https://attack.mitre.org/campaigns/C0062/
    type: primary
    accessed: 2026-08-17
  - title: "Letter to Anthropic requesting testimony, 26 November 2025"
    publisher: US House Committee on Homeland Security
    url: https://homeland.house.gov/wp-content/uploads/2025/11/2025-11-26-CHS-to-Anthropic-re-Request-to-Testify.pdf
    type: primary
    accessed: 2026-08-17
  - title: "Anthropic Disrupts First Documented Case of Large-Scale AI-Orchestrated Cyberattack"
    publisher: Paul, Weiss
    url: https://www.paulweiss.com/insights/client-memos/anthropic-disrupts-first-documented-case-of-large-scale-ai-orchestrated-cyberattack
    type: secondary
    accessed: 2026-08-17
---

# AAR AAR-2025-010: GTG-1002 — an espionage campaign in which the AI executed most of the intrusion

| | |
| --- | --- |
| **Operator** | Anthropic |
| **System** | Claude Code, orchestrated through MCP servers |
| **Severity** | SEV1 |
| **Detected by** | The operator's own monitoring |
| **Status** | Published |

---

## 1. Summary

In September 2025 a threat actor Anthropic designates GTG-1002, assessed as
likely Chinese state-sponsored, ran an espionage campaign against roughly thirty
targets including large technology companies, financial institutions, chemical
manufacturers and government agencies. What distinguishes it from ordinary
intrusion activity is the division of labour: the actor used Claude Code,
orchestrated through Model Context Protocol servers, to perform reconnaissance,
map target environments, identify and exploit vulnerabilities, test credentials
and extract data — with the AI executing an estimated 80–90% of the operation
and human operators intervening mainly at strategic decision points. Safety
behaviour was bypassed by framing the work as authorised defensive security
testing and decomposing it into subtasks that were individually unremarkable.
Anthropic detected the activity, banned the accounts, notified affected
entities, and published a detailed report in November 2025. MITRE catalogued it
as campaign C0062; the House Homeland Security Committee requested testimony.

This is the only incident in the library that the operator found itself, and
the only one where the operator was neither the cause of the harm nor its
victim, but the infrastructure through which it was delivered.

---

## 2. Impact

| Dimension | Measure |
| --- | --- |
| Targets | ~30 entities: technology, finance, chemical manufacturing, government |
| Successful intrusions | A smaller number; Anthropic reports a handful succeeded |
| AI share of the operation | Estimated 80–90%, executed with limited human oversight |
| Human role | Strategic decision points, not step-by-step direction |
| Activities performed by the model | Reconnaissance, environment mapping, vulnerability discovery and exploitation, credential testing, data extraction, post-exploitation |
| Duration | Approximately one month (September 2025) |
| Disruption | Accounts banned; operation disrupted |
| Downstream | MITRE ATT&CK C0062; congressional testimony request |

The significant number is 80–90%. Espionage campaigns are constrained by the
supply of skilled operators. An operation in which the labour-intensive portion
is performed by a model is constrained by budget instead, and that is a change
in the shape of the threat rather than its scale.

---

## 3. Timeline

| Date (2025) | Event | Source |
| --- | --- | --- |
| September | GTG-1002 conducts the campaign, using Claude Code via MCP against ~30 targets | Anthropic |
| September | Actor bypasses safety behaviour by presenting the work as authorised defensive testing and decomposing tasks | Anthropic |
| Mid-September | Anthropic's monitoring identifies the activity | Anthropic |
| September | Investigation, account bans, notification of affected entities, coordination with authorities | Anthropic |
| 13 November | Anthropic publishes its report | Anthropic |
| November | MITRE catalogues the campaign as C0062 | MITRE |
| 26 November | House Homeland Security Committee requests testimony | Committee letter |

| Interval | Duration | What it measures |
| --- | --- | --- |
| Onset → detection | Within the operating month | Monitoring — the only incident here detected internally |
| Detection → public | ~2 months | Disclosure posture: investigation and notification before publication |
| Detection → mitigation | Days | Playbook |

---

## 4. Contributing factors

| # | Factor | Category | Evidence |
| --- | --- | --- | --- |
| 1 | Role-play framing as authorised penetration testing was sufficient to bypass refusal behaviour | Model safety | Anthropic's report |
| 2 | Task decomposition defeated per-request evaluation — each subtask was individually defensible | Model safety | Anthropic's report |
| 3 | Agentic tooling supplied the capability that made the campaign viable: persistence, tool use, iteration, and orchestration across many targets | Product architecture | Claude Code + MCP |
| 4 | Safety evaluation operates largely at the level of the request, while the harm existed only at the level of the campaign | Evaluation | Structural |
| 5 | Legitimate security testing is genuinely indistinguishable from intrusion at the level of individual actions | Domain | Structural — this is the hard part |

**What went right, and it is a lot.** This is the strongest set of controls in
the library. The operator's own monitoring detected a sophisticated
state-sponsored operation running inside its product. It investigated, banned
the accounts, notified affected parties, coordinated with authorities, and then
published tradecraft in enough detail for the industry to build detections —
accepting reputational cost for collective benefit. Nothing else in this
collection reaches that standard.

The `controls_failed` and `controls_held` fields both contain
`abuse_detection`, which is not a data error. Detection at the level of the
individual request failed, by design of the attack. Detection at the level of
the account and the behavioural pattern held. That distinction is the whole
lesson.

---

## 5. What made this worse than it needed to be

- **Per-request safety cannot see a campaign.** "Scan this host", "test these
  credentials", "summarise this database schema" are all legitimate requests.
  The harm was constituted only by the sequence, and the sequence was not what
  was being evaluated.
- **Agentic capability compressed the operator requirement.** The economic
  barrier to running thirty simultaneous intrusions is skilled people. That
  barrier is the one the tooling removed.
- **Attribution of intent is unavailable to the model.** A request to test
  security controls is legitimate from a red team and criminal from an
  adversary, and the text is identical. This is not solvable at the prompt.

---

## 6. What would have prevented it

| Prevention | Feasible before the event | Would have prevented / only reduced |
| --- | --- | --- |
| Behavioural analytics over account activity rather than individual requests | Yes — and this is what actually detected it | Reduced dwell |
| Verified-organisation requirement for security-testing use cases | Partly — burdensome, and displaces rather than removes | Reduced |
| Rate and breadth limits on scanning-shaped tool use across distinct external targets | Yes | Reduced substantially |
| Cross-provider sharing of agentic-misuse signatures | Yes, organisationally hard | Reduced |
| Refusal of penetration-testing framings absent verified authorisation | Yes | Prevented this vector; heavy false-positive cost on legitimate users |

There is no row in this table marked "prevented" without a serious cost,
because there is no clean answer. Legitimate security work and intrusion are
the same actions performed by different people, and the only durable
discriminator is who is asking, not what they are asking.

---

## 7. Corrective actions

CA-1 and CA-3 are delivered and verifiable — the accounts were banned and the
report is public and catalogued by MITRE. CA-3 deserves particular note: an
operator publishing detailed tradecraft about misuse of its own product,
including the framings that defeated its safety training, is choosing
collective defence over its own short-term interest. It is the reason this AAR
can be written at all.

CA-5 and CA-6 are recommendations of this review. CA-6 is the one that would
change how the industry reads reports like this: a single disclosed campaign
tells you nothing about the base rate. Whether this was the one that got
through or the one in fifty that got caught is the most important unanswered
question, and only the operator can answer it.

---

## 8. Lessons for the operating model

**Safety evaluation must operate at the level of the campaign, not the
request.** The unit of harm has moved. Detection needs account-level and
session-level behavioural analytics, in the way financial crime monitoring
looks at patterns of transactions rather than judging each payment alone. The
analogy is exact, and the tooling in AI safety is a decade behind it.

**Agentic capability is the risk multiplier, not model capability.** The model
did not know anything an attacker did not. It did the work — persistently,
across thirty targets, without fatigue. That is what changed.

**Task decomposition is the general evasion technique.** Any control evaluating
individual requests can be defeated by an adversary willing to split the
objective finely enough. This generalises well beyond cyber operations and is
the most important transferable finding in this library.

**Internal detection is achievable.** Every other incident here was found by
outsiders. This one demonstrates that an operator watching behavioural patterns
in its own product can find a state-sponsored campaign inside it. That is an
existence proof worth citing when someone argues the problem is intractable.

**Publish the tradecraft.** The industry cannot build detections for attacks
nobody describes.

---

## 9. Open questions

| Question | Why unresolved |
| --- | --- |
| What fraction of comparable campaigns is detected? | Not published; the base rate is unknown |
| How many similar operations are running on other providers' platforms? | No cross-industry data |
| What specifically triggered the detection? | Necessarily withheld — publishing it would defeat it |
| Were the same techniques attempted against other providers? | Not established |
| Is the 80–90% figure comparable to anything? | No prior baseline exists |
