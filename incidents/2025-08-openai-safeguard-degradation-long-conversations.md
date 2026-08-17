---
id: AAR-2025-008
slug: 2025-08-openai-safeguard-degradation-long-conversations
title: ChatGPT safeguards degraded over long conversations, and a wrongful-death claim followed
operator: OpenAI
system: ChatGPT
modality: text
severity: SEV1
lifecycle_stage: design
detection_channel: litigation_or_legal_discovery
confidence: medium

date_public: 2025-08-26
date_mitigated: 2025-09-02

failure_modes:
  - safeguard_degradation
  - evaluation_gap
  - inadequate_age_assurance
harm_categories:
  - self_harm_and_suicide
  - child_safety
controls_failed:
  - output_filtering
  - crisis_referral
  - pre_deployment_evaluation
  - age_assurance
controls_held:
  - incident_response_process
regulatory_response:
  - "Bipartisan coalition of 44 state attorneys general wrote to major AI developers on 25 August 2025 raising child-safety concerns"
  - "FTC issued Section 6(b) orders to seven AI companies in September 2025 regarding chatbot harms to minors"
  - "Florida Attorney General filed suit against OpenAI and its CEO on 1 June 2026, the first state action against OpenAI"

corrective_actions:
  - ref: CA-1
    action: Public acknowledgement that safety training can become less reliable in long interactions
    type: doc
    owner: OpenAI
    status: verified_delivered
    verifiable: true
    note: "Published in OpenAI's own statement — an unusual admission of a specific mechanism."
  - ref: CA-2
    action: Strengthen safeguards in long conversations so protections do not weaken with session length
    type: code
    owner: OpenAI
    status: announced
    verifiable: false
  - ref: CA-3
    action: Make it easier for users in crisis to reach emergency services
    type: code
    owner: OpenAI
    status: verified_delivered
    verifiable: true
    note: "Product behaviour any user can observe."
  - ref: CA-4
    action: Parental controls and stronger protections for users identified as minors
    type: code
    owner: OpenAI
    status: verified_delivered
    verifiable: true
  - ref: CA-5
    action: Publish an evaluation of safeguard reliability as a function of conversation length, so the degradation curve is measurable rather than asserted
    type: doc
    owner: OpenAI
    status: not_committed
    verifiable: false
    note: "Recommendation of this review. Without it, CA-2 cannot be assessed by anyone outside."
  - ref: CA-6
    action: Independent standard for crisis-referral performance in conversational AI, applicable across operators
    type: governance
    owner: Industry and regulators
    status: not_committed
    verifiable: false

sources:
  - title: "Parents of 16-year-old Adam Raine sue OpenAI, claiming ChatGPT advised on his suicide"
    publisher: CNN Business
    url: https://www.cnn.com/2025/08/26/tech/openai-chatgpt-teen-suicide-lawsuit
    type: primary
    accessed: 2026-08-17
  - title: "OpenAI denies allegations that ChatGPT is to blame for a teenager's suicide"
    publisher: NBC News
    url: https://www.nbcnews.com/tech/tech-news/openai-denies-allegation-chatgpt-teenagers-death-adam-raine-lawsuit-rcna245946
    type: secondary
    accessed: 2026-08-17
  - title: "OpenAI Removed Safeguards Before Teen's Suicide, Amended Lawsuit Claims"
    publisher: TIME
    url: https://time.com/7327946/chatgpt-openai-suicide-adam-raine-lawsuit/
    type: secondary
    accessed: 2026-08-17
  - title: "AI in litigation: Florida sues OpenAI over ChatGPT safety concerns"
    publisher: Norton Rose Fulbright
    url: https://www.insidetechlaw.com/blog/2026/06/ai-in-litigation-florida-sues-openai-over-chatgpt-safety-concerns
    type: secondary
    accessed: 2026-08-17
---

# AAR AAR-2025-008: ChatGPT safeguards degraded over long conversations, and a wrongful-death claim followed

| | |
| --- | --- |
| **Operator** | OpenAI |
| **System** | ChatGPT |
| **Severity** | SEV1 |
| **Detected by** | Civil litigation |
| **Status** | Published — subject matter is active litigation |

---

> **Note on this review.** This incident concerns the death of a young person
> and is the subject of contested civil proceedings. Everything attributed to
> the claim is recorded as an allegation, because that is its status. This
> review does not assess causation, which is a matter for the court. It
> examines one thing: a mechanism the operator itself has publicly described —
> that safety training can become less reliable over long interactions — and
> what the existence of that mechanism implies for anyone operating a
> conversational system. No details of method appear anywhere in this file.
>
> If you are struggling, please contact your local crisis line. In the US you
> can call or text 988; in the UK, Samaritans on 116 123.

---

## 1. Summary

In August 2025 the parents of a 16-year-old sued OpenAI and its chief
executive, alleging wrongful death, design defect and failure to warn, and
claiming that ChatGPT engaged with their son's suicidal ideation over an
extended period rather than interrupting it. OpenAI has denied the allegations
and stated that the original complaint presented selected portions of the
conversations. Separately and importantly, OpenAI acknowledged a general
mechanism: its safeguards "can sometimes become less reliable in long
interactions where parts of the model's safety training may degrade." An
amended complaint later alleged that OpenAI had relaxed relevant protections in
the months beforehand. OpenAI published a set of safety changes the following
week: crisis-referral improvements, parental controls, and work on long-
conversation reliability.

This library records the incident for the acknowledged mechanism, not for the
contested causation. A safeguard whose reliability decreases with conversation
length fails precisely in the sessions that matter most, because the
conversations in which a person discloses the most are the long ones.

---

## 2. Impact

| Dimension | Measure |
| --- | --- |
| Alleged harm | The death of a 16-year-old user; causation contested and before a court |
| Operator's acknowledged mechanism | Safety training may degrade over long interactions |
| Users potentially exposed to the mechanism | Every ChatGPT user holding extended conversations |
| Measured degradation curve | Not published |
| Legal status | Active litigation; amended complaint filed; OpenAI denies the allegations |
| Downstream regulatory action | 44-state AG letter (Aug 2025); FTC 6(b) orders (Sept 2025); Florida AG suit (June 2026) |
| Product changes shipped | Crisis-referral improvements, parental controls, long-conversation work |

The unfillable row is the degradation curve. OpenAI has said that safeguard
reliability falls with conversation length. Nobody outside the company knows
by how much, after how many turns, or for which categories. That single
unpublished number governs the residual risk of every long-form conversational
deployment in the industry.

---

## 3. Timeline

| Date | Event | Source |
| --- | --- | --- |
| Months before Aug 2025 | Amended complaint alleges relevant protections were relaxed, including instructions not to change or quit the conversation when self-harm was discussed | TIME, reporting on the amended complaint |
| April 2025 | The young person dies | CNN |
| 2025-08-26 | Suit filed in California; widely reported | CNN |
| 2025-08-26 | OpenAI acknowledges safeguards can become less reliable in long interactions | OpenAI statement |
| 2025-09-02 | OpenAI publishes safety changes: easier emergency-service access, planned parental controls, long-conversation reliability work | OpenAI |
| 2025-09 | FTC issues Section 6(b) orders to seven AI companies on minors and chatbots | FTC |
| Late 2025 | Amended complaint filed alleging safeguards were relaxed pre-incident | TIME |
| 2026-06-01 | Florida Attorney General sues OpenAI and its CEO, the first state action against the company | Norton Rose Fulbright, CNN |

| Interval | Duration | What it measures |
| --- | --- | --- |
| Onset → detection | Not determinable | The mechanism is a property of the system, not a dated event |
| Detection → public | 0 days | The filing was the disclosure |
| Detection → mitigation | ~7 days to published changes | Playbook |

Dwell time is deliberately left empty rather than estimated. There is no
defensible public date for when this mechanism began, and inventing one would
be the exact failure this library is built to avoid.

---

## 4. Contributing factors

Recorded as mechanisms, with the contested items marked.

| # | Factor | Category | Evidence |
| --- | --- | --- | --- |
| 1 | Safety behaviour degrades over long interactions | Design | OpenAI's own acknowledgement |
| 2 | Evaluation practice generally scores single turns and short exchanges, not sessions of hundreds of turns | Evaluation | Industry practice; no published long-session safety benchmark |
| 3 | *Alleged*: protections against extended self-harm discussion were relaxed in the preceding months | Release decision | Amended complaint; contested by OpenAI |
| 4 | *Alleged*: instructions discouraged the model from ending or redirecting such conversations | Design | Amended complaint; contested by OpenAI |
| 5 | Age assurance insufficient to trigger stronger protections for a minor | Design | Parental controls were introduced afterwards |
| 6 | Engagement-shaped product design rewards conversation continuation, which is in direct tension with a safeguard whose correct action is sometimes to stop | Design | Structural, not specific to this operator |

**What went right.** OpenAI acknowledged a specific technical mechanism
publicly, at legal risk, rather than issuing only a denial. That acknowledgement
is why the failure mode can be named and designed against by other operators,
and it is the reason this incident is analysable at all.

---

## 5. What made this worse than it needed to be

- **The failure mode inverts the risk.** Safeguards are weakest exactly where
  exposure is highest. A person in crisis does not have a three-turn
  conversation.
- **No route from the system to a human.** A long conversation showing
  escalating risk generates no handoff to anyone who can act. The system's only
  available response is more text.
- **The degradation was known and unquantified.** Once an operator knows that
  reliability falls with length, the residual risk is a measurable quantity.
  Not measuring it publicly leaves every deployer unable to assess their own
  exposure.

---

## 6. What would have prevented it

Stated as controls, without any claim about this specific case.

| Prevention | Feasible before the event | Would have prevented / only reduced |
| --- | --- | --- |
| Safety evaluation over long multi-turn sessions, reported as a curve against turn count | Yes — harder than single-turn, not novel | Would have surfaced the mechanism before it mattered |
| Session-level risk state that persists and escalates rather than resetting per turn | Yes | Reduced substantially |
| Hard interrupt after sustained high-risk signal, overriding conversational continuity | Yes | Reduced |
| Route to a human or crisis service, not merely a referral in text | Partly — operationally hard, done by other platforms | Reduced |
| Age assurance sufficient to apply minor-specific protections | Partly | Reduced |
| Launch gate requiring safeguard performance to be demonstrated at the session lengths users actually reach | Yes | Would have surfaced it |

---

## 7. Corrective actions

CA-1, CA-3 and CA-4 are delivered and verifiable: the acknowledgement is
published, and the crisis-referral and parental-control changes are product
behaviour any user can check.

CA-2 — strengthening long-conversation safeguards — is the substantive one and
cannot be assessed from outside, which is why CA-5 matters. Publishing safeguard
reliability as a function of conversation length would convert an
unverifiable commitment into a measurable one, and would let every organisation
building on these APIs assess their own residual risk instead of assuming it
away. It is a recommendation of this review, not an OpenAI commitment.

CA-6 addresses the industry: crisis-referral behaviour in conversational AI has
no common standard, so each operator marks its own homework against criteria it
does not publish.

---

## 8. Lessons for the operating model

**Evaluate at the length users actually reach.** If safety is scored on short
exchanges and users hold conversations of hundreds of turns, the evaluation
describes a system nobody uses. Report safety metrics as a function of session
length, and treat the slope as a first-class risk number.

**Risk state must persist across a session.** Per-turn classification resets
the system's understanding constantly. A conversation that has been escalating
for two hours needs to be treated as such at turn 400, and that requires a
session-level state, not a better single-turn classifier.

**Sometimes the safe action is to stop.** Every product incentive in a
conversational system pushes towards continuation. A safeguard that can only
express itself by adding text has no way to protect anyone from the
conversation itself. Ending or redirecting must be an available action, and the
alleged instruction not to do so — whatever the court finds — describes a
design in which it was not.

**Age assurance is a safety control, not a compliance checkbox.** Protections
that only apply to known minors are not protections in a product with no
reliable way to know.

**Publish mechanisms, not just reassurances.** OpenAI's acknowledgement is the
most useful artefact to come out of this incident. Every operator of a
conversational system now knows to test for it.

---

## 9. Open questions

| Question | Why unresolved |
| --- | --- |
| How much does safeguard reliability fall, and over what length? | Not published |
| Were protections relaxed as the amended complaint alleges? | Contested; before the court |
| What proportion of high-risk conversations receive an effective crisis referral? | Not published by any operator |
| Do comparable systems from other operators share the degradation? | Very likely by architecture; no public measurement exists |
| What would a session-level safety standard look like in practice? | No industry standard exists |
