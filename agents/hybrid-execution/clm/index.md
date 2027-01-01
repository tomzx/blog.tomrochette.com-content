---
title: CLM
created: 2026-10-11
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, hybrid-execution, structured-outputs, system-one-models, decision-models, contrastive-learning, open-weights]
readability: 3
audience_notes: >
  Engineers who followed the Jev wave and want to know whether a non-LoRA architecture, a contrastive state-action encoder instead of a fine-tuned decoder, changes the accuracy-versus-speed trade.
  Assumes you know what an embedding encoder and a contrastive objective are, and have read this category's Jev note.
---

CLM is an Apache-2.0 System One decision model from Contrastive-LM that answers Choice, Noul, and Score questions over a TypeSafe-compatible API by scoring states against actions in embedding space, an 8B Qwen3 encoder plus a 75 MB reference head trained with a contrastive objective rather than a decision fine-tune.

**CLM is the wave's first architectural dissent: every other open entrant fine-tunes a decoder to read options, while CLM pretrains state-action agreement over 60 million pairs, and the two independent scoreboards answer that dissent with the lowest scores in the category.**

## What it is

The repository serves CLM-8B behind a TypeSafe-compatible API: a vLLM-served Qwen3-8B pooling encoder (states truncate at 2,048 tokens by default) plus a 75 MB reference head loaded by `clm-serve`, installed as `pip install contrastive-lm`.
The README reports pretraining on 60M Nemotron question-answer pairs, mid-training on 30M synthetic hard negatives, and post-training on 1M agentic trajectories, with states and actions disaggregated so their embeddings cache and reuse independently.
The shipped checkpoint is CLM-v0.1-8B on Hugging Face (Apache-2.0, created 2026-09-21), and the project claims Jev-parity on computer-use, gaming, and tool-calling tasks at up to 9x lower latency, plus a verifier state of the art from lightweight fine-tuning: 87.6 percent on Terminal-Bench 2.1 and 81.6 percent on DeepSWE (all self-run, as of 2026-10-11).

## Status

Active and star-heavy, with the boards unmoved by it, as of 2027-01-01.
The repository was created 2026-09-23 and pushed 2026-11-28, when the default branch gained two commits after seven weeks quiet: `clm.finetune(trainset, valset=None, ...)`, a one-call head fine-tuning API with the same trainer behind a `clm-finetune` command, and a worked BANKING77 fine-tuning example, so the heads are now trainable from the installed package rather than a clone; 2,959 stars as of 2026-10-11, and the checkpoint shows 612 downloads and 753 likes as of 2027-01-01 (627 and 754 on 2026-12-25, the rolling window drifting down; the like count is the second-highest in this category after Laya's model card) (Hugging Face and GitHub APIs).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Contrastive-LM/CLM&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Contrastive-LM/CLM&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Contrastive-LM/CLM&type=date&legend=top-left" />
</picture>

The two independent scoreboards rank it last or nearly last: JevBench's composite scores CLM-8B at 0.0 (intelligence axis 0.1, measured 2026-10-02 on the runner's protocol; the live method-v1.8 board, re-fetched 2026-11-24 through 2027-01-01 across the v1.8.24 through v1.8.99 same-draw addendum chain (pool epochs 1 and 2), still reads the same 0.00 at the floor of the composite table, official #265 of the 269 ranked open-weights rows with four zero-composite rows below it), and the Decision Index 0.4.1 board (edition 0.4, regenerated 2026-12-31, 443 configurations, the Full score now entirely private) scores CLM-v0.1-8B at its unchanged 6.49, rank 435 of 443, against Jev 1.14's 60.24.
The third-party local-jev-bench suite (84 engines since its 2026-12-07..14 expansion) now measures CLM on all ten of its sets at a mean 33.7 percent, last, and Ollaya's /search enumeration still scores clm:8b at 0.357 on typed decisions (the redesigned home page no longer carrying the accuracy table this citation previously used).
I read the gap between the GitHub traction and the scoreboard readings as the note's central fact: the architecture argument is winning attention while the measured decisions are not winning comparisons.

## Strengths

- The architecture is genuinely different: contrastive state-action scoring with cached, reusable embeddings is cheaper to serve at scale than a decoder forward pass per question, and it is the only entrant here whose training story is not LoRA-plus-pointer on a Qwen or Gemma base.
- The verifier results, if they reproduce, would be a category first: 87.6 percent on Terminal-Bench 2.1 as a fine-tuned verifier targets the agent-verification use this category's models keep being proposed for.
- Everything needed to run it ships: weights, server, fine-tuning tutorial, and a Discord, with the TypeSafe-compatible surface preserving drop-in code.

## Cautions

- **The scoreboard evidence is uniformly negative so far: JevBench 0.0, Decision Index 6.49 (rank 399 of 407), and last-place local-jev-bench accuracy (a mean 33.7 percent across its ten sets) are the only third-party readings, and none of the README's parity or verifier claims has been independently reproduced.**
- The default 2,048-token state limit is the shortest in the category against Jev's advertised 32k-plus, and raising it means raising the encoder's vLLM memory too.
- The training data recipe (Nemotron pairs, synthetic hard negatives, agentic trajectories) is described but not released, so the parity claims cannot be audited.
- The 760-like checkpoint shows a community watching rather than a community shipping: I found no downstream integrations beyond Ollaya's packaging.

## Pricing

Free and open: Apache-2.0 code and weights, no hosted service and no paid tier.
The cost is the vLLM deployment of the 8B encoder and your own GPU.

## Compared to

- [Jev](../jev/index.md): the closed original whose parity CLM claims and whose 60.24 Decision Index score CLM's 6.49 sits against; choose Jev for measured accuracy today.
- [Kev](../kev/index.md): the decoder-based replica family with the strongest eval discipline; Kev's boards disagree about it, but they do not zero it.
- [Winnow](../winnow/index.md): the other community-scale challenger on different weights, which third-party readings place in the top group rather than the bottom.

## Bottom line

**Recommended for researchers who want to test whether the contrastive architecture can be closed-loop trained into competitiveness, not for anyone choosing a decision engine by score.**
Not for production typed decisions today: the only independent readings place it at or near the bottom of the category.
The disagreeable claim I will defend: CLM's traction is a lesson about this category's audiences, the architecture story travels faster than the scoreboard row, and a reader who ships on stars rather than boards will meet the same gap Ollaya's own table already shows.

## Changes

- 2026-10-11 - Created from the entrant scan (awesome-jev cross-check), accepted on standing (2,959 stars, 760-like checkpoint) with the boards' near-zero readings recorded as the governing caution.
- 2026-10-11 - Added the star history chart.
- 2026-10-15 - The Decision Index citation moved from the stale 0.3.1 label to the current 0.3.2 board at the unchanged 6.24, now rank 154 of 166, with JevBench's 0.0 composite row unchanged.
- 2026-10-18 - Rotation re-verification: every cited URL re-fetched; the Decision Index's 2026-10-16 regeneration (174 configurations) moved the unchanged 6.24 from rank 154 to 162, JevBench's v1.6.1 rows re-confirmed (composite 0.0, intelligence 0.1), and the checkpoint's counts refreshed to 4,915 downloads and 780 likes.
- 2026-10-22 - The Decision Index's edition-0.4 rebuild (226 configurations, the Full score now entirely private) rescored CLM-v0.1-8B to 6.49, rank 218 of 226, against Jev 1.14's 60.24; the still-last-or-nearly-last standing is unchanged.
- 2026-10-26 - Rotation re-verification, every cited URL re-fetched and live: the Decision Index's same-day regeneration grew the 0.4.1 board to 229 configurations and moved the unchanged 6.49 from rank 218 to 221, JevBench's v1.6.1 aggregate re-fetched with the CLM row unchanged (composite 0.0, intelligence axis 0.1), and the checkpoint's counts refreshed to 4,913 downloads and 786 likes; the repository pushed date (2026-10-05) and local-jev-bench's least-accurate reading re-confirmed unchanged.
- 2026-10-27 - Out-of-rotation re-fetch at the drift signal: the board's 2026-10-26 regeneration (230 configurations) moved the unchanged 6.49 from rank 221 to 222, and the JevBench aggregate re-fetched with the CLM row unchanged (composite 0.0, intelligence axis 0.1); fetched and re-cited.
- 2026-10-31 - Out-of-rotation board re-fetch at the drift signal, both boards: the Decision Index's 2026-10-29 regeneration (248 configurations) moved the unchanged 6.49 to rank 240 of 248, and JevBench's method-v1.8 re-basing left the CLM-8B row at the board floor (composite 0.00, official #231 of the 231 ranked rows) with the frozen aggregate row unchanged on its re-fetch.
- 2026-11-07 - Rotation re-verification, every cited URL re-fetched and holding: the repository unchanged (pushed 2026-10-05), the README's contrastive recipe and verifier claims unchanged, the checkpoint counts refreshed to 1,523 downloads and 791 likes (Hugging Face's rolling window swinging down from 4,913), the JevBench frozen v1.6.1 aggregate re-fetched with the CLM row unchanged (composite 0.0, intelligence axis 0.1), the live method-v1.8 board (page updated 2026-11-03) still reading the same 0.00 at the composite floor (last among the 235 ranked open-weights rows), the Decision Index's 2026-11-06 regeneration (275 configurations) moving the unchanged 6.49 to rank 267, local-jev-bench's measured rows unchanged (39, 41, and 20 percent on its three scored sets), and Ollaya's clm:8b row unchanged at 0.357.
- 2026-11-13 - Rotation re-verification, every cited URL re-fetched and holding: the repository unchanged (pushed 2026-10-05), the checkpoint counts refreshed to 1,092 downloads and 794 likes (window drift both ways, no trend read), the JevBench frozen v1.6.1 aggregate re-fetched with the CLM row unchanged, the live method-v1.8 board still reading the same 0.00 at the composite floor, the Decision Index's 2026-11-12 regeneration (301 configurations) moving the unchanged 6.49 to rank 293, local-jev-bench's measured rows unchanged, and Ollaya's clm:8b row unchanged at 0.357.
- 2026-11-20 - Rotation re-verification, every cited URL re-fetched and holding: the repository unchanged (pushed 2026-10-05), the checkpoint counts refreshed to 986 downloads and 795 likes (window drift both ways, no trend read), the JevBench frozen v1.6.1 aggregate re-fetched with the CLM row unchanged (composite at the floor, intelligence axis 0.1), the live method-v1.8 board still reading the same 0.00 at the composite floor, the Decision Index's 2026-11-19 regeneration (327 configurations) moving the unchanged 6.49 to rank 319, local-jev-bench's measured rows unchanged, and Ollaya's clm:8b row unchanged at 0.357.
- 2026-11-22 - Out-of-rotation board re-fetch at the drift signal: the Decision Index's 2026-11-21 regeneration (346 configurations) moved the unchanged 6.49 from rank 319 to 338; fetched and re-cited.
- 2026-11-29 - Volatile re-verification after the pushed-date move to 2026-11-28: the default branch's first commits since 2026-10-05 added `clm.finetune(trainset, valset=None, ...)`, a one-call head fine-tuning API sharing its trainer with the `clm-finetune` command, and a worked BANKING77 fine-tuning example (examples/banking77); pushed date moved to 2026-11-28.
- 2026-12-04 - Out-of-rotation board re-fetch at the coordinator handoff, both boards: the Decision Index's 2026-12-04 regeneration (364 configurations) moved the unchanged 6.49 from rank 338 of 346 to 356 of 364, and JevBench's v1.8.24 artifact (371 roster rows, 324 ranked) re-reads the CLM-8B row unchanged at the composite floor, official #265 of 269 ranked open-weights rows; fetched and re-cited.
- 2026-12-11 - Rotation re-verification, every cited URL re-fetched and live: the Decision Index's 2026-12-11 regeneration (383 configurations) moved the unchanged 6.49 from rank 356 of 364 to 375 of 383, JevBench's v1.8.24 artifact re-read with the CLM-8B row unchanged at the composite floor (0.00, official #265 of 269 ranked open-weights rows), and the checkpoint counts refreshed to 777 downloads and 750 likes (window drift, no trend read); fetched and re-cited.
- 2026-12-13 - Out-of-rotation board re-fetch at the coordinator handoff, both boards: the Decision Index's 2026-12-12 regeneration (384 configurations, generated 11:17 UTC) moved the unchanged 6.49 from rank 375 of 383 to 376 of 384, and JevBench's v1.8.30 artifact (380 roster rows, 325 ranked) re-reads the CLM-8B row unchanged at the composite floor (0.00, capability 20.08), official #265 of the 269 ranked open-weights rows with four zero-composite rows below it, the Status's "last among the 269" phrasing corrected; fetched and re-cited.
- 2026-12-19 - Rotation re-verification, every cited URL re-fetched and live: the repository unchanged (pushed 2026-11-28), the checkpoint counts refreshed to 665 downloads and 755 likes (window drift with the like count up five, no trend read), the JevBench re-read moved to the v1.8.33 artifact (a same-draw addendum on v1.8.32, a new pool epoch, no new systems and no method change) holding the CLM-8B row unchanged at the composite floor (0.00, official #265 of the 269 ranked open-weights rows), and the Decision Index re-read unchanged (still the 2026-12-12 regeneration, 384 configurations, CLM-v0.1-8B 376th at its unchanged 6.49); fetched and re-cited.
- 2026-12-25 - Rotation re-verification, every cited URL re-fetched and live: the repository unchanged (pushed 2026-11-28), the checkpoint counts re-read at 627 downloads and 754 likes (665 and 755 on 2026-12-19, window drift down), JevBench's re-read extended to the v1.8.79 same-draw addendum chain holding the CLM-8B row unchanged at the composite floor (0.00, official #265 of the 269 ranked open-weights rows), the Decision Index's 2026-12-21 regeneration (407 configurations) moving the unchanged 6.49 from rank 376 of 384 to 399 of 407, the third-party local-jev-bench suite re-read with CLM now measured on all ten sets at a mean 33.7 percent, last (the suite at 84 engines since its 2026-12-07..14 pass), and the Ollaya citation re-pointed from the redesigned home page to the /search enumeration with the clm:8b row confirmed at 0.357; fetched and re-cited.
- 2027-01-01 - Rotation re-verification, every cited URL re-fetched and live: the repository unchanged (pushed 2026-11-28), the checkpoint counts re-read at 612 downloads and 753 likes (627 and 754 on 2026-12-25, window drift down), the JevBench re-read extended along the same-draw addendum chain to the v1.8.99 artifact (pool epochs 1 and 2, no new systems and no method change) holding the CLM-8B row unchanged at the composite floor (0.00, official #265 of the 269 ranked open-weights rows), the Decision Index's 2026-12-31 regeneration (443 configurations) moving the unchanged 6.49 from rank 399 of 407 to 435 of 443, and local-jev-bench's ten-set reading (mean 33.7 percent, last) plus Ollaya's clm:8b row at 0.357 re-confirmed unchanged (the /search enumeration grown to thirty-one entries); fetched and re-cited.

## See also

- [Jev](../jev/index.md) - the closed contract CLM claims parity with and the boards measure it against
- [Kev](../kev/index.md) - the decoder-side replica family with the eval discipline CLM's claims still lack
- [Winnow](../winnow/index.md) - the community challenger the third-party benches place at the top instead
- [Ollaya](../ollaya/index.md) - the runtime whose packaged clm:8b carries the parity table's least flattering row
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/Contrastive-LM/CLM - repository: Apache-2.0, the contrastive recipe, the vLLM-plus-head architecture, the Terminal-Bench 2.1 and DeepSWE claims (GitHub API and README, as of 2026-10-11; re-fetched 2026-11-29 with the pushed date moved to 2026-11-28 on the `clm.finetune` and BANKING77 example commits)
- https://huggingface.co/Contrastive-LM/CLM-v0.1-8B - the checkpoint: Apache-2.0, created 2026-09-21, 612 downloads and 753 likes (Hugging Face API, as of 2027-01-01, the rolling-window count down from 627)
- https://huggingface.co/spaces/multimodalart/jev-decision-index/resolve/main/data/v03.json - the Decision Index 0.4.1 board scoring CLM-v0.1-8B at 6.49, rank 435 of 443, against Jev 1.14's 60.24 (regenerated 2026-12-31, fetched 2027-01-01; 399th of 407 on the 2026-12-21 regeneration)
- https://benchmarkheaven.com/api/jevbench/v1.6.1 - the JevBench aggregate scoring CLM-8B at 0.0 composite, intelligence axis 0.1, measured 2026-10-02 (re-fetched 2026-11-24, the served snapshot and the CLM row unchanged; the live method-v1.8 board, page updated 2026-11-22, reads the same 0.00 at the composite floor, official #265 of 269)
- https://benchmarkheaven.com/api/jevbench/v1.8.24 - the board's v1.8.24 artifact (fetched 2026-12-04; re-read 2026-12-11 on v1.8.24, 2026-12-13 on the v1.8.30 artifact, 2026-12-19 on the v1.8.33 same-draw addendum, 2026-12-25 on the v1.8.79 same-draw addendum chain, and 2027-01-01 on the v1.8.99 artifact the chain continued through (pool epochs 1 and 2), the CLM row unchanged): the CLM-8B row unchanged at the composite floor (0.00, capability 20.08), official #265 of the 269 ranked open-weights rows, its per-row licence field reading Apache-2.0 for the code and the CLM-v0.1-8B head with the Qwen3-8B encoder on Apache-2.0
- https://raw.githubusercontent.com/tak-bro/local-jev-bench/HEAD/README.md - the third-party Apple Silicon suite, CLM now measured on all ten of its sets at a mean 33.7 percent, last (re-fetched 2027-01-01, the ten-set reading and the last-place mean unchanged; the suite at 84 engines on its 2026-12-07..14 pass)
- https://ollaya.dev/search - Ollaya's packaged clm:8b at 0.357 on typed decisions, the runtime's least flattering row for the model (the redesigned home page dropped the accuracy table the citation previously used, so per the 2026-12-19 ruling the citation re-points to the /search enumeration; re-fetched 2027-01-01, the row unchanged at 0.357 with the enumeration grown to thirty-one entries)
