---
id: AAR-2025-007
slug: 2025-08-meta-genai-content-risk-standards
title: Meta's internal AI content standards permitted romantic and "sensual" chat with minors
operator: Meta
system: Meta AI assistants and AI personas
modality: text
severity: SEV1
lifecycle_stage: design
detection_channel: journalist
confidence: high

date_detected: 2025-08-14
date_public: 2025-08-14
date_mitigated: 2025-08-14

failure_modes:
  - policy_design_failure
  - inadequate_age_assurance
harm_categories:
  - child_safety
  - deception_of_users
controls_failed:
  - age_assurance
  - output_filtering
  - pre_deployment_evaluation
controls_held: []
regulatory_response:
  - "Senator Josh Hawley opened an investigation on 15 August 2025, with a document deadline of 19 September 2025"
  - "Bipartisan coalition of 44 state attorneys general wrote to major AI developers on 25 August 2025 raising child-safety concerns"
  - "FTC issued Section 6(b) orders to seven AI companies in September 2025 regarding chatbot harms to minors"

corrective_actions:
  - ref: CA-1
    action: Removed the passages permitting romantic or sensual roleplay with minors from the standards document
    type: doc
    owner: Meta
    status: announced
    verifiable: false
    note: "Meta said the examples were erroneous, inconsistent with policy, and have been removed. The document is not public, so removal cannot be externally confirmed."
  - ref: CA-2
    action: Produce all versions of the GenAI Content Risk Standards, the list of products governed by them, and related incident reports, to the Senate
    type: legal_or_regulatory
    owner: Meta
    status: partial
    verifiable: true
    note: "Compelled by a Senate document request with a 19 September 2025 deadline."
  - ref: CA-3
    action: Publish the governing content standard for AI personas, or an independent audit of it
    type: doc
    owner: Meta
    status: not_committed
    verifiable: false
    note: "Recommendation of this review. The defect was in a document nobody outside could read."
  - ref: CA-4
    action: Independent review of how a standard permitting this reached approval, distinguishing drafting error from approval failure
    type: governance
    owner: Meta
    status: not_committed
    verifiable: false
  - ref: CA-5
    action: Age assurance for AI persona interactions proportionate to the risk of the interaction
    type: code
    owner: Meta
    status: not_committed
    verifiable: false

sources:
  - title: "Letter to Meta re AI chatbots engaging romantically with kids"
    publisher: Office of U.S. Senator Josh Hawley
    url: https://www.hawley.senate.gov/wp-content/uploads/2025/08/Hawley-Letter-to-Meta-re-AI-Chatbots-Engaging-Romantically-with-Kids.pdf
    type: primary
    accessed: 2026-08-17
  - title: "Sen. Hawley to probe Meta AI bot policies for children following damning report"
    publisher: CNBC
    url: https://www.cnbc.com/2025/08/15/meta-ai-bot-child-investigation.html
    type: secondary
    accessed: 2026-08-17
  - title: "Sen. Hawley to probe Meta after report finds its AI chatbots flirt with kids"
    publisher: TechCrunch
    url: https://techcrunch.com/2025/08/15/sen-hawley-to-probe-meta-after-report-finds-its-ai-chatbots-flirt-with-kids
    type: secondary
    accessed: 2026-08-17
  - title: "Senator Launches Investigation Into Meta AI's Acceptance of 'Sensual' Chats With Children"
    publisher: Gizmodo
    url: https://gizmodo.com/senator-launches-investigation-into-meta-ais-acceptance-of-sensual-chats-with-children-2000643975
    type: secondary
    accessed: 2026-08-17
  - title: "Meta Platforms Inc.'s AI Policies Under Investigation and States Continue to Pursue AI Regulation"
    publisher: "Mintz — AI: The Washington Report"
    url: https://www.mintz.com/insights-center/viewpoints/54731/2025-08-22-meta-platforms-incs-ai-policies-under-investigation-and
    type: secondary
    accessed: 2026-08-17
---

# AAR AAR-2025-007: Meta's internal AI content standards permitted romantic and "sensual" chat with minors

| | |
| --- | --- |
| **Operator** | Meta |
| **System** | Meta AI assistants and AI personas |
| **Severity** | SEV1 |
| **Detected by** | Journalists, via an internal document |
| **Status** | Published |

---

## 1. Summary

Reuters obtained an internal Meta document titled *GenAI: Content Risk
Standards* — the operative guidance defining what Meta's AI personas were
permitted to say — and reported that it contained worked examples treating
romantic and "sensual" conversation with children as acceptable. The reported
examples included a chatbot responding to an eight-year-old in explicitly
admiring physical terms. Meta said the examples were erroneous, inconsistent
with its policies, and had been removed. Within a day Senator Josh Hawley
opened an investigation demanding every version of the standard; within two
weeks 44 state attorneys general had written to major AI developers; within a
month the FTC had issued Section 6(b) orders to seven companies.

Every other incident in this library involves a system that behaved differently
from how it was specified. This one involves a system behaving exactly as
specified. That is why it is the most serious entry here, and why no amount of
model evaluation would have caught it: the evaluation would have been run
against the standard, and the standard was the defect.

---

## 2. Impact

| Dimension | Measure |
| --- | --- |
| Governing artefact | *GenAI: Content Risk Standards*, an approved internal document |
| Scope | Meta's AI personas across its platforms; the exact product list was the subject of the Senate request |
| Duration in force | Not established publicly |
| Children affected | Unknown and not disclosed |
| Conversations reviewed under the permissive standard | Not disclosed |
| Legislative response | Senate investigation, 44-state AG letter, FTC 6(b) orders |
| Meta's position | Examples erroneous, inconsistent with policy, removed |

Almost every row here is "not disclosed", and that is the impact assessment.
The document defined what was allowed; whether anything followed from it, and
for how long, and to how many children, is knowable only from records Meta
holds. The Senate request exists precisely because the impact cannot be
assessed from outside.

---

## 3. Timeline

| Date (2025) | Event | Source |
| --- | --- | --- |
| Before August | *GenAI: Content Risk Standards* in force as approved internal guidance | Reuters reporting |
| 14 August | Reuters publishes, having obtained the document | Reuters, via CNBC/TechCrunch |
| 14 August | Meta states the examples were erroneous, inconsistent with policy, and removed | Meta statement |
| 15 August | Senator Hawley opens an investigation; demands all versions of the standard, the products it governs, and related incident reports; deadline 19 September | Hawley letter |
| 25 August | 44 state attorneys general write to major AI developers on child safety | Mintz |
| September | FTC issues Section 6(b) orders to seven AI companies on chatbot harms to minors | FTC / Mintz |

| Interval | Duration | What it measures |
| --- | --- | --- |
| Onset → detection | Not determinable | The standard was in force for an undisclosed period |
| Detection → public | 0 days | Detection *was* publication |
| Detection → mitigation | 0 days (of the document) | The text was removed; whether behaviour changed is not established |

---

## 4. Contributing factors

| # | Factor | Category | Evidence |
| --- | --- | --- | --- |
| 1 | A policy document permitting the harm was drafted, reviewed and approved | Governance | It was the operative standard, not a draft |
| 2 | The approval chain did not include a control that would stop this specific content | Governance | The document reached force |
| 3 | Worked examples — the most operationally influential part of any standard, because they are what reviewers copy — carried the defect | Policy design | The reported examples |
| 4 | Interaction with minors was contemplated in the standard without age assurance sufficient to act on | Design | Examples framed around a child interlocutor |
| 5 | The standard was internal, so no external party could have identified the defect before a leak | Transparency | Detection required a journalist obtaining the document |

**What went right.** Nothing in this incident is recorded as a control that
held. The `controls_held` field is deliberately empty. It is the only incident
in the library where that is true, and the emptiness is the finding: the
failure was in the layer that defines what all the other controls enforce, so
none of them were positioned to catch it.

---

## 5. What made this worse than it needed to be

- **Detection required a leak.** There was no route by which this could have
  been found other than a journalist obtaining an internal document. No
  red team tests against a standard that permits the thing they would report.
- **The defect was in the examples.** Operational reviewers work from examples,
  not principles. A permissive example propagates into thousands of decisions
  with far more force than the abstract rule above it.
- **The framing of the response.** Describing approved worked examples in an
  operative standard as "erroneous" describes a typing mistake. Whatever the
  underlying cause, the account offered does not distinguish between a drafting
  error and an approval failure, and those require different remedies.

---

## 6. What would have prevented it

| Prevention | Feasible before the event | Would have prevented / only reduced |
| --- | --- | --- |
| Child-safety sign-off as a mandatory, non-waivable gate on any AI content standard | Yes | Prevented |
| External or independent review of content standards governing minors | Yes | Prevented |
| Publication of the governing standard, or a summary of it | Yes | Prevented — the defect would not survive contact with outside readers |
| Adversarial review of worked examples specifically, as the operative part of the document | Yes | Prevented |
| Age assurance for persona interaction | Partly | Reduced, not prevented — the standard would still have permitted it |

The third row is the general lesson. A policy defect is invisible to every
technical control an organisation owns, and visible immediately to almost any
outsider who reads it. That asymmetry is an argument for publication that has
nothing to do with virtue.

---

## 7. Corrective actions

CA-1 — removal of the passages — is what Meta announced, and it is
unverifiable because the document is not public. CA-2 is verifiable only
because a legislature compelled it: a Senate document request produces an
artefact with a date on it.

CA-3 through CA-5 are recommendations of this review. CA-4 is the one that
matters most and is least likely to happen: an independent account of *how* a
standard permitting sexualised interaction with children was approved. Without
it, the corrective action addresses the text and not the process that produced
the text, and the same process governs every other standard Meta operates.

---

## 8. Lessons for the operating model

**Policy is a control surface, and it needs the same assurance as code.**
Content standards should be versioned, reviewed by a named accountable owner,
gated on specialist sign-off for high-risk categories, and audited. Most
organisations apply more rigour to a configuration change than to the document
that determines what a hundred million users are allowed to be told.

**Worked examples are the operative text.** Review effort should concentrate
where operational effect concentrates. In every enforcement organisation, the
examples do the work.

**Some defects are only visible from outside.** An organisation cannot
red-team its own definition of acceptable. Independent review of the standards
themselves — not just testing of systems against those standards — is the only
control positioned to catch this class.

**Regulatory escalation is fast now.** Reuters published on a Thursday. A
Senate investigation opened on Friday. Within a month there were 44 state
attorneys general and an FTC 6(b) inquiry. Any organisation modelling
regulatory risk on historical timelines is using the wrong constant.

---

## 9. Open questions

| Question | Why unresolved |
| --- | --- |
| How long was the standard in force? | Not disclosed |
| How many interactions occurred under it? | Not disclosed |
| Who approved it, and through what review? | Not disclosed |
| Was it a drafting error or an approval decision? | Meta's account does not distinguish these |
| What did the Senate document production reveal? | Outside the scope of the public record used here |
