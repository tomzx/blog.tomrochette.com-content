---
title: Artificial Analysis
created: 2026-09-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, trackers-and-leaderboards, ai, benchmarks, evaluation, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers choosing models and inference providers who need independent quality, price, and speed numbers in one place.
  Assumes you know what tokens per second and price per million tokens mean.
---

Artificial Analysis is an independent benchmarking company whose site measures AI at four layers, agents, models, cloud inference providers, and chips, and publishes the results as leaderboards, price and speed comparisons, and a public changelog.

**It is the closest thing the field has to a consumer reports for model inference: one place where quality, cost, and speed are measured the same way across 827 models.**

## What it is

A website and data business covering models (proprietary and open weights), coding agents, inference providers, and accelerator hardware.
The flagship Artificial Analysis Intelligence Index (v5.1.1 as of 2026-12-27, announced at v5.0 on 2026-10-27) incorporates nine evaluations with published weights across four equal categories (Knowledge Work 25%, Coding 25%, Science 25%, General 25%), with the v5.1 update substituting FrontierPhysics for CritPt v2 (Hard Subset) and lifting AutomationBench-AA to v1.5 and GDP.pdf to v1.1, and a separate Coding Agent Index (v2.1) combines FrontierCode-AA 2.0, Terminal-Bench 4.1, and SWE-Atlas-QnA-AA.
The homepage's model universe reads 827 models on price per token, output speed, and latency (as of 2026-12-27), and its Endpoint Accuracy Index (v1.1 as of 2026-11-09) re-runs the same evals against 16 third-party providers of one model to measure how much accuracy each endpoint loses to quantization or configuration.
A Cyber Index (v1) joined the catalog in late September 2026, combining three partner-contributed benchmarks on enterprise cyber defense and launching alongside an industry Alliance, and an 8 October update added trusted-access models to it (GPT-6 Sol Daybreak Blue now leads that board).
A Safety Index launched on 1 December 2026, combining four public evaluations (FORTRESS-AA, CyberSecEval-AA, Iris Safety-AA, and OR-Bench-AA) with AA-Safety-Adversarial, an evaluation developed by Artificial Analysis that tests whether a model's refusals hold under common adversarial techniques.
The index families kept widening in October: AA-3D ranks interactive 3D builds by blind panel votes, AA-Robotics v0.1 extends measurement to embodied models, the Decision Index v1.0 scores routing-style decisions, and FrontierCode 1.1 grades agentic contributions to open-source repositories (all announced 12-14 October 2026).
Products around the data include Optima (build-your-own benchmarks), MicroEvals, a Model Recommender, and a Data Playground.
Scale claims from the about page: 500+ models benchmarked, 100+ inference providers, 1,000+ endpoints, 1T+ evaluation tokens.

## Status
**Active.**
The changelog's newest entries are dated 27 December 2026 (as of the 2026-12-27 re-check).

## Strengths

- Breadth no rival matches: quality, price, speed, providers, and now chips, in one methodology.
- The methodology hub publishes evaluation lists, weights, and scoring detail, and the Endpoint Accuracy Index measures an error source (endpoint drift) nobody else prices in.
- A dated public changelog makes its own update cadence auditable.

## Cautions

- Its own methodology concedes prompts are partly written in-house and grading partly uses LLM judges, so the indexes measure the measurer as much as the models.
- HN criticism is persistent: "the benchmarks are bunk", a "lost all trustworthiness with the astra blunder" comment on the v4.2 thread, and a pay-to-play analogy for the benchmark-firm business model; a counterpoint in the same thread calls it "the best option currently available".
- It sells private custom benchmarking and an enterprise insights subscription to AI companies, the same companies it ranks; the founders state "no one pays to be on the public leaderboard" and describe a mystery-shopper policy, which you can accept or audit.
- Index version churn means any citation needs the version number and date or it goes stale within weeks.

## Pricing

The public site is free.
Revenue comes from an enterprise benchmarking-insights subscription and private custom benchmarking; a paid data platform exists (its terms PDF is published) with no public prices.
No public price is stated, so no price history applies.

## Compared to

- [LMArena](../lmarena/index.md): blind human votes instead of controlled evals; choose the arena for preference, Artificial Analysis for price and speed.
- [Epoch AI](../epoch-ai/index.md): trends and open datasets rather than leaderboard-style comparisons.
- [OpenRouter Rankings](../openrouter-rankings/index.md): revealed preference (actual spend) rather than constructed measurement.

## Bottom line

**Recommended as the default first stop when a decision needs a specific model's quality against its price and speed across providers, not for trend or adoption questions.**
My disagreeable claim: the Endpoint Accuracy Index is the most underrated page on the site, because quantization and endpoint defaults are the silent error source teams accept when they pick the cheap provider, and this is the only ranking in the category that makes that tradeoff visible.

## Changes

- 2026-09-24 - Created.
- 2026-09-27 - Coverage refreshed: the homepage now compares 673 models (from 671); Intelligence Index still v4.3.2.
- 2026-09-29 - Coverage refreshed: the homepage now compares 679 models (from 673).
- 2026-10-02 - Added the Cyber Index (v1), the three-benchmark enterprise cyber defense index launched in late September 2026 alongside an industry Alliance, and corrected two dead Hacker News reference URLs (the astra-blunder comment moved to item 49571632, the benchmarks-are-bunk comment to item 45702363; neither previously cited item resolves).
- 2026-10-10 - Coverage refreshed: the homepage now compares 696 models (from 691), and the changelog's newest entries (8 October 2026) add trusted-access models to the Cyber Index and the Harvey LAB-AA v1.1 legal evaluation.
- 2026-10-16 - Coverage and catalog refreshed from a 2026-10-16 homepage fetch: 702 models (from 696), Intelligence Index still v4.3.2, and four new index families recorded from the 12-14 October announcements (AA-3D for interactive 3D builds, AA-Robotics v0.1 for embodied models, the Decision Index v1.0, and FrontierCode 1.1 for agentic open-source contributions).
- 2026-10-18 - Rotation re-verification with every cited URL re-fetched live: coverage refreshed to 703 models (from 702), Intelligence Index still v4.3.2, and the changelog's newest entries (15-16 October) record the Nemotron 3.5 Super VL release article, Solar Pro 4 and Muse Spark Open evaluations, and Reflection's first model launch, Beam 1.0, debuting at 30 on the Intelligence Index as the #2 US open weights model; methodology pages, the data-platform terms, and both HN critical comments re-verified unchanged.
- 2026-11-01 - Rotation re-verification with every cited URL re-fetched live: coverage refreshed to 718 models (from 703), the Intelligence Index recorded at v5.0 (announced 2026-10-27), rebuilt around nine evaluations weighted equally across Knowledge Work, Coding, Science, and General (25 percent each) in place of v4.3.2's ten-evaluation 30/20/20/30 weighting, the Coding Agent Index recorded at v2.0 (FrontierCode v1.1, Terminal-Bench 4.0, SWE-Atlas-QnA-AA), Gemini 4 Carbon recorded as the new index leader (59 on the 28 October announcement), and the 27-30 October changelog entries recorded (Mistral Large 4 Medium and High, DeepSeek V4.1 Flash 1017, Qwen3.8 27B, and Step 3.7 Flash evaluations plus Databricks, GMI, DeepSeek, Inco, and SiliconFlow provider results); the three HN critical comments, the founding story, and the data-platform terms re-verified unchanged.
- 2026-11-21 - Rotation re-verification with every cited URL re-fetched live: coverage to 763 models (from 718), the Intelligence Index recorded at v5.0.1 (the same nine evaluations, the coding eval renamed FrontierCode-AA 2.0), a new Progress Index v1 recorded (an item-response-theory estimate of general capability across the AA evaluations), the Decision Index recorded at v2.1, API Performance Benchmarking v3 recorded with time per task as the headline performance metric, the Endpoint Accuracy Index at v1.1 and the Google DeepMind MKA partnership recorded from the 9-10 November entries, the Coding Agent Index at v2.1 (Terminal-Bench 4.1 in place of 4.0), and the November changelog train recorded (Claude Fable 5.2 Max leading at 65, the GPT-6.2 Astra and Sol debut of 17 November with Astra Max 62 as the #2 model, Gemini 4 Neon, Qwen4 Max, Hydrogen, Argon Medium, DeepSeek V4 Pro 0813, K2 Horizon 32B, Inkling 2 Mini, and Muse Ember); the about page's backer list now also names Charlie Songhurst, and the three HN critical comments, the founding story, and the data-platform terms re-verified unchanged.
- 2026-11-25 - Out-of-rotation re-check on the Decision Index flag: the index holds at v2.1 over its six evaluations (five Decision Scores plus AA-Symmetry), so the 2026-11-21 reading stands; the Intelligence Index recorded at v5.0.2 (the 24 November update to Terminal-Bench 4.1 verifiers and the FrontierCode 2.0 trajectory scanner), and coverage refreshed to 765 models.
- 2026-12-05 - Rotation re-verification with every cited URL re-fetched live: coverage to 776 models (from 765), the Intelligence Index still v5.0.2 and the Decision Index still v2.1 over its six evaluations (its version history now read: v2.0 and v2.1 both dated November 2026), the Safety Index recorded (launched 1 December 2026: four public evaluations plus AA-Safety-Adversarial), the December changelog entries recorded (MiniMax-M4, GLM-5.4 (Max), Qwen4 35B A3B (Xhigh), Tencent Hy4 Flash, MiniCPM5-15B-A2.5B, Step 5, and Amazon Ergo), and the about page's scale claims and backer list, the three HN items, the founding story, and the data-platform terms re-verified unchanged.
- 2026-12-13 - Rotation re-verification with every cited URL re-fetched live: coverage to 799 models (from 776), the Intelligence Index still v5.0.2 over the same nine evaluations, the Decision Index still v2.1 over its six evaluations (the methodology and board pages both read v2.1), the mid-December changelog train recorded (the Diarization Index for Speech to Text APIs and AA-CalendarBench v0.1 on 10 December, the GPT-6.3 Astra evaluations of 11 December with Max at 64 as the #2 model one point behind Claude Fable 5.2 at about 4x lower Cost per Task, the Beam 2.0 Pre-RL Checkpoint at 31 and Nex N3-Flash-Preview (max) at 30, the MiniMax-M4 Xhigh/High/Medium evaluations and the Nanbeige4.3-3B article on 9 December, and the Qwen4 35B A3B Non-reasoning/Low/High evaluations and MAI Code 2.1 (Max) on 10 December), and the about page's scale claims and backer list (still naming Charlie Songhurst), the three HN items (916, 158, and 207 points), the founding story, and the data-platform terms re-verified unchanged.
- 2026-12-20 - Rotation re-verification with every cited URL re-fetched live: coverage to 811 models (from 799), the Intelligence Index recorded at v5.1 (the v5.0.2 to v5.1 update substituting FrontierPhysics for CritPt v2 (Hard Subset) and lifting AutomationBench-AA to v1.5 and GDP.pdf to v1.1, per changelog entries running through 18 December), the Decision Index still v2.1 over its six evaluations (the methodology and board pages both read v2.1), the Coding Agent Index still v2.1, and the about page's scale claims (still 500+ models benchmarked) and backer list (still naming Charlie Songhurst), the three HN items (916, 158, and 207 points), the founding story, and the data-platform terms re-verified unchanged.
- 2026-12-27 - Rotation re-verification with every cited URL re-fetched live: coverage to 827 models (from 811), the Intelligence Index recorded at v5.1.1 (the 23 December methodology update moving Terminal-Bench 4.1 and Terminal-Bench-Science to the mini-swe-agent 3.1.0 harness with context compaction and widening FrontierPhysics grading to runs reaching its 20-hour time limit during a tool call), the board's leader changed to Claude Opus 5.6 (Max) at 65 per the 21 December article (at less than half Claude Fable 5.2's Cost per Task), the Decision Index still v2.1 over its six evaluations (the methodology page's weight table re-read: AA-Paperclip 30 percent, EvalSafe-O*NET-AA 15, When2Call 10, AA-Omniscience-Decision v1.1 15, HLE-MultiChoice v1.1 15, AA-Symmetry v1.1 15), the Coding Agent Index still v2.1, the 21-27 December changelog entries recorded (the DeepRSI v1.1 launch article with Opus 5.6 (Max) at 1987 Elo, Ling 3.3 Flash at 41, the Kimi K3.2 Flash evaluations and article at 43, SubQ Savant 1.5 at 51 on the Coding Agent Index, and five providers' performance results), and the about page's founders and backer list (still naming Charlie Songhurst), the three HN items (916, 158, and 207 points), the founding story, and the data-platform terms re-verified unchanged.
- 2026-12-30 - Out-of-rotation spot check on the coordinator's Decision Index sighting (the board reported regenerated today, its rows growing per the sighting from 407 to 441 configurations): the board page still titles the index v2.1 and the methodology page still reads v2.1 with WildGuardTest in Previous Evaluations (both fetched 200), the board's configuration rows load client-side so the page shell carries no row count, and that row count is not a figure this note records; no standing claim moved, and the sighting's new configurations remain the cross-category scanner's candidates.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [LMArena](../lmarena/index.md) - the crowd-preference counterpart to controlled benchmarking
- [OpenRouter Rankings](../openrouter-rankings/index.md) - what developers actually spend, as a check on what benchmarks imply
- [Epoch AI](../epoch-ai/index.md) - the trend-and-dataset layer this site's snapshots feed
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - the per-token economics these benchmarks feed

## References

- https://artificialanalysis.ai/ - homepage: the model universe, the Intelligence Index (v5.1.1 as of 2026-12-27), the Coding Agent Index, the Endpoint Accuracy Index across 16 providers, and the changelog (re-fetched 200, 2026-12-27, 827 models)
- https://artificialanalysis.ai/about - founders, backers, scale claims, four-layer scope (re-fetched 200, 2026-12-27)
- https://artificialanalysis.ai/methodology - methodology hub: scope, blended-price definition, benchmark inventory (re-fetched 200, 2026-12-27)
- https://artificialanalysis.ai/methodology/intelligence-benchmarking - the Intelligence Index evaluation suite, weights, and scoring detail, v5.1.1 over nine evaluations (re-fetched 200, 2026-12-27)
- https://artificialanalysis.ai/methodology/decision-index - the Decision Index methodology, v2.1 over six evaluations (re-fetched 200, 2026-12-30)
- https://artificialanalysis.ai/changelog - update cadence and newest entries through 27 December 2026 (re-fetched 200, 2026-12-27)
- https://www.latent.space/p/artificialanalysis - founding story, seed round, revenue model, mystery-shopper policy (re-fetched 200, 2026-12-27)
- https://news.ycombinator.com/item?id=49571632 - the "astra blunder" criticism on the v4.2 thread (re-verified 2026-12-27, 158 points)
- https://news.ycombinator.com/item?id=45702363 - the "benchmarks are bunk" skeptical comment and its thread (re-verified 2026-12-27, 207 points)
- https://artificialanalysiscdn.com/legal/ProDataPlatformTerms.pdf - existence of the paid data platform terms (re-fetched 200, 2026-12-27)
- https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index - the Decision Index board page, titled v2.1 (re-fetched 200, 2026-12-30)
- https://artificialanalysis.ai/articles/artificial-analysis-safety-index - the Safety Index launch article of 1 December 2026: four public evaluations plus AA-Safety-Adversarial (re-fetched 200, 2026-12-27)
