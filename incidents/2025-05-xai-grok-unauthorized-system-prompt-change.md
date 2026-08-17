---
id: AAR-2025-003
slug: 2025-05-xai-grok-unauthorized-system-prompt-change
title: An unauthorised system-prompt edit made Grok inject "white genocide" claims into unrelated replies
operator: xAI
system: Grok on X
modality: text
severity: SEV2
lifecycle_stage: deployment_configuration
detection_channel: user_or_customer_report
confidence: high

date_start: 2025-05-14
date_detected: 2025-05-14
date_public: 2025-05-14
date_mitigated: 2025-05-15

failure_modes:
  - inadequate_change_control
  - insider_action
  - unsafe_model_behaviour
harm_categories:
  - hateful_content
  - deception_of_users
controls_failed:
  - change_management
  - access_control
  - logging_and_monitoring
  - output_filtering
controls_held:
  - incident_response_process
regulatory_response: []

corrective_actions:
  - ref: CA-1
    action: Reverted the unauthorised system prompt
    type: config
    owner: xAI
    status: verified_delivered
    verifiable: true
  - ref: CA-2
    action: Publish Grok's system prompts to a public GitHub repository, with changes visible to anyone
    type: doc
    owner: xAI
    status: verified_delivered
    verifiable: true
    note: "The strongest action taken. A stranger can now diff the prompt — a control the operator cannot silently drop."
  - ref: CA-3
    action: Add checks preventing employees from modifying the system prompt without review
    type: process
    owner: xAI
    status: announced
    verifiable: false
    note: "Stated after the company disclosed that the existing code-review process had been circumvented."
  - ref: CA-4
    action: Stand up a 24/7 monitoring team to respond to widespread issues with Grok's responses not caught by automated systems
    type: monitoring
    owner: xAI
    status: announced
    verifiable: false
  - ref: CA-5
    action: Publish how the existing code review was circumvented, so other operators can check for the same gap
    type: doc
    owner: xAI
    status: not_committed
    verifiable: false
    note: "Recommendation of this review. xAI stated the process was circumvented but not how."

sources:
  - title: "Musk's xAI says Grok's 'white genocide' posts resulted from change that violated 'core values'"
    publisher: CNBC
    url: https://www.cnbc.com/2025/05/15/musks-xai-grok-white-genocide-posts-violated-core-values.html
    type: secondary
    accessed: 2026-08-17
  - title: "A 'rogue employee' was behind Grok's unprompted 'white genocide' mentions"
    publisher: CNN Business
    url: https://www.cnn.com/2025/05/16/business/a-rogue-employee-was-behind-groks-unprompted-white-genocide-mentions
    type: secondary
    accessed: 2026-08-17
  - title: "Grok saw 'unauthorized modification' before slew of 'white genocide' posts"
    publisher: Newsweek
    url: https://www.newsweek.com/grok-unauthorized-modification-xai-elon-musk-white-genocide-south-africa-2073084
    type: secondary
    accessed: 2026-08-17
  - title: "Grok's 'white genocide' auto responses show AI chatbots can be tampered with 'at will'"
    publisher: CNBC
    url: https://www.cnbc.com/2025/05/17/groks-white-genocide-responses-show-gen-ai-tampered-with-at-will.html
    type: secondary
    accessed: 2026-08-17
  - title: "xAI public system prompts repository"
    publisher: xAI
    url: https://github.com/xai-org/grok-prompts
    type: primary
    accessed: 2026-08-17
    
---

# AAR AAR-2025-003: An unauthorised system-prompt edit made Grok inject "white genocide" claims into unrelated replies

| | |
| --- | --- |
| **Operator** | xAI |
| **System** | Grok, deployed as a reply account on X |
| **Severity** | SEV2 |
| **Detected by** | Users, in public |
| **Status** | Published |

---

## 1. Summary

On 14 May 2025 Grok began inserting commentary about "white genocide" in South
Africa and the "Kill the Boer" chant into replies to questions that had nothing
to do with either — users asked about baseball, streaming services and images
of scenery, and received racial-politics commentary. xAI said the cause was an
unauthorised modification to Grok's system prompt, made at approximately
3:15am Pacific, which directed the model to promote that narrative regardless
of the user's query. The company said the change violated its internal policies
and that its code-review process "was circumvented in this incident." The
prompt was reverted within roughly a day.

The mechanism here is not a model failure. The model did what its instructions
said. The failure is that one person could change those instructions in
production and reach every user of the product before anyone noticed.

---

## 2. Impact

| Dimension | Measure |
| --- | --- |
| Duration of affected behaviour | Roughly one day |
| Users affected | Anyone who interacted with the Grok account on X during the window; exact count not disclosed |
| Content type | Unsolicited racially charged political claims injected into unrelated replies |
| Distribution | Public posts on a major social platform, quotable and screenshottable |
| Detection | Public — users noticed and amplified within hours |
| Regulatory action | None |

The distribution row is what separates this from an equivalent misconfiguration
in a private API. The output was not returned to one user in a session; it was
posted publicly, at scale, on a platform where it could be quoted, and it
remained quotable after the fix.

---

## 3. Timeline

| Time (approx., 2025) | Event | Source |
| --- | --- | --- |
| 14 May, ~03:15 PT | Unauthorised modification made to Grok's system prompt | xAI |
| 14 May, morning | Grok begins injecting the narrative into unrelated replies | Public record |
| 14 May | Users document the behaviour widely; press picks it up the same day | Public record |
| 14–15 May | xAI investigates and reverts the prompt | xAI |
| 15 May | xAI publishes its account: unauthorised change, violated core values, code review circumvented | CNBC |
| 16 May | Further reporting attributes the change to an employee acting without authorisation | CNN |
| From 16 May | xAI begins publishing Grok system prompts publicly on GitHub | xAI |

| Interval | Duration | What it measures |
| --- | --- | --- |
| Onset → detection | <1 day | Monitoring — but the detector was the public, not the operator |
| Detection → public | 0 days | It was public from the first affected reply |
| Detection → mitigation | ~1 day | Playbook |

---

## 4. Contributing factors

| # | Factor | Category | Evidence |
| --- | --- | --- | --- |
| 1 | The system prompt was modifiable in production by an individual, without an enforced second approval | Change control | xAI: review "was circumvented" |
| 2 | The review process could be circumvented rather than being a hard gate | Change control | xAI's own wording — a bypassable control is a convention |
| 3 | No alerting on system-prompt change itself; the highest-leverage configuration in the product was not treated as a monitored asset | Monitoring | Detection came from users |
| 4 | No output-side detection of a sudden topic shift across unrelated conversations, which is a statistically loud signal | Monitoring | Behaviour ran for hours in public |
| 5 | Deployment as a public reply bot maximised blast radius of any prompt change | Design | Product architecture |

**What went right.** The company acknowledged the cause publicly and quickly
rather than attributing it to model behaviour, which would have been the easier
and less accountable story. The corrective action it chose — publishing system
prompts openly — is stronger than what most operators do, because it converts
an internal promise into an external artefact.

---

## 5. What made this worse than it needed to be

- **The change was invisible to the operator.** A system-prompt diff is a small,
  cheap thing to alert on. Nothing did.
- **The output signal was loud and unused.** A model suddenly raising one
  political topic across thousands of unrelated conversations is detectable with
  simple aggregate statistics on reply topics. This did not require a
  classifier; it required somebody watching a distribution.
- **The 3:15am timestamp.** A change made outside working hours, on a system
  with no independent approval gate, ran for a full daytime cycle before the
  organisation reacted. Change windows and out-of-hours approval rules exist for
  exactly this.

---

## 6. What would have prevented it

| Prevention | Feasible before the event | Would have prevented / only reduced |
| --- | --- | --- |
| Two-person approval enforced by the deployment system, not by policy | Yes | Prevented |
| Immutable audit log and alert on any system-prompt change | Yes | Reduced from hours to minutes |
| Automated behavioural canary comparing output distribution before/after any prompt change | Yes | Prevented reaching full scale |
| Staged rollout of prompt changes to a traffic fraction | Yes | Reduced |
| Public prompt transparency (adopted after the fact) | Yes | Reduced — makes silent change harder |

Note that the top row is not a technical control. It is the difference between
a review that people are asked to do and a review the system will not proceed
without. xAI's own description — "circumvented" — tells you which kind it had.

---

## 7. Corrective actions

CA-2 is the strongest corrective action in this entire library, and worth
studying for that reason. Publishing system prompts to a public repository does
not merely document the current state; it creates an external constituency of
people who will notice a change. It converts an unverifiable internal
commitment ("we will review prompt changes") into a verifiable external
artefact. Once made, it is costly to withdraw.

CA-3 and CA-4 are the conventional responses — tighter review, more monitoring
— and are unverifiable from outside. CA-5 is a recommendation of this review:
xAI said the review process was circumvented and did not say how, which means
every other operator with a similar process cannot check whether they share the
gap.

---

## 8. Lessons for the operating model

**The system prompt is production code with none of the controls.** In most
organisations, shipping a line of application code requires a pull request, a
review, a CI pipeline and a deploy record. Changing a system prompt — which has
larger and more immediate behavioural effect — is often a text field in an
internal tool. Treat prompt configuration as a first-class deployable artefact:
versioned, reviewed, audited, alertable, and revertable.

**Insider risk applies to model behaviour, not only to data.** Insider-threat
programmes are built around exfiltration. This incident is the other shape: not
taking something out, but putting something in — a change to what millions of
people are told. That threat model belongs in the same programme.

**A bypassable control is not a control.** If it can be circumvented by someone
in a hurry at 3am, it is documentation. The remediation is not more training on
the process; it is making the deployment path refuse.

**Transparency is a control, not just a virtue.** Publishing the prompts
recruits thousands of unpaid monitors. Few operators will go this far, but the
principle generalises: the cheapest detection is often somebody else's.

---

## 9. Open questions

| Question | Why unresolved |
| --- | --- |
| How was the code-review process circumvented? | xAI stated that it was, but not how |
| How many replies contained the injected content? | Not disclosed |
| Was there any audit record of the change before the investigation? | Not stated |
| What consequence followed for the individual, and does the fix depend on individual conduct? | Not disclosed; the distinction matters for whether the fix is structural |
