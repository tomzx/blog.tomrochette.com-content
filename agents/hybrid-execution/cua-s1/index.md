---
title: CUA-S1
created: 2026-09-20
updated: 2026-12-07
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, hybrid-execution, structured-outputs, computer-use, system-one-models, open-weights]
readability: 3
audience_notes: >
  Engineers who read the Jev launch and wondered whether the no-text-generation decision-model idea has an open-weights counterpart.
  Assumes you know what a classification head and calibrated probabilities are.
---

CUA-S1 is Cua's research family of small, specialist "System One" models for computer use, and its first checkpoint, cua-s1-forms, is a 706,048-parameter open-weights scorer that assigns one probability to fill, check, click, or skip for each form element without generating any text.

**This is the first open-weights take on the decision-model contract TypeSafe's Jev launched with: the same no-text-generation input/output deal, but 2.8 MB, MIT-licensed, and trained in public on synthetic forms data, which makes the category's core question, who can verify the numbers, suddenly answerable.**

## What it is

The model is a byte-level embedding plus a two-layer Transformer encoder (width 128, four heads) that scores each interface element independently: every candidate option (fill with one extracted document entity, check, click, skip) attends against the context tokens and softmaxes into one probability per option, in a single forward pass.
The option-attention head is lifted from the community jevlike project, the checkpoint metadata names a source file `jevform-best.pt`, and the Hugging Face README calls it "jev-like", so the lineage is explicit rather than implied.
Plain code, not the model, extracts `Label: value` entities, orders the chosen actions, and hands them to the Cua Driver for execution; planning stays with whatever general LLM you already run.
It lives inside the trycua/cua monorepo (MIT) as a source component, with weights published separately on Hugging Face under MIT.

## Status

Early research artifact, ten weeks old at this re-verification, and unusually candid about it.
The component README still describes a source-only release whose checkpoint table reads "weights not distributed", while the main README and the checkpoint metadata point at the `cua-ai/cua-s1-forms` weights created on Hugging Face on 2026-09-18, a documentation wrinkle worth knowing before you cite either.
The launch Show HN thread (2026-09-19) reached 95 points as of 2026-11-29, and the host repository shows 29,785 stars as of 2026-10-15 (pushes current to 2026-12-07; the cua-s1 component's changes since the 2026-10-20 client security fix are the 2026-11-13 dependency security bump (pillow 13.0.0 and soupsieve 4.1, three CVE fixes) and two 2026-11-20 dependency-security commits (an mcp bump to 1.30.0+ for GHSA-qx49-fqc8-xw99 and a python security sweep, no scoring change recorded), re-verified against the component's commit path on 2026-12-07, with the 2026-11-26 to 11-29 release wave around it (cua-spaces v0.41.14 through v0.41.30, cua-spacesd v0.18.0, cua-sdk v0.31.2 through v0.31.5, cua-driver-rs v0.63.0 through v0.68.0 and its nightly line, and bench v0.4.24 through v0.4.29) all Spaces, daemon, SDK, driver, and bench releases, then the 2026-11-30 to 12-07 waves (cua-spaces v0.41.31 through v0.41.60, cua-spacesd v0.18.1 then v0.19.0, cua-sdk through v0.31.16, cua-driver-rs through v0.73.3 plus its nightly line, and bench through v0.4.34) with one commit on the component's own path, a 2026-12-01 driver fix keeping window ids above 2^53 exact over MCP (#8942), and none since), though nearly all of that is the surrounding Cua computer-use project, created 2025-01-31, not the model.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=trycua/cua&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=trycua/cua&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=trycua/cua&type=date&legend=top-left" />
</picture>

The original headline numbers remain vendor-run and synthetic-only: 99.94% top-1 on a held-out 22,054-example synthetic split, ECE 0.000148, and 2,589 rows per second, all from the checkpoint's own metadata.
The Hugging Face model card was materially expanded on 2026-09-21: the checkpoint now ships as a safetensors pair (the loader rejects pickled files by design), a first real-world demo eval landed (100% top-1 over 196 decisions on three real forms and three real PDFs, plus a 37% shuffled-context control), and a zero-fine-tuning head-to-head against the hosted Jev API scored 99.7% for this model against 83.6% for Jev, with the card conceding Jev was never trained on this project's no-op labeling convention.
The repository no longer ships the original pickle checkpoint at all: it was removed (tracked as trycua/cua#3977, where loading the published .pt failed the loader's own format gate and unpickling is arbitrary code execution), the safetensors pair is the only supported format, and the card now warns against loading any .pt copy, with the component README's pinned-artifacts table carrying the removal note.
The family has since grown to four checkpoints: cua-s1-nano-0.1, an 855K-parameter from-scratch option-attention scorer for general element/action decisions, and a 4B line, cua-s1-4b-0.1 and cua-s1-4b-0.2, LoRA adapters on a frozen Qwen3.5-4B covering text and multimodal modalities, each trained with its own supervised stage and its own reinforcement-learning stage against live GUI environments.
The weight pins were refreshed on 2026-09-26 to revisions that add model cards and licenses, and the model card now discloses the forms checkpoint's own boundary: on 41 held-out decisions over out-of-catalogue forms it scored 29.3 percent, defaulting to high-confidence skips.
The first independent artifacts appeared the days after launch: three community quantizations on Hugging Face and a browser-demo Space built on the checkpoint, with card likes at 119 as of 2026-11-29.

## Strengths

- **The guarantee is architectural: with no token-by-token generation, a malformed action or a refusal string is not a failure mode, which is the same property Jev sells, now inspectable.**
- Open weights at 2.8 MB make the whole thing reproducible on a laptop: architecture, synthetic data generator, training code, and evaluation metrics ship in the same repository.
- Calibration is a first-class output (the checkpoint reports ECE, and the runtime separates accuracy, abstention, and wrong-action metrics), which is what threshold-based auto-accept logic needs.
- The safety boundary is designed rather than bolted on: dry-run by default, snapshot-bound element tokens, submission restricted to a single exactly-labeled Submit button, and PDF reads confined to configured roots.

## Cautions

- **The performance evidence is still vendor-run: synthetic-only at launch, now extended with a 196-decision real eval and a Jev head-to-head published on the model card itself, but no independent party has re-run any of it, and the model card still warns that specialist models overfit their evaluation distribution.**
- Scope was one profile at launch, form filling over `Label: value` documents, on a 706k-parameter model: the family's nano and 4B checkpoints now aim at general element/action decisions, but the independent evidence (the 29.3 percent out-of-catalogue form result) says the specialist-overfits warning still governs everything shipped so far.
- The Show HN thread's sharpest question, whether the Jev nod implies RLCD training, went unanswered, and "System One" is by the project's own admission an engineering analogy, not an architecture class.
- Hugging Face does not track downloads for the checkpoint and the API surface is days old, with the model card reserving the right to license future checkpoints separately for commercial production use.

## Pricing

Free and open where it exists today: MIT-licensed source code and MIT-licensed weights on Hugging Face, with no hosted service or paid tier.
The model card reserves the right to attach artifact-specific terms, including separate commercial licensing, to future checkpoints.

## Compared to

- [Jev](../jev/index.md): the closed, hosted, frontier-class version of the same contract with no public weights and no third-party verification; CUA-S1 is the toy-scale open bracket on the same idea, and together they frame the category's open-closed axis.
- [Outlines](../outlines/index.md): constrained decoding guarantees schema-valid text from a general model you serve; CUA-S1 instead removes text generation for one narrow decision class, at the cost of generality.
- [Instructor](../instructor/index.md): still the right layer when the decision needs semantic judgment or business rules an option scorer cannot express.

## Bottom line

**Recommended for computer-use and form-automation researchers who want to inspect, retrain, or benchmark a real decision-model checkpoint instead of trusting a launch post.**
Not for production form automation today: synthetic-only validation and a 706k-parameter scope make this a research artifact, not a dependency.
The disagreeable claim I will defend: a 706k-parameter model trained in public on synthetic data answers the "can't hallucinate" question more usefully than Jev's 1,981-point thread did, because everything here can be checked by anyone, and the category's winners will be decided by verifiability, not launch-day points.

## Changes

- 2026-09-20 - Created from the entrant scan after the 2026-09-19 Show HN launch.
- 2026-09-21 - Recorded the expanded Hugging Face model card: safetensors checkpoint format, a first real-world eval (196 decisions, 100% top-1, 37% shuffled-context control), and a head-to-head against hosted Jev (99.7% versus 83.6%); refreshed thread (89 points) and repository (about 25,300 stars) counts.
- 2026-09-22 - Recorded the first independent artifacts (three community quantizations and a browser-demo Space), and refreshed thread (92 points), repository (about 26,000 stars), and card (107 likes) counts.
- 2026-10-06 - Recorded the family's growth to four checkpoints (nano-0.1, an 855K from-scratch element/action scorer; the 4B-0.1 and 4B-0.2 LoRA line on Qwen3.5-4B with supervised plus RL stages), the 2026-09-26 pinned licensed weight revisions, and the model card's 29.3 percent out-of-catalogue form disclosure; refreshed the host repository count to about 28,200 stars.
- 2026-10-07 - Added the trycua/cua star history chart to the Status section.
- 2026-10-17 - Volatile re-verification after the host repository's pushes: recorded the removal of the legacy pickle checkpoint from the Hugging Face repository (trycua/cua#3977), leaving the safetensors pair as the only supported format; checkpoint metrics, thread standing (95 points), and card likes re-verified unchanged.
- 2026-10-25 - Rotation re-verification, every cited URL re-fetched and holding: the component README and model card unchanged (the same four checkpoints and framing, the first now named cua-s1-form-v0), the checkpoint metrics unchanged (top1 0.9994, ECE 0.000148, 2,589 rows per second), the thread at 95 points, card likes at 116, and SECURITY.md live; the host repository pushed 2026-10-25 with the cua-sdk-v0.9.0 and cua-spaces-v0.15.0 releases, neither touching the cua-s1 component.
- 2026-10-30 - Volatile re-verification after the host's pushes to 2026-10-30: the cua-s1 component is untouched since the 2026-10-20 client security fix, and the 2026-10-29 and 10-30 releases (cua-spaces-v0.18.0 and cua-spaces-v0.19.0) are Spaces-app releases that do not touch it.
- 2026-11-01 - Volatile re-verification after the host's pushes to 2026-11-01: the cua-s1 component remains untouched since the 2026-10-20 client security fix, and the 2026-10-30 cua-spaces releases v0.19.0 through v0.19.2 plus the 2026-11-01 cua-driver-rs nightly are Spaces and driver releases that do not touch it.
- 2026-11-05 - Volatile re-verification after the host's pushes to 2026-11-05: the cua-s1 component remains untouched since the 2026-10-20 client security fix, and the 2026-11-04 to 11-05 releases (cua-spaces v0.21.0 beta.3 and beta.5, the new cua-spacesd v0.11.0, the lume and cua-driver-rs nightlies) do not touch it.
- 2026-11-07 - Volatile re-verification after the host's pushes to 2026-11-07: the cua-s1 component remains untouched since the 2026-10-20 client security fix (verified against the component's commit path), and the 2026-11-05 to 11-07 releases (cua-spaces v0.22.0, cua-spacesd v0.12.4 and v0.12.5, cua-sdk v0.12.1, cua-driver-rs v0.41.1 and v0.41.2, plus the nightlies) are driver, Spaces, and SDK releases that do not touch it.
- 2026-11-08 - Volatile re-verification after the host's pushes to 2026-11-08: the cua-s1 component remains untouched since the 2026-10-20 client security fix (re-verified against the component's commit path), and the 2026-11-07 and 11-08 releases (cua-spaces v0.22.2 and v0.22.3, cua-spacesd v0.12.6 and v0.12.7, cua-driver-rs v0.43.2, plus the nightly) are Spaces and driver releases that do not touch it.
- 2026-11-11 - Volatile re-verification after the host's pushes to 2026-11-11: the cua-s1 component remains untouched since the 2026-10-20 client security fix (re-verified against the component's commit path), and the 2026-11-09 to 11-11 release wave (cua-spaces v0.26.0 through v0.33.3, cua-spacesd v0.12.8 through v0.15.2, cua-sdk v0.16.0 through v0.24.0, cua-driver-rs v0.44.0 through v0.47.8, and a bench v0.4.x line) is Spaces, daemon, SDK, driver, and bench releases that do not touch it.
- 2026-11-13 - Volatile re-verification after the host's pushes to 2026-11-13: the cua-s1 component remains untouched since the 2026-10-20 client security fix (re-verified against the component's commit path), and the 2026-11-12 to 11-13 release wave (cua-spaces v0.34.0 through v0.36.5, cua-spacesd v0.15.3 through v0.16.1, cua-sdk v0.25.2 through v0.27.2, cua-driver-rs v0.47.17 through v0.49.1, bench v0.4.2 and v0.4.3, lume v0.7.1 and v0.7.2, and a sandbox v0.10.2) is Spaces, daemon, SDK, driver, bench, VM, and sandbox releases that do not touch it.
- 2026-11-14 - Volatile re-verification after the host's pushes to 2026-11-14: the cua-s1 component's first change since the 2026-10-20 client security fix landed 2026-11-13, a dependency security bump (pillow 13.0.0 and soupsieve 4.1, three CVE fixes, no scoring change recorded), and the 2026-11-13 to 11-14 release wave (cua-spaces v0.36.4 through v0.36.12, cua-spacesd v0.16.1, cua-sdk v0.27.4, cua-driver-rs v0.49.8 and v0.49.9 prereleases, plus a nightly) is Spaces, daemon, SDK, and driver releases that do not otherwise touch it.
- 2026-11-15 - Volatile re-verification after the host's pushes to 2026-11-15: the cua-s1 component remains untouched since the 2026-11-13 dependency security bump (re-verified against the component's commit path), and the 2026-11-14 to 11-15 release wave (cua-spaces v0.36.13 through v0.36.18, cua-driver-rs v0.49.10 and v0.49.11 plus the v0.51.0 through v0.51.4 line, cua-sdk v0.27.5, bench v0.4.5 through v0.4.7, and nightlies) is Spaces, driver, SDK, and bench releases that do not touch it.
- 2026-11-18 - Volatile re-verification after the host's pushes to 2026-11-18: the cua-s1 component remains untouched since the 2026-11-13 dependency security bump (re-verified against the component's commit path), and the 2026-11-16 to 11-18 release wave (cua-spaces v0.36.20 through v0.36.27 and the v0.37.0-v0.38.8 line, cua-sdk v0.28.0 through v0.28.2, cua-driver-rs v0.52.3 through v0.53.0 plus a nightly, and bench v0.4.10) is Spaces, driver, SDK, and bench releases that do not touch it.
- 2026-11-20 - Volatile re-verification after the host's pushes to 2026-11-20: the cua-s1 component remains untouched since the 2026-11-13 dependency security bump (re-verified against the component's commit path), and the 2026-11-18 to 11-20 release wave (cua-spaces v0.38.10 through v0.39.2, cua-spacesd v0.16.2 through v0.16.6, cua-sdk v0.28.3 through v0.29.0, cua-driver-rs v0.53.1 through v0.55.0 plus a nightly, and bench v0.4.11 and v0.4.12) is Spaces, daemon, SDK, driver, and bench releases that do not touch it.
- 2026-11-21 - Volatile re-verification after the host's pushes to 2026-11-21: two dependency-security commits landed on the component 2026-11-20 (an mcp bump to 1.30.0+ for GHSA-qx49-fqc8-xw99 and a python security sweep, no scoring change recorded, re-verified against the component's commit path), and the 2026-11-21 releases (cua-spaces v0.40.1 and v0.40.2, cua-sdk v0.30.1 and v0.31.0, cua-driver-rs v0.56.2 and v0.56.3) are Spaces, SDK, and driver releases that do not otherwise touch it.
- 2026-11-22 - Volatile re-verification after the host's pushes to 2026-11-22: the cua-s1 component remains untouched since the two 2026-11-20 dependency-security commits (re-verified against the component's commit path), and the 2026-11-21 to 11-22 releases (cua-spaces v0.41.0 through v0.41.3, cua-spacesd v0.17.4, cua-driver-rs v0.56.4 through the v0.57.0 prerelease plus its nightly line, cua-sdk re-reading v0.30.1 and v0.31.0, and bench v0.4.17 through v0.4.19) are Spaces, daemon, driver, SDK, and bench releases that do not touch it.
- 2026-11-29 - Rotation re-verification, every cited URL re-fetched and live (the component README, model card, and SECURITY.md read through their raw paths after GitHub's HTML pages answered a scripted fetch with 429): the component README and model card unchanged (the same four checkpoints, the safetensors-only rule, and the 29.3 percent out-of-catalogue form result), the checkpoint metrics unchanged, the thread re-read at 95 points and card likes at 119, the cua-s1 component untouched since the two 2026-11-20 dependency-security commits (re-verified against its commit path), and the 2026-11-26 to 11-29 release wave (cua-spaces v0.41.14 through v0.41.30, cua-spacesd v0.18.0, cua-sdk v0.31.2 through v0.31.5, cua-driver-rs v0.63.0 through v0.68.0 plus its nightly line, and bench v0.4.24 through v0.4.29) Spaces, daemon, SDK, driver, and bench releases that do not touch it; the stale "days old" opening corrected to the family's ten weeks.
- 2026-12-02 - Volatile re-verification after the 2026-11-30 to 12-02 pushes and releases (no cua-s1 model release): the wave ran to cua-spaces v0.41.48, cua-spacesd v0.18.1, cua-sdk v0.31.11, cua-driver-rs v0.71.1 (plus its v0.71.2 nightly), and bench v0.4.33, all Spaces, daemon, SDK, driver, and bench releases, with one commit on the component's own path, a 2026-12-01 driver fix keeping window ids above 2^53 exact over MCP (#8942); pushed date moved to 2026-12-02.
- 2026-12-04 - Volatile re-verification after the 2026-12-03 to 12-04 pushes and releases (no cua-s1 model release): the wave ran to cua-spaces v0.41.53, cua-spacesd v0.19.0, cua-sdk v0.31.13, cua-driver-rs v0.73.0 (3 features and 17 fixes, one printing an OpenCode V2 MCP config, #9095, plus its v0.73.1 nightly), and bench v0.4.34, all Spaces, daemon, SDK, driver, and bench releases, with no commit on the component's own path since the 2026-12-01 window-id fix (#8942) across 74 commits on main since 2026-12-02; the model card's likes unchanged at 119 and the launch thread at 95 points; pushed date moved to 2026-12-04.
- 2026-12-05 - Volatile re-verification after the 2026-12-04 to 12-05 pushes and releases (no cua-s1 model release): the wave ran from cua-spaces v0.41.54 to v0.41.59 and cua-sdk v0.31.14 to v0.31.16, with cua-driver-rs v0.73.1 published (#9198) past the v0.73.0 read, on fixes keeping a container Space's files across stop and start with a `files: keep | discard` choice (#9195), launching apps with the user's environment rather than the driver's (#9196), a fork of a memory checkpoint keeping the source's mounts (#9202), nftables support asked of the engine host once rather than on every create (#9216), and Cua Spaces for macOS bundling Cua Driver 0.73.1 (#9207) and cua 0.31.15 then 0.31.16 (#9212, #9220); pushed date moved to 2026-12-05.
- 2026-12-07 - Volatile re-verification after the 2026-12-05 to 12-07 pushes and releases (no cua-s1 model release and no commit on the component's path since the 2026-12-01 window-id fix): cua-driver-rs v0.73.2 (2026-12-07, capture approvals read from the account home rather than HOME, #9238) and v0.73.3 (2026-12-07, the macOS capture consent read bounded so `get_window_state` cannot hang, #9143) with its v0.73.2-nightly.20261206 and v0.73.4-nightly.20261207 builds, and cua-spaces v0.41.60 (2026-12-07) bundling Driver 0.73.3 (#9243), all driver and Spaces releases; pushed date moved to 2026-12-07.

## See also

- [Jev](../jev/index.md) - the closed System One model whose decision contract this open-weights checkpoint mirrors
- [Outlines](../outlines/index.md) - the self-hosted constrained-decoding path to output guarantees
- [Instructor](../instructor/index.md) - the validate-and-retry layer for decisions that still need generated text
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - where the planning model that pairs with a decision model gets chosen

## References

- https://github.com/trycua/cua - host repository: 29,785 stars, MIT, created 2025-01-31, CUA-S1 announced in the main README (GitHub API, as of 2026-10-15; re-fetched 2026-12-05 with pushes current to 2026-12-05, the cua-s1 component's changes since the 2026-10-20 client security fix being the 2026-11-13 pillow and soupsieve CVE bump and two 2026-11-20 dependency-security commits (mcp for GHSA-qx49-fqc8-xw99 plus a python security sweep), and the 2026-11-26 to 11-29 cua-spaces, cua-spacesd, cua-sdk, cua-driver-rs, and bench releases not otherwise touching it)
- https://github.com/trycua/cua/tree/main/libs/cua-s1 - component README: the four-checkpoint family (forms, nano-0.1, 4B-0.1/0.2), pinned licensed revisions, safety boundary, MCP server caveats (re-fetched 2026-11-29 through its raw path)
- https://github.com/trycua/cua/blob/main/libs/cua-s1/MODEL_CARD.md - model card: tinyx byte-level encoder, option-attention head, the 29.3 percent out-of-catalogue form result, synthetic-only evaluation, licensing caveat (re-fetched 2026-11-29 through its raw path)
- https://huggingface.co/cua-ai/cua-s1-forms - weights: MIT, created 2026-09-18, 706,048 parameters, 119 likes as of 2026-11-29, downloads not tracked, safetensors-only since the pickle checkpoint was removed (trycua/cua#3977; card and removal note re-fetched 2026-10-17)
- https://huggingface.co/cua-ai/cua-s1-forms/raw/main/cua-s1-forms.json - checkpoint config and best-validation metrics (top1 0.9994, ECE 0.000148, 2,589 rows/s, source checkpoint jevform-best.pt)
- https://news.ycombinator.com/item?id=49767564 - the Show HN thread (95 points as of 2026-11-29, 5 top-level comments, 2026-09-19), including the unanswered RLCD question
- https://github.com/trycua/cua/blob/main/libs/cua-s1/SECURITY.md - deployment threat model and least-privilege guidance (re-fetched 2026-11-29 through its raw path)
