---
title: Kev
created: 2026-09-21
updated: 2026-12-12
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, hybrid-execution, structured-outputs, system-one-models, decision-models, open-weights, fine-tuning]
readability: 3
audience_notes: >
  Engineers who read this category's Jev note and want a trainable, self-hosted model that speaks the same System One API.
  Assumes you know what a LoRA adapter and a Brier score are.
---

Kev is Jared Palmer's Apache-2.0 family of decision models that reimplements the Jev contract on your own GPU, three LoRA adapters on Qwen3.5 bases (0.8B, 4B, 9B) plus a full-weights Kev-27B fine-tune of Qwen3.8-27B, serving the same typed questions over an endpoint the official TypeSafe SDK can target unchanged.

**Kev is the first Jev replica whose evaluation discipline is stronger than the vendor it replicates: pre-registered criteria, a locked test set read once per checkpoint, and published gap tables against live Jev.**

## What it is

A repository with training code, a serving server exposing `POST /v1/systemone` (noul, choice, and score questions), a web playground for option-order probes, and frozen eval suites, plus four checkpoints in a Hugging Face collection now versioned together as Kev 1.0: the 0.8B, 4B, and 9B LoRA adapters on Qwen3.5 bases and a full-weights Kev-27B, a complete fine-tune of Qwen's post-trained Qwen3.8-27B, with the earlier Qwen3 generation and a 0.5B prototype kept published.
Each of the three small checkpoints is a rank-16 LoRA adapter and a small pointer head on a fixed base, with an attention mask giving question isolation (the Qwen3.5 models' recurrent DeltaNet layers run each question as its own row against a shared state cache); Kev-27B trains every backbone weight and ships as 51 GB of bf16 full weights plus the pointer head.
Code and weights are Apache-2.0, matching the Qwen bases, and the author credits the [Jev's Architecture Unmasked](https://archerhume.com/posts/jevs-architecture-unmasked) write-up for the design and notes the project was built with Devin.
The API tests run TypeSafe's own example requests against the local server, which is the compatibility claim made testable.

## Status

**Active and a month old, with traction on every axis I can measure.**
The repository was created 2026-09-17 and pushed 2026-12-10 (the default branch's newest commits the 2026-12-09 #305, moving compare's NLL-floor sensitivity to the paired cohort, and the 2026-12-10 #307, kev-deploy and kev-finetune pinning KEV_REF to that revision, past the 2026-12-03 KEV_REF pin, #299, past five 2026-12-02 commits: request preprocessing bounded before admission, refusing nesting past 32 levels and date facts past 128 dates (#264), the one-hot target built without np.eye (#270), the OneCycleLR startup fix for ten optimizer steps (#223), dataset builders downloading only into a directory you own (#268), and the #296 pin, themselves past the 2026-11-24 #293 and #295 fixes and the 2026-11-20 KEV_REF pin, #292), with 9,148 stars as of 2026-10-15, 752 forks as of 2026-12-12, and three releases (the 0.5B prototype on 2026-09-17, the 0.8B/4B/9B family on 2026-09-20, and kev-1.0 on 2026-10-01, which versions the four checkpoints as one family with `v1.0` tags on every Hub repo and pins cards, eval suites, and serving code for the next generation to be measured against, training nothing new); the recent commits are fine-tune-side fixes (a JSONL split on LF only so U+2028-class separators stay one record, #277, and refusal-tolerant benchmark reports that finish without scores, #291) plus a Kev-27B-on-a-128-GB-Mac MLX report carrying transfer-v4 development notes toward v2 full weights and v1 LoRA parity (#175), with no new checkpoint or release.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=jaredpalmer/kev&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=jaredpalmer/kev&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=jaredpalmer/kev&type=date&legend=top-left" />
</picture>

The family grew a flagship in the same window: Kev-9B v2 shipped 2026-09-30 (a refitted temperature, v1 kept at a Hub tag) and Kev-27B v2 joined it, with a 65,536-token validated context against 8,192 for the small family and README-claimed numbers within three points of Jev, or ahead of it, on 9 of 11 new-source categories while matching Jev's 0.90 MMLU, at the cost of needing an 80 GB GPU.
The Hacker News thread (2026-09-21) exploded from about 30 points when I first checked to 463 points as of 2026-10-06, clearing the bar this note originally recorded it failing, with the substantive use-case discussion (coding-agent verifiers, spam filtering, knowledge-cutoff concerns) now carrying far more weight than drive-by upvotes.
A browser demo on Hugging Face Spaces (Kev-4B and Kev-0.8B, no install) and an MLX serving path for Apple Silicon landed in the same window, and kev-4b shows 7,694 downloads as of 2026-12-12 (Hugging Face's rolling window, read as a dated figure and not a trend).
The two independent boards read the family far apart, and both readings are current as of 2026-12-12: on the [Decision Index](../decision-index/index.md) 0.4.1 board (383 configurations after the 2026-12-11 regeneration, every score unchanged from the 364-configuration board of 2026-12-04, the Full score now entirely private) Kev 27B ranks one hundred third at its unchanged 59.56 (ninety-fifth on the 2026-12-04 board and eighty-seventh on the 2026-11-21 board), having slid sixth of 117, then thirteenth, eighteenth, and twenty-fourth of 174 as the 0.3.x regenerations crowded the board before the 0.4 rebuild added more entrants, and it is no longer the highest-ranked checkpoint from this category's notes there apart from Jev itself (the AnyJev family's rows and the Decider 31B now sit above it), while on JevBench the same checkpoint reads mid-table on the re-based method-v1.8 scale (71.26, official #74 of 269 ranked systems, re-read 2026-12-12 on the v1.8.27 artifact, 378 roster rows with the official composite rank unchanged from the v1.8.20 through v1.8.25 reads and the thirty-seventh-by-capability reading of 78.94 standing dated 2026-12-04) after compositing at 5.8 on the frozen v1.6.1 snapshot that still scores kev-8b at 10.6 and kev-4b at 6.6, a spread across protocols worth reading before citing either number.
The 2026-11-29 re-read went through the board's v1.8.20 artifact (352 roster rows, 324 ranked, 269 of them open weights), whose per-row licence fields hold every Kev row Apache-2.0, list Kev-9B v2 with a complete run (capability 61.5) but unranked, and carry the first board rows built on Kev that its author did not train: Malkuth-2B and Malkuth-4B, a multilingual post-train from a third party (newfull5/malkuth, 5 stars, created 2026-09-24, served through Kev's own server with the evaluations pinned to a Kev revision), at 4.13 and 28.21 on the composite under CC-BY-NC-4.0 research-only weight licences (XNLI and RACE in their training mix), so the family's board record now has an ecosystem tail and its code licence does not travel to every post-train's weights.
What still carries the evidentiary weight: the README converts two independent third-party test sets, SemIf's 144 authored decisions and scienthoon's 900-ticket Jev calibration, and scores its models against those projects' own published live-Jev results.

## Strengths

- **Verifiability is designed in: the research log records pre-registered adopt criteria, a locked test read once, and a gap table that concedes every weakness (MMLU 0.74 versus Jev's 0.90, Brier 0.291 versus 0.211, confident errors 7.5% versus 3.7%).**
- API compatibility is the practical hook: point the TypeSafe SDK at `127.0.0.1` and code written against Jev runs locally.
- External test sets score well: on SemIf's decisions Kev-9B takes 0.917 against Jev's 0.965, and on scienthoon's tickets it wins routing 0.952 versus 0.897 while essentially tying tone (0.911 versus 0.914).
- `--init_from` delta fine-tunes are minutes, not hours, and one user's report on 836 support-tool decisions kept 0.83 on Kev's own eval while reaching 0.88 on the new domain.
- The limitations section names failure modes by number, including that fine-tuning erodes the base's date arithmetic (0.82 to 0.72 on deadline questions).

## Cautions

- Calibration is the gap that matters for threshold logic: on new-source data Kev-4B assigns at least 0.9 probability to a wrong answer on 8.2% of questions (7.5% for the 9B), so test on your own data before branching on confidence, and the third-party JevBench board lands the same punch independently (Kev-4B 59.7 overall with a 42.0 calibration axis against Jev's 74.4 on the v1.2 board, falling to 36.1 against Jev's 63.3 on the sealed v1.4 revision).
- Mac serving now runs through the shipped MLX backend (Kev-0.8B: 149 ms new state and 28 ms repeated through the prefix cache on an M5, a large recovery from the 779 ms PyTorch MPS path), but it is a different backbone execution than the CUDA fp32 path the evaluations use, so parity is claimed to bf16 rounding rather than proven end to end, and the Kev-27B Apple Silicon path is expected to need a 96-128 GB Mac and is unmeasured.
- Option order can flip answers despite question isolation, the small family trained mostly on 384-token states with fine-tunes reaching 7,552 tokens against its 8,192-token validated limit (only Kev-27B is validated at 65,536), and the single-threaded server has no authentication.
- Every comparison to Jev is self-run and admittedly uncontrolled, since nobody knows what Jev was trained on.

## Pricing

Free and open: Apache-2.0 code and weights on Hugging Face, no hosted tier and no paid plan.
The real cost is hardware and training spend if you reproduce the family; the author's logged budget was about $475 of a $500 overnight authorization on rented H100s.

## Compared to

- [Jev](../jev/index.md): the closed original keeps 32k-plus context and better calibration; choose kev when the API contract matters more than those two things and you want inspectable weights you can fine-tune.
- [Laya](../laya/index.md): the other multi-checkpoint open family; Laya is encoder-scale, multilingual, and routed, while kev is decoder-scale, English-focused, and drop-in compatible with the TypeSafe SDK.
- [Nimble](../nimble/index.md): the one-day recipe with a human-labeled external benchmark suite; choose kev for the maintained server, playground, and delta fine-tuning path, Nimble for the curation method.

## Bottom line

**Recommended for engineers who want the System One contract running on their own hardware with a real evaluation harness, and who will fit decision thresholds on their own data rather than trusting the shipped calibration.**
Not for low-latency Mac serving today, for long-context states on modest hardware (only the 27B is validated past 8k tokens, and it wants an 80 GB GPU), or for anyone who needs Jev-level calibration out of the box.
The disagreeable claim I will defend: the weights are the second-most valuable artifact here, and the pre-registered, locked-test research log is the first, because it is a higher evidentiary standard than the closed vendor it replicates, and the rest of this category should be judged against it.

## Changes

- 2026-09-21 - Created from the owner-prompted open-alternative scan; accepted below the 100-point HN bar on author standing, star traction, and the external-eval ecosystem.
- 2026-09-22 - Recorded the thread clearing the bar (454 points), the star and fork surge (4,766 and 259), the shipped MLX Apple Silicon path with its latency recovery, the Hugging Face Spaces browser demo, the JevBench third-party scores (Kev-4B 59.7), and refreshed kev-4b download counts.
- 2026-09-25 - Recorded the continuing traction surge (6,750 stars, 389 forks, kev-4b at about 6,100 downloads) and the JevBench v1.4 sealed-board re-scoring (Kev-4B 36.1 against Jev's 63.3).
- 2026-09-29 - Refreshed traction (7,732 stars, 480 forks, kev-4b at about 10,800 downloads, thread 462 points).
- 2026-10-02 - Recorded the family's growth and the Kev 1.0 release (2026-10-01, `v1.0` tags on every Hub repo pinning cards, suites, and serving code): Kev-9B v2 shipped 2026-09-30 and the new Kev-27B v2 flagship (full bf16 weights on Qwen3.8-27B, 65,536-token validated context, README-claimed within three points of Jev or ahead on 9 of 11 new-source categories, MMLU 0.90 matching Jev, an 80 GB GPU requirement); refreshed stars (8,196), forks (523), kev-4b downloads (about 14,100), and the release count to three.
- 2026-10-07 - Added the jaredpalmer/kev star history chart to the Status section.
- 2026-10-07 - Recorded the two-board disagreement: Kev 27B sixth of 112 on the Decision Index 0.3 board (58.78, the highest-ranked checkpoint from this category's notes there apart from Jev) against near-the-bottom composites for the whole family on JevBench's v1.6.1 scale (kev-27b 5.8, kev-8b 10.6, kev-4b 6.6); refreshed stars to about 8,600, forks to 567, kev-4b downloads to about 18,100, and the pushed date to 2026-10-06.
- 2026-10-12 - The Decision Index 0.3.1 regeneration (144 configurations) moved Kev 27B from sixth to seventeenth at its unchanged 58.78 as 27 systems entered above it; refreshed stars to 8,964, forks to 582, and the pushed date to 2026-10-11.
- 2026-10-13 - The 0.3.2 relabel and second same-day regeneration (149 configurations) moved Kev 27B from seventeenth to thirteenth at its unchanged 58.78; refreshed stars to 9,025, forks to 602, and the pushed date to 2026-10-12.
- 2026-10-15 - The Decision Index's 2026-10-14 regeneration (166 configurations) moved Kev 27B from thirteenth to eighteenth at its unchanged 58.78 as the new entrants above it kept entering; refreshed stars to 9,148, forks to 616, and the pushed date to 2026-10-14.
- 2026-10-18 - Volatile re-verification after the 2026-10-16 push (two training-code fixes, no new checkpoint or release): the Decision Index's 2026-10-16 regeneration (174 configurations) moved Kev 27B from eighteenth to twenty-fourth at its unchanged 58.78; refreshed forks to 625 and the pushed date to 2026-10-16.
- 2026-10-22 - The Decision Index's 0.4.1 rebuild (226 configurations, the Full score now entirely private) moved Kev 27B from twenty-fourth to forty-sixth at 59.56 as 52 new entrants crowded the board, and it no longer carries this category's highest non-Jev row (the AnyJev family's three rows and the Decider 31B passed it); refreshed forks to 640 and the pushed date to 2026-10-21.
- 2026-10-24 - Volatile re-verification after the 2026-10-22/23 pushes (fine-tune-side fixes, no new checkpoint or release): the Decision Index's same-day 0.4.1 regeneration (229 configurations) left Kev 27B forty-sixth at its unchanged 59.56; pushed date moved to 2026-10-23.
- 2026-10-27 - Out-of-rotation re-fetch at the drift signal: the board's 2026-10-26 regeneration (230 configurations) moved the unchanged 59.56 from forty-sixth to forty-seventh; the repository's pushed date moved to 2026-10-26 on branch activity with the default branch's newest commits still the 2026-10-22 fine-tune-side fixes and no new checkpoint or release; fetched and re-cited.
- 2026-10-31 - Out-of-rotation board re-fetch at the drift signal, both boards: the Decision Index's 2026-10-29 regeneration (248 configurations) crowd-shifted the unchanged 59.56 from forty-seventh to fifty-fifth, and JevBench's method-v1.8 re-basing moved the 27B from the frozen snapshot's 5.8 composite to mid-table (71.26, official #51 of 235 ranked systems, fetched 2026-10-31).
- 2026-11-05 - Volatile re-verification after the pushed-date move to 2026-11-03: branch activity, the default branch's newest commits still the 2026-10-22 fine-tune-side fixes, kev-1.0 (2026-10-01) still the latest release, and no new checkpoint; pushed date moved to 2026-11-03.
- 2026-11-07 - Out-of-rotation board re-fetch at the drift signal: the Decision Index's 2026-11-06 regeneration (275 configurations) crowd-shifted the unchanged 59.56 from fifty-fifth to sixty-second, and JevBench's 2026-11-07 read (page updated 2026-11-03) re-reads the 27B's method-v1.8 composite unchanged at 71.26, official #51 of the 235 ranked open-weights systems.
- 2026-11-11 - Volatile re-verification after the pushed_at move to 2026-11-10: branch activity, the default branch's newest commits still the 2026-10-22 fine-tune-side fixes, kev-1.0 (2026-10-01) still the latest release, and no new checkpoint; pushed date moved to 2026-11-10.
- 2026-11-13 - Out-of-rotation board re-fetch at the drift signal: the Decision Index's 2026-11-12 regeneration (301 configurations) crowd-shifted the unchanged 59.56 from sixty-second to seventy-fourth; the repository, releases, and JevBench reading re-read unchanged; fetched and re-cited.
- 2026-11-20 - Volatile re-verification after the pushed_at move to 2026-11-19: the default branch's newest commits moved past the 2026-10-22 fixes to the 2026-11-19 batch (a fine-tune-side JSONL LF-split fix, refusal-tolerant benchmark reports, and a Kev-27B-on-a-128-GB-Mac MLX report with transfer-v4 development notes toward v2 full weights and v1 LoRA parity), kev-1.0 (2026-10-01) still the latest release and no new checkpoint; pushed date moved to 2026-11-19.
- 2026-11-20 - Out-of-rotation board re-fetch at the drift signal: the Decision Index's 2026-11-19 regeneration (327 configurations) crowd-shifted the unchanged 59.56 from seventy-fourth to seventy-eighth; the 2026-11-19 commits, releases, and JevBench reading re-read unchanged; fetched and re-cited.
- 2026-11-22 - Volatile re-verification and out-of-rotation board re-fetch at the drift signal: the default branch gained one commit past the 2026-11-19 batch (2026-11-20, kev-deploy and kev-finetune pinning KEV_REF to a fixed revision, #292, no new checkpoint or release; pushed date moved to 2026-11-21), and the Decision Index's 2026-11-21 regeneration (346 configurations) crowd-shifted the unchanged 59.56 from seventy-eighth to eighty-seventh; fetched and re-cited.
- 2026-11-29 - Volatile re-verification after the pushed-date move to 2026-11-25 (two 2026-11-24 default-branch fixes past the #292 pin, leading whitespace preserved in array strings, #293, and incomplete playground questions kept editable, #295; no new checkpoint or release) and the JevBench re-read owed since 2026-11-25: the v1.8.20 artifact holds the 27B row unchanged (71.26, official #74 of 269) with every Kev row Apache-2.0 in its licence field, lists Kev-9B v2 unranked on a complete run, and carries the first board rows built on Kev that its author did not train (Malkuth-2B and Malkuth-4B, a third-party multilingual post-train at 4.13 and 28.21 under CC-BY-NC-4.0 research-only weight licences); the Decision Index re-read unchanged (generated 2026-11-21); forks refreshed to 699 and kev-4b downloads to 9,314.
- 2026-12-04 - Volatile re-verification after the pushed_at move to 2026-12-03 (no new checkpoint or release): five 2026-12-02 default-branch commits bound request preprocessing before admission (nesting past 32 levels and date facts past 128 dates refused, #264), build the one-hot target without np.eye (#270), fix the OneCycleLR startup for ten optimizer steps (#223), download dataset builders only into an owned directory (#268), and re-pin KEV_REF (#296), with the 2026-12-03 #299 pin on top; the Decision Index's the 2026-12-04 regeneration (364 configurations, GSM8K rebuilt and ForecastBench retired) crowd-shifted Kev 27B from eighty-seventh to ninety-fifth at its unchanged 59.56; JevBench's v1.8.24 artifact (371 roster rows, still 324 ranked) holds every ranked row at its composite and capability ranks unchanged from v1.8.20; forks re-read at 701 and kev-4b downloads at 8,156.

- 2026-12-09 - Volatile re-verification after the pushed_at move to 2026-12-08 (branch activity, the default branch's newest commit still the 2026-12-03 KEV_REF pin #299, no new checkpoint or release): kev-4b's Hugging Face rolling-window figure re-read at 7,879 (from 8,156).
- 2026-12-12 - Volatile re-verification after the pushed_at move to 2026-12-10 (no new checkpoint or release): two default-branch commits past the 2026-12-03 KEV_REF pin, compare's NLL-floor sensitivity moved to the paired cohort (#305, 2026-12-09) and kev-deploy and kev-finetune re-pinned to that revision (#307, 2026-12-10); the Decision Index's 2026-12-11 regeneration (383 configurations) crowd-shifted the unchanged 59.56 from ninety-fifth to one hundred third while Jev 1.14 crowd-shifted to ninety-fifth at its unchanged 60.24; JevBench re-read on the v1.8.27 artifact (378 roster rows) holding the 27B at official #74 of 269 at 71.26; forks re-read at 752 and kev-4b downloads at 7,694.

## See also

- [Jev](../jev/index.md) - the closed model whose System One API kev reimplements locally
- [Laya](../laya/index.md) - the other open-weights decision family, encoder-scale and multilingual
- [Nimble](../nimble/index.md) - the contrastive-curation recipe trained on Qwen3.5-9B
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - where the planner that sits above a decision layer gets chosen

## References

- https://github.com/jaredpalmer/kev - repository: Apache-2.0, created 2026-09-17, 9,148 stars as of 2026-10-15, 752 forks, pushed 2026-12-10 with the newest default-branch commits #305 (2026-12-09) and #307 (2026-12-10) past the 2026-12-03 KEV_REF pin (#299) and the five 2026-12-02 commits (#264, #270, #223, #268, #296) (GitHub API, as of 2026-12-12)
- https://github.com/jaredpalmer/kev/releases/tag/kev-1.0 - the Kev 1.0 family release (2026-10-01): four checkpoints, `v1.0` Hub tags, pinned weights revisions and validated-context table
- https://raw.githubusercontent.com/jaredpalmer/kev/main/README.md - the LoRA-plus-pointer-head architecture, question isolation, eval tables against Jev, serving and training limits
- https://raw.githubusercontent.com/jaredpalmer/kev/main/PLAN.md - the pre-registered research log: gap table to Jev, locked-test discipline, the $475-of-$500 budget
- https://news.ycombinator.com/item?id=49783999 - the launch thread (463 points as of 2026-10-06, from about 30 points a day earlier), its use-case confusion and bandwagon skepticism the critical signals
- https://huggingface.co/collections/jaredpalmer/kev-6aad9d0ea49f2589665e07cd - the weight collection; kev-4b created 2026-09-19, Apache-2.0, 7,694 downloads (Hugging Face API, as of 2026-12-12; 8,156 on 2026-12-04)
- https://benchmarkheaven.com/api/jevbench/v1.8.20 - the JevBench v1.8.20 artifact (fetched 2026-11-29): 352 roster rows and 324 ranked (269 open weights), the Kev 27B row at 71.26, the per-row licence fields for every Kev row, and the unranked Kev-9B v2 and Malkuth rows
- https://benchmarkheaven.com/api/jevbench/v1.8.24 - the board's artifact at that version (fetched 2026-12-04; v1.8.25, re-fetched 2026-12-05, holds the same 324 ranked rows at unchanged ranks; v1.8.27, re-fetched 2026-12-12, carries 378 roster rows, still 324 ranked with the 27B's official #74 composite rank unchanged): 371 roster rows, still 324 ranked (269 open weights, 55 API) with every ranked row's composite and capability ranks unchanged from v1.8.20, so the Kev 27B row holds its #74 of 269 at 71.26, the Malkuth rows stay at 4.13 and 28.21, and Kev-9B v2 stays unranked (unpriced)
- https://github.com/newfull5/malkuth - the third-party multilingual post-train on Kev behind the board's Malkuth rows: Apache-2.0 code, 5 stars, created 2026-09-24, served through Kev's server with its evaluations pinned to a Kev revision (GitHub API and README, as of 2026-11-29)
- https://github.com/TheoLeeCJ/SemIf-OpenJev - the independent 144-decision test set (4,677 stars; the /SemIf URL redirects here after the rename) whose live-Jev results kev converts and scores against
- https://github.com/scienthoon/jev-ood-calibration - the independent 900-ticket Jev calibration whose test set appears in kev's external evals
- https://archerhume.com/posts/jevs-architecture-unmasked - the architecture write-up kev credits for the design
- https://github.com/jaredpalmer - the author's profile grounding the Turborepo and Cognition standing
- https://huggingface.co/spaces/multimodalart/jev-decision-index/resolve/main/data/v03.json - the Decision Index 0.4.1 Full-score data behind the Kev 27B reading (one hundred third of 383 after the 2026-12-11 regeneration, generated 2026-12-11T01:49:24Z, every score unchanged including Kev 27B's 59.56 and Jev 1.14's 60.24 at ninety-fifth; fetched 2026-12-12; ninety-fifth of 364 after the 2026-12-04 regeneration with GSM8K rebuilt and ForecastBench retired, fetched 2026-12-04)
