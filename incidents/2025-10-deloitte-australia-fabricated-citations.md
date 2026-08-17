---
id: AAR-2025-009
slug: 2025-10-deloitte-australia-fabricated-citations
title: Deloitte refunded the Australian government for a report containing AI-fabricated citations
operator: Deloitte Australia
system: Azure OpenAI GPT-4o used in report preparation
modality: text
severity: SEV3
lifecycle_stage: runtime_operation
detection_channel: academic_research
confidence: high

date_start: 2025-07-04
date_detected: 2025-08-20
date_public: 2025-08-26
date_mitigated: 2025-10-03

failure_modes:
  - fabricated_output
  - missing_human_review
  - inadequate_provenance_disclosure
harm_categories:
  - integrity_of_public_record
  - erosion_of_professional_standards
controls_failed:
  - human_in_the_loop
  - provenance_disclosure
controls_held:
  - incident_response_process
regulatory_response:
  - "Australian Senate scrutiny of AI use in government consulting contracts followed"

corrective_actions:
  - ref: CA-1
    action: Published a revised report with more than a dozen fabricated references removed and the reference list rewritten
    type: doc
    owner: Deloitte Australia
    status: verified_delivered
    verifiable: true
    note: "Revised report published 3 October 2025; both versions are public and can be compared."
  - ref: CA-2
    action: Disclosed in the revised report that Azure OpenAI GPT-4o was used in its preparation
    type: doc
    owner: Deloitte Australia
    status: verified_delivered
    verifiable: true
    note: "The disclosure appears only in the revised version — it was absent from the original."
  - ref: CA-3
    action: Partial refund of the contract value to the Department of Employment and Workplace Relations
    type: legal_or_regulatory
    owner: Deloitte Australia
    status: verified_delivered
    verifiable: true
  - ref: CA-4
    action: Mandatory citation verification against source-of-truth databases for any deliverable using generative AI
    type: process
    owner: Deloitte Australia
    status: not_committed
    verifiable: false
    note: "Recommendation of this review. Citation checking is automatable and was evidently not performed."
  - ref: CA-5
    action: Standing contractual requirement for AI-use disclosure in government consulting engagements
    type: governance
    owner: Commonwealth of Australia
    status: not_committed
    verifiable: false

sources:
  - title: "Deloitte to pay partial refund to Australian government for report that used AI"
    publisher: The Register
    url: https://www.theregister.com/2025/10/06/deloitte_ai_report_australia/
    type: primary
    accessed: 2026-08-17
  - title: "Deloitte to refund Australian government over AI hallucinations in $440,000 report"
    publisher: Fortune
    url: https://fortune.com/2025/10/07/deloitte-ai-australia-government-report-hallucinations-technology-290000-refund
    type: secondary
    accessed: 2026-08-17
  - title: "Deloitte's AI fiasco: why chatbots hallucinate and who else got caught"
    publisher: Business Standard
    url: https://www.business-standard.com/technology/tech-news/deloitte-ai-hallucination-report-australia-gpt4o-fabricated-references-125100800915_1.html
    type: secondary
    accessed: 2026-08-17
  - title: "Deloitte's AI use created a blunder Down Under"
    publisher: Morning Brew
    url: https://www.morningbrew.com/stories/2025/10/07/deloitte-s-ai-use-created-a-blunder-down-under
    type: secondary
    accessed: 2026-08-17
---

# AAR AAR-2025-009: Deloitte refunded the Australian government for a report containing AI-fabricated citations

| | |
| --- | --- |
| **Operator** | Deloitte Australia |
| **System** | Azure OpenAI GPT-4o, used in preparing a government deliverable |
| **Severity** | SEV3 |
| **Detected by** | An academic reading the published report |
| **Status** | Published |

---

## 1. Summary

Australia's Department of Employment and Workplace Relations commissioned
Deloitte to review the compliance framework and IT system underpinning welfare
penalties, at a contract value of about A$440,000. The 237-page report was
published in July 2025. A University of Sydney academic, Dr Christopher Rudge,
read it and found citations to sources that did not exist — including a
fabricated court judgment and non-existent papers attributed to named academics
at Lund University and the University of Sydney. Deloitte investigated, and in
October published a revised version with more than a dozen references removed,
the reference list rewritten, and a newly added disclosure that Azure OpenAI
GPT-4o had been used in preparation. A partial refund was paid. Deloitte
maintained that the substance of the review and its recommendations were
unchanged.

The severity is SEV3 because the analytical conclusions survived and the errors
were corrected. It is in the library because of what the detection route says:
a government department paid for, received, accepted and published a document
whose fabricated citations were found by a member of the public who happened to
read it carefully.

---

## 2. Impact

| Dimension | Measure |
| --- | --- |
| Contract value | ~A$440,000 |
| Refund | Partial — the final instalment |
| Document length | 237 pages |
| Fabrications identified | More than a dozen references, including a non-existent court judgment and papers falsely attributed to named academics |
| Third parties affected | Named academics credited with work they did not write |
| Period in the public record uncorrected | July to October 2025 |
| AI use disclosed in original | No |
| Recommendations changed | None, per Deloitte |

The row about named academics is the one that is easy to skip past. Fabricated
citations are not a victimless formatting problem: real, identifiable
researchers had invented work attributed to them in a government publication for
roughly three months.

---

## 3. Timeline

*Precision note: the October dates are firm. The July publication and the
August detection are established to the month in reporting but not to the day;
the front-matter dates for those two events are therefore approximate and the
derived intervals below should be read as ±1 week.*

| Date (2025) | Event | Source |
| --- | --- | --- |
| Early 2025 | Deloitte engaged by DEWR to conduct the review | Public record |
| July (approx. 4th) | Report published by the department | Public record |
| Late August (approx. 20th) | Dr Christopher Rudge identifies fabricated citations | Reporting |
| Late August (approx. 26th) | Findings reported publicly; Deloitte begins investigating | Reporting |
| 3 October | Revised report published: references removed and rewritten, AI-use disclosure added | DEWR / reporting |
| 6–7 October | Partial refund confirmed and widely reported | The Register, Fortune |

| Interval | Duration | What it measures |
| --- | --- | --- |
| Publication → detection | ~47 days | Quality assurance, on both the supplier and client side |
| Detection → public | ~6 days | Disclosure |
| Detection → correction | ~44 days | Remediation of the public record |

The longest interval in the table is the last one: after the errors were known,
the incorrect version remained the official published document for six weeks.

---

## 4. Contributing factors

| # | Factor | Category | Evidence |
| --- | --- | --- | --- |
| 1 | Generative AI output was incorporated without verification of the citations it produced | Process | The fabrications reached publication |
| 2 | No citation-checking step, despite this being mechanically checkable against databases | Process | The errors were found by a reader doing exactly that check |
| 3 | AI use was not disclosed in the original, so the client could not calibrate its own review | Transparency | The disclosure appears only in the revised version |
| 4 | Client-side acceptance did not include verification of sources | Client assurance | The department published it |
| 5 | Length worked as concealment — fabrications distributed through 237 pages are individually unremarkable | Design of the artefact | Structural |
| 6 | Fabricated citations are superficially perfect: correct format, plausible authors, plausible titles | Model behaviour | Nature of the failure |

**What went right.** Once the errors were established, Deloitte investigated,
corrected the public record, disclosed the AI use, and refunded part of the fee.
The department published the corrected version. The correction is fully
verifiable because both documents are public and can be compared — a standard
of transparency higher than most incidents in this library achieve.

---

## 5. What made this worse than it needed to be

- **Six weeks of an uncorrected official document.** The detection was the hard
  part; republishing was not. The incorrect version continued to be the record.
- **No disclosure in the original.** Had the client known GPT-4o was used, a
  targeted citation check would have been the obvious response, and it would
  have taken an afternoon.
- **The errors were in the most checkable part of the document.** Citations are
  verifiable against databases in a way that analysis is not. The failure was in
  the one area where a control was cheap and available.

---

## 6. What would have prevented it

| Prevention | Feasible before the event | Would have prevented / only reduced |
| --- | --- | --- |
| Automated citation verification against bibliographic databases | Yes — trivially | Prevented |
| Mandatory AI-use disclosure in the deliverable | Yes | Would have triggered the check |
| Client-side acceptance testing including source verification | Yes | Prevented |
| Named human sign-off on factual claims in AI-assisted deliverables | Yes | Reduced |
| Prohibition on AI-generated citations, as distinct from AI-assisted drafting | Yes | Prevented |

Row one is the whole incident. Every fabricated citation in the report could
have been caught by a script that looks up each reference and flags the ones
that return nothing. That script did not exist at the supplier or at the client.

---

## 7. Corrective actions

The delivered actions here are unusually verifiable — a revised document, a
disclosure statement, and a refund are all public artefacts. That is a function
of the client being a government department: the transparency was compelled by
the setting rather than chosen.

CA-4 and CA-5 are recommendations of this review. CA-5 is the systemic one:
this incident was resolved as a contract dispute between two parties, and the
same exposure exists across every consulting engagement in every government
that has not made AI-use disclosure a standing contractual term.

---

## 8. Lessons for the operating model

**Verifiable claims must be verified mechanically.** Citations, statutes, case
references, figures and quotations produced with AI assistance are all
checkable against authoritative sources. Where a check can be automated, human
review is not a substitute for it — humans reading 237 pages do not notice that
one of forty references is imaginary.

**Disclosure is a control, not an etiquette.** The purpose of telling a client
that AI was used is to let them apply appropriate scrutiny. Non-disclosure
removed the client's ability to defend itself, which is precisely why
disclosure requirements are becoming contractual.

**Fabrication is confident and well-formatted, which is why review misses it.**
Nothing about a fabricated citation looks wrong. Detection requires lookup, not
reading.

**Accountability for AI-assisted work sits with the professional, not the
tool.** The refund is the right shape of outcome: the firm sold a deliverable
and the deliverable had defects. This is the disposition that makes
"the model hallucinated" an explanation rather than an excuse.

**Corrections must be as fast as detection.** Six weeks of a known-bad official
document is a separate failure from the one that produced it, and it belongs to
the client as much as the supplier.

---

## 9. Open questions

| Question | Why unresolved |
| --- | --- |
| How much of the report was AI-generated? | Not disclosed |
| Were the named academics notified before publication of the correction? | Not disclosed |
| Has Deloitte implemented mandatory citation verification since? | No public statement |
| Were other deliverables from the same period reviewed? | Not disclosed |
| Does the Commonwealth now require AI-use disclosure contractually? | Not established in the sources used here |
