---
title: "whatmodel.sh"
created: 2026-10-17
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, leaderboards, benchmarks, llm, local-models, terminal, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers choosing a model and needing to know whether it fits the machine and budget they already have, plus anyone citing composite scores who wants the raw results one download away.
  Assumes you know what a benchmark leaderboard is and why averaging percentages across tests is unreliable.
---

whatmodel.sh is a curl-first composite leaderboard that fits every public benchmark result it can find onto one item-response-theory scale, then tells you which models your specific machine can run, at what speed, and at what price.

## What it is

A terminal-first leaderboard: `curl whatmodel.sh` returns the overall table, query parameters (`ram=`, `gpu=`, `vram=`, `max=`) filter it to what a given machine can run and afford, and `?format=json` exposes the same data to scripts and agents.
The scoring fits a single latent ability per model across 22,113 linked results with item response theory, pooling a level per evaluator run so one hot or cold setup cannot move a score ([method](https://whatmodel.sh/method)).
It covers 998 ranked text models fit from 48,190 published benchmark results across 578 benchmarks, plus separate image, video, TTS, STT, and decision lists, publishes raw results and benchmark definitions as downloads, and measures API speeds itself with the raw runs published ([terms](https://whatmodel.sh/terms), [API](https://whatmodel.sh/api?format=json)) (coverage as of 2026-12-25).
The application is public: the repository the Show HN links (github.com/jakemanger/whatmodel) is MIT-licensed TypeScript holding the scoring pipeline and the generated leaderboard pages, created 2026-09-28.
It is operated by Merlinsbeard Pty Ltd, and the site's about-the-author card presents the creator as Jake, first name only, with social links; it launched with a Show HN on 2026-10-12 ([the thread](https://news.ycombinator.com/item?id=50053608)).

## Status
**Active.**
Pushed 2026-12-30, with the board stamp reading 2026-12-24 22:13 UTC (as of the 2027-01-01 re-check).
No releases.

## Strengths

- The statistical grounding is the strongest in its kind: IRT with per-run level pooling, guessing-rate removal, saturated-test downweighting, and explicit uncertainty, with the prior art (Epoch's Capabilities Index, LMArena, HELM) credited and differentiated.
- Every result keeps a source link, and the raw data is re-downloadable (`results.json`, `benchmarks.json`), so a cited score can be traced and the board re-derived offline.
- The machine-fit angle is unique in its category: RAM and VRAM estimates from GGUF headers, measured per-chip speed medians rather than estimates, and price-cap filters in the query itself.
- Its own API speed measurements are published as raw runs, and a community bench script feeds reviewed submissions into the same tables.

## Cautions

- The method validation is self-reported: the hidden-test replay (about 85% pair accuracy, versus 77% for naive averaging) has no independent replication.
- One operator, whose own card gives only a first name, no team page, and near-zero community footprint (a two-point Show HN, a 43-star repository with 2 forks), so the code being public does not mean anyone has read it.
- Scores shift as models arrive and scores from different scales are not comparable, a documented but easy-to-cite-wrong property.
- The open-source grant splits three ways: MIT code in the repository, a CC BY-SA 4.0 licence covering only whatmodel.sh's own dataset contributions, and the underlying benchmark numbers keeping their original licences.

## Pricing

Free to use and to query.
The terms (updated 2026-10-30) price the sponsorship placements: a starting price of US$99/month, billed monthly through Stripe, displayed in labelled desktop sidebars and a mobile strip, with the operator reviewing every submission and able to decline or pause an ad.
The compiled numerical dataset is contributed under CC BY-SA 4.0; each underlying source keeps its own licence.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-30 | Sponsorship placement | Introduced at US$99/month starting price, Stripe-billed, in labelled placements (the 2026-10-19 terms had disclosed placements with no price) | https://whatmodel.sh/terms |

## Compared to

- [LLM Stats](../llm-stats/index.md): both are agent-facing composites, but LLM Stats normalizes public evidence into per-model entries with an MCP server, while whatmodel.sh fits one latent scale and answers the machine-fit question LLM Stats never asks.
- [BenchLM](../benchlm/index.md): both re-rank other boards' outputs, but BenchLM labels how much evidence stands behind each position while whatmodel.sh collapses everything into a single fitted score and hands you the raw results instead.
- [Epoch AI](../epoch-ai/index.md): the methodological sibling, since Epoch's Capabilities Index fits the same kind of model to benchmarks; Epoch is the nonprofit with the open datasets and the audits, whatmodel.sh the smaller operator adding run-level pooling and the hardware-fit layer.

## Bottom line

**Recommended for engineers picking a model that fits the machine and budget they already have, and for anyone who wants a comparable score with the raw results one download away.**
Not for citation as ground truth: one self-validated method, one operator, and no independent replication.

## Changes

- 2026-10-17 - Created after the trackers-and-leaderboards pass surfaced it in a candidate search and the coordinator resolved it the same run, with six sources fetched, the self-validation and thin-footprint cautions recorded as the critical angles, and the twelfth matrix column added.
- 2026-10-29 - Rotation re-verification with every cited URL re-fetched (the oversized board and method pages via curl): coverage refreshed to 888 ranked text models from 22,353 linked results across 575 benchmarks as of 2026-10-29, the terms update of 2026-10-19 recorded with its new paid-sponsorship disclosure, and the open-source record corrected, the Show HN's repository link resolving to a public MIT-licensed repository (43 stars, pushed 2026-10-29) that the creation run's no-public-repository finding missed.
- 2026-11-14 - Rotation re-verification with every cited URL re-fetched (the oversized board and method pages via curl): coverage refreshed to 891 ranked text models from 37,490 published benchmark results across 575 benchmarks as of 2026-11-03 (board stamp 2026-11-03 02:37 UTC), a new /decision list joined the image, video, TTS, and STT lists, the 2026-10-30 terms revision prices the sponsorship placements at US$99/month starting through Stripe (the Pricing section now states an actual price, so the note gains its Price history table), the about-the-author card corrected the operator record (creator presented as Jake, first name only), and the repository re-verified (pushed 2026-11-03, star figure unchanged by policy).
- 2026-12-02 - Rotation re-verification with every cited URL re-fetched: the board stamp moved to 2026-11-14 09:19 UTC and coverage to 910 ranked text models from 37,800 published benchmark results across 576 benchmarks (from 891, 37,490, and 575), Claude Fable 5.2 now alone at the top at 89, the default table served as a 1 KB plain-text top 10 and the JSON document opened with a task taxonomy and comparison sets, the terms (last updated 2026-10-30, US$99/month), the method page, and the one-story HN footprint unchanged, and the repository re-verified (pushed 2026-11-16, download-size measurements, star figure unchanged by policy).
- 2026-12-10 - Rotation re-verification with every cited URL re-fetched: the board stamp moved to 2026-12-10 01:30 UTC and coverage to 938 ranked text models from 38,137 published benchmark results across 576 benchmarks (from 910, 37,800, and 576), Claude Fable 5.2 still alone at the top with its fitted score reading 86 (89 on the 11-14 stamp), the 1 KB plain-text top 10, the JSON task taxonomy and comparison sets, the lists line, the terms (last updated 2026-10-30, US$99/month through Stripe), and the method's pair-accuracy statement unchanged, the one-story HN footprint and the two-point, zero-comment launch thread unchanged, and the repository re-verified (pushed 2026-12-10, 56 stars and 3 forks at that fetch, star figure unchanged by policy).
- 2026-12-17 - Rotation re-verification with every cited URL re-fetched: the board stamp moved to 2026-12-16 22:20 UTC and coverage to 973 ranked text models from 46,339 published benchmark results across 576 benchmarks (from 938, 38,137, and 576), and the board changed hands at the top for the first time this note has recorded, GPT-6.3 Astra newly first at 88 with Claude Fable 5.2 second at 85, the 1 KB plain-text top 10, the JSON task taxonomy and comparison sets, the terms (last updated 2026-10-30, US$99/month through Stripe), the method's pair-accuracy statement, the help surface, and the one-story HN footprint unchanged, and the repository re-verified (pushed 2026-12-16, 65 stars at that fetch, star figure unchanged by policy).
- 2026-12-18 - Rotation re-verification with every cited URL re-fetched: the board stamp moved to 2026-12-17 22:17 UTC and coverage to 975 ranked text models from 46,407 published benchmark results across 576 benchmarks (from 973, 46,339, and 576), the top two unchanged (GPT-6.3 Astra first at 88, Claude Fable 5.2 second at 85), the 1 KB plain-text top 10, the JSON task taxonomy and comparison sets, the terms (last updated 2026-10-30, US$99/month through Stripe), the method's pair-accuracy statement and typical-error-2.3 figure, the help surface's lists line, and the one-story HN footprint unchanged, and the repository re-verified (pushed 2026-12-17 23:16 UTC, 65 stars and 3 forks at that fetch, star figure unchanged by policy).
- 2026-12-25 - Rotation re-verification with every cited URL re-fetched: the board stamp moved to 2026-12-24 22:13 UTC and coverage to 998 ranked text models from 48,190 published benchmark results across 578 benchmarks (from 975, 46,407, and 576), and the board changed hands at the top for the second time this note has recorded, GPT-Ada (limited preview) newly first at 90 with GPT-6.3 Astra second at 87, Claude Opus 5.6 third at 86, and Claude Fable 5.2 fourth at 84 (the Astra-and-Fable pair that led through 2026-12-18), the 1 KB plain-text top 10, the JSON task taxonomy and comparison sets, the terms (last updated 2026-10-30, US$99/month through Stripe), the method's pair-accuracy statement and typical-error-2.3 figure, the help surface's lists line, and the one-story HN footprint unchanged, and the repository re-verified (pushed 2026-12-24T23:22:40Z, star figure unchanged by policy).
- 2027-01-01 - Rotation re-verification with every cited URL re-fetched: the board stamp unchanged at 2026-12-24 22:13 UTC with coverage holding at 998 ranked text models from 48,190 published benchmark results across 578 benchmarks and the same GPT-Ada-led top four (90, 87, 86, 84), the 1 KB plain-text top 10, the JSON task taxonomy and comparison sets, the terms (last updated 30 October 2026, US$99/month through Stripe), the method's pair-accuracy statement and typical-error-2.3 figure, the help surface's lists line, and the one-story HN footprint unchanged, and the repository re-verified (pushed 2026-12-30T01:06:39Z, star figure unchanged by policy).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [LLM Stats](../llm-stats/index.md) - the closest composite by kind, and the API-and-MCP alternative when the machine-fit question does not matter.
- [BenchLM](../benchlm/index.md) - the other evidence-collapsing composite, worth reading beside this one for its per-position evidence labels.
- [Epoch AI](../epoch-ai/index.md) - the nonprofit whose Capabilities Index is the published prior art for the IRT fit used here.
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - the decision layer these composite scores feed, and its argument for not trusting any one of them.

## References

- https://whatmodel.sh - the live board and its query interface, stamp 2026-12-24 22:13 UTC with 10 of 998 text models in the default table (re-fetched 200 via curl, 2027-01-01)
- https://whatmodel.sh/method - the IRT methodology, per-run level pooling, the validation replay statement, and the data publications (re-fetched 200 via curl, 2027-01-01)
- https://whatmodel.sh/terms - the operator of record (Merlinsbeard Pty Ltd), the CC BY-SA dataset licence, the code exclusion, and the US$99/month sponsorship terms (re-fetched 200 via curl, 2027-01-01)
- https://whatmodel.sh/api?format=json - the agent-facing JSON surface opening with the task taxonomy and the comparison sets (re-fetched 200 via curl, 2027-01-01)
- https://whatmodel.sh/?help=1 - the query-parameter surface behind the machine-fit and price-cap claims (re-fetched 200 via curl, 2027-01-01)
- https://news.ycombinator.com/item?id=50053608 - the 2026-10-12 Show HN launch, two points and zero comments (re-fetched 200, 2027-01-01)
- https://api.github.com/repos/jakemanger/whatmodel - the repository the Show HN links: created 2026-09-28, MIT, TypeScript, 43 stars as of 2026-10-29, pushed 2026-12-30 (re-fetched 200, 2027-01-01)
- https://raw.githubusercontent.com/jakemanger/whatmodel/main/README.md - the repo's generated leaderboard behind the coverage counts (998 models, 48,190 results, 578 benchmarks, stamp 2026-12-24 22:13 UTC) (re-fetched 200, 2027-01-01)
- https://hn.algolia.com/api/v1/search?query=%22whatmodel%22&tags=story - still exactly one story, the launch thread (re-fetched 200, 2027-01-01)
