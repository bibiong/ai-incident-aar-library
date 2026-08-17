# Weekly Cadence

The habit this repository exists to sustain. The backfill is the starting
inventory; the cadence is the product.

---

## Why weekly

A library assembled in one burst and abandoned is a portfolio artefact. A
library with a commit every week for a year is evidence of a practice. The
difference is visible in the git history and is the entire point.

Weekly is also the right interval for the material. Incidents surface faster
than monthly review can absorb, and the useful primary sources — regulator
notices, court filings, operator postmortems — typically appear three to ten
days after first reporting. A weekly pass catches them while a daily pass would
mostly catch speculation.

## The rule

**One review per week, or a written statement that no incident met the bar.**

The second half matters as much as the first. A week with no qualifying
incident is recorded in `incidents/_backlog.md` with the candidates considered
and why each was rejected. This is what makes the library a record of judgement
rather than a record of availability.

## The weekly pass (about 90 minutes)

**1. Scan (20 min).** Work the sources in the checklist below. Collect
candidates without evaluating them.

**2. Triage (10 min).** Apply the inclusion test in
[METHODOLOGY.md](METHODOLOGY.md): AI as proximate contributor, primary sources
available, a real control question. Most candidates fail on the second test.

**3. Verify (20 min).** Before writing anything, locate the primary source. If
there isn't one, stop — record the candidate in the backlog and move on. This
step is where the library's credibility is actually created, and it is the step
that is tempting to skip.

**4. Write (30 min).** `make new TITLE="..."` scaffolds the file. Fill the
front matter first: choosing terms from the closed vocabulary is where the
analysis happens, and the prose is easier once it is done.

**5. Validate and regenerate (10 min).**

```bash
make validate && make reports
```

**6. Commit.** One incident per commit, with the incident id in the message.

## Monthly, in addition

- **Revisit corrective action statuses.** An action marked `announced` three
  months ago may now be observable. Update it.
- **Re-read the two most recent reviews.** Consistency of coding drifts, and it
  drifts silently.
- **Check for a follow-up on any open question.** Court outcomes, regulator
  findings and operator postmortems often land months after the incident.

## Quarterly

- Re-read [LIMITATIONS.md](LIMITATIONS.md) against the current library. As
  coverage grows, some limitations weaken and others do not.
- Review the taxonomy for terms that have become too broad to be useful.

## Source checklist

**Primary — check every week**

- Operator security bulletins and engineering blogs (AWS, Microsoft MSRC,
  Google, OpenAI, Anthropic, Meta)
- CVE and NVD feeds for AI product identifiers
- Regulator publications: FTC, Ofcom, the European Commission (DSA),
  eSafety Australia, national data protection authorities
- State attorney general press offices, US
- Court dockets in matters already tracked here

**Secondary — check every week**

- The AI Incident Database (`incidentdatabase.ai`)
- OECD AI Incidents Monitor
- Established newsrooms with a technology desk
- Named security vendors' research blogs

**Never** — aggregator sites, "top 10 AI failures" content, or any source that
fails the disqualifying-signal test in
[SOURCING_STANDARDS.md](SOURCING_STANDARDS.md). This is not fastidiousness: the
first search run while building this library returned several confident,
professionally formatted accounts of incidents that do not appear to have
happened.

## Automation

`.github/workflows/weekly.yml` opens a checklist issue every Monday and
re-runs validation against the whole library, so a broken link or a schema
change surfaces without anyone remembering to look.

It does not write the review. Nothing about this process is automatable in the
part that matters, which is the judgement about whether a thing is true.
