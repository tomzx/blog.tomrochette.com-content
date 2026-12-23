---
title: AI Release Tracker
created: 2026-09-24
updated: 2026-12-23
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, trackers-and-leaderboards, ai, releases, open-data]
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

Alive and observable: the 2026-11-02 archived homepage (the capture trail now runs 19 snapshots from December 2025 through November 2026) tracks 270 models from 11 companies with a newest tracked release of Gemini 4 Carbon (October 28, 2026), per-lab "expected next release" cards for every lab, the "Sponsored by $499/month" slot, and the September-November release wave confirmed recorded, while the earlier captures still show the growth trail (258 models and Claude Haiku 5.5 newest on the 2026-10-07 capture, 231 models and Qwen3.8-Flash-Next newest on the 2026-08-26 capture).
The operator's lab-name quirk keeps drifting: the same xAI-labeled-in-English row read "SpaceXAI" on the August and October captures and reads "SpaceXSI" on the November one.
No capture of any page has landed since that crawl as of 2026-12-23 (the domain-wide CDX inventory re-pulled whole on 2026-12-23, now 5,134 lines, holds zero captures after the 2026-11-02 crawl, newest timestamp still 2026-11-02), so the archived homepage this note reads is more than seven weeks old, and the live homepage now 429s a browser-user-agent fetch as well.
The Business Insider citation is now verified against the article itself: BI's June 24, 2026 "hidden cost of AI coding" feature names the builder, Peter Assentorp, a coder and designer based in Denmark who "built a database to keep tabs on the expanding AI horsepower", and uses his tally (18 major releases in 2023, 69 in 2025, 30 more by mid-2026), so the Show HN thread (2 points, 6 comments, 2025-12-02, HN user curlii) is no longer the site's entire public footprint.
An HN search for the site now returns a second story as well (OSWorld 2.1, 1 point, no comments, 2026-12-16, HN user teleforce): its URL is the tracker's own /benchmark/osworld-2.1 page, so the footprint stands at two thin stories plus the BI feature.
The submitted benchmark page is also the newest liveness signal this note holds: it postdates the newest archive capture (2026-11-02), so the site was still publishing pages that no crawl has picked up.
The corpus flat files still have no archive captures after 2026-08-26 (CDX re-checked through 2026-12-23, still exactly the two captures of 2026-08-25 and 2026-08-26), so the machine-readable exports remain pinned to the August snapshot, and the live flat files keep their standing 429.
The footer reads "© 2026 To sider ApS · CVR DK42753491", a Danish private limited company, so it is a side-project-grade operation with corporate paperwork, and its homepage still carries the sponsor slot offered at $499/month where the August capture showed an unpriced "Buy this spot"; the FAQ's "free to use, has no ads" sentence still stands in the same capture that displays the paid slot.
**Treat it as alive, current through its rendered pages, useful, and one person away from dormant.**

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

## See also

- [LLM Stats](../llm-stats/index.md) - the live rankings layer that consumes the same release stream
- [Artificial Analysis](../artificial-analysis/index.md) - independent quality, price, and speed measurement of what the tracker logs
- [Epoch AI](../epoch-ai/index.md) - the long-run trend layer built from release-adjacent data
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Keeping Up With AI Is a Losing Strategy](../../../keeping-up-with-ai/index.md) - why a cheap change-detector beats trying to read everything

## References

- https://web.archive.org/web/20260826134434/https://aireleasetracker.com/ - archived homepage: FAQ (231 models, 10 companies, free/pro alerts, no ads), footer "To sider ApS · CVR DK42753491" (re-fetched 200, 2026-10-29, unchanged; re-fetched 200, 2026-11-14, unchanged, its "Buy this spot" slot still carrying no price and its newest release still Qwen3.8-Flash-Next of August 26; re-fetched 200, 2026-12-02, unchanged, after one 429 from Wayback's throttle; re-fetched 200, 2026-12-10, unchanged; re-fetched 200, 2026-12-16, unchanged; re-fetched 200, 2026-12-23, unchanged)
- https://web.archive.org/web/20260826134434/https://aireleasetracker.com/llms-full.txt - dataset scope, last-updated date, benchmark glossary, attribution terms (re-fetched 200, 2026-10-29, still resolving; re-fetched 200, 2026-11-14, still resolving, capture count still two, 2026-08-25 and 2026-08-26; re-fetched 200, 2026-12-02, still resolving; re-fetched 200, 2026-12-10, still resolving; re-fetched 200, 2026-12-16, still resolving; re-fetched 200, 2026-12-23, still resolving)
- https://web.archive.org/web/20260826134434/https://aireleasetracker.com/models.json - structured export: 231 models with release dates, parameters, context windows, benchmarks (re-fetched 200, 2026-10-29, still resolving; re-fetched 200, 2026-11-14, still resolving, capture count still two; re-fetched 200, 2026-12-02, still resolving; re-fetched 200, 2026-12-10, still resolving; re-fetched 200, 2026-12-16, still resolving; re-fetched 200, 2026-12-23, still resolving)
- https://www.businessinsider.com/ai-coding-tools-software-engineers-workplace-paralysis-2026-6 - the BI feature that verifies the citation: names Peter Assentorp of Denmark as the builder and cites his tally (18 releases in 2023, 69 in 2025, 30 more by mid-2026) (re-fetched 200, 2026-10-29, unchanged; re-fetched 200, 2026-11-14, unchanged; re-fetched 200, 2026-12-02, unchanged, still naming Assentorp; re-fetched 200, 2026-12-10, unchanged, still naming Assentorp four times; re-fetched 200, 2026-12-16, unchanged, still naming Assentorp; re-fetched 200, 2026-12-23, unchanged, still naming Assentorp)
- https://news.ycombinator.com/item?id=46119002 - the Show HN thread and the author's description of purpose and notifications (re-fetched 200, 2026-10-29, unchanged, HN user curlii; re-fetched 200, 2026-11-14, unchanged; re-fetched 200, 2026-12-02, unchanged, 2 points; re-fetched 200, 2026-12-10, unchanged, 2 points and 6 comments; re-fetched 200, 2026-12-16, unchanged, still 2 points and 6 comments; re-fetched 200, 2026-12-23, unchanged, still 2 points (6 comments by the search API's num_comments))
- https://hn.algolia.com/api/v1/items/46119002 - full thread JSON backing the footprint claim (re-fetched 200, 2026-10-29, unchanged; re-fetched 200, 2026-11-14, unchanged; re-fetched 200, 2026-12-02, unchanged; re-fetched 200, 2026-12-10, unchanged, the walk counting 6 comments; re-fetched 200, 2026-12-16, unchanged, the walk counting 6 comments again; re-fetched 200, 2026-12-23, unchanged)
- https://hn.algolia.com/api/v1/search?query=aireleasetracker&tags=story - the footprint evidence (one story through 2026-12-10; re-fetched 200, 2026-10-29, still exactly one story; re-fetched 200, 2026-11-14, still exactly one story; re-fetched 200, 2026-12-02, still exactly one story; re-fetched 200, 2026-12-10, still exactly one story; re-fetched 200, 2026-12-16, now two stories: the OSWorld 2.1 post (1 point, 2026-12-16, HN user teleforce), whose URL is the tracker's own /benchmark/osworld-2.1 page; re-fetched 200, 2026-12-23, still exactly two stories)
- https://web.archive.org/cdx/search/cdx?url=aireleasetracker.com&matchType=domain - snapshot cadence and subpage inventory (re-fetched 200, 2026-10-29, newest content capture then the 2026-10-15/16 Mistral Large 4 model page with static assets through 2026-10-17; re-fetched 200, 2026-12-02; re-fetched 200, 2026-12-10, the full 4,938-line inventory holding zero captures after 2026-12-02; re-fetched 200, 2026-12-16, again 4,938 lines, still zero captures after 2026-12-02, newest timestamp still 2026-11-02; re-fetched 200, 2026-12-23, now 5,134 lines, newest timestamp still 2026-11-02 (20261102160209) and zero captures after it, the exact-URL homepage trail still 19 snapshots)
- https://web.archive.org/cdx/search/cdx?url=aireleasetracker.com&matchType=domain&from=20260827&to=20261010&fl=timestamp,original,statuscode&limit=40 - site pages captured again from 2026-10-07: homepage, /about, /sitemap.xml, model pages (Claude Haiku 5.5), and compare pages (GPT-6.1 Sol, Claude Opus 5.5) (re-fetched 200, 2026-10-29, unchanged, newest content page /contact at 2026-10-09; re-fetched 200, 2026-11-14, unchanged; re-fetched 200, 2026-12-02, unchanged; re-fetched 200, 2026-12-10, unchanged; re-fetched 200, 2026-12-16, unchanged; re-fetched 200 on a solo retry after the batched ERR, 2026-12-23, unchanged)
- https://web.archive.org/cdx/search/cdx?url=aireleasetracker.com&matchType=domain&from=20261010&to=20261011&fl=timestamp,original,statuscode&limit=40 - empty body: no site captures in that window (re-fetched 2026-10-29, the Wayback CDX 503'd on this narrow query in three tries; the window's emptiness re-confirmed by the domain-wide CDX, which shows no captures between 2026-10-10 and 2026-10-14; re-fetched 200, 2026-11-14, empty body again; re-fetched 200, 2026-12-02, empty body again; re-fetched 200, 2026-12-10, empty body again; re-fetched 200, 2026-12-16, empty body again; re-fetched 200, 2026-12-23, empty body again)
- https://web.archive.org/cdx/search/cdx?url=aireleasetracker.com&matchType=domain&from=20261017&to=20261114&fl=timestamp,original,statuscode&limit=40 - the new-capture window behind this rotation: a full-site crawl on 2026-11-02 (homepage, /about, /contact, /contact?topic=sponsorship, and per-model pages across the labs from Claude Fable 5 through DeepSeek V4) (fetched 200, 2026-11-14; re-fetched 200, 2026-12-02, unchanged; re-fetched 200, 2026-12-10, unchanged on a solo retry after batched 503/504 reads; re-fetched 200, 2026-12-16, unchanged on a solo retry after a batched 503; re-fetched 200 on a second solo try after a 503, 2026-12-23, the same 2026-11-02 crawl inventory)
- https://web.archive.org/cdx/search/cdx?url=aireleasetracker.com/llms-full.txt&from=20260801&to=20261114&fl=timestamp,statuscode&limit=40 - corpus file captured only 2026-08-25 and 2026-08-26 (re-fetched 200, 2026-10-29 through 20261019, still two captures; re-fetched 200, 2026-11-14 through 20261114, still exactly two captures; re-fetched 200, 2026-12-02 through 20261202, still exactly two captures; re-fetched 200, 2026-12-10 through 20261210, still exactly two captures, the 2026-11-15-to-12-10 window empty; re-fetched 200, 2026-12-16 through 20261216, still exactly two captures; re-fetched 200, 2026-12-23 through 20261223, still exactly two captures)
- https://web.archive.org/web/20261007193910/https://aireleasetracker.com/ - archived homepage: 258 models from 11 companies, newest tracked release Claude Haiku 5.5 (Oct 7, 2026), expected-next-release cards, the Business Insider mention, per-company model lists, and the "Sponsored by $499/month" slot (re-fetched 200, 2026-10-29, unchanged; re-fetched 200, 2026-12-02, unchanged; re-fetched 200, 2026-12-10, unchanged; re-fetched 200, 2026-12-16, unchanged; re-fetched 200, 2026-12-23, unchanged, 258 models, Claude Haiku 5.5, and the $499 slot text still in place)
- https://web.archive.org/web/20261102160158/https://aireleasetracker.com/ - the newest archived homepage: 270 models from 11 companies, newest tracked release Gemini 4 Carbon (Oct 28, 2026), the expected-next cards for every lab, the "Sponsored by $499/month" slot, the BI mention, the FAQ's "has no ads" sentence, and the SpaceXSI spelling (fetched 200, 2026-11-14; re-fetched 200, 2026-12-02, unchanged; re-fetched 200, 2026-12-10, unchanged; re-fetched 200, 2026-12-16, unchanged (Gemini 4 Carbon, the $499/month slot, the SpaceXSI spelling, and the expected-next cards all still in place); re-fetched 200, 2026-12-23, unchanged (270 models, 11 companies, Gemini 4 Carbon, the $499 slot, the SpaceXSI spelling, and the expected-next cards all still in place))
- https://web.archive.org/cdx/search/cdx?url=aireleasetracker.com&matchType=domain&from=20261103&to=20261202&fl=timestamp,original,statuscode&limit=20 - empty body: no capture of any site page after the 2026-11-02 crawl through 2026-12-02 (fetched 200, 2026-12-02; re-fetched 200, 2026-12-10, empty body again on a solo retry after a batched 504; re-fetched 200, 2026-12-16, empty body again; re-fetched 200, 2026-12-23, empty body again)
- https://aireleasetracker.com/ - the live homepage: 429 to a browser-user-agent fetch, the wall this note's caution records (fetched 429, 2026-12-02; re-fetched 429, 2026-12-16; re-fetched 429, 2026-12-23) <!-- preflight-allow: https://aireleasetracker.com/ -->
- https://aireleasetracker.com/models.json - the live structured export: 429 again, so the exports stay pinned to the August captures (fetched 429, 2026-12-02; re-fetched 429, 2026-12-16; re-fetched 429, 2026-12-23) <!-- preflight-allow: https://aireleasetracker.com/models.json -->
