---
title: Jeff
created: 2026-09-29
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, hybrid-execution, structured-outputs, system-one-models, decision-models, open-weights, fine-tuning, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who followed the Jev wave and want a small, fine-tunable model that speaks the Jev request format on their own hardware.
  Assumes you know what a fine-tune and a fitted temperature are.
---

Jeff is an MIT-licensed family of small Jev-compatible decision models, three fine-tunes (Qwen3.5-0.8B, Qwen3.5-2B, and Gemma 4 E2B) that read a situation plus plain-word options and return one calibrated probability per option in a single forward pass, served locally in Jev's request format.

**Jeff repositioned itself in November 2026 from a fine-tune family into a library of decision functions sold as "a new software primitive", and its dated self-run comparison against Jev 1.14 and OpenAI's Decisions API (Jeff 91.1 percent, Jev 81.8, OpenAI 72.6 on the same 4,500 rows) is still the frankest reporting in the wave, printed with per-task losses beside the wins and its own dated-results caveat.**

## What it is

An MIT-licensed fork-line of AutoJev, Denis Yarats' recipe that fine-tunes Qwen3.8-27B for Jev-style decisions, that keeps the one-forward-pass, fitted-temperature design and swaps in small students (0.8B and 2B Qwen3.5, Gemma 4 E2B), with three Apache-2.0 checkpoints on Hugging Face under the mstrasser account.
It is now a library of decision functions on an Apache-2.0 v1.4 base: a catalogue of thirty-four open adapters, SDKs for five languages, a hosted API at api.jeffhub.ai, decision graphs, and MCP tools, with low-confidence decisions escalating to another function, an LLM, or a person.
A local server still exposes Jev's `/v1/systemone` format with choice, noul, and score questions, the training data is not released, and the project is not affiliated with TypeSafe.

## Status

**Pivoted.**
Pushed 2026-11-06, when eight sync commits from the jeff-dev branch rewrote the README into the platform framing, the default branch's first movement in thirty days; unchanged as of 2027-01-01.
No open issues as of 2026-11-07, the last count on record.
Latest release v1.4, the Apache-2.0 base published 2026-11-05 (the Python and Node SDKs followed as jeff-sdk 1.4.2 on 2026-11-15).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=firelex/jeff&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=firelex/jeff&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=firelex/jeff&type=date&legend=top-left" />
</picture>

## Strengths

- **The self-run comparisons argue against themselves in public: the v1.3 table printed reasoning-tier losses beside classification wins, and the new head-to-head keeps per-task rows with a dated-results caveat, the evidence discipline this category's launch posts skipped.**
- Speed at 0.8B scale is real and local: 22 ms on one workstation GPU, 28 ms on a laptop-class Apple chip, no API and no waitlist.
- The fine-tune path is demonstrated, not promised: a voice-navigation fine-tune moved held-out accuracy from 31.7% to 95.8% in under half an hour on one GPU.
- Everything needed to re-run or retrain ships in the repository: training scripts, data-source licenses, leak filter, and a dashboard.

## Cautions

- **The launch thread's real-world reports split hard: one commenter measured 70% for Jeff against 94% for Jev on his own classification and called it unacceptable, and another called the 0.8B "completely useless" on job-ad classification, so the zero-shot numbers do not transfer to every domain.**
- **The platform pivot broke its own citations: v1.3 and its fifteen adapters were retired unpublished on 2026-11-05, the Python and Node SDKs reached PyPI and npm the next day (jeff-sdk 1.4.1, 2026-11-06) while Rust, C#, and Java ship no registry commands, and the hosted API at api.jeffhub.ai makes the account the distribution path, so nothing about the November state is pinned the way the v1.3 README's tables were.**
- "Trained at home" ran on an RTX PRO 6000 plus two DGX Sparks, which is workstation spending, not hobbyist hardware, and the thread said so.
- Hard option ceilings by checkpoint: the Qwen models take up to 254 options (widened from the original A-Z coding in v1.1) and the Gemma E2B checkpoint still caps at 26; inputs beyond the trained 8,192 tokens are refused with a 422 unless `JEFF_MAX_TOKENS` raises the limit, and accuracy beyond that length is unmeasured.
- Benchmark scores do not predict game play (the 2B plays the games worse than the 0.8B), forecasting-style questions score at random, and it is English and text only.
- Every comparison to Jev is the author's own run, now against the live Jev 1.14 and OpenAI Decisions APIs rather than published figures, and no third party has verified any of it; the hub page's own dated-results caveat says the 2026-10-17 measurement predates the v1.4 adapters.

## Pricing

Free and open at the core: MIT-licensed code (including AutoJev's notice), the v1.4 base Apache-2.0, and the catalogue adapters under their own licences (the v1.3 split had sanctions and soc at CC BY-NC 4.0 and aml and trading-desk under their data sources' terms, so commercial reuse needs an adapter-by-adapter check); a hosted API at api.jeffhub.ai now exists behind per-account keys, whose pricing is not stated on any fetched page.
The cost is your own GPU locally and, if you retrain, the synthetic-data generation run.

## Compared to

- [Jev](../jev/index.md): the closed original wins every reasoning-heavy benchmark and carries no weights; Jeff wins the classification slices and runs at 22 ms on your own machine, which is exactly the trade its README states.
- [Kev](../kev/index.md): the other Jev-API-compatible family; kev ships the pre-registered locked-test eval discipline and delta fine-tunes, Jeff ships the frankest self-run comparisons (per-task losses printed beside the wins) and the cheaper training recipe.
- [NanoJev](../nanojev/index.md): the other small self-run replica; NanoJev benchmarked games with zero community attention, Jeff arrived with a 573-point thread in its first week.

## Bottom line

**Recommended for engineers who want a small Jev-format student model they can specialize on their own data in an afternoon, and for studying how far 0.8-2B fine-tunes close on a frontier decision API.**
Not as a Jev replacement on reasoning-heavy workloads, and not for anyone who needs a number a second party has confirmed.
The disagreeable claim I will defend: the v1.3 table matching Jev's published overall while conceding every reasoning benchmark, and the new head-to-head flipping the overall on the author's own task mix, are together the strongest evidence yet that the decision contract and the reasoning are separable, which is this category's founding thesis made falsifiable on a workstation GPU.

## Changes

- 2026-09-29 - Created from the entrant scan after the 2026-09-28 Show HN thread cleared the bar (471 points, the frankest benchmark table in the wave).
- 2026-10-06 - Recorded the v1.3 restructure (adapter-first base, fifteen adapters with GGUF exports, Jeff-Code's paired-equal-quality-at-47-percent-less-time claim, the v1.2 checkpoints' move to a jeff-legacy Hugging Face org) and refreshed traction (about 1,400 stars, 575-point thread, pushed 2026-10-05).
- 2026-10-06 - Corrected the age claim (created 2026-09-28, eight days old, not three weeks).
- 2026-10-07 - Added the firelex/jeff star history chart to the Status section.
- 2026-10-15 - JevBench's board, which listed no Jeff checkpoint at the last verification, now carries Jeff-1.0-Large at official rank ten of 162 (composite 68.6, capability 81.5 second), the family's first third-party board reading; the note's no-board claim corrected.
- 2026-10-20 - Rotation re-verification, every cited URL re-fetched, with two corrections the current README forced: the Jeff-Code speedup reads 47 percent faster per task (0.68x the baseline, 32 percent less time), not 47 percent less task time as this note had it, and the hard 26-option ceiling belongs to the Gemma E2B checkpoint alone, the Qwen models having taken 254 options since v1.1 with an 8,192-token input cap since v1.3; also recorded Jeff-Code's move into its own firelex/jeff-code repository on Pi with jeffhub.ai as the hub, the adapter licence split (sanctions and soc CC BY-NC 4.0), the board row's move to official #12 of 184 (composite 68.6, capability third), the thread at 576 points, and the 0.8B checkpoint at 3,053 downloads under the jeff-legacy redirect.
- 2026-10-25 - Rotation re-verification and a correction: the board row this note credited to the family on 2026-10-15 and 2026-10-20 is jgeuter's unrelated Gemma-4-31B fine-tune sharing the Jeff name (Hugging Face jgeuter/Jeff-1.0-Large, CC BY-NC-4.0, created 2026-10-08, official rank 20 at 68.5 on the method-v1.7 board), so the family's accuracy claim is back to zero third-party readings; every cited URL re-fetched (repository unchanged since 2026-10-07, the thread at 576 points, the jeff-legacy redirect holding with the 0.8B at 3,164 downloads, AutoJev unchanged, the README's benchmark table intact).
- 2026-10-27 - Out-of-rotation board re-fetch at the drift signal: the board's 2026-10-27 read (revision v1.7.48, 232 ranked systems) moved the jgeuter Jeff-1.0-Large row from official rank 20 to 26 and added a second Jeff-named row, Jeff-1.1-Medium at official rank 13, whose Hugging Face owner check (jgeuter/Jeff-1.1-Medium) confirmed it is the same unrelated author's, so the family still carries no board row of its own; the repository remains unchanged since 2026-10-07.
- 2026-10-31 - Out-of-rotation board re-fetch at the drift signal: the board moved to method v1.8 (235 ranked systems), where the Jeff-name collision widened to three jgeuter rows (Jeff-1.1-Medium now official #11 at 75.11, Jeff-1.1-Large and Jeff-1.1-Qwen-4B added unranked, Jeff-1.0-Large no longer listed) plus two Jeffan rows by a third author, owners checked from the rows' Hugging Face links, so the family still carries no board row of its own.
- 2026-11-07 - Volatile re-verification that surfaced a repositioning and recorded it: the repository's first default-branch movement since 2026-10-07 (eight jeff-dev sync commits on 2026-11-05 and 11-06) rewrote the README into a platform framing, Jeff as a library of decision functions ("a new software primitive") with a 34-adapter namespaced catalogue, a v1.4 Apache-2.0 base released 2026-11-05 (v1.3 and its adapters retired unpublished per the repo's bases.yaml), five SDKs none of which is published yet, a hosted API at api.jeffhub.ai, escalation on low confidence, decision graphs, and MCP tools, while the `/v1/systemone` Jev-format surface survives in the server code; the README's benchmark table is gone and the hub's comparison page now carries a dated 2026-10-17 head-to-head (Jeff 0.8B adapters 91.1 percent against Jev 1.14's 81.8 and OpenAI Decisions' 72.6 on 4,500 rows, ECE 0.016 against 0.085 and 0.115, measured on the adapters published at the time), so the thesis and cautions were rewritten; the Decision Index's 2026-11-06 regeneration added a jeff-uncapped row (6.21, rank 268 of 275) whose owner the board does not state, the JevBench jgeuter rows re-read unchanged, forks refreshed to 83 with no open issues, and the pushed date moved to 2026-11-06.
- 2026-11-08 - Out-of-rotation correction at the registry signal: the Python and Node SDKs are published after all, jeff-sdk 1.4.1 on PyPI (uploaded 2026-11-06T09:51Z) and npm (09:53Z), both missed by the 11-07 verification, and the rewritten README's quickstart installs from the registries (`pip install jeff-sdk`, with Apple silicon behind a `jeff-runtime[mac]` extra and no MLX mention left), while Rust, C#, and Java still carry no registry commands; the repository is unchanged (pushed 2026-11-06).
- 2026-11-13 - Out-of-rotation board re-fetch at the drift signal: the Decision Index's 2026-11-12 regeneration (301 configurations) crowd-shifted the unattributed jeff-uncapped row's unchanged 6.21 from rank 268 to 294 of 301; the JevBench jgeuter rows, the repository, and the SDK registries re-read unchanged; fetched and re-cited.
- 2026-11-20 - Out-of-rotation board re-fetch at the drift signal: the Decision Index's 2026-11-19 regeneration (327 configurations) crowd-shifted the unattributed jeff-uncapped row's unchanged 6.21 from rank 294 to 320 of 327; fetched and re-cited.
- 2026-11-22 - Out-of-rotation board re-fetch at the drift signal: the Decision Index's 2026-11-21 regeneration (346 configurations) crowd-shifted the unattributed jeff-uncapped row's unchanged 6.21 from rank 320 to 339; fetched and re-cited.
- 2026-11-25 - Rotation re-verification, every cited URL re-fetched and live: the board re-read (v1.8.20, 269 ranked open-weights systems) finds jgeuter's Jeff-1.1-Qwen-4B now ranked (composite 77.40) beside the ranked Jeff-1.1-Medium, Jeff-1.1-Large still unranked, and the Jeff-1.0-Large row listed again without an author, beside the two Jeffan rows by a third author already recorded, so the family still carries no board row of its own.
- 2026-12-04 - Out-of-rotation board re-fetch at the coordinator handoff, both boards: JevBench's v1.8.24 artifact (371 roster rows, 269 ranked open-weights systems) re-reads the Jeff-named rows unchanged (jgeuter's Jeff-1.1-Qwen-4B official #8 at 77.40 and Jeff-1.1-Medium #21 at 75.11, Jeff-1.1-Large unranked, the author-less Jeff-1.0-Large #42 at 73.36, the two Jeffan rows) and also lists a not-measured "jeff (Logan Markewich, GLiFormer 400M)" row, present since v1.8.20 and unrecorded until now, not measured on the v1.6.0 pool, and the Decision Index's 2026-12-04 regeneration (364 configurations) crowd-shifted the unattributed jeff GLiFormer-large row's unchanged 6.21 from rank 339 to 357; fetched and re-cited.
- 2026-12-11 - Rotation re-verification, every cited URL re-fetched and live: the Decision Index's 2026-12-11 regeneration (383 configurations) crowd-shifted the unattributed jeff-uncapped row's unchanged 6.21 from rank 357 of 364 to 376, and JevBench's v1.8.24 artifact re-read with every Jeff-named row unchanged (jgeuter's Jeff-1.1-Qwen-4B official #8 at 77.40, Jeff-1.1-Medium #21 at 75.11, Jeff-1.1-Large unranked, the author-less Jeff-1.0-Large #42 at 73.36); the repository remains unchanged (pushed 2026-11-06); fetched and re-cited.
- 2026-12-16 - Rotation re-verification, every cited URL re-fetched and live: the repository remains unchanged (pushed 2026-11-06), while the registries moved to jeff-sdk 1.4.2 (PyPI uploaded 2026-11-15T11:51Z, npm 11:56Z), a publication the repository's unchanged default branch does not account for, so the bump's contents stay unestablished; the Decision Index's 2026-12-12 regeneration (384 configurations, still the served board on this read) crowd-shifted the unattributed jeff-uncapped row at its unchanged 6.21 from rank 376 of 383 to 377 of 384; JevBench's v1.8.34 artifact re-read with every Jeff-named row unchanged (jgeuter's Jeff-1.1-Qwen-4B official #8 at 77.40, Jeff-1.1-Medium #21 at 75.11, Jeff-1.1-Large unranked, the author-less Jeff-1.0-Large #42 at 73.36, the not-measured jeff (Logan Markewich, GLiFormer 400M) listing, and the two Jeffan rows); the hub head-to-head re-read carrying its 17 October 2026 dating and the same 91.1, 81.8, and 72.6 figures; the 0.8B checkpoint re-read at 322 downloads and 24 likes under the jeff-legacy redirect; the thread re-read at 576 points; fetched and re-cited.
- 2026-12-22 - Rotation re-verification, every cited URL re-fetched and live: the repository unchanged (pushed 2026-11-06) and the registries re-fetched holding jeff-sdk 1.4.2 on both PyPI and npm with no publication past it; the thread re-read at 576 points; the 0.8B checkpoint re-read at 287 downloads and 24 likes under the jeff-legacy redirect (window drift, from 322); and the JevBench re-read moved to the true v1.8.34 artifact, correcting the 2026-12-16 read's version label, which cannot be right (v1.8.34's addendum names v1.8.33 as its predecessor, the artifact the 2026-12-19 kev read first fetched, and the 2026-12-17 kev read still topped out at v1.8.32, so the board carried no v1.8.34 on 12-16; the row figures that read recorded stand unchanged today), a same-draw addendum (empty new_keys, method_change false, a new pool epoch) with every Jeff-named row re-derived from the artifact's own data and unchanged (jgeuter's Jeff-1.1-Qwen-4B official #8 of 269 at 77.40, Jeff-1.1-Medium #21 at 75.11, Jeff-1.1-Large unranked, the author-less Jeff-1.0-Large #42 at 73.36, the not-measured jeff (Logan Markewich, GLiFormer 400M) listing carried in the artifact's not-measured list, and the two Jeffan rows at official #73 and #137); fetched and re-cited.
- 2026-12-28 - Rotation re-verification, every cited URL re-fetched and live: the repository unchanged (pushed 2026-11-06) and the registries re-fetched holding jeff-sdk 1.4.2 on both PyPI and npm with no publication past it; the thread re-read at 576 points; the 0.8B checkpoint re-read at 252 downloads and 24 likes under the jeff-legacy redirect (window drift, from 287); the hub head-to-head re-read carrying its 17 October 2026 dating and the same 91.1, 81.8, and 72.6 figures; and the JevBench re-read moved to the chain's newest member, the v1.8.79 artifact (a same-draw addendum chain from v1.8.33, pool epochs 1 and 2, the roster at 380 rows and 325 ranked unchanged), where the unchanged scores crowd-shift the Jeff-named rows on the new pool epoch (jgeuter's Jeff-1.1-Qwen-4B official #8 to #14 of 269 at 77.40, Jeff-1.1-Medium #21 to #32 at 75.11, Jeff-1.1-Large still unranked, the author-less Jeff-1.0-Large #42 to #58 at 73.36, the not-measured jeff (Logan Markewich, GLiFormer 400M) listing carried, and the two Jeffan rows at #92 and #173); the Decision Index's 2026-12-21 regeneration (407 configurations) crowd-shifts the unattributed jeff-uncapped row at its unchanged 6.21 from rank 377 of 384 to 400 of 407; fetched and re-cited.
- 2027-01-01 - Out-of-rotation board re-fetch at the coordinator handoff: the Decision Index's 2026-12-31 regeneration (443 configurations, generated 2026-12-31T02:12:48Z) crowd-shifted the unattributed jeff-uncapped row at its unchanged 6.21 from rank 400 of 407 to 436 of 443; fetched and re-cited.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the training-hardware walkthrough, the twice-reorganized version narrative, and the adapter and SDK enumerations; the facts and the references that still ground claims are unchanged.

## See also

- [Jev](../jev/index.md) - the closed original whose request format Jeff speaks and whose published numbers anchor the benchmark table
- [Kev](../kev/index.md) - the other Jev-API-compatible open family, with the stricter eval discipline
- [JevBench](../jevbench/index.md) - the third-party scoreboard whose hard tier appears in Jeff's table as a separately-scored column
- [NanoJev](../nanojev/index.md) - the other small self-run replica, games instead of public benchmarks
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/firelex/jeff - repository: MIT, created 2026-09-28, about 1,500 stars (recorded 2026-10-20), 83 forks, no open issues, pushed 2026-11-06 (GitHub API, as of 2026-11-07)
- https://raw.githubusercontent.com/firelex/jeff/main/README.md - the platform framing (the decision-function library, the SDK table, the repository layout, the licence split), rewritten 2026-11-05/06, with the quickstart installing the Python and Node SDKs from the registries
- https://raw.githubusercontent.com/firelex/jeff/main/apps/hub/content/docs/guides/hosted-decision-apis.md - the dated 2026-10-17 head-to-head: Jeff 91.1 percent against Jev 1.14's 81.8 and OpenAI Decisions' 72.6 on the same 4,500 rows, ECE 0.016 against 0.085 and 0.115, with the page's own not-the-current-adapters caveat (fetched 2026-11-07)
- https://raw.githubusercontent.com/firelex/jeff/main/apps/hub/content/docs/guides/introduction.md - the decision-as-primitive framing, the Decision object, and the no-generation statement (fetched 2026-11-07)
- https://github.com/firelex/jeff/tree/main/catalogue - the 34-adapter namespaced catalogue and bases.yaml, whose comment records the v1.4 base release of 2026-11-05 and v1.3's retirement (fetched 2026-11-07)
- https://raw.githubusercontent.com/firelex/jeff/main/docs/operating.md - escalation on low confidence, decision graphs, the MCP tools, the `/v1/decide` and `/v1/systemone` server surfaces, and the engine process (fetched 2026-11-07)
- https://huggingface.co/mstrasser/Jeff-Qwen3.5-0.8B - the 0.8B checkpoint: Apache-2.0, created 2026-09-28, redirecting to the jeff-legacy org, 252 downloads and 24 likes as of 2026-12-28
- https://pypi.org/pypi/jeff-sdk/json - the Python SDK: jeff-sdk 1.4.2, uploaded 2026-11-15T11:51Z (after 1.4.1 on 2026-11-06)
- https://registry.npmjs.org/jeff-sdk - the Node SDK: jeff-sdk 1.4.2, published 2026-11-15T11:56Z (after 1.4.1 on 2026-11-06)
- https://news.ycombinator.com/item?id=49883844 - the launch thread (576 points as of 2026-10-20, 2026-09-28), including the negative reports from classification use outside the benchmark suites
- https://github.com/denis-pplx/autojev - the parent recipe: MIT, 120 stars, fine-tunes Qwen3.8-27B for Jev-style decisions
- https://benchmarkheaven.com/jev-models - the live board (method v1.8), whose Jeff-named rows (Jeff-1.1-Medium and siblings) link jgeuter's Hugging Face repositories, other authors' Gemma-4 fine-tunes, not this family
- https://benchmarkheaven.com/api/jevbench/v1.8.79 - the chain's newest member (read 2026-12-28): the Jeff-named rows crowd-shifted at unchanged scores (jgeuter's Jeff-1.1-Qwen-4B #14 at 77.40, Jeff-1.1-Medium #32 at 75.11, Jeff-1.1-Large unranked at 73.59, the author-less Jeff-1.0-Large #58 at 73.36, and the two Jeffan rows #92 and #173)
- https://huggingface.co/jgeuter/Jeff-1.0-Large - the first board row's actual model: a Gemma-4-31B-it fine-tune, CC BY-NC-4.0, created 2026-10-08, unrelated to firelex/jeff (fetched 2026-10-25)
- https://huggingface.co/jgeuter/Jeff-1.1-Medium - the second board row's model, owner-checked 2026-10-27: the same jgeuter author's Gemma-4 fine-tune, unrelated to firelex/jeff
