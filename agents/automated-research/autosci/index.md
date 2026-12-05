---
title: AutoSci
created: 2026-10-11
updated: 2026-12-05
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, research-wiki, memory, multi-harness, open-source]
readability: 3
audience_notes: >
  Engineers comparing full-lifecycle research agents and looking for ones that run on their own harness, including OpenCode.
  Assumes you know what a research wiki and an MCP server are.
---

AutoSci is a memory-centric research agent that runs the full scientific lifecycle (reading, thinking, experimenting, writing, evolving) around a linked research wiki whose memory persists across projects, shipped as skills on Claude Code with official Codex and OpenCode preview branches.

**It is the idea-to-paper sub-family's first member shipping an OpenCode adaptation and the first built around a compounding cross-project memory (SciMem) rather than a per-run pipeline, which makes it the natural comparison point for Kapso's campaign hub and the category's OpenCode-native research platform.**

## What it is

A bilingual English-and-Chinese skills-and-Python platform (github.com/PKU-DAIR/AutoSci, MIT, internal beta; the repository moved from the skyllwt personal account into the PKU-DAIR organization in October 2026) described in the May 2026 paper "AutoSci: A Memory-Centric Agentic System for the Full Scientific Research Lifecycle" (arXiv 2605.31468, 19 listed authors led by Weitong Qian, with Bin Cui, the DAIR lab's head, as senior author).
Four modules carry the loop: SciMem (schema-governed research memory splitting long-term knowledge from project memory), SciFlow, SciDAG, and SciEvolve.
The main branch is the stable Claude Code version; autosci-codex and autosci-opencode are official preview adaptations, and the paper's full system is frozen on the paper branch (tag arxiv-v1).
The OpenCode build turns papers and notes into a linked wiki, with an llm-review MCP server for writing review and confirmation gates before destructive actions, experiment execution, and external communication.
The README traces the project to an earlier OmegaWiki prototype and invokes Karpathy's LLM-wiki vision.

## Status

Active and beta: 1,698 stars as of 2026-10-11, 214 forks, created 2026-04-09, last pushed 2026-11-22 (a further WeChat-group QR refresh), with the README carrying a 30-plus-skill roster and a September 28 `/hiera-experiment` guided method-iteration skill (proposal, review, and run of method variants against an existing experiment, candidate history under `runs/hiera/`), as of 2026-12-05.
The repository now lives under the PKU-DAIR organization, the Peking University Data and Intelligence Research lab whose senior author Bin Cui leads it; the old skyllwt URLs redirect and the README still points at them.
Since the note's creation the README also grew a works-produced section listing three papers generated end to end with the platform (Triton GPU-kernel optimization, PTM-aware degrader target nomination for biomedical drug discovery, and an LLM attitude-ratings study).
No GitHub releases and no relevant Hacker News threads surfaced this run; the README calls the project an internal beta guided by community feedback.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=PKU-DAIR/AutoSci&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=PKU-DAIR/AutoSci&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=PKU-DAIR/AutoSci&type=date&legend=top-left" />
</picture>

## Strengths

- Memory that compounds across projects is the design difference: SciMem's long-term knowledge memory outlives any single run, the same bet Kapso makes with its knowledge hub.
- The only idea-to-paper member shipping an OpenCode adaptation, alongside the stable Claude Code build and a Codex preview.
- Confirmation gates are explicit: destructive actions, experiment execution, and external communication hold for the human.
- The paper is public with the full system frozen as a tag, so the claims stay checkable against the exact code that produced them.

## Cautions

- Internal beta by the README's own badge: expect churn between the branches, and the OpenCode preview is the thinnest of the three.
- The writing reviewer is an LLM (llm-review over MCP), so quality gates inherit the model's judgment rather than any external oracle.
- Daily arXiv ingestion is recommendation-only with no unattended writeback, a boundary the OpenCode notes restate.
- No releases, no independent evaluation, and a Hacker News footprint of zero for this run's search; 1,698 stars arrived without visible technical discussion.

## Pricing

Free and open source under MIT; there is no paid tier, so pricing does not apply.
Costs are your own model access and optional retrieval APIs (the OpenCode notes name Semantic Scholar).

## Compared to

- [Kapso](../kapso/index.md): the other memory-across-runs member; Kapso prices lessons with evidence against evaluators, AutoSci governs a wiki with schemas and an LLM reviewer.
- [AutoResearchClaw](../autoresearchclaw/index.md): the stage-pipeline rival with citation verification; AutoSci trades the stage count for the persistent wiki and multi-harness builds.
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md): the keep-or-revert loop AutoSci's evolve module echoes at project scale rather than single-script scale.

## Bottom line

**Recommended for engineers who want the full lifecycle on their own harness, OpenCode included, with memory that survives the project, and for readers tracking whether wiki-centric memory beats per-run pipelines.**
Not for anyone needing a stable release: all three builds are beta, and the OpenCode preview is newest.

## Changes

- 2026-10-11 - Created.
- 2026-10-25 - Volatile re-verification: recorded the repository's October transfer from the skyllwt personal account into the PKU-DAIR organization (Bin Cui's Peking University DAIR lab), the October 21 push, the chart's move to the canonical PKU-DAIR path, and the README's new works-produced section with three sample papers.
- 2026-11-05 - Reworded the internal-beta sentence (banned-term cleanup); the October 30 WeChat QR push remains the repository's newest main commit.
- 2026-11-20 - Rotation re-verification: all references re-fetched and live, with the push unchanged at November 13, and recorded the README's 30-plus-skill roster and the September 28 `/hiera-experiment` guided method-iteration skill (proposal, review, and run of method variants against an existing experiment, candidate history under `runs/hiera/`).
- 2026-12-05 - Rotation re-verification: all seven references re-fetched and live, with the push still the November 22 WeChat QR refresh, no release, the README's internal-beta badge and 30-command roster unchanged, and the Hacker News search returning only other projects' threads; the works-produced titles read from the README's table.

## See also

- [Kapso](../kapso/index.md) - the other cross-project memory design in the category
- [AutoResearchClaw](../autoresearchclaw/index.md) - the stage-pipeline idea-to-paper rival
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md) - the keep-or-revert loop at single-run scale
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/PKU-DAIR/AutoSci - repository (the skyllwt/AutoSci URL redirects here), MIT license, 1,698 stars, last push 2026-10-30 (as of 2026-10-30; fetched 200, 2026-11-20 and 2026-12-05)
- https://api.github.com/repos/PKU-DAIR/AutoSci - pushed_at 2026-11-22 grounding the status line, the November 22 WeChat QR docs commit (#100) following the November 13 (#99) and October 30 ones, with no GitHub release (fetched 200, 2026-11-14, 2026-11-20, 2026-12-03 and 2026-12-05)
- https://api.github.com/orgs/PKU-DAIR - the organization: Data and Intelligence Research (DAIR) Lab at Peking University, email bin.cui@pku.edu.cn (fetched 200, 2026-10-25, 2026-11-20 and 2026-12-05)
- https://raw.githubusercontent.com/PKU-DAIR/AutoSci/main/README.md - branch layout, SciMem/SciFlow/SciDAG/SciEvolve, internal-beta status, OmegaWiki origin, paper link, the works-produced table, and the 30-plus-skill roster with the `/hiera-experiment` skill (fetched 200, 2026-10-25, 2026-11-20 and 2026-12-05)
- https://arxiv.org/abs/2605.31468 - the paper: authors and the four-module memory-centric design (fetched 200 via the arXiv API, 2026-10-11, 2026-11-20 and 2026-12-05)
- https://raw.githubusercontent.com/PKU-DAIR/AutoSci/autosci-opencode/README.md - the OpenCode build: wiki, llm-review MCP, confirmation gates, boundaries (fetched 200, 2026-10-11, 2026-11-20 and 2026-12-05)
- https://hn.algolia.com/api/v1/search?query=AutoSci - the search returning no threads for this project (fetched 200, 2026-10-11, 2026-11-20 and 2026-12-05)
