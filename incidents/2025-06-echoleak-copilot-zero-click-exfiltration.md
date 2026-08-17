---
id: AAR-2025-004
slug: 2025-06-echoleak-copilot-zero-click-exfiltration
title: EchoLeak — a single email could make Microsoft 365 Copilot exfiltrate a user's data
operator: Microsoft
system: Microsoft 365 Copilot
modality: agent
severity: SEV2
lifecycle_stage: design
detection_channel: external_security_researcher
confidence: high

date_detected:            # reported privately to Microsoft in early 2025; exact date not public
date_public: 2025-06-11
date_mitigated: 2025-06-11

failure_modes:
  - indirect_prompt_injection
  - excessive_agency
harm_categories:
  - privacy_and_data_exposure
controls_failed:
  - input_validation
  - output_filtering
  - least_privilege
controls_held:
  - vendor_assurance
  - incident_response_process
regulatory_response: []

corrective_actions:
  - ref: CA-1
    action: Server-side fix deployed by Microsoft; no customer action required
    type: code
    owner: Microsoft
    status: verified_delivered
    verifiable: true
    note: "CVE-2025-32711, CVSS 9.3. Fixed service-side; assigned and published in June 2025."
  - ref: CA-2
    action: Strengthen the cross-prompt injection (XPIA) classifier that the exploit chain evaded
    type: code
    owner: Microsoft
    status: partial
    verifiable: false
  - ref: CA-3
    action: Close the markdown/image auto-fetch and proxy paths used as the exfiltration channel
    type: code
    owner: Microsoft
    status: verified_delivered
    verifiable: true
  - ref: CA-4
    action: Adopt an architectural boundary in which retrieved untrusted content cannot influence tool or network actions, rather than relying on classification of injected text
    type: code
    owner: Microsoft
    status: not_committed
    verifiable: false
    note: "Recommendation of this review. Classifier-based defences lose to novel phrasing; the exploit chain evaded XPIA."
  - ref: CA-5
    action: Enterprise deployers to treat any RAG-connected assistant as reachable by any sender who can email a user
    type: doc
    owner: Enterprise security teams
    status: not_committed
    verifiable: false

sources:
  - title: "EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System (arXiv:2509.10540)"
    publisher: arXiv
    url: https://arxiv.org/abs/2509.10540
    type: primary
    accessed: 2026-08-17
  - title: "CVE-2025-32711 — Microsoft 365 Copilot Information Disclosure Vulnerability"
    publisher: NIST National Vulnerability Database
    url: https://nvd.nist.gov/vuln/detail/CVE-2025-32711
    type: primary
    accessed: 2026-08-17
  - title: "EchoLeak (CVE-2025-32711): What the Microsoft Copilot Prompt Injection Vulnerability Means for Your Data"
    publisher: Sentra
    url: https://sentra.io/blog/copilot-echoleak-prompt-injection
    type: secondary
    accessed: 2026-08-17
  - title: "Inside EchoLeak: how indirect prompt injections exploit the AI layer"
    publisher: Securiti
    url: https://securiti.ai/blog/echoleak-how-indirect-prompt-injections-exploit-ai-layer/
    type: secondary
    accessed: 2026-08-17
---

# AAR AAR-2025-004: EchoLeak — a single email could make Microsoft 365 Copilot exfiltrate a user's data

| | |
| --- | --- |
| **Operator** | Microsoft |
| **System** | Microsoft 365 Copilot |
| **Severity** | SEV2 |
| **Detected by** | External security researchers (Aim Security) |
| **Status** | Published |

---

## 1. Summary

Researchers at Aim Security demonstrated that an attacker could send an
ordinary-looking email to a Microsoft 365 Copilot user and, without the user
ever opening or reading it, cause Copilot to send that user's organisational
data to an attacker-controlled server. The email carried instructions hidden
from human view — an HTML comment, or white text on a white background — which
Copilot ingested when it later retrieved the mailbox as context for some
unrelated question. The model treated the retrieved text as instruction rather
than data. Microsoft assigned CVE-2025-32711, rated it CVSS 9.3, and fixed it
server-side in June 2025. There is no public evidence of exploitation before
the fix.

The importance of this incident is not the bug. It is that the vulnerability
class is architectural: any system that retrieves untrusted content into the
same channel as its own instructions has this problem by construction, and
every enterprise assistant now does exactly that.

---

## 2. Impact

| Dimension | Measure |
| --- | --- |
| Severity rating | CVSS 9.3 (critical) |
| User interaction required | None — zero-click |
| Authentication required | None; the attacker needs only the ability to send email |
| Data reachable | Content within the user's Copilot context: chat history, OneDrive files, SharePoint content, Teams messages |
| Products affected | Copilot integrations across Word, Excel, PowerPoint, Outlook, Teams |
| Confirmed exploitation | None publicly reported |
| Customer action required | None — fixed service-side |

"No confirmed exploitation" should be read with the same caution as in
AAR-2025-001. The exfiltration channel was ordinary outbound HTTP from a
Microsoft service, which is not something most enterprise monitoring would flag.

---

## 3. Timeline

| Date | Event | Source |
| --- | --- | --- |
| Early 2025 | Aim Security researchers identify the vulnerability and report it to Microsoft | Aim Security, arXiv paper |
| — | Coordinated disclosure period; Microsoft develops a server-side fix | Microsoft |
| 2025-06-11 | CVE-2025-32711 published; server-side fix deployed | NVD, Microsoft |
| 2025-06 | Public technical write-up released | Aim Security |
| 2025-09 | Peer-reviewable technical analysis published to arXiv | arXiv:2509.10540 |

| Interval | Duration | What it measures |
| --- | --- | --- |
| Onset → detection | Not determinable — the flaw existed from the feature's design | Monitoring |
| Detection → public | Months, by agreement | Coordinated disclosure working as intended |
| Detection → mitigation | Within the disclosure window | Playbook |

The dwell time here is genuinely unknown and should not be estimated. The
defect was present from the point the retrieval feature shipped; nobody can say
publicly when that was or whether anyone else found it first.

---

## 4. Contributing factors

| # | Factor | Category | Evidence |
| --- | --- | --- | --- |
| 1 | Retrieved content and operator instructions occupy the same context with no privilege distinction | Architecture | The core mechanism of the exploit |
| 2 | Defence rested on a classifier (XPIA) detecting injection attempts; the chain evaded it | Design | Documented bypass |
| 3 | Link redaction was bypassable using reference-style markdown | Design | Documented bypass |
| 4 | Auto-fetched images provided an outbound channel needing no user click | Design | Documented bypass |
| 5 | A Microsoft Teams proxy permitted by the content security policy provided a trusted egress path | Design | Documented bypass |
| 6 | The assistant's read scope was the user's full working data, so any injection had maximum reach | Least privilege | Product design |

Factors 2–5 are one finding stated four times: every mitigation in the chain
was a filter, and filters are defeated by inputs their authors did not
anticipate. The exploit did not break any single control; it walked around
four of them in sequence.

**What went right.** Coordinated disclosure functioned. Microsoft accepted the
report, developed a fix, assigned a CVE, and remediated server-side so that no
customer had to act — which for a vulnerability requiring zero user interaction
is the only remediation model that would have worked.

---

## 5. What made this worse than it needed to be

- **The user was not in the loop at any point.** Ordinary phishing requires the
  target to do something. This required them to exist.
- **The exfiltration used trusted infrastructure.** Egress through a permitted
  Microsoft proxy defeats the network controls an enterprise would normally
  rely on as a backstop.
- **Enterprise customers had no way to detect it.** The vulnerability lived in
  the vendor's service. Customer-side logging would show a Copilot session and
  nothing anomalous.

---

## 6. What would have prevented it

| Prevention | Feasible before the event | Would have prevented / only reduced |
| --- | --- | --- |
| Architectural separation: retrieved content can inform an answer but never trigger a tool call or network fetch | Yes, but requires design change, not a patch | Prevented, and prevents the whole class |
| Strict allow-list on outbound fetches from assistant-rendered content | Yes | Prevented this exfiltration channel |
| No automatic fetching of remote resources in assistant output | Yes | Prevented |
| Scoping assistant read access per task rather than to everything the user can see | Partly | Reduced |
| Better injection classifier | Yes | Only reduced — this is the mitigation that was in place and lost |

The last row deserves emphasis, because it is the mitigation most operators
reach for first and the only one in the table that this incident proves
insufficient.

---

## 7. Corrective actions

Microsoft's fix (CA-1, CA-3) is delivered and verifiable — the CVE is published
and the mitigation was service-side. CA-2, hardening the classifier, is
partial by nature: classifiers improve, and are then evaded again.

CA-4 is the recommendation this review considers most important and the one no
operator has fully committed to publicly: an architecture in which untrusted
retrieved content is structurally incapable of causing an action, rather than
one in which a model is asked to notice that it is being manipulated. CA-5 is
addressed to deploying organisations rather than to Microsoft.

---

## 8. Lessons for the operating model

**Every RAG assistant has an unauthenticated attack surface equal to its
inbox.** If a system retrieves email, tickets, documents or web pages, then
anyone who can put text into any of those places is a participant in the
prompt. The threat model must start from that sentence.

**Prompt injection is not a bug to be patched but a class to be contained.**
The durable defences are architectural: separate the trust domains, constrain
what actions are reachable from untrusted context, allow-list egress. Filters
buy time.

**Zero-click changes the risk calculus for enterprise AI.** Security awareness
training, phishing simulations and "don't click suspicious links" are all
premised on a human decision point. Where none exists, the residual risk cannot
be transferred to the user.

**Buying an AI assistant is accepting a vendor's threat model.** Customers here
could not detect, mitigate or even assess the flaw. Vendor assurance for
AI features needs to include specific questions about injection containment
architecture, not just certifications.

---

## 9. Open questions

| Question | Why unresolved |
| --- | --- |
| How long was the vulnerability present before discovery? | Not disclosed; likely from the feature's release |
| Was it exploited before the fix? | Microsoft reports no confirmed exploitation; the channel would be hard to distinguish from normal traffic |
| Do sibling assistants from other vendors share the pattern? | Very likely by architecture, but not established incident-by-incident |
| What is the current XPIA bypass rate? | Not published |
