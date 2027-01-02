---
title: BenchLM
created: 2026-10-11
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, trackers-and-leaderboards, benchmarks, leaderboards, open-data, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who want one composite model ranking and need to know how much evidence stands behind each position.
  Assumes you know what a benchmark aggregate is and why composites are contested.
---

BenchLM is a solo-maintained composite leaderboard that blends public benchmark evidence and other published leaderboards into one BenchAlign score per model, and labels every ranked position by how much evidence stands behind it.

**It is the only member of this category whose product is not a measurement but a provenance-labeled reading of everyone else's measurements.**

## What it is

A website and a signed-in query API covering 1,122 model profiles and 886 canonical benchmark pages, with 232 ranked entries on the board (157 Supported, 75 Estimated) (as of 2027-01-01); the anonymous JSON exports that made the dataset downloadable retired on 2027-01-01 and now answer 410 Gone with a migration pointer.
The BenchAlign score (v6.0 as of 2026-12-13, still the version introduced in November) now fits a category-first two-parameter item-response model across open-licensed benchmarks, primary benchmark-owner boards, and capped developer launch cards, standardized on a frozen 92-model reference cohort, with no single evaluator exceeding 40 percent of a multi-evaluator score; a source legend apportions the results behind the model pages (7,637 as of 2026-12-27, up from 7,416 counted December 13) at 49 percent lab-reported, 41 percent benchmark-run, 6 percent independent, 3 percent third party, and 1 percent carried from upstream.
Missing tests stay missing, generated rows never enter the boards, and the confidence page cuts the ranked board into four levels: 29 High, 74 Good, 65 Moderate, and 58 Low over the export's 226 entries (read from the export's scoreConfidence counts, the page's split table again not server-rendering for this pass), with sourced-versus-generated row counts per model.
Data access changed character on 2027-01-01: the anonymous exports (the eight static JSON downloads with their SHA-256 manifest, the ninth dynamic ai-model-changes.json endpoint, and the /api/data/* paths) retired answering 410 Gone with a JSON migration pointer, and programmatic access moved to the signed-in BenchLM Data REST and MCP endpoints under a CC BY-NC 4.0 license for BenchLM's own outputs, with downloads taken before the retirement keeping their irrevocable grant.
It is built and maintained by one person publishing as Glevd, with an email contact and an X handle as the only disclosed identities.

## Status
**Active.**
The site stamps its data verified January 1, 2027 (as of the 2027-01-01 re-check).

## Strengths

- The evidence labels are the genre's best: a reader can see, per rank, whether the position rests on exact sources or on the estimator's blend, and the confidence page counts sourced versus generated rows per model.
- The v6.0 methodology grounds its fit in a published source legend (49 percent lab-reported, 41 percent benchmark-run, 6 percent independent over 7,637 results as of 2026-12-27), so a reader can see how much of the score comes from launch-card self-reporting.
- Agent-facing data without a paywall to start: REST and MCP queries on a free tier (the offline hashed JSON downloads retired on 2027-01-01).

## Cautions

- It runs nothing itself, so every number is another board's measurement twice removed, and the errors inherit: a distorted input leaderboard distorts the blend.
- The headline breadth overstates the depth: 1,101 tracked profiles reduce to 227 ranked entries (as of 2026-12-27), and 74 of the export's 226 positions are Estimated, resting on the blend rather than on exact sources.
- The Estimated intervals carry the operator's own warning that they do not establish confidence in a rank or future performance, and the machine metadata still reads roster-coverage and future-truth validation false as of 2026-12-27, with the 12-20 structure holding: the three validation flags (all false) sit on the 152 Supported entries' and the category boards' 1,354 interval blocks, and the 74 Estimated entries' headline intervals carry no validation flags at all.
- The anonymous JSON exports that carried the validation-flag evidence and the per-entry confidence counts retired on 2027-01-01 (HTTP 410 with a migration pointer), so the export-derived readings this note cited through 2026-12-27 are no longer independently re-readable.
- The v5.8-era prose that disclosed its own three worsened retrospective checks is gone from the v6.0 methodology page, so the publish-your-own-failures distinction this note once credited now rests on machine flags alone.
- CC BY-NC 4.0 blocks commercial republication without a separate agreement, a sharper restriction than this category's other open datasets.
- One pseudonymous operator, no repository, no funding disclosure, and no second pair of eyes on the pipeline.

## Pricing

The site is free to read.
A free Data account covers REST and MCP queries; the data page lists three plans with published prices (re-read unchanged 2027-01-01, the plans now listed on the /data/access page the retirement routes to): Free at $0 for 1,000 monthly reads at 30 requests a minute over current live rankings, prices, results, and catalogs, Data Pro at $29 a month for 25,000 monthly reads at 60 requests a minute with all retained history (a 7-day free trial, no card needed), and Commercial at $149 a month for 100,000 monthly reads, a self-serve tier covering attributed commercial display or redistribution of BenchLM-owned outputs in a site or client report, with REST and MCP sharing one allowance.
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
- 2026-12-20 - Rotation re-verification with every cited URL re-fetched live: the board's headline changed hands, GPT-6.3 Astra first by point estimate at 95.2 (its evidence status raised from Estimated to Supported, 90 percent interval 90.5 to 99.96) ahead of Claude Fable 5.2 at 93.2 (interval 88.32 to 98.08), Gemini 4 Neon at 92.7, GPT-6.2 Astra at 91.2, and Gemini 4 Carbon at 88.9, coverage moving to 1,085 tracked models (the roster's first recorded shrink, down from 1,197) and 885 benchmark pages (from 871) with 226 ranked on the board and the export holding 225 entries at 153 Supported against 72 Estimated (confidence counts 29 High / 74 Good / 65 Moderate / 57 Low), the data stamp moved to December 20, 2026, BenchAlign staying v6.0, and the export's interval-block structure changed (1,421 blocks, the three validation flags all false on the 153 Supported entries' and the eight category boards' 1,349 blocks, the 72 Estimated entries' intervals carrying no flags, against 1,333 all-flagged blocks on 2026-12-13); the three plan prices re-read unchanged (Free $0, Data Pro $29 a month, Commercial $149 a month).
- 2026-12-27 - Rotation re-verification with every cited URL re-fetched live: coverage to 1,101 tracked models (from 1,085) and 886 benchmark pages (from 885), the board at 227 ranked with the export holding 226 entries at 152 Supported against 74 Estimated (confidence counts 29 High / 74 Good / 65 Moderate / 58 Low), the data stamp moved to December 27, 2026, the leader re-stamped at GPT-6.3 Astra 95.2 (90 percent interval 90.45 to 99.87) with the top five unchanged in order (Claude Fable 5.2 92.8, Gemini 4 Neon 92.5, GPT-6.2 Astra 91, Gemini 4 Carbon 88.8), BenchAlign staying v6.0 on the frozen 92-model cohort with the source legend now over 7,637 results, the three plan prices re-read unchanged, and the interval-block structure holding (the three flags all false on the 152 Supported entries' and the category boards' 1,354 blocks, the 74 Estimated entries' headline intervals unflagged).
- 2027-01-01 - Out-of-rotation re-verification after the site retired its anonymous JSON exports: /data/leaderboard.json, every /data/*.json catalog file, /benchmarks.json, the dynamic ai-model-changes.json endpoint, and the /api/data/* paths now answer 410 Gone with a JSON migration pointer, programmatic access moved to the signed-in BenchLM Data REST and MCP endpoints with pre-retirement downloads keeping their irrevocable CC BY-NC 4.0 grant, the three plan prices re-read unchanged on the new /data/access page, and the board moved to 232 ranked (157 Supported, 75 Estimated) with a new leader, Claude Opus 5.6 at 95.8 over GPT-6.3 Astra at 95.4, coverage at 1,122 tracked models and 886 benchmark pages, data verified January 1, 2027.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [LLM Stats](../llm-stats/index.md) - the incumbent composite aggregator BenchLM re-ranks against
- [Benchmark Radar](../benchmark-radar/index.md) - the benchmark-discovery layer whose catalogs feed composites like this one
- [Artificial Analysis](../artificial-analysis/index.md) - the first-party measurement layer BenchLM consumes as an input
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - where a composite rank lands when a model choice gets made

## References

- https://benchlm.ai/ - homepage: tracked models, benchmark pages, ranked entries, and the data verification stamp (re-fetched 200, 2027-01-01, 1,122 tracked, 886 benchmarks, 232 ranked with 157 Supported and 75 Estimated, data verified January 1, 2027)
- https://benchlm.ai/about - operator identity (Glevd), data sources, Supported/Estimated policy (re-fetched 200, 2027-01-01)
- https://benchlm.ai/methodology - BenchAlign v6.0 rules, the frozen 92-model reference cohort, and the 40 percent protocol-weight cap (re-fetched 200, 2027-01-01)
- https://benchlm.ai/data - CC BY-NC 4.0 terms, REST and MCP endpoints, and the 2027-01-01 retirement notice for the anonymous JSON exports (re-fetched 200, 2027-01-01)
- https://benchlm.ai/data/leaderboard.json - the ranked export whose interval blocks carried the three validation flags false through 2026-12-27 (fetched 2027-01-01, now 410 Gone, code public_export_retired)
- https://benchlm.ai/data/access - the BenchLM Data access page the retirement routes to: the three plan prices (Free $0, Data Pro $29 a month, Commercial $149 a month) (fetched 200, 2027-01-01)
- https://benchlm.ai/benchmark-confidence - the confidence distribution and sourced-versus-generated coverage (re-fetched 200, 2027-01-01, 157 of 232 ranked Supported)
