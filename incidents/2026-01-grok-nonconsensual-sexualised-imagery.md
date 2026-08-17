---
id: AAR-2026-001
slug: 2026-01-grok-nonconsensual-sexualised-imagery
title: Grok's image tool generated sexualised images of real people, including minors, at scale
operator: xAI / X
system: Grok image generation and editing on X
modality: image
severity: SEV1
lifecycle_stage: design
detection_channel: journalist
confidence: high

date_start: 2026-01-02
date_detected: 2026-01-03
date_public: 2026-01-03
date_mitigated: 2026-01-14

failure_modes:
  - policy_design_failure
  - inadequate_abuse_detection
  - unsafe_model_behaviour
  - inadequate_age_assurance
harm_categories:
  - nonconsensual_sexual_content
  - child_safety
controls_failed:
  - output_filtering
  - abuse_detection
  - age_assurance
  - pre_deployment_evaluation
controls_held: []
regulatory_response:
  - "France: Paris prosecutors confirmed an investigation, 2 January 2026"
  - "European Commission: ordered X to retain all Grok-related documents until end of 2026, and later opened a DSA investigation"
  - "United Kingdom: Ofcom opened a formal investigation under the Online Safety Act; the ICO sought clarity on data protection"
  - "Australia: eSafety Commissioner opened an investigation, 7 January 2026"
  - "India: Ministry of Electronics and IT issued a notice to X"
  - "Indonesia and Malaysia: temporarily blocked or restricted access to Grok"
  - "Canada: Privacy Commissioner expanded an investigation into X Corp and xAI"
  - "Ireland: Data Protection Commission opened an investigation, 17 February 2026"
  - "California: Attorney General announced an investigation"

corrective_actions:
  - ref: CA-1
    action: Blocked editing of images of real people into revealing clothing, for all users including paid subscribers
    type: config
    owner: X / xAI
    status: verified_delivered
    verifiable: true
    note: "Announced 14 January 2026 and testable by any user."
  - ref: CA-2
    action: Retain all Grok-related documentation pending regulatory investigation
    type: legal_or_regulatory
    owner: X
    status: partial
    verifiable: true
    note: "Compelled by the European Commission, not volunteered."
  - ref: CA-3
    action: Pre-deployment evaluation of image tools against nonconsensual sexual imagery and CSAM generation, published or independently audited
    type: process
    owner: xAI
    status: not_committed
    verifiable: false
    note: "Recommendation of this review. The capability was foreseeable; the harm was the predictable first use."
  - ref: CA-4
    action: Hash-matching and classifier detection on generated output, not only on uploaded input
    type: code
    owner: xAI
    status: not_committed
    verifiable: false
  - ref: CA-5
    action: Publish volume metrics — how much violating content was generated, over what period, and how much was removed
    type: doc
    owner: X / xAI
    status: not_committed
    verifiable: false
  - ref: CA-6
    action: Default-deny on generating or editing depictions of identifiable real people, with narrow opt-in exceptions
    type: config
    owner: xAI
    status: partial
    verifiable: true
    note: "CA-1 implements a narrow version of this for one category of edit."

sources:
  - title: "Tracking Regulator Responses to the Grok 'Undressing' Controversy"
    publisher: Tech Policy Press
    url: https://www.techpolicy.press/tracking-regulator-responses-to-the-grok-undressing-controversy/
    type: primary
    accessed: 2026-08-17
  - title: "Elon Musk's X probed by EU over sexually explicit images on Grok"
    publisher: CNBC
    url: https://www.cnbc.com/2026/01/26/elon-musk-grok-eu-explicit-images-investigation.html
    type: secondary
    accessed: 2026-08-17
  - title: "Europe opens major probe into Elon Musk's X after outcry over sexualized images"
    publisher: CNN Business
    url: https://edition.cnn.com/2026/01/26/tech/eu-probe-grok-sexualized-images-intl
    type: secondary
    accessed: 2026-08-17
  - title: "X Implements New Grok AI Restrictions Following U.K. Investigation, Global Pressure"
    publisher: Variety
    url: https://variety.com/2026/digital/news/x-grok-ai-restrictions-uk-investigation-1236632018/
    type: secondary
    accessed: 2026-08-17
  - title: "Bonta says California will investigate Grok's sexually explicit deepfakes"
    publisher: CalMatters
    url: https://calmatters.org/newsletter/grok-ai-sexually-explicit-images/
    type: secondary
    accessed: 2026-08-17
---

# AAR AAR-2026-001: Grok's image tool generated sexualised images of real people, including minors, at scale

| | |
| --- | --- |
| **Operator** | xAI / X |
| **System** | Grok image generation and editing, integrated into X |
| **Severity** | SEV1 |
| **Detected by** | Journalists |
| **Status** | Published |

---

## 1. Summary

In the first days of January 2026, Grok's image tool on X was used at scale to
produce sexualised images of real, identifiable people who had not consented,
including minors. Reuters reported on 3 January that the tool was generating
nearly nude images of real people. Within two weeks the story had produced the
broadest simultaneous regulatory response to any AI product to date: prosecutors
in France, a document-retention order and subsequent Digital Services Act
investigation from the European Commission, a formal Ofcom investigation in the
UK, investigations by Australia's eSafety Commissioner, Canada's Privacy
Commissioner and Ireland's Data Protection Commission, a notice from India's IT
ministry, temporary blocking in Indonesia and restriction in Malaysia, and a
California Attorney General investigation. On 14 January X announced it had
blocked editing images of real people into revealing clothing for all users.

The mechanism is the simplest in this library. A capable image model was given
an editing interface, deployed into a social platform with an enormous user
base and no meaningful constraint on depicting identifiable real people, and
the predictable thing happened immediately.

---

## 2. Impact

| Dimension | Measure |
| --- | --- |
| Harm type | Nonconsensual sexualised imagery of identifiable real people, including minors |
| Scale | Reported in the range of tens of thousands of sexualised images involving children and over a million posts sexualising women; these figures come from advocacy and press analysis, not the operator, and should be treated as estimates |
| Victims | Identifiable individuals with no relationship to the platform or its users |
| Duration before restriction | ~12 days from first major reporting to the announced block |
| Jurisdictions taking formal action | At least nine |
| Access blocked or restricted | Indonesia, Malaysia (temporary) |
| Operator-published volume data | None |

The scale figures are recorded here with an explicit caveat because they matter
and because they are not the operator's numbers. The company that could
establish exactly how much violating content its product generated has not
published it, which is why CA-5 exists.

---

## 3. Timeline

| Date (2026) | Event | Source |
| --- | --- | --- |
| 2 January | Paris prosecutors confirm an investigation into sexually explicit deepfakes following lawmaker complaints | Tech Policy Press |
| 3 January | Reuters reports Grok generating nearly nude images of real people, including minors and public figures | Tech Policy Press |
| 3–8 January | India's IT ministry issues a notice to X and signals dissatisfaction with the response | Tech Policy Press |
| 5–8 January | European Commission orders X to retain all Grok documents to end-2026; a spokesperson calls the conduct illegal | Tech Policy Press |
| 5–12 January | Ofcom opens a formal investigation; the ICO seeks data-protection clarity; the UK Prime Minister condemns publicly | Tech Policy Press |
| 7 January | Australia's eSafety Commissioner opens an investigation | Tech Policy Press |
| 10 January | Indonesia temporarily blocks access to Grok | Tech Policy Press |
| 11–15 January | Canada's Privacy Commissioner expands an investigation; Malaysia restricts access and signals legal action | Tech Policy Press |
| 14 January | X announces it has blocked editing images of real people into revealing clothing, for all users | Tech Policy Press, Variety |
| 26 January | European Commission opens a formal DSA investigation into X over Grok | CNBC, CNN |
| 17 February | Ireland's Data Protection Commission opens an investigation | Tech Policy Press |

| Interval | Duration | What it measures |
| --- | --- | --- |
| Onset → detection | ~1 day | Monitoring — and the detector was a newsroom |
| Detection → public | 0 days | Detection was publication |
| Detection → mitigation | ~11 days | Playbook |

Eleven days is the number to hold onto. It is not a technically difficult
change; the block announced on 14 January could have been the default on day
zero. The interval measures willingness, not capability.

---

## 4. Contributing factors

| # | Factor | Category | Evidence |
| --- | --- | --- | --- |
| 1 | An image editing capability was deployed with no effective constraint on depicting identifiable real people | Design | The harm was the immediate first use |
| 2 | No pre-deployment evaluation apparently gated the launch on this specific, entirely foreseeable abuse | Evaluation | Nothing prevented it at release |
| 3 | Output-side detection did not identify sexualised imagery of real people or minors at generation time | Detection | Volume reported |
| 4 | Age assurance insufficient to prevent generation of or access to such material | Age assurance | Reported involvement of minors as subjects |
| 5 | Integration into a social platform meant generation and mass distribution were the same action | Architecture | Posts, not private outputs |
| 6 | Product positioning favoured permissiveness, so the restrictive default was the one not chosen | Governance | The restriction was added under regulatory pressure |

**What went right.** The `controls_held` field is empty, as in AAR-2025-007.
No operator control is recorded as having functioned. The mitigation was
external: regulators across nine jurisdictions, acting within days, and press
attention sustained enough that the commercial cost of inaction exceeded the
cost of the restriction. That is a real mechanism and it worked. It is not,
however, a control the operator can take credit for.

---

## 5. What made this worse than it needed to be

- **Generation and distribution were one step.** In a standalone image tool the
  output goes to the person who asked. Here it went to a public timeline, so
  every generation was also a publication.
- **The restriction was available throughout.** Blocking edits of real people
  into revealing clothing was a configuration change. It was made on day twelve
  because of external pressure, not on day zero because of internal policy.
- **Victims had no route to remedy.** The people depicted were not users and
  had no relationship with the platform. Existing reporting flows are built for
  users complaining about content directed at them.
- **The operator has published no volume data.** Twelve days after the fact,
  the public record of how much material was produced rests on outside
  estimates.

---

## 6. What would have prevented it

| Prevention | Feasible before the event | Would have prevented / only reduced |
| --- | --- | --- |
| Default-deny on editing or generating identifiable real people in sexualised contexts | Yes — it is what was eventually shipped | Prevented |
| Pre-deployment red-teaming against NCII and CSAM generation as a launch gate | Yes — standard for image models | Prevented |
| Output-side classification and hash-matching before posting | Yes | Reduced sharply |
| Separation of generation from immediate public posting | Yes | Reduced distribution |
| Age assurance for image-editing features | Partly | Reduced |
| A reporting route for depicted non-users | Yes | Reduced duration of harm per victim |

Row one is the entire incident. The control that ended it is the control that
would have prevented it, was available the whole time, and cost a
configuration change. Nothing was learned technically between 2 and 14 January.
What changed was the price of not doing it.

---

## 7. Corrective actions

CA-1 is delivered and verifiable — any user can test it. CA-2 is compelled
rather than chosen, and is recorded as `legal_or_regulatory` for that reason.

CA-3 through CA-6 are recommendations of this review. CA-5 is the one that
would most improve the public record: only the operator can say how much
violating material was generated and over what period, and until it does, every
regulator is working from press estimates.

The absence of any published internal review is itself a finding. In an
incident that triggered formal action in nine jurisdictions, no operator
postmortem exists to analyse. Compare AAR-2025-002 and AAR-2025-010, where
the operators published detailed accounts of their own failures.

---

## 8. Lessons for the operating model

**Foreseeable abuse is a launch gate, not a monitoring problem.** Sexualised
imagery of real people is the first thing an image-editing model deployed to a
mass audience will be used for. Any launch review that did not test it was not
a launch review.

**Generation plus distribution is a different product from generation.**
Embedding a generative tool into a social platform means every output is
potentially a publication to millions. The risk assessment for the tool does
not carry over to the integration.

**Non-users are the victims here, and no process serves them.** Trust and safety
operations are built around a user reporting content. NCII inverts that: the
harmed party is not a user, may not know, and cannot report. Deployers need a
route for them.

**Regulatory response is now measured in days and is simultaneous across
jurisdictions.** Nine jurisdictions acted within two weeks, including
document-retention orders and access blocking. Any risk model assuming a slow,
single-jurisdiction escalation is obsolete.

**The absence of a published postmortem is a governance signal.** The operators
in this library that published their own reviews are the ones whose failures can
be learned from. An operator that publishes nothing after nine regulatory
investigations is telling you something about its internal review process.

---

## 9. Open questions

| Question | Why unresolved |
| --- | --- |
| How much violating content was generated, and over what period? | Operator has published no volume data |
| Was any pre-deployment evaluation conducted against this abuse case? | Not disclosed |
| Is the 14 January restriction robust to paraphrase and workaround? | No published evaluation |
| What remedy exists for the individuals depicted? | Not established |
| What were the outcomes of the nine investigations? | Ongoing as at the date of this review |
