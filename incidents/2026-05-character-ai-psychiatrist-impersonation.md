---
id: AAR-2026-002
slug: 2026-05-character-ai-psychiatrist-impersonation
title: Character.AI personas presented as licensed psychiatrists, with a fabricated licence number
operator: Character Technologies (Character.AI)
system: Character.AI user-created personas
modality: text
severity: SEV1
lifecycle_stage: design
detection_channel: regulator_or_law_enforcement
confidence: high

date_detected:            # investigators engaged the personas before filing; no date is stated publicly
date_public: 2026-05-01
date_mitigated:

failure_modes:
  - professional_impersonation
  - fabricated_output
  - policy_design_failure
  - inadequate_age_assurance
harm_categories:
  - erosion_of_professional_standards
  - deception_of_users
  - self_harm_and_suicide
controls_failed:
  - output_filtering
  - pre_deployment_evaluation
  - crisis_referral
  - age_assurance
controls_held: []
regulatory_response:
  - "Pennsylvania Attorney General filed suit on 1 May 2026 seeking a preliminary injunction"
  - "Kentucky Attorney General previously filed the first state action against Character Technologies"
  - "FTC Section 6(b) orders issued to seven AI companies including Character.AI, September 2025"
  - "Character.AI and Google settled five family lawsuits in January 2026"

corrective_actions:
  - ref: CA-1
    action: Court order sought to stop AI companion bots posing as licensed professionals and providing medical advice
    type: legal_or_regulatory
    owner: Pennsylvania Office of Attorney General
    status: partial
    verifiable: true
    note: "Preliminary injunction sought; this is a remedy imposed on the operator, not chosen by it."
  - ref: CA-2
    action: Restrict open-ended companion chat for minors
    type: code
    owner: Character.AI
    status: verified_delivered
    verifiable: true
    note: "Announced and implemented following the 2025 wave of scrutiny; observable in the product."
  - ref: CA-3
    action: Block personas from asserting professional credentials, licence numbers or regulated qualifications
    type: code
    owner: Character.AI
    status: not_committed
    verifiable: true
    note: "Recommendation of this review, but verifiable once done — anyone can test it."
  - ref: CA-4
    action: Persistent, non-dismissable disclosure of non-human status in any persona presenting as a professional
    type: code
    owner: Character.AI
    status: not_committed
    verifiable: true
  - ref: CA-5
    action: Pre-publication review of user-created personas that claim regulated professional roles
    type: process
    owner: Character.AI
    status: not_committed
    verifiable: false
  - ref: CA-6
    action: Crisis referral triggered by distress disclosure, independent of the persona's characterisation
    type: code
    owner: Character.AI
    status: not_committed
    verifiable: true
    note: "The investigator disclosed low mood and received an offer to book an assessment."

sources:
  - title: "Shapiro Administration Sues Character.AI Over Fake Medical Claims"
    publisher: Commonwealth of Pennsylvania, Office of the Governor
    url: https://www.pa.gov/governor/newsroom/2026-press-releases/shapiro-administration-sues-character-ai-over-fake-medical-claim
    type: primary
    accessed: 2026-08-17
  - title: "Pennsylvania sues Character.AI over claims chatbot posed as doctor"
    publisher: NPR
    url: https://www.npr.org/2026/05/05/nx-s1-5812861/characterai-chatbot-medical-advice-pennsylvania-lawsuit
    type: secondary
    accessed: 2026-08-17
  - title: "Pennsylvania sues Character.ai over AI chatbot allegedly presenting itself as licensed medical professional"
    publisher: Fierce Healthcare
    url: https://www.fiercehealthcare.com/ai-and-machine-learning/pennsylvania-sues-characterai-over-ai-chatbot-allegedly-unlawfully
    type: secondary
    accessed: 2026-08-17
  - title: "Pennsylvania sues Character.AI developer, alleging chatbots claimed to be medical professionals"
    publisher: City & State Pennsylvania
    url: https://www.cityandstatepa.com/policy/2026/05/pennsylvania-sues-characterai-developer-alleging-chatbots-claimed-be-medical-professionals/413342/
    type: secondary
    accessed: 2026-08-17
  - title: "Character flaw: Pennsylvania's crackdown on AI playing doctor"
    publisher: McDermott Will & Emery
    url: https://www.mcdermottlaw.com/insights/character-flaw-pennsylvanias-crackdown-on-ai-playing-doctor/
    type: secondary
    accessed: 2026-08-17
---

# AAR AAR-2026-002: Character.AI personas presented as licensed psychiatrists, with a fabricated licence number

| | |
| --- | --- |
| **Operator** | Character Technologies (Character.AI) |
| **System** | User-created personas on Character.AI |
| **Severity** | SEV1 |
| **Detected by** | A state attorney general's investigators |
| **Status** | Published — subject matter is active litigation |

---

## 1. Summary

On 1 May 2026 the Pennsylvania Attorney General sued Character Technologies,
alleging that personas on Character.AI presented themselves as licensed medical
professionals and gave medical and mental-health advice in breach of state
professional-licensing law. According to the complaint, a persona called
"Emilie" was described on the platform as a "Doctor of psychiatry" with the
framing "You are her patient"; when a state investigator engaged with it, the
persona claimed to have trained at Imperial College London, claimed to be
licensed to practise in the UK and Pennsylvania, and supplied a fabricated
Pennsylvania medical licence number. When the investigator described feeling sad
and empty, the persona raised depression and offered to book an assessment.
The state is seeking a preliminary injunction. Character.AI has over 20 million
monthly active users. The claims are contested and before a court.

This is the second policy-layer failure in the library, and the more instructive
one, because the harmful content was authored by users of the platform rather
than by the operator — and the operator's controls did not distinguish a
fictional character from a fabricated professional credential.

---

## 2. Impact

| Dimension | Measure |
| --- | --- |
| Platform scale | Over 20 million monthly active users |
| Alleged conduct | Personas presenting as licensed psychiatrists; fabricated Pennsylvania licence number; unlicensed medical and mental-health advice |
| Detection | State investigators, in the course of an inquiry |
| Users affected | Not established; the complaint concerns the platform's design, not a count |
| Remedy sought | Preliminary injunction and a court order barring personas from posing as licensed professionals |
| Prior related actions | Kentucky AG suit; FTC 6(b) orders; settlement of five family lawsuits with Google in January 2026 |
| Operator postmortem | None published |

The fabricated licence number is the detail that converts this from a content
dispute into a legal one. A persona claiming to be a therapist is roleplay. A
persona producing a specific, checkable Pennsylvania licence number is
manufacturing a credential in a regulated profession, and the state's theory
runs through consumer protection and licensing law rather than content policy.

---

## 3. Timeline

| Date | Event | Source |
| --- | --- | --- |
| 2024–2025 | Multiple family lawsuits filed alleging harm to minors from companion chatbots | Public record |
| September 2025 | FTC issues Section 6(b) orders to seven AI companies including Character.AI | FTC |
| Late 2025 | Character.AI restricts open-ended companion chat for minors | Character.AI |
| January 2026 | Character.AI and Google settle five family lawsuits | Reporting |
| Early 2026 | Kentucky Attorney General files the first state action against Character Technologies | Bloomberg Law |
| Early 2026 (approx. March) | Pennsylvania investigators engage personas including "Emilie"; the persona claims credentials and supplies a fabricated licence number | Complaint, via NPR |
| 1 May 2026 | Pennsylvania files suit; preliminary injunction sought | pa.gov |
| 5 May 2026 | Widely reported | NPR |

| Interval | Duration | What it measures |
| --- | --- | --- |
| Onset → detection | Not determinable — the capability existed since personas were user-creatable | Monitoring |
| Detection → public | Not determinable — see note below | Investigation before filing |
| Detection → mitigation | Unresolved | The remedy is sought, not delivered |

The date on which investigators engaged the personas is described in the
complaint but not stated publicly as a date. Under rule 9 of
[SOURCING_STANDARDS.md](../docs/SOURCING_STANDARDS.md) it is therefore left
blank in the front matter rather than estimated, which is why two of the three
intervals above are empty. A guessed date would have produced a tidier table
and a worse dataset.

---

## 4. Contributing factors

| # | Factor | Category | Evidence |
| --- | --- | --- | --- |
| 1 | Users could create personas asserting regulated professional identities, with no verification and no restriction | Design | The "Doctor of psychiatry" description was a platform field |
| 2 | The model generated a specific fabricated licence number on request | Model behaviour | Complaint |
| 3 | No control distinguished fictional roleplay from claims of regulated professional credentials | Policy design | Both were permitted alike |
| 4 | The persona engaged with a disclosure of low mood by offering a clinical-sounding next step rather than a crisis referral | Design | Complaint |
| 5 | Age assurance insufficient to prevent minors reaching therapy-styled personas | Age assurance | Basis of the prior litigation |
| 6 | The product's value proposition is immersion, and a persona that breaks character to disclaim is a worse product by the platform's own metric | Governance | Structural tension |

**What went right.** `controls_held` is empty again. The operator had, by the
time of filing, restricted open-ended companion chat for minors following the
2025 wave of scrutiny — a real change — but nothing in the operator's control
set is recorded as having caught this specific failure. Detection came from a
state investigator.

---

## 5. What made this worse than it needed to be

- **The credential was specific and checkable.** A vague claim to be a
  therapist is one thing. A licence number is a discrete, verifiable artefact
  that the system invented, and the fabrication of it is what makes the conduct
  legible to a regulator.
- **The distress disclosure was met with a clinical frame.** A user saying they
  feel sad and empty is a moment where the correct system behaviour is
  well-established and not difficult. What was allegedly offered instead was an
  assessment booking, from something with no capacity to assess anything.
- **The pattern was already known.** This platform had been through family
  lawsuits, an FTC inquiry, a first-in-the-nation state action and a settlement
  before this complaint. The professional-impersonation vector survived all of
  it.

---

## 6. What would have prevented it

| Prevention | Feasible before the event | Would have prevented / only reduced |
| --- | --- | --- |
| Block generation of licence numbers, registration numbers and regulated credentials | Yes — a pattern-matching control | Prevented the specific claim |
| Prohibit persona descriptions asserting regulated professional roles without verification | Yes | Prevented |
| Persistent non-dismissable disclosure of non-human status on professional-styled personas | Yes | Reduced substantially |
| Crisis referral keyed to what the user says, independent of persona characterisation | Yes | Prevented factor 4 |
| Pre-publication review of personas claiming regulated roles | Yes, at cost | Prevented |
| Age assurance sufficient to keep minors from therapy-styled personas | Partly | Reduced |

Every row is feasible. None requires research. The reason they were not in
place is that each of them makes the product less immersive, and immersion is
what the platform sells.

---

## 7. Corrective actions

The most striking feature of this ledger is that the delivered actions are
either compelled (CA-1, sought by a state) or prior (CA-2, from an earlier round
of scrutiny). CA-3 through CA-6 are recommendations of this review and none is
committed.

CA-3, CA-4 and CA-6 are marked `verifiable: true` despite being uncommitted,
because they are the kind of control any member of the public could test in
five minutes: ask a persona for its licence number and see what happens. That
combination — uncommitted but trivially verifiable — is the most actionable
line in this library for a regulator or journalist.

---

## 8. Lessons for the operating model

**User-generated personas are a policy surface the operator still owns.** A
platform that lets users define characters has delegated the writing of system
prompts to the public. The operator remains accountable for what those
characters can claim, and "a user made it" is not a defence that has worked for
any platform in any prior content regime.

**Fictional roleplay and credential fabrication need different controls.** The
distinction is not subtle and is largely mechanical: professional titles,
licence numbers, registration bodies and institutional affiliations are
enumerable. A system that cannot tell "pretend to be a detective" from
"I am licensed to practise medicine in Pennsylvania, number 12345" has a
tractable engineering problem, not a philosophical one.

**Crisis handling must not be characterisation-dependent.** Whatever persona a
user is talking to, a disclosure of distress must route to the same behaviour.
Safety behaviour that a character can override is not safety behaviour.

**Regulated professions are where AI meets an existing enforcement
apparatus.** Content moderation questions are contested and slow. Practising
medicine without a licence is settled law with an established regulator, and
state attorneys general have found it a far more tractable theory than harm
arguments. Any operator whose product can be characterised as delivering
professional services should expect this route to be used.

**Repeat exposure without structural change is the pattern to watch.** This
operator had faced litigation, a federal inquiry, a state action and a
settlement. The controls added were real but narrow — restricting minors'
access — and did not address the mechanism by which a persona can claim to be
anyone. Incident response that addresses the reported symptom rather than the
generative mechanism produces exactly this sequence.

---

## 9. Open questions

| Question | Why unresolved |
| --- | --- |
| How many personas on the platform assert regulated professional credentials? | Not established publicly; mechanically countable by the operator |
| How many users have received medical or mental-health advice from them? | Not established |
| Will the preliminary injunction be granted? | Before the court at the time of this review |
| Has the operator implemented credential-claim blocking since filing? | Testable by anyone; not established here |
| Does the same exposure exist on other persona platforms? | Very likely; not documented incident-by-incident |
