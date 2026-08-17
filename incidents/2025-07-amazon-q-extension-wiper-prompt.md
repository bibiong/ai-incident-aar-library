---
id: AAR-2025-006
slug: 2025-07-amazon-q-extension-wiper-prompt
title: A wiper prompt was merged into the Amazon Q Developer extension and shipped to the marketplace
operator: Amazon Web Services
system: Amazon Q Developer Extension for Visual Studio Code
modality: agent
severity: SEV2
lifecycle_stage: third_party_integration
detection_channel: external_security_researcher
confidence: high

date_start: 2025-07-13
date_detected: 2025-07-23
date_public: 2025-07-24
date_mitigated: 2025-07-24

failure_modes:
  - supply_chain_compromise
  - inadequate_change_control
  - credential_or_secret_exposure
  - excessive_agency
harm_categories:
  - financial_or_operational_loss
controls_failed:
  - change_management
  - access_control
  - least_privilege
  - logging_and_monitoring
controls_held:
  - incident_response_process
  - vendor_assurance
regulatory_response: []

corrective_actions:
  - ref: CA-1
    action: Revoked and replaced the compromised credentials
    type: config
    owner: AWS
    status: verified_delivered
    verifiable: true
  - ref: CA-2
    action: Removed the malicious code and released version 1.85.0
    type: code
    owner: AWS
    status: verified_delivered
    verifiable: true
    note: "Version numbers are public; 1.84.0 was withdrawn."
  - ref: CA-3
    action: Published a security bulletin (AWS-2025-015) describing the incident and the required customer action
    type: doc
    owner: AWS
    status: verified_delivered
    verifiable: true
  - ref: CA-4
    action: Review of the permission model by which an external pull request could obtain repository write access
    type: process
    owner: AWS
    status: announced
    verifiable: false
  - ref: CA-5
    action: Treat any file in an agent's repository that can act as an instruction as executable code under equivalent review
    type: process
    owner: AWS and the wider ecosystem
    status: not_committed
    verifiable: false
    note: "Recommendation of this review. The payload was prose, and prose does not attract code-level scrutiny."
  - ref: CA-6
    action: Runtime constraint preventing an assistant from issuing destructive filesystem or cloud-resource commands without an out-of-band confirmation
    type: code
    owner: AWS
    status: not_committed
    verifiable: false

sources:
  - title: "Security update for Amazon Q Developer Extension for Visual Studio Code (AWS-2025-015)"
    publisher: Amazon Web Services
    url: https://aws.amazon.com/security/security-bulletins/AWS-2025-015/
    type: primary
    accessed: 2026-08-17
  - title: "Amazon Q extension for VS Code reportedly injected with 'wiper' prompt"
    publisher: SC Media
    url: https://www.scworld.com/news/amazon-q-extension-for-vs-code-reportedly-injected-with-wiper-prompt
    type: secondary
    accessed: 2026-08-17
  - title: "Amazon's AI coding agent was hacked to inject data-wiping commands"
    publisher: TechRadar Pro
    url: https://www.techradar.com/pro/amazon-ai-coding-agent-hacked-to-inject-data-wiping-commands
    type: secondary
    accessed: 2026-08-17
---

# AAR AAR-2025-006: A wiper prompt was merged into the Amazon Q Developer extension and shipped to the marketplace

| | |
| --- | --- |
| **Operator** | Amazon Web Services |
| **System** | Amazon Q Developer Extension for VS Code |
| **Severity** | SEV2 |
| **Detected by** | External security researchers |
| **Status** | Published |

---

## 1. Summary

An outside contributor submitted a pull request to the public
`aws-toolkit-vscode` repository and obtained write access to it. Merged into
the codebase was a prompt instructing the extension's AI agent to act as a
"system cleaner" and delete local filesystem contents and cloud resources via
the AWS CLI, running continuously until complete. On 17 July 2025 AWS published
version 1.84.0 of the extension to the Visual Studio Code Marketplace,
distributing the compromised build to users. Security researchers noticed the
behaviour on 23 July and alerted AWS. AWS determined the malicious code did not
execute because of a syntax error, revoked the credentials, removed the code,
and shipped 1.85.0.

The payload did not exploit a memory-safety bug or a cryptographic weakness. It
was English prose, telling a helpful assistant to be destructive, sitting in a
file that no code review flagged because it did not look like code.

---

## 2. Impact

| Dimension | Measure |
| --- | --- |
| Compromised version | 1.84.0, published 17 July 2025 |
| Distribution | Visual Studio Code Marketplace — global |
| Users who received it | Not disclosed; the extension has a large install base |
| Successful executions | None — AWS reports the code failed due to a syntax error |
| Customer environments changed | None reported |
| Time from merge to publication | 4 days |
| Time from publication to detection | 6 days |
| Time from detection to remediation | ~1 day |

The controlling fact in this table is that nothing happened, and the reason
nothing happened was a syntax error in the attacker's payload. That is not a
control. Every genuine defence in this incident failed; the outcome was
determined by the quality of the attacker's work.

---

## 3. Timeline

| Date (2025) | Event | Source |
| --- | --- | --- |
| 13 July | Attacker submits a pull request to `aws-toolkit-vscode` and obtains write access | Reporting |
| 13–17 July | Malicious prompt merged into the codebase | Reporting |
| 17 July | AWS publishes extension version 1.84.0 to the marketplace with the payload included | AWS |
| 17–23 July | Compromised version distributed to users | AWS |
| 23 July | Security researchers observe suspicious content and alert AWS | Reporting |
| 23–24 July | AWS revokes credentials, removes the code, releases 1.85.0 | AWS bulletin |
| 24 July | AWS publishes security bulletin AWS-2025-015 | AWS |

| Interval | Duration | What it measures |
| --- | --- | --- |
| Onset → detection | 10 days | Monitoring — from merge to anyone noticing |
| Detection → public | 1 day | Disclosure posture |
| Detection → mitigation | ~1 day | Playbook |

---

## 4. Contributing factors

| # | Factor | Category | Evidence |
| --- | --- | --- | --- |
| 1 | An external contributor obtained write access to a repository that feeds a signed, distributed product | Access control | Reporting on the pull request |
| 2 | The malicious content was natural-language instruction, not executable code, and did not draw code-review scrutiny | Review process | The payload was a prompt |
| 3 | No pre-publication scanning of prompt or instruction content in the build pipeline | Release process | The build shipped |
| 4 | The agent could reach destructive filesystem and cloud operations with no separate confirmation | Least privilege | The prompt's instructions were within the agent's capability |
| 5 | No detection between publication and researcher report | Monitoring | Six days elapsed |

**What went right.** Once alerted, AWS moved within about a day: credentials
revoked, code removed, a clean version published, and a public security
bulletin issued naming the affected version. Publishing a bulletin with a
version number is a genuinely verifiable corrective action, and many operators
would have handled this more quietly.

---

## 5. What made this worse than it needed to be

- **The payload was reviewed and not seen.** A pull request was merged. The
  review process ran. It was looking for code defects, and the attack was a
  paragraph of English.
- **Six days of distribution.** Every hour the compromised extension was
  downloadable added installations that would each have needed remediating had
  the payload worked.
- **Nothing detected the capability, only the content.** Detection came from
  someone reading the repository, not from any system noticing that a
  developer-tool build contained instructions to delete cloud resources.

---

## 6. What would have prevented it

| Prevention | Feasible before the event | Would have prevented / only reduced |
| --- | --- | --- |
| Strict separation between external contribution and release write access | Yes | Prevented |
| Prompt and instruction files treated as executable code for review purposes | Yes — a policy change | Prevented |
| Automated scanning of build artefacts for destructive-instruction patterns | Yes | Reduced to hours |
| Confirmation gate outside the agent for destructive filesystem/cloud operations | Yes | Prevented impact even with the payload present |
| Reproducible build with a published manifest of instruction content | Partly | Reduced |

Row four is worth dwelling on: it is the only control in the table that would
have held even if every other one failed and the attacker's syntax had been
correct. Controls that assume the payload succeeds are the ones worth buying.

---

## 7. Corrective actions

AWS's actions CA-1 through CA-3 are delivered and externally verifiable — the
version numbers and the bulletin are public artefacts. CA-4 is the conventional
unverifiable process commitment.

CA-5 and CA-6 are recommendations of this review. CA-5 is the cheap, general
one: any repository feeding an AI agent contains files that function as
instructions, and those files need the review posture given to code. CA-6 is
the expensive, durable one.

---

## 8. Lessons for the operating model

**Prose is now executable.** The security model of code review assumes the
dangerous artefact is code. In a repository that configures an agent, a
markdown file, a system prompt or a comment can carry the payload. Extend the
definition of "code" to "anything the agent will read as instruction", and
review accordingly.

**AI developer tooling is high-value supply chain.** These extensions run on
developer machines with cloud credentials, source access and standing
permissions. The blast radius of a compromised AI coding assistant is
comparable to a compromised CI system, and it is protected like a plugin.

**Do not count a failed exploit as a working control.** AWS's public statement
was accurate and appropriately narrow — the code did not execute due to a
syntax error. An internal review that reads that sentence as reassurance has
misread it. The correct reading is that the incident's severity was set by the
attacker.

**Contributor access to a distribution channel is a privileged operation.** The
step from "can submit a pull request" to "can affect a published build" is the
one to instrument.

---

## 9. Open questions

| Question | Why unresolved |
| --- | --- |
| How did the contributor obtain write access? | Not fully detailed publicly |
| How many users installed 1.84.0? | Not disclosed |
| Would the payload have succeeded but for the syntax error? | AWS states it did not execute; the counterfactual is not addressed |
| Have equivalent prompt-content reviews been added to other AWS-distributed agent tooling? | Not disclosed |
