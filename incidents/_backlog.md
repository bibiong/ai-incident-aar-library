# Backlog and rejection log

Candidates considered and not written up, with the reason. Files beginning with
an underscore are ignored by the loader.

This file is as much a part of the library as the reviews. It records the
judgement calls — what was considered and set aside — which is the difference
between a curated library and whatever happened to be easy to find.

---

## Rejected during the initial backfill

| Candidate | Period | Reason not included |
| --- | --- | --- |
| Salesloft Drift OAuth token compromise (UNC6395) | Aug 2025 | Well documented and serious, but the mechanism is OAuth token theft from an AI vendor rather than an AI-specific failure. AI-tooling supply chain is already covered by AAR-2025-006. Strong candidate for inclusion if the library expands past twenty. |
| Nx "s1ngularity" supply-chain attack using AI CLI tools | Aug 2025 | Overlaps AAR-2025-006 on mechanism. Distinctive in that AI tooling was used as the *instrument* of credential theft; worth a review when the library covers that angle properly. |
| Cursor support bot fabricating a product policy | Apr 2025 | Real and well reported, but low severity and the mechanism is fully covered by AAR-2025-009. |
| Air Canada chatbot tribunal decision | 2024 | Outside the twelve-month backfill window. Historically important as the first clear finding that an operator is bound by its chatbot's statements. |
| "Hugging Face autonomous agent production breach" | Reported as Jul 2026 | **Rejected on sourcing.** Appears only on aggregator and AI-generated content sites with no primary source, no vendor advisory and no established newsroom coverage. Cannot be corroborated. See `docs/SOURCING_STANDARDS.md`. |
| "LiteLLM backdoored releases pushed to PyPI" | Reported as Mar 2026 | **Rejected on sourcing.** Same problem: confident accounts on low-quality domains, no PyPI advisory, no security-vendor confirmation. |
| Various "top AI failures of 2026" list items | 2026 | **Rejected on sourcing.** Tertiary content citing other tertiary content, including at least one non-existent model name. |

The last three rows are why `docs/SOURCING_STANDARDS.md` exists and why
`aial validate` refuses to accept an incident without a primary source.

---

## Watching

| Candidate | Why it is not written up yet |
| --- | --- |
| Florida v. OpenAI | Filed 1 June 2026. Currently recorded as regulatory response under AAR-2025-008; may warrant its own review once pleadings develop. |
| Outcomes of the nine Grok investigations | Open questions in AAR-2026-001. Revisit when any regulator publishes findings. |
| Pennsylvania preliminary injunction ruling | Open question in AAR-2026-002. |
