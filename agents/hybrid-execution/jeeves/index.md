---
title: Jeeves
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, hybrid-execution, structured-outputs, system-one-models, decision-models, reasoning, open-weights, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who followed the Jev wave and want to know whether letting a decision model think briefly before deciding closes the accuracy gap to the hosted original.
  Assumes you know what a LoRA fine-tune and a calibration error are, and have read this category's Jev note.
---

Jeeves is PostHog's MIT-licensed research model, a 9B Jev-style decision model (a LoRA and pointer head on Qwen3.5-9B plus a small diffusion drafter) trained with SFT (plus CISPO in v1, which v2 dropped) to reason briefly before it answers typed questions.

**Jeeves is the first entrant to attack the wave's core weakness, that single-pass decision models trade accuracy for speed, and its answer, think briefly before deciding but answer directly when already confident, keeps beating hosted Jev's published numbers on its own tests, 0.905 on the v2 checkpoint against Jev's 0.857, while conceding the speed the contract was built for.**

## What it is

A research model from PostHog, the product-analytics company, inspired by Kev: a LoRA and pointer head on a Qwen3.5-9B decoder with a small diffusion drafter, so it drafts a short reasoning chain and then reads out its answer.
It answers noul, choice, and score questions in one request through a Jev-compatible local server, runs on CUDA (bf16 or fp8) and on Apple Silicon through MPS, and ships full training code, train/dev/test data, and Apache-2.0 weights on Hugging Face under MIT code.
The trade is latency: about 20 ms per request without thinking and a 1.2 s median with the confidence gate on one H100 in fp8.

## Status

**Active.**
Pushed 2026-12-02 on branch activity (a docs-only commit, #12), the default branch still at its 2026-10-16 head, as of 2026-12-27.
No releases on record; the v2 checkpoint shipped with the 2026-10-16 push.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=PostHog/jeeves&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=PostHog/jeeves&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=PostHog/jeeves&type=date&legend=top-left" />
</picture>

## Strengths

- **Reasoning composes with the decision contract: thinking lifts the same v1 checkpoint from 0.804 to 0.889 on its test split, the clearest published answer yet to whether the single-pass accuracy ceiling is architectural or just untrained, and the v2 rerun holds the gain at 0.905 with fewer questions reasoning.**
- The unknown-question discipline beats the original: 0.055 of unknowable questions answered at p 0.9 or higher against Jev's published 0.090, with better calibration error than Jev on public items (0.037 against 0.049).
- Everything needed to check it ships: training code, data, drafter, and a server, so the tables are re-runnable in a way most launch posts are not.
- Third-party adoption arrived within a week: Ollaya packages jeeves:9b in its library.

## Cautions

- **Every comparison is self-run against published numbers measured on different samples, the caveat this wave keeps failing to escape, the benchmark's sealed tiers have never seen Jeeves, and v2's headline does not carry to the public JevBench items (0.896 against v1's 0.913).**
- Thinking still costs the latency the contract exists to remove: 1.2 s median with the confidence gate and 8.2 s at p90 on an H100, against Jev's published 70-500 ms, so the millisecond use case stays out of reach; the result is a dial, not a free lunch.
- Apple silicon needs about 48 GB to avoid swapping with default caches.
- The thread's skeptics landed the same two punches the whole wave absorbs: one called the primary use case "posting on social media about Jev", and others asked why not just fine-tune a small model, with no independent evaluation yet on either side.

## Pricing

Free and open: MIT-licensed code and Apache-2.0 weights, no hosted service and no paid tier.
The cost is a CUDA GPU (or a large Mac) and the patience to wait out the thinking budget.

## Compared to

- [Kev](../kev/index.md): the acknowledged inspiration; Kev ships the locked-test eval discipline and the wider checkpoint family, Jeeves ships the reasoning result on top of the same architecture.
- [Jev](../jev/index.md): the closed original still wins transfer, latency, and independent scrutiny; Jeeves wins its own held-out test and the public JevBench items it ran.
- [Jeff](../jeff/index.md): the other second-generation student line; Jeff's v1.3 adapters decide when a big model should think, Jeeves makes the small model think itself, and both keep the calibration-first framing.

## Bottom line

**Recommended for researchers of the decision contract who want to test whether brief reasoning generalizes, and for PostHog-scale teams with GPUs to spare.**
Not as a production dependency today: ten weeks old, one company behind it, and no number a second party has confirmed.
The disagreeable claim I will defend: if brief reasoning generalizes across the wave, the single-pass architecture stops being the point and the contract becomes any calibrated classifier with a thinking budget, which is bad news for everyone selling speed as the moat.

## Changes

- 2026-10-06 - Created from the entrant scan after the 2026-09-29 Show HN thread cleared the bar (242 points, PostHog standing, full training artifacts shipped).
- 2026-10-06 - Corrected the bottom-line age claim (created 2026-09-29, seven days old, not three weeks).
- 2026-10-07 - Added the PostHog/jeeves star history chart to the Status section.
- 2026-10-17 - Volatile re-verification after the 2026-10-16 push: recorded the v2 rerun (SFT on short finished chains, CISPO dropped, fitted temperatures, a 0.9 confidence gate, test 0.905 and transfer 0.780 against Jev's 0.800, JevBench public items 0.896 against v1's 0.913) and the JevK5 (v0.3) column; thesis, strengths, cautions, and status updated, all numbers still author-run.
- 2026-10-22 - Rotation re-verification, every cited URL re-fetched and holding (repository, README, the 242-point thread, the weights, Ollaya's library); the weights refreshed to 371 downloads and 7 likes; nothing else changed.
- 2026-10-30 - Rotation re-verification, every cited URL re-fetched and live, with one correction the current README forced: the v2-era latency table replaced the v1 figures this note carried, so the thinking trade now reads about 20 ms direct, 1.2 s median with the confidence gate, and 1.9 s median (8.1 s p90) when every question reasons on one H100 in fp8, and the caution updated to the same numbers; also recorded the README's new citation block, the separate PostHog/jeeves-fp8 weights repository, and the limitation that v1 and v2 are level (0.922 against 0.926) when reasoning on every item; the repository is unchanged since 2026-10-16, the thread holds 242 points, and the weights refreshed to 356 downloads.
- 2026-11-05 - Rotation re-verification, every cited URL re-fetched and holding (repository, README, the 242-point thread, the weights, Ollaya's library); the repository is unchanged since 2026-10-16, the weights refreshed to 195 downloads (the rolling counter down from 356 with no release, no trend read) and 8 likes; nothing else changed.
- 2026-11-13 - Rotation re-verification, every cited URL re-fetched and holding (repository, README, the 242-point thread, the weights, Ollaya's library with the jeeves:9b row live); the repository is unchanged since 2026-10-16, forks refreshed to 24, and the weights re-read at 124 downloads and 9 likes (window drift both ways, no trend read); nothing else changed.
- 2026-11-21 - Rotation re-verification, every cited URL re-fetched and holding (repository, README, the 242-point thread, the weights, Ollaya's library with the jeeves:9b row live); the repository is unchanged since 2026-10-16 with forks refreshed to 26, and the weights re-read at 95 downloads and 9 likes (window drift both ways, no trend read); the stale seven-day age claims in the Status header and Bottom line corrected to seven weeks.
- 2026-12-02 - Volatile re-verification after the pushed-date move to 2026-11-30: branch activity only, the default branch still at its 2026-10-16 #11 merge with no new commit or release; forks re-read at 25.
- 2026-12-10 - Rotation re-verification, every cited URL re-fetched and holding (repository, README, the 242-point thread, the weights, Ollaya's library with the jeeves:9b row live): the 2026-12-02 push recorded as docs-only (a commit asking for reviews through the PostHog stamp over MCP, #12, on a branch; the default branch still at its 2026-10-16 head), forks re-read at 25, the weights re-read at 90 downloads and 9 likes (window drift), and the thread re-read at 242; nothing else changed.
- 2026-12-16 - Rotation re-verification, every cited URL re-fetched and holding (repository unchanged since the 2026-12-02 push, the default branch still at its 2026-10-16 head): the README's v2 tables re-read carrying the same figures, the thread re-read at 242 points, the weights re-read at 85 downloads and 9 likes (window drift), forks re-read at 26, and Ollaya's library re-read with the jeeves:9b row live at its unchanged 0.756 accuracy and 182 ms; nothing else changed.
- 2026-12-22 - Rotation re-verification, every cited URL re-fetched and holding (repository unchanged since the 2026-12-02 push, the default branch still at its 2026-10-16 head): the README's v2 tables re-read carrying the same figures, the thread re-read at 242 points, the weights re-read at 71 downloads and 9 likes (window drift), forks re-read unchanged at 26, and Ollaya's library re-read with the jeeves:9b row live at its unchanged 0.756 accuracy and 182 ms; nothing else changed.
- 2026-12-27 - Rotation re-verification, every cited URL re-fetched and holding (repository unchanged since the 2026-12-02 push, the default branch still at its 2026-10-16 head): the README's v2 tables re-read carrying the same figures (0.905 test, 0.896 on the JevBench public items, the fp8 weights repository named), the thread re-read at 242 points, the weights re-read at 66 downloads and 9 likes (window drift), forks re-read unchanged at 26, and Ollaya's library re-checked with the jeeves:9b row live (Jeeves v2, the entry data-updated 2026-10-16, the same row the 2026-12-16 read held at 0.756 accuracy and 182 ms); nothing else changed.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the block and CISPO training detail, the p90 and Apple Silicon latency figures, and the hardware-specific parentheticals; the facts and the references that still ground claims are unchanged.

## See also

- [Kev](../kev/index.md) - the architecture Jeeves builds on and the eval discipline it should be judged against
- [Jev](../jev/index.md) - the closed model whose published numbers anchor every table here
- [JevBench](../jevbench/index.md) - the third-party scoreboard whose sealed tiers have not yet scored Jeeves
- [Ollaya](../ollaya/index.md) - the runtime that already packages jeeves:9b
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/PostHog/jeeves - repository: MIT, created 2026-09-29, 429 stars, 26 forks, pushed 2026-12-02 on a docs-only branch commit with the default branch still at its 2026-10-16 head (GitHub API, as of 2026-12-16)
- https://raw.githubusercontent.com/PostHog/jeeves/master/README.md - the benchmark tables, the LoRA-plus-pointer-head-plus-drafter architecture, CISPO training, the v2 latency table (20 ms direct, 1.2 s median gated, 1.9 s full thinking), the jeeves-fp8 weights repository, and the citation block
- https://news.ycombinator.com/item?id=49891290 - the launch thread (2026-09-29, 242 points), including the copycat and social-media skepticism
- https://huggingface.co/PostHog/jeeves - weights: Apache-2.0, created 2026-09-29, 71 downloads and 9 likes as of 2026-12-22 (Hugging Face API)
- https://ollaya.dev/ - third-party adoption: jeeves:9b in the Ollaya library and its accuracy table (0.756 accuracy and 182 ms, served on Jeeves v2)
