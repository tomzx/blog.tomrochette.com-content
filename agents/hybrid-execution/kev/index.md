---
title: Kev
created: 2026-09-21
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, hybrid-execution, structured-outputs, system-one-models, decision-models, open-weights, fine-tuning, llm=deepseek-v4.1-flash]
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

**Active.**
Created 2026-09-17 and pushed 2026-12-30 on branch activity.
PRs still landing, the latest #327 (2026-12-30).
Latest release kev-1.0, published 2026-10-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=jaredpalmer/kev&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=jaredpalmer/kev&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=jaredpalmer/kev&type=date&legend=top-left" />
</picture>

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
- 2026-12-13 - Out-of-rotation board re-fetch at the coordinator handoff, both boards: the Decision Index's 2026-12-12 regeneration (384 configurations, generated 11:17 UTC) crowd-shifted the unchanged 59.56 from one hundred third to one hundred fourth while Jev 1.14 crowd-shifted to ninety-sixth at its unchanged 60.24, and JevBench's v1.8.30 artifact (380 roster rows, 325 ranked) holds the 27B at official #74 of 269 at 71.26 with the Malkuth rows at 4.13 and 28.21 and Kev-9B v2 still unranked; fetched and re-cited.
- 2026-12-17 - Rotation re-verification, every cited URL re-fetched and live (the one non-200 in the 36-URL sweep was the laya note's star-history chart 403ing in the shared burst, the digest's throttling pattern): the repository re-read unchanged (pushed 2026-12-13 still the head date, kev-1.0 (2026-10-01) still the latest release, no new checkpoint); kev-4b's Hugging Face rolling-window figure re-read at 8,293 (from 8,250); the Decision Index re-read unchanged (still generated 2026-12-12T11:17:10Z, 384 configurations, Kev 27B one hundred and fourth at its unchanged 59.56); the JevBench re-read moved to the v1.8.32 artifact (the same-draw addendum opening Pool Epoch 2, roster 380 and 325 ranked unchanged, the source note stating Pool Epoch 1 scores, costs and ranks unchanged) holding the 27B at 71.26, official #74 of 269, with its capability reading standing at 78.94 and a sealed-v1.6-pool measurement in the artifact's Pool Epoch 2 twelve-top-20 batch (2026-10-07).
- 2026-12-15 - Volatile re-verification after the pushed-date move to 2026-12-13 (no new checkpoint or release): one default-branch commit past the 2026-12-10 #307, kev-deploy and kev-finetune pinning KEV_REF to 63cb7e5 on locked dependency security fixes (#308, #309, 2026-12-13); kev-4b's Hugging Face rolling-window figure re-read at 8,250 (from 7,694); the JevBench re-read moved to the v1.8.31 artifact (a same-draw addendum on v1.8.30, a new cost pool epoch e2 with no new systems and no method change) holding the 27B at 71.26, official #74 of 269; the Decision Index re-read unchanged (the 2026-12-12 regeneration still the newest board at 384 configurations, Kev 27B one hundred and fourth at its unchanged 59.56).
- 2026-12-19 - Volatile re-verification after the pushed_at move to 2026-12-18 (no new checkpoint or release): two default-branch commits past the 2026-12-13 #309, serve bounding HTTP request bodies with a 413 before JSON parsing or tokenization (#312, 2026-12-17) and kev-deploy and kev-finetune pinning KEV_REF to that revision (#313, 2026-12-18); kev-4b's Hugging Face rolling-window figure re-read at 8,408 (from 8,293); the JevBench re-read moved to the v1.8.33 artifact (another same-draw addendum on v1.8.32, a new pool epoch, no new systems and no method change) holding the 27B at 71.26, official #74 of 269, with the Malkuth rows still at 4.13 and 28.21 and Kev-9B v2 unranked; the Decision Index re-read unchanged (still the 2026-12-12 regeneration, 384 configurations, one hundred and fourth at its unchanged 59.56).
- 2026-12-22 - Volatile re-verification after the pushed_at move to 2026-12-21 (no new checkpoint or release): five default-branch commits past the 2026-12-18 #313, serve bounding async admission and keeping tokenization off the event loop (#316, 2026-12-20), kev-deploy and kev-finetune pinning KEV_REF to 7d9d34f (#317), the same scripts forwarding KEV_MAX_PENDING_ADMISSIONS and KEV_MAX_BODY_BYTES to the container (#318), a docs commit linking the Hugging Face Jobs recipe (#314), and rounds using the panel's scored cohort and drop_ids for versus references (#319, 2026-12-21); the JevBench re-read moved to the v1.8.34 artifact, a same-draw addendum on v1.8.33 (empty new_keys, method_change false, a new pool epoch), confirming the 27B row from the artifact's own data at 71.26, official #74 of 269 ranked open-weights systems, with the Malkuth rows still at 4.13 and 28.21 and Kev-9B v2 unranked.
- 2026-12-23 - Volatile re-verification after the pushed_at move to 2026-12-23 (no new checkpoint or release): branch activity with the default branch head still the 2026-12-22 #323 (kev-deploy and kev-finetune pinning KEV_REF to 4f35de8), the JevBench citation moves to the v1.8.62 artifact (a same-draw addendum, pool epoch e2, the roster at 380 rows and 325 ranked unchanged) still holding the 27B at 71.26, official #74 of 269 ranked open-weights systems, and the Decision Index re-read at the 2026-12-21 regeneration (407 configurations) crowd-shifting the 27B to one hundred and fourteenth at its unchanged 59.56.
- 2026-12-25 - Volatile re-verification after the pushed_at move to 2026-12-24 (no new checkpoint or release): three default-branch commits past the 2026-12-22 #323, serve failing unclaimed queued work and skipping CUDA graph captures on shutdown (#321), kev-deploy and kev-finetune pinning KEV_REF to c91ca1a (#324), and the shutdown-capture claim point documented (#325); the JevBench citation moves to the v1.8.79 artifact (a same-draw addendum chain, pool epochs 1 and 2, the roster at 380 rows and 325 ranked unchanged) still holding the 27B at 71.26, official #74 of 269 ranked open-weights systems; fetched and re-cited.
- 2026-12-31 - Rotation re-verification, every cited URL re-fetched and live, folded with the volatile pass: the pushed-date move to 2026-12-30 on #327 (kev-finetune's convert_data.py keeping object states and ignoring a byte order mark) past the 2026-12-25 #326 KEV_REF re-pin to 80a7055, no new checkpoint or release; fetched and re-cited.
- 2027-01-01 - Out-of-rotation board re-fetch at the coordinator handoff: the Decision Index's 2026-12-31 regeneration (443 configurations, generated 2026-12-31T02:12:48Z) crowd-shifted the unchanged 59.56 from one hundred fourteenth to one hundred thirty-second, and the rows above it re-read (the Decider 31B eighty-first, the Valen 1.5 27B eighty-sixth, and the AnyJev lm6q row sixty-fourth above, with the AnyJev family's other two rows now below); fetched and re-cited.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Jev](../jev/index.md) - the closed model whose System One API kev reimplements locally
- [Laya](../laya/index.md) - the other open-weights decision family, encoder-scale and multilingual
- [Nimble](../nimble/index.md) - the contrastive-curation recipe trained on Qwen3.5-9B
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - where the planner that sits above a decision layer gets chosen

## References

- https://github.com/jaredpalmer/kev - repository: Apache-2.0, created 2026-09-17, pushed 2026-12-30 with the newest default-branch commit #327 (GitHub API, as of 2026-12-31)
- https://github.com/jaredpalmer/kev/releases/tag/kev-1.0 - the Kev 1.0 family release (2026-10-01): four checkpoints, `v1.0` Hub tags, pinned weights revisions and validated-context table
- https://raw.githubusercontent.com/jaredpalmer/kev/main/README.md - the LoRA-plus-pointer-head architecture, question isolation, eval tables against Jev, serving and training limits
- https://raw.githubusercontent.com/jaredpalmer/kev/main/PLAN.md - the pre-registered research log: gap table to Jev, locked-test discipline, the $475-of-$500 budget
- https://huggingface.co/collections/jaredpalmer/kev-6aad9d0ea49f2589665e07cd - the weight collection holding the four checkpoints; kev-4b created 2026-09-19, Apache-2.0 (Hugging Face API, as of 2026-12-19)
- https://github.com/TheoLeeCJ/SemIf-OpenJev - the independent 144-decision test set (4,677 stars; the /SemIf URL redirects here after the rename) whose live-Jev results kev converts and scores against
- https://github.com/scienthoon/jev-ood-calibration - the independent 900-ticket Jev calibration whose test set appears in kev's external evals
- https://archerhume.com/posts/jevs-architecture-unmasked - the architecture write-up kev credits for the design
- https://github.com/jaredpalmer - the author's profile grounding the Turborepo and Cognition standing
