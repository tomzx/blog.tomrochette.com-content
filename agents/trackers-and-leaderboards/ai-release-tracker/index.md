---
title: AI Release Tracker
created: 2026-09-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, trackers-and-leaderboards, ai, releases, open-data, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers and agents that need a dated record of what AI models shipped when, with the launch-day numbers attached.
  Assumes you know what a model release cycle is; no benchmarking background required.
---

AI Release Tracker is a free timeline of major frontier AI model releases since ChatGPT's launch on November 30, 2022, with launch-day benchmark scores, pricing, and machine-readable exports for each entry.

**It answers the one question every other site in this category layers something on top of: what shipped, when, with which launch-day numbers.**

## What it is

A timeline site whose FAQ describes "a free, continuously updated timeline of every major AI model release from the world's leading AI labs", tracking 270 models from 11 companies as of the 2026-11-02 archived homepage (OpenAI, Anthropic, Google, Meta, SpaceXSI, DeepSeek, Mistral, Moonshot AI, Z.ai, Qwen, NVIDIA).
Each entry records the release date, benchmark scores as published at launch (GPQA Diamond, SWE-Bench Verified, MMMU, Terminal-Bench, and others), parameter counts, context windows, license tier, and first-party API pricing where the lab publishes one.
Scores are framed as historical records, not live standings, and third-party-leaderboard figures are marked with their source.
The site also publishes "Expected" next-release dates per lab, which the author described as an average of the intervals between previous releases.
Surfaces: the timeline, per-benchmark ranking pages, model compare pages, analytics, pricing comparison, free email notifications on new releases, and flat-file exports: `/models.json` and a `llms-full.txt` corpus described as "plain text for LLM ingestion", free to use with an attribution link.

## Status
**Active.**
Last observed publishing activity 2026-12-16, when the site's own /benchmark/osworld-2.1 page surfaced in an HN submission past the newest archive capture (2026-11-02).
Newest tracked release Gemini 4 Carbon (October 28, 2026), read from that archived homepage.

## Strengths

- The flat files (`/models.json`, `llms-full.txt`) are the category's friendliest data source for agents: one fetch, structured, free, attribution-licensed.
- Launch-day scores are quotable in a way leaderboard standings are not, because a record of what the lab claimed on release day does not silently move.
- No account wall, and a scope (releases only) it does not pretend to extend past; a single $499/month sponsor slot is the only monetization visible on the page.

## Cautions

- Single-operator bus factor: one named person (Peter Assentorp), one company registration, no repository, no visible team.
- Verification is thin: the community footprint is one small Show HN thread plus a one-point submission of the site's own benchmark page (2026-12-16), so data-entry errors would surface slowly.
- Naming quirks (xAI labeled "SpaceXAI" in the August and October captures, "SpaceXSI" in the November one) and via-attributed benchmark numbers mean the corpus needs spot checks before you cite it.
- The live site 429s automated fetchers, so agents should use the flat files or the archive rather than scraping the UI.

## Pricing

Free to use.
The homepage carries a sponsor slot offered at $499/month (2026-10-07 archived capture; the 2026-08-26 capture showed the same slot unpriced as "Buy this spot"), so the earlier "no ads" description no longer holds.
The Pro instant-alerts tier still publishes no price.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-07 | Sponsorship slot | Listed at $499/month on the homepage, the first published price for the slot (the 2026-08-26 capture showed it unpriced) | https://web.archive.org/web/20261007193910/https://aireleasetracker.com/ |

## Compared to

- [LLM Stats](../llm-stats/index.md): current composite rankings with an API; AI Release Tracker is the historical log LLM Stats's score churns over.
- [Artificial Analysis](../artificial-analysis/index.md): live quality, price, and speed; choose it for what is true today, the tracker for what was claimed at launch.
- [Epoch AI](../epoch-ai/index.md): trend datasets and research; the tracker is the raw release stream Epoch-style analysis consumes.

## Bottom line

**Recommended for engineers and agents who want a dated, quotable "what shipped when" record with a machine-readable corpus, not for deciding what to deploy this week.**
My disagreeable claim: this is the most valuable site in the category for agents and the least visited by humans, because "what changed since last time" is the first question of every refresh run, and this is the only member that answers it as a flat file.

## Changes

- 2026-09-24 - Created.
- 2026-10-06 - Recorded the observability gap: no Wayback captures of the site or llms-full.txt after 2026-08-26, and the live site 429'd this run's models.json fetch, so coverage of the September-October release wave is unconfirmed.
- 2026-10-10 - The Wayback gap closed: the 2026-10-07 archived homepage shows 258 models from 11 companies (NVIDIA added), a newest tracked release of Claude Haiku 5.5 (October 7, 2026), and the September-October wave confirmed recorded, and the archived blurb adds a self-claimed Business Insider citation; the corpus flat files still lack archive captures after 2026-08-26.
- 2026-10-17 - Rotation re-verification with every cited URL re-fetched live: the Business Insider citation verified against the article, which names the builder (Peter Assentorp, Denmark) and uses his release tally; no site captures after 2026-10-09 and still no flat-file captures after 2026-08-26; and the pricing record corrected for the homepage's new $499/month sponsor slot (the August capture showed it unpriced), which retires the "ad-free" description.
- 2026-10-29 - Rotation re-verification with every cited URL re-fetched: the archive trail resumed past the October 7 snapshot (a Mistral Large 4 model page captured 2026-10-15/16 and static assets through 2026-10-17, homepage capture count still 17), the corpus flat files still captured only 2026-08-25/26, the live flat files still 429, and the Business Insider citation, the Show HN thread (2 points, 6 comments), and the single-story footprint re-verified unchanged.
- 2026-11-14 - Rotation re-verification with every cited URL re-fetched: the archived homepage's newest capture moved to 2026-11-02 (19 captures, December 2025 through November 2026), reading 270 models from 11 companies with a newest tracked release of Gemini 4 Carbon (October 28, 2026), the per-lab expected-next cards, the $499/month slot, and the To sider ApS footer unchanged, the operator's xAI spelling now reading SpaceXSI, per-model pages and the sponsorship contact captured the same day, the corpus flat files still captured only 2026-08-25/26 with the live fetch still 429, and the Business Insider citation, Show HN thread, and single-story footprint re-verified unchanged.
- 2026-12-02 - Rotation re-verification with every cited URL re-fetched: no archive capture of any page since the 2026-11-02 crawl (CDX re-checked through 2026-12-02), the corpus flat files still captured only 2026-08-25/26, the live flat files and homepage still 429 (the homepage to a browser user agent too), and the Business Insider citation, Show HN thread (2 points, 6 comments), and single-story footprint re-verified unchanged.
- 2026-12-10 - Rotation re-verification with every cited URL re-fetched (the live homepage and models.json keep their standing 429 readings): no archive capture of any page since the 2026-11-02 crawl (the domain-wide CDX inventory re-pulled whole, 4,938 lines, zero captures after 2026-12-02), the corpus flat files still captured only 2026-08-25/26 with the 2026-11-15-to-12-10 window empty, and the Business Insider citation (still naming Assentorp), the Show HN thread (2 points, 6 comments, by HN user curlii), and the single-story footprint re-verified unchanged.
- 2026-12-16 - Rotation re-verification with every cited URL re-fetched (the live homepage and models.json keep their standing 429 readings): no archive capture of any page since the 2026-11-02 crawl (the domain-wide CDX re-pulled whole, again 4,938 lines, zero captures after 2026-12-02), the corpus flat files still captured only 2026-08-25/26, the Business Insider article (still naming Assentorp), the Show HN thread (2 points, 6 comments), and the archived homepages re-verified unchanged, and the HN footprint moved from one story to two: an HN user submitted the tracker's own /benchmark/osworld-2.1 page (1 point, 2026-12-16), the first sign of a page newer than the newest capture.
- 2026-12-23 - Rotation re-verification with every cited URL re-fetched (the live homepage and models.json keep their standing 429 readings): no archive capture of any page since the 2026-11-02 crawl (the domain-wide CDX re-pulled whole on 2026-12-23, now 5,134 lines, newest timestamp still 2026-11-02), the corpus flat files still captured only 2026-08-25/26 (re-checked through 2026-12-23), the Business Insider article (still naming Assentorp), the Show HN thread (still 2 points and 6 comments), the three archived homepages, and the HN footprint (still exactly two stories) re-verified unchanged.
- 2026-12-29 - Rotation re-verification with every cited URL re-fetched (the live homepage and models.json keep their standing 429 readings, and the Wayback snapshot host answered 503 on four solo tries each for the five archived pages this run, so their claims stand on the 2026-12-23 verified reads): no archive capture of any page since the 2026-11-02 crawl (the domain-wide CDX re-pulled whole on 2026-12-29, 5,228 lines, newest timestamp still 20261102160209, zero captures after it), the corpus flat files still captured only 2026-08-25/26 (the llms-full.txt window re-checked through 2026-12-29, still exactly two captures), and the Business Insider article (still naming Assentorp), the Show HN thread (still 2 points and 6 comments by the search API), the Algolia thread JSON, and the HN footprint (still exactly two stories) re-verified unchanged.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [LLM Stats](../llm-stats/index.md) - the live rankings layer that consumes the same release stream
- [Artificial Analysis](../artificial-analysis/index.md) - independent quality, price, and speed measurement of what the tracker logs
- [Epoch AI](../epoch-ai/index.md) - the long-run trend layer built from release-adjacent data
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Keeping Up With AI Is a Losing Strategy](../../../keeping-up-with-ai/index.md) - why a cheap change-detector beats trying to read everything

## References

- https://web.archive.org/web/20260826134434/https://aireleasetracker.com/ - archived homepage: FAQ, footer "To sider ApS · CVR DK42753491", and the sponsor slot unpriced as "Buy this spot" (re-fetched 200, 2026-10-29)
- https://web.archive.org/web/20260826134434/https://aireleasetracker.com/llms-full.txt - the llms-full.txt corpus, benchmark glossary, and attribution terms (re-fetched 200, 2026-10-29)
- https://web.archive.org/web/20260826134434/https://aireleasetracker.com/models.json - the structured export's fields: release dates, parameters, context windows, benchmarks (re-fetched 200, 2026-10-29)
- https://www.businessinsider.com/ai-coding-tools-software-engineers-workplace-paralysis-2026-6 - names Peter Assentorp of Denmark as the builder and cites his release tally (re-fetched 200, 2026-12-29, still naming Assentorp)
- https://news.ycombinator.com/item?id=46119002 - the Show HN thread and the author's description of purpose and notifications (re-fetched 200, 2026-12-29, 2 points and 6 comments)
- https://hn.algolia.com/api/v1/items/46119002 - full thread JSON backing the footprint claim (re-fetched 200, 2026-12-29)
- https://hn.algolia.com/api/v1/search?query=aireleasetracker&tags=story - the two-story HN footprint: the Show HN thread and the 2026-12-16 OSWorld 2.1 submission (re-fetched 200, 2026-12-29, still exactly two stories)
- https://web.archive.org/cdx/search/cdx?url=aireleasetracker.com&matchType=domain - snapshot cadence: zero captures after the 2026-11-02 crawl, newest timestamp 20261102160209 (re-fetched 200, 2026-12-29, 5,228 lines)
- https://web.archive.org/web/20261007193910/https://aireleasetracker.com/ - archived homepage: 258 models from 11 companies, newest tracked release Claude Haiku 5.5 (Oct 7, 2026), and the "Sponsored by $499/month" slot grounding the Pricing section and the Price history row (re-fetched 200, 2026-12-23, the slot text still in place)
- https://web.archive.org/web/20261102160158/https://aireleasetracker.com/ - the newest archived homepage: 270 models from 11 companies and newest tracked release Gemini 4 Carbon (Oct 28, 2026), grounding the What-it-is scope (fetched 200, 2026-11-14)
- https://aireleasetracker.com/ - the live homepage: 429 to a browser-user-agent fetch, the wall this note's caution records (fetched 429, 2026-12-29) <!-- preflight-allow: https://aireleasetracker.com/ -->
- https://aireleasetracker.com/models.json - the live structured export: 429 to automated fetches like the homepage (fetched 429, 2026-12-29) <!-- preflight-allow: https://aireleasetracker.com/models.json -->
