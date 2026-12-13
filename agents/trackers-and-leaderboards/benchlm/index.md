---
title: BenchLM
created: 2026-10-11
updated: 2026-12-13
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, trackers-and-leaderboards, benchmarks, leaderboards, open-data]
readability: 3
audience_notes: >
  Engineers who want one composite model ranking and need to know how much evidence stands behind each position.
  Assumes you know what a benchmark aggregate is and why composites are contested.
---

BenchLM is a solo-maintained composite leaderboard that blends public benchmark evidence and other published leaderboards into one BenchAlign score per model, and labels every ranked position by how much evidence stands behind it.

**It is the only member of this category whose product is not a measurement but a provenance-labeled reading of everyone else's measurements.**

## What it is

A website, a downloadable dataset, and a query API covering 1,197 model profiles and 871 canonical benchmark pages, with 222 ranked entries on the board (the leaderboard export holds 221: 150 Supported, 71 Estimated) (as of 2026-12-13).
The BenchAlign score (v6.0 as of 2026-12-13, still the version introduced in November) now fits a category-first two-parameter item-response model across open-licensed benchmarks, primary benchmark-owner boards, and capped developer launch cards, standardized on a frozen 92-model reference cohort, with no single evaluator exceeding 40 percent of a multi-evaluator score; a source legend apportions the 7,416 results behind the model pages (counted December 13, 2026) at 49 percent lab-reported, 41 percent benchmark-run, 6 percent independent, 3 percent third party, and 1 percent carried from upstream.
Missing tests stay missing, generated rows never enter the boards, and the confidence page cuts the ranked board into four levels: 29 High, 74 Good, 64 Moderate, and 54 Low/Estimated over the export's 221 entries (read from the export's scoreConfidence counts after the page's split table did not server-render for this pass), with sourced-versus-generated row counts per model.
Data access is unusually complete for the genre: eight static JSON downloads with a SHA-256 manifest and content versions, a ninth dynamic endpoint (ai-model-changes.json) that sits outside the hashed manifest, plus a free Data account exposing REST and MCP endpoints under a CC BY-NC 4.0 license for BenchLM's own outputs.
It is built and maintained by one person publishing as Glevd, with an email contact and an X handle as the only disclosed identities.

## Status

Active and fresh: the site stamps its data refreshed December 13, 2026, with 1,197 tracked models, and the scoring policy iterates in dated steps (BenchAlign v6.0 as of this re-check, rebuilt from current inputs on every build).
The board's headline held while its evidence base widened again: Claude Fable 5.2 is first by point estimate at 93.30 with a 90 percent interval of 88.54 to 98.02, ahead of GPT-6.3 Astra at 93.0 as an Estimated entry (interval 82.16 to 100) and Gemini 4 Neon at 92.5 and GPT-6.2 Astra at 91.3 (both Supported), while the ranked total sits at 222 on the board and the export holds 221 entries with Supported at 150 against 71 Estimated, the widest evidence base the board has printed.
The community footprint is close to zero: an HN search finds no BenchLM story of its own as of 2026-12-13, and the one independent sighting is still the June 2026 Show HN (Models Pie, 4 points) that names BenchLM as one of its three data sources.
No company, funding, or team is disclosed, so treat it as a one-person project with institutional-scale coverage and no institutional ballast.
**Treat it as a working cross-check layer, not a source of record.**

## Strengths

- The evidence labels are the genre's best: a reader can see, per rank, whether the position rests on exact sources or on the estimator's blend, and the confidence page counts sourced versus generated rows per model.
- The v6.0 methodology grounds its fit in a published source legend (49 percent lab-reported, 41 percent benchmark-run, 6 percent independent over 7,416 results), so a reader can see how much of the score comes from launch-card self-reporting.
- Agent-facing data without a paywall to start: hashed static JSON for offline use, plus REST and MCP on a free tier.

## Cautions

- It runs nothing itself, so every number is another board's measurement twice removed, and the errors inherit: a distorted input leaderboard distorts the blend.
- The headline breadth overstates the depth: 1,197 tracked profiles reduce to 222 ranked entries (as of 2026-12-13), and 71 of the export's 221 positions are Estimated, resting on the blend rather than on exact sources.
- The Estimated intervals carry the operator's own warning that they do not establish confidence in a rank or future performance, and the machine metadata still reads roster-coverage and future-truth validation false as of 2026-12-13, every one of the leaderboard export's 1,333 interval blocks (its 221 entries, Supported and Estimated alike, plus its eight category boards) marking future-truth, coverage, and roster-coverage validation false.
- The v5.8-era prose that disclosed its own three worsened retrospective checks is gone from the v6.0 methodology page, so the publish-your-own-failures distinction this note once credited now rests on machine flags alone.
- CC BY-NC 4.0 blocks commercial republication without a separate agreement, a sharper restriction than this category's other open datasets.
- One pseudonymous operator, no repository, no funding disclosure, and no second pair of eyes on the pipeline.

## Pricing

The site is free to read.
A free Data account covers REST and MCP queries; the data page lists three plans with published prices (as of 2026-12-13): Free at $0 for 1,000 monthly reads at 30 requests a minute over current live rankings, prices, results, and catalogs, Data Pro at $29 a month for 25,000 monthly reads at 60 requests a minute with all retained history (a 7-day free trial, no card needed), and Commercial at $149 a month for 100,000 monthly reads, a self-serve tier covering attributed commercial display or redistribution of BenchLM-owned outputs in a site or client report, with REST and MCP sharing one allowance.
Redistributing the raw compiled feed through an API, downloads, or resale still needs a separately agreed license.
The passes through 2026-11-21 read the Pro and Research plans as having no public prices; the Research plan does not appear in the data page's current pricing block.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-05 | Free | $0 for 1,000 monthly reads at 30 requests a minute, first observed on this date | https://benchlm.ai/data |
| 2026-12-05 | Data Pro | $49 a month for 25,000 monthly reads at 60 requests a minute with all retained history, first observed on this date | https://benchlm.ai/data |
| 2026-12-13 | Data Pro | $49 -> $29 a month (the 25,000 monthly reads, 60 requests a minute, and all retained history unchanged) | https://benchlm.ai/data |
| 2026-12-13 | Commercial | introduced at $149 a month for 100,000 monthly reads, self-serve attributed commercial display and redistribution | https://benchlm.ai/data |

## Compared to

- [LLM Stats](../llm-stats/index.md): the other composite aggregator; choose LLM Stats for its API maturity and MCP tooling, BenchLM when the question is how much evidence sits behind a rank.
- [Benchmark Radar](../benchmark-radar/index.md): the catalog of benchmarks themselves; BenchLM consumes that kind of evidence to rank models instead.
- [Artificial Analysis](../artificial-analysis/index.md): first-party measurement with published weights; BenchLM is a second opinion on that measurement, not a replacement.

## Bottom line

**Recommended as an evidence-reading layer over other people's leaderboards, and for agents that want hashed, dated JSON; not as a primary source for any deployment decision, because nothing in it was measured by the site that publishes it.**
My disagreeable claim: the most valuable writing BenchLM ever shipped was the failed-checks paragraph, and its quiet disappearance from the v6.0 methodology page is the better lesson, because the publish-your-own-broken-validation artifact every larger player in this category declines to ship proved fragile even here.

## Changes

- 2026-10-11 - Created.
- 2026-10-16 - Coverage refreshed from re-fetched homepage and confidence pages: 950 tracked models (from 889), 638 benchmark pages (from 625), 224 ranked entries (from 218) with 89 Supported (from 83), the confidence split now 27/62/69/66, the board's own verification stamp moved to October 15, and the BenchAlign leader reading 86.49.
- 2026-10-23 - Rotation re-verification with every cited URL re-fetched live: coverage to 972 tracked models (from 950), 668 benchmark pages (from 638), and 227 ranked entries (from 224) with 87 Supported (from 89) against 140 Estimated, the confidence split now 26/65/70/66, the board's verification stamp moved to October 20, and the site now declaring its own headline a statistical tie (Claude Opus 5.5 at 86.69 and GPT-6.1 Sol at 84.19 on overlapping 90 percent intervals); the data page added a ninth dynamic endpoint (ai-model-changes.json) outside the hashed manifest.
- 2026-11-01 - Rotation re-verification with every cited URL re-fetched live: coverage to 1,004 tracked models (from 972), 724 benchmark pages (from 668), and 216 ranked entries (from 227) with 77 Supported (from 87) against 139 Estimated, the confidence split now 27 High / 64 Good / 66 Moderate / 59 Low-Estimated with the level labels renamed from Full/Limited/Estimated, the board's stamp moved to October 29, 2026, and the headline tie replaced by Gemini 4 Carbon first by point estimate at 88.38 (Estimated, conditional range 78.7 to 98.1) with Claude Opus 5.5 the top Supported entry at 86.29; BenchAlign stays v5.8 and the CC BY-NC 4.0 data terms and ninth dynamic endpoint unchanged.
- 2026-11-21 - Rotation re-verification with every cited URL re-fetched live: coverage to 1,034 tracked models (from 1,004), 828 benchmark pages (from 724), and 215 ranked entries (from 216) with Supported jumping from 77 to 145 against 70 Estimated, the confidence split now 28 High / 75 Good / 58 Moderate / 54 Low-Estimated, the board's stamp moved to November 21, 2026, the headline replaced by Claude Fable 5.2 first by point estimate at 93.30 (a Supported entry with a 90 percent interval of 88.6 to 98.0), and the scoring policy recorded at BenchAlign v6.0 (a category-first two-parameter item-response fit over open-licensed benchmarks, primary benchmark-owner boards, and capped developer launch cards, on a frozen 92-model reference cohort with no single evaluator above 40 percent, with a source legend over 6,946 results); the v5.8-era prose disclosing the three worsened retrospective checks is gone from the methodology page (machine validation flags remain), so the Strengths, Cautions, and Bottom line were corrected, and the CC BY-NC 4.0 data terms and ninth dynamic endpoint unchanged.
- 2026-12-05 - Rotation re-verification with every cited URL re-fetched live: coverage to 1,056 tracked models (from 1,034), 860 benchmark pages (from 828, 143 grouped into eight categories), and 218 ranked entries (from 215) with 146 Supported against 72 Estimated, the confidence split now 28 High / 75 Good / 60 Moderate / 55 Low / Estimated, the board's stamp moved to December 4, 2026, the leader Claude Fable 5.2 at 93.20 (90 percent interval 88.49 to 97.99, ahead of Gemini 4 Neon at 92.30 and GPT-6.2 Astra at 91.40, all three Supported), BenchAlign staying v6.0 with the source legend now over 7,178 results (49 percent lab-reported, 41 percent benchmark-run, 6 percent independent, 3 percent third party, 1 percent carried from upstream), and the Cautions breadth line corrected from its stale 2026-11-01 figures, and the Pricing section rewritten with a Price history table after the data page published plan prices (Free at $0 for 1,000 monthly reads, Data Pro at $49 a month for 25,000 monthly reads with all retained history), where the passes through 2026-11-21 had read no public price.
- 2026-12-05 - Located the source of the Cautions clause on roster-coverage and future-truth validation: the leaderboard export's interval blocks, all 1,308 reading the three validation flags false (Supported and Estimated alike), now cited as a reference with the clause re-dated.
- 2026-12-13 - Rotation re-verification with every cited URL re-fetched live: coverage to 1,197 tracked models (from 1,056), 871 benchmark pages (from 860), and 222 ranked entries on the board (from 218) with the export holding 221 entries at 150 Supported against 71 Estimated and its confidence counts at 29 High / 74 Good / 64 Moderate / 54 Low, the board's stamp moved to December 13, 2026, the leader Claude Fable 5.2 re-stamped at 93.30 (90 percent interval 88.54 to 98.02) with GPT-6.3 Astra entering second as an Estimated entry at 93.0 (interval 82.16 to 100) ahead of Gemini 4 Neon at 92.5 and GPT-6.2 Astra at 91.3, BenchAlign staying v6.0 with the source legend now over 7,416 results counted December 13, and every one of the export's 1,333 interval blocks (221 entries plus its eight category boards) still reading the three validation flags false; and the data page repriced, Data Pro cut from $49 to $29 a month and a self-serve Commercial tier introduced at $149 a month for 100,000 monthly reads, both recorded in Price history.

## See also

- [LLM Stats](../llm-stats/index.md) - the incumbent composite aggregator BenchLM re-ranks against
- [Benchmark Radar](../benchmark-radar/index.md) - the benchmark-discovery layer whose catalogs feed composites like this one
- [Artificial Analysis](../artificial-analysis/index.md) - the first-party measurement layer BenchLM consumes as an input
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - where a composite rank lands when a model choice gets made

## References

- https://benchlm.ai/ - homepage: 1,004 tracked, 724 benchmarks, 216 ranked, 77 Supported, leader Gemini 4 Carbon at 88.38 (Estimated, conditional range 78.7 to 98.1) with Claude Opus 5.5 at 86.29 the top Supported entry, data stamped "verified October 29, 2026" (fetched 200, 2026-10-11; re-fetched 200, 2026-10-23, counts up from 950/224/87 and the leader score from 86.49; re-fetched 200, 2026-11-01, counts up from 972/668/227/87 and the headline tie replaced by the Gemini 4 Carbon point-estimate lead; re-fetched 200, 2026-11-21, now 1,034 tracked, 828 benchmarks, 215 ranked with 145 Supported, leader Claude Fable 5.2 at 93.3 with a 90 percent interval of 88.6 to 98.0, data refreshed November 21, 2026; re-fetched 200, 2026-12-05, now 1,056 tracked, 860 benchmarks, 218 ranked with 146 Supported and 72 Estimated, leader Claude Fable 5.2 at 93.20 with a 90 percent interval of 88.49 to 97.99, data refreshed December 4, 2026; re-fetched 200, 2026-12-13, now 1,197 tracked, 871 benchmarks, 222 ranked, the leader re-stamped at 93.30 with a 90 percent interval of 88.54 to 98.02 and GPT-6.3 Astra second as an Estimated entry, data refreshed December 13, 2026)
- https://benchlm.ai/about - operator identity (Glevd), data sources, Supported/Estimated policy, what the site does not track (fetched 200, 2026-10-11; re-fetched 200, 2026-10-23, now also 141 grouped benchmarks, dataset stamped October 20; re-fetched 200, 2026-11-01, unchanged, 1,004 models and 724 benchmarks with 141 grouped into eight categories; re-fetched 200, 2026-11-21, dataset updated November 21, 2026, 6,946 results counted on model pages; re-fetched 200, 2026-12-05, dataset updated December 4, 2026, 860 benchmarks with 143 grouped into eight categories, 7,178 results counted on model pages, 36 source families); re-fetched 200, 2026-12-13, Glevd identity unchanged
- https://benchlm.ai/methodology - BenchAlign v5.8 rules, the preference cap and peer constraints, and the three failed validation checks (fetched 200, 2026-10-11; re-fetched 200, 2026-10-23, unchanged, catalog refreshed October 20; re-fetched 200, 2026-11-01, BenchAlign v5.8 unchanged, rebuilt from current inputs on every build, dataset refresh stamped October 29, 2026; re-fetched 200, 2026-11-21, now BenchAlign v6.0, a two-parameter item-response fit on a frozen 92-model reference cohort with no single evaluator above 40 percent, with a source legend over 6,946 results; the v5.8-era failed-checks prose no longer appears on the page; re-fetched 200, 2026-12-05, BenchAlign v6.0 unchanged, source legend over 7,178 results counted December 4, 2026); re-fetched 200, 2026-12-13, BenchAlign v6.0 unchanged with the frozen 92-model reference cohort and the 40 percent protocol-weight cap re-read, source legend over 7,416 results
- https://benchlm.ai/data - CC BY-NC 4.0 terms, free Data account, REST and MCP endpoints, eight static JSON downloads with a SHA-256 manifest (fetched 200, 2026-10-11; re-fetched 200, 2026-10-23, now also the ninth dynamic ai-model-changes.json endpoint outside the manifest; re-fetched 200, 2026-11-01, unchanged, schema 1.0 source last updated October 29, 2026; re-fetched 200, 2026-11-21, 828 canonical benchmark pages as of November 21, 2026, schema 1.0 source last updated November 21, 2026, still eight static downloads plus the dynamic endpoint; re-fetched 200, 2026-12-05, schema 1.0 source last updated December 4, 2026, and the plan prices Free at $0 for 1,000 monthly reads and Data Pro at $49 USD a month for 25,000 monthly reads with all retained history); re-fetched 200, 2026-12-13, the plans repriced (Free $0 for 1,000 monthly reads, Data Pro $29 a month for 25,000 monthly reads, Commercial $149 a month for 100,000 monthly reads with self-serve attributed commercial display)
- https://benchlm.ai/data/leaderboard.json - the ranked export behind the board (generated December 4, 2026, 217 entries): all 1,308 of its interval blocks, on the main board and the category boards, read validatedFutureTruth, coverageValidated, and simultaneousRosterCoverageValidated false (fetched 200, 2026-12-05); re-fetched 200, 2026-12-13, generated December 13, 2026, 221 entries (150 Supported, 71 Estimated), all 1,333 interval blocks still reading the three flags false
- https://benchlm.ai/benchmark-confidence - the confidence distribution (27 High, 64 Good, 66 Moderate, 59 Low/Estimated over 216 ranked as of 2026-11-01, the labels renamed from Full/Good/Limited/Estimated) and sourced-versus-generated coverage (fetched 200, 2026-10-11; re-fetched 200, 2026-10-16, 2026-10-23, and 2026-11-01; re-fetched 200, 2026-11-21, split 28 High / 75 Good / 58 Moderate / 54 Low-Estimated over 215 ranked; re-fetched 200, 2026-12-05, split 28 High / 75 Good / 60 Moderate / 55 Low / Estimated over 218 ranked); re-fetched 200, 2026-12-13, the page still titled December 2026 with its split table not server-rendering for this fetch, so the split is read from the export's scoreConfidence counts (29 High / 74 Good / 64 Moderate / 54 Low over 221)
- https://hn.algolia.com/api/v1/search?query=benchlm&tags=story - no BenchLM story of its own; the June 2026 Models Pie Show HN names BenchLM as a data source (fetched 200, 2026-10-11; re-fetched 200, 2026-10-23 and 2026-11-01, still no own story; re-fetched 200, 2026-11-21, still no own story, Models Pie still the sighting; re-fetched 200, 2026-12-05, a quoted typo-intolerant search returns one story, Models Pie at 4 points); re-fetched 200, 2026-12-13, still one story (Models Pie at 4 points, unquoted reads inflated by typo tolerance)
