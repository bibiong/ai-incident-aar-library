# Sourcing Standards

**Owner:** library maintainer
**Enforced by:** `aial validate`, which fails the build on breach

---

## Why this document exists first

While researching the backfill for this library, a plain web search for "major
AI incidents 2026" returned confident, well-formatted accounts of incidents
that appear not to have happened: a named intrusion at a major AI infrastructure
provider, a supply-chain compromise of a widely used model gateway, model names
that do not exist. Each was published on a site with a plausible domain, a
professional layout, and a byline. Each was, on inspection, unsupported by any
primary source or any established newsroom.

This is now the operating environment for anyone writing about AI incidents.
The failure mode of an incident library is not that it is incomplete. It is
that it becomes a confident, structured, professional-looking record of things
that did not occur — which is more damaging than no library at all, because the
structure lends authority to the error.

Everything below exists to make that failure mode expensive.

---

## Source classes

| Class | Definition | Examples |
| --- | --- | --- |
| **Primary** | Published by a party to the incident, or by an official body with jurisdiction over it | Operator postmortems and security bulletins; CVE records; regulator notices and investigations; court filings; legislative correspondence; the discovering researcher's own technical write-up |
| **Secondary** | Independent reporting by an established newsroom, or analysis by a named security vendor or law firm | Reuters, NPR, CNBC, CNN, The Register, TechCrunch, Fortune; Wiz, Unit 42, Aim Security; firm client memos |
| **Tertiary** | Aggregation, commentary, listicles, SEO content | Never sufficient on its own; usable only to locate a primary source |

## Hard rules

These are checked mechanically. An incident violating any of them will not
validate, and the repository's CI will fail.

1. **Minimum three sources per incident.**
2. **Minimum one primary source per incident.** If the only support for an
   incident is journalism about journalism, it does not go in the library.
3. **Every source carries a real, resolvable URL and a named publisher.**
4. **Every source is classified** as primary, secondary or tertiary.

## Soft rules

These are judgement calls the validator cannot make, and the reason a human
writes these reviews.

5. **Two independent sources for any specific number.** Counts, dates, dollar
   values and durations are where errors propagate. A figure appearing in one
   article and then in fifteen aggregators is one source.
6. **Attribute contested claims.** Where a matter is before a court or disputed
   by the operator, the review says "alleges" and names who alleges it. Two
   incidents in this library concern active litigation and are written
   accordingly.
7. **Prefer the operator's own words for the operator's own failures.** Where a
   company has published a postmortem, quote its account of the mechanism
   rather than a journalist's paraphrase.
8. **Record precision honestly.** If a date is known to the month and not the
   day, the timeline says so and the derived interval carries a ±. Fabricated
   precision is the most common way a careful review becomes an inaccurate one.
9. **Leave fields empty rather than estimating.** A blank `date_start` produces
   a smaller dataset. A guessed `date_start` produces a wrong one, and the
   analysis layer cannot tell the difference.
10. **Distinguish "no evidence of X" from "X did not happen."** Several
    incidents here report no confirmed exploitation. In most cases that is a
    statement about the logging, not about the attackers, and the review says so.

## Disqualifying signals

A source exhibiting these is treated as tertiary at best, regardless of how
authoritative it looks:

- No named author, or an author with no other verifiable work
- Specific claims with no link to any primary record
- Statistics attributed to a research organisation that cannot be found
- Product or model names that do not appear in any vendor documentation
- Publication dates that postdate the events by hours with no named reporting
- A domain that exists to aggregate this category of content

## What "verifiable" means in the corrective-action ledger

Every corrective action carries a boolean `verifiable`. It is `true` only if a
person outside the organisation could establish whether the action was taken —
a published repository, a shipped version number, a regulator filing, an
observable product behaviour, a public document.

"We have strengthened our internal review process" is `false`. It may be
entirely true. Nobody outside can tell, and the ledger's job is to record that
distinction rather than to collapse it.

## Corrections

Errors found after publication are corrected in place, with the correction
noted in the commit message. The git history is the correction log. Incidents
are never silently edited to match later reporting; where the public
understanding of an incident changes, the review records both the original
account and the revision.
