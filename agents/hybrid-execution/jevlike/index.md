---
title: Jevlike
created: 2026-09-21
updated: 2026-12-27
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, hybrid-execution, structured-outputs, system-one-models, decision-models, open-weights]
readability: 3
audience_notes: >
  Engineers who read the Jev note and want to see what the community's one-day reverse-engineering actually is: how a one-pass option scorer is built, what its demos prove and do not, and what it costs to train your own.
  Assumes you know what attention and a softmax over options are, and ideally have read this category's Jev note.
---

Jevlike is the community's one-day reverse-engineering of the Jev decision contract: an MIT Python starter that trains a small model to return one probability per text option in a single forward pass, with no text generation anywhere.

**Jevlike matters less as a model than as evidence about the category: the Jev interface was copied in hours by one person with AI coding tools, so the moat, if TypeSafe has one, cannot be the interface.**

## What it is

An MIT repository by vinnylarouge, three commits all on 2026-09-16, whose trailers credit OpenAI Codex and Claude Fable 5.1 as co-authors, which makes the launch thread's "building in stealth for 2 hours" joke close to literal.
The mechanism is one option-attention head: each option becomes a query vector that attends over the context tokens, a shared dot product scores every option-context pair, and a softmax across options yields one probability per option in a single pass.
The default encoder learns byte embeddings from scratch (192 bytes of context, 32 per option by default), with an optional frozen Hugging Face encoder such as Qwen2.5-0.5B behind a small trained scorer head.
Training data is one JSON object per line (context, N options, correct index), and the CLI ships data generation, training, and an eval that prints top-1, top-3, expected calibration error, and a shuffled-context control.
A vision variant reuses the same head to score controller buttons from image patches: one 12-option table covering seven Doom buttons and five chess keys, with checkpoints checked into the repository.

## Status

Dormant since launch day by every number I can check, as of 2026-12-20.
Created and last pushed 2026-09-16, 1,351 stars as of 2026-10-07, 120 forks and seven open issues as of 2026-12-20, a single contributor, and no tags or releases to pin.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=vinnylarouge/jevlike&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=vinnylarouge/jevlike&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=vinnylarouge/jevlike&type=date&legend=top-left" />
</picture>

The Show HN thread ("Reverse-engineered Jev-like model", 2026-09-16) reached 169 points as of 2026-10-06.
The afterlife is elsewhere: Cua's CUA-S1 form-filling checkpoint documents that its option-attention head is adapted from jevlike, now with a formal `THIRD_PARTY_NOTICES.md` in the trycua/cua repository pinning jevlike commit 94f5fd1 (the Hugging Face card itself no longer carries the credit), so the code's real legacy is inside other projects rather than in this one, and the JevBench board ranks no jevlike checkpoint because the starter ships game demos rather than a served decision model.

## Strengths

- **The eval discipline is the right discipline for this category: calibration error and a shuffled-context control are printed by default, and the data guide warns about near-duplicate leakage across splits.**
- The expectations section is unusually self-critical: about 98% on synthetic menus, but only 26-29% on target-disjoint Wikispeedia next-click against roughly 8% for shuffled and random-encoder controls, followed by the plain admission "We did not show equal quality with Jev or reproduce TypeSafe's private training method."
- The demos disclose their own weakness: the chess checkpoint wins 4-0-46-0 against a random mover and loses 0-2-48 to Stockfish level 0, with the film's windows flagged as "selected for activity and not typical-play or competence claims."
- In the launch thread, a commenter credited the three-sentence README with explaining Jev better than TypeSafe's own announcement, which is a real documentation contribution.

## Cautions

- **The Doom film drew the thread's sharpest fire: one commenter called the side-by-side "a satire at best" because the two panels' results visibly differ, and another noted they "almost never agree on anything", so the demo argues speed, not correctness.**
- It is a starter, not a reproduction: the shipped game checkpoints are early ones, and nothing here claims Jev-level quality, only the same input-output deal.
- Effectively frozen: one day of commits, then silence, five open issues, no releases, so anyone building on it inherits an unmaintained tree.
- The 192-byte default context is tiny against Jev's advertised long-state budget; you can raise it, but the training recipes shown were not demonstrated at longer states.

## Pricing

Free and open: MIT-licensed code and in-repository checkpoints, no hosted service, no paid tier.
The cost is your own training run and whatever encoder you freeze behind the head.

## Compared to

- [Jev](../jev/index.md): the closed, hosted original with frontier-class claims and no third-party verification; jevlike is the inspectable but weaker bracket on the same contract.
- [Laya](../laya/index.md): the open-weights effort that kept compounding after launch day (trained checkpoints, a router, multilingual coverage); choose Laya for a working open decision model, jevlike to understand or train a minimal one.
- [CUA-S1](../cua-s1/index.md): the downstream project that lifted this repo's AttentionHead into form filling, which is the strongest evidence that the starter's value was architectural.

## Bottom line

**Recommended for engineers who want to read or train a minimal one-pass option scorer, and for anyone teaching themselves why this contract is cheap; not for production decisions.**
The disagreeable claim I will defend: jevlike's one-day existence refutes more of Jev's mystique than any benchmark could, because if the interface is trivial to copy, then everything that matters is data and calibration, which is exactly the part no clone has shown.
I would not route a real decision through this repo today, but I would make every Jev skeptic read its README.

## Changes

- 2026-09-21 - Created from the owner-prompted open-source alternatives sub-run.
- 2026-09-22 - Refreshed traction counts (1,243 stars, 110 forks, 168 thread points) and noted the repository remains frozen at launch day.
- 2026-10-07 - Added the vinnylarouge/jevlike star history chart to the Status section.
- 2026-10-17 - Full re-verification: all five references re-fetched and live (repository still frozen at 2026-09-16, launch thread still 169 points); the CUA-S1 credit re-grounded in trycua/cua's THIRD_PARTY_NOTICES.md, which pins the adapted primitives to jevlike commit 94f5fd1.
- 2026-10-22 - Rotation re-verification: all five references re-fetched and live, the repository still frozen at 2026-09-16 and the thread still 169 points; forks and open-issue counts refreshed.
- 2026-10-26 - Rotation re-verification: all five references re-fetched and live, the repository still frozen at 2026-09-16 with forks (121) and open issues (8) unchanged, the thread still 169 points, and trycua/cua's THIRD_PARTY_NOTICES.md still crediting the adapted jevlike primitives; nothing material moved.
- 2026-10-31 - Rotation re-verification: all five references re-fetched and live, the repository still frozen at 2026-09-16 with forks (121) and open issues (8) unchanged, the thread still 169 points, and trycua/cua's THIRD_PARTY_NOTICES.md still crediting the adapted primitives at commit 94f5fd1; nothing moved.
- 2026-11-08 - Rotation re-verification: all five references re-fetched and live, the repository still frozen at 2026-09-16 with forks (121) and open issues (8) unchanged, the thread still 169 points, and trycua/cua's THIRD_PARTY_NOTICES.md still crediting the adapted primitives at commit 94f5fd1; nothing moved.
- 2026-11-14 - Rotation re-verification: all five references re-fetched and live, the repository still frozen at 2026-09-16 with forks (121) and open issues (8) unchanged, the thread still 169 points, and trycua/cua's THIRD_PARTY_NOTICES.md still crediting the adapted primitives at commit 94f5fd1; nothing moved.
- 2026-11-21 - Rotation re-verification: all five references re-fetched and live, the repository still frozen at 2026-09-16 with forks at 122 and open issues down to seven, the thread still 169 points, and trycua/cua's THIRD_PARTY_NOTICES.md still crediting the adapted primitives at commit 94f5fd1; nothing else moved.

- 2026-12-09 - Rotation re-verification: all five references re-fetched and live, the repository still frozen at 2026-09-16 with forks at 120 (from 122) and open issues steady at seven, the thread still 169 points, and trycua/cua's THIRD_PARTY_NOTICES.md still crediting the adapted primitives at commit 94f5fd1; nothing else moved.

- 2026-12-14 - Rotation re-verification: all five references re-fetched and live, the repository still frozen at 2026-09-16 with forks at 120 and open issues steady at seven, the thread still 169 points, and trycua/cua's THIRD_PARTY_NOTICES.md still crediting the adapted primitives at commit 94f5fd1; nothing moved.

- 2026-12-20 - Rotation re-verification: all five references re-fetched and live, the repository still frozen at 2026-09-16 with forks at 120 and open issues steady at seven, the thread still 169 points, the commit trailers re-confirmed (OpenAI Codex and Claude Fable 5.1), and trycua/cua's THIRD_PARTY_NOTICES.md still crediting the adapted primitives at commit 94f5fd1 with the checkpoint card still carrying no credit; nothing moved.
- 2026-12-27 - Rotation re-verification: all five references re-fetched and live, the repository still frozen at 2026-09-16 with forks at 120 and open issues steady at seven, the thread still 169 points, and trycua/cua's THIRD_PARTY_NOTICES.md still crediting the adapted primitives at commit 94f5fd1; nothing moved.

## See also

- [Jev](../jev/index.md) - the closed System One model this project reverse-engineered a day after launch
- [CUA-S1](../cua-s1/index.md) - the open checkpoint that lifted jevlike's AttentionHead into form filling
- [Laya](../laya/index.md) - the open-weights rival that kept compounding where jevlike went quiet
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - where the text-generating model above a decision layer gets chosen

## References

- https://github.com/vinnylarouge/jevlike - repository: MIT, 1,351 stars as of 2026-10-07 (the chart is the live signal), 120 forks, created and last pushed 2026-09-16 (GitHub API, forks and push date as of 2026-12-27)
- https://raw.githubusercontent.com/vinnylarouge/jevlike/main/README.md - the option-attention architecture, data format, eval design, and the expectations section with the no-equal-quality admission (re-fetched 2026-12-20)
- https://news.ycombinator.com/item?id=49731282 - the 169-point launch thread (2026-09-16, re-read 2026-12-20), including the satire and panel-disagreement criticisms (fetched via the Algolia items API)
- https://raw.githubusercontent.com/vinnylarouge/jevlike/main/examples/doom/README.md - the vision variant: 12-option table, DAgger-before-PPO training order, early-checkpoint caveat (re-fetched 200, 2026-12-20)
- https://huggingface.co/cua-ai/cua-s1-forms - downstream adoption: the checkpoint card and its Cua-S1 docs (the credit now formalized in trycua/cua's libs/cua-s1/THIRD_PARTY_NOTICES.md, adapted material limited to byte-collation and attention-model primitives, pinned to jevlike commit 94f5fd1; both re-fetched 200, 2026-12-20)
