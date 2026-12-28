---
title: AutoSci
created: 2026-10-11
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, research-wiki, memory, multi-harness, open-source]
readability: 3
audience_notes: >
  Engineers comparing full-lifecycle research agents and looking for ones that run on their own harness or through a hosted research space.
  Assumes you know what a research wiki is.
---

AutoSci is a memory-centric research agent from Peking University's DAIR lab that runs the full scientific lifecycle (reading, thinking, experimenting, writing, evolving) around a linked research wiki whose memory persists across projects, delivered as a hosted research space with the paper's MIT-licensed skill suite as the open-source core.

**It is the idea-to-paper sub-family's first member built around a compounding cross-project memory (SciMem) rather than a per-run pipeline, which makes it the natural comparison point for Kapso's campaign hub, and the member that shipped the category's first OpenCode adaptation and then removed it from the repository two months later.**

## What it is

A bilingual English-and-Chinese platform (github.com/PKU-DAIR/AutoSci, MIT; the repository moved from the skyllwt personal account into the PKU-DAIR organization in October 2026) described in the May 2026 paper "AutoSci: A Memory-Centric Agentic System for the Full Scientific Research Lifecycle" (arXiv 2605.31468, 19 listed authors led by Weitong Qian, with Bin Cui, the DAIR lab's head, as senior author).
Four modules carry the loop: SciMem (schema-governed research memory splitting long-term knowledge from project memory), SciFlow, SciDAG, and SciEvolve.
A December 2026 restructure rewrote main into the portal-facing README, with paper (also the arxiv-v1 tag) carrying the paper's full system; the autosci-codex and autosci-opencode preview branches were removed on December 9 and their refs were back by 2026-12-18 at July 12 and September 28 heads that predate the removal, so the OpenCode build this note originally profiled (wiki generation, an llm-review MCP server, confirmation gates before destructive actions) is reachable again as a stale ref, its branch README fetched live on 2026-12-18 and 2026-12-28, with no work on either preview past those heads.
The hosted web platform at autosci.pkudair.site is a cloud personal research agent with a persistent research space, a Research Tree view of a project's branching directions, live LaTeX and PDF preview, and remote compute integration (your own lab servers and Slurm clusters), and it brings Claude Code, Codex, Kimi Code, and Antigravity subscriptions straight into the space on macOS, Windows, and Linux.
The paper-branch README traces the project to an earlier OmegaWiki prototype, and it carries the works-produced table, the internal-beta badge, and a 28-entry skills table, with the September 28 `/hiera-experiment` guided method-iteration skill no longer listed.

## Status

Active and beta: 1,698 stars as of 2026-10-11, 214 forks, created 2026-04-09, last pushed 2026-12-14 (the Feishu group QR code restored to its previous image, #106, the newest commit on main, after #105 refreshed it and removed the WeChat group QR; before it, a pull request and a discussion event with no commit behind them, and the December 9 documentation commit at 09:06 UTC, which removed the scheduled daily-arXiv workflow from main, so scheduled ingestion lives in the paper build's /daily-arxiv skill rather than the repository's automation), with one open issue and pull request by the repository API as of 2026-12-12.
The first release arrived on December 9, 2026: v1.5.0, published 07:30 UTC as the version described in the paper, with the arxiv-v1 tag pointing at the same commit and the release notes describing the agent as running on Claude Code.
The December restructure cut the branch list to main and paper (branches API, read 2026-12-09), removing the codex and opencode previews, and rewrote the main README around the hosted platform, with GitHub Discussions and Feishu and WeChat user groups added alongside.
The branch list re-read on 2026-12-18 shows seven branches: the codex and opencode preview refs back at July 12 and September 28 heads, beside Morrow-Yang-patch-1 (a December 12 README update), dev-dcy-biology, and hiera-opencode-dev; the push stays at the December 14 Feishu QR restore (#106) and v1.5.0 the latest release.
The paper-branch README still lists the works-produced table with three papers generated end to end (Triton GPU-kernel optimization, PTM-aware degrader target nomination for biomedical drug discovery, and an LLM attitude-ratings study), and still badges the project an internal beta.
No relevant Hacker News threads surfaced this run: the story search's hits are other projects (AutoScientists, AutoScientist, Carl, AWS autoscaling), none this project.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=PKU-DAIR/AutoSci&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=PKU-DAIR/AutoSci&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=PKU-DAIR/AutoSci&type=date&legend=top-left" />
</picture>

## Strengths

- Memory that compounds across projects is the design difference: SciMem's long-term knowledge memory outlives any single run, the same bet Kapso makes with its knowledge hub.
- The paper is public and its exact version stays frozen: the arxiv-v1 tag and the v1.5.0 release are the same commit, so the paper's claims remain checkable against the code that produced them.
- The hosted platform bridges harnesses: four coding-agent subscriptions (Claude Code, Codex, Kimi Code, Antigravity) work inside one research space, against your own lab servers and Slurm clusters.
- Human gates remain in the loop: the `/research` orchestrator runs with human gates, `/exp-eval`'s verdict gate has an independent review LLM auto-update the linked idea's status and graph edges, and `/reset` is destructive cleanup bounded by scope.

## Cautions

- The multi-harness bet narrowed in December 2026 and has not un-narrowed: the Codex and OpenCode preview refs returned without work past their July and September heads, so the maintained open-source route is Claude Code (or the paper-branch code), and the hosted platform side is closed-source.
- The review layer is an LLM: cross-model review runs a second LLM (any OpenAI-compatible API) as the independent reviewer for ideas, experiments, and drafts, so quality gates inherit a model's judgment rather than any external oracle.
- Daily arXiv ingestion is recommendation-only by default: inform mode just notifies, and auto-ingest into the wiki requires an explicit `--mode auto-ingest` flag.
- Internal beta by the badge, no independent evaluation surfaced, and platform pricing unpublished (as of 2026-12-09): 1,698 stars arrived without visible technical discussion, and the hosted side's terms are not on its README or portal pages.

## Pricing

The open-source skill suite is free under MIT.
The hosted web platform's pricing is not published on the pages fetched this run (as of 2026-12-09); costs are your own model subscriptions and compute, plus whatever the platform charges once it prices.

## Compared to

- [Kapso](../kapso/index.md): the other memory-across-runs member; Kapso prices lessons with evidence against evaluators, AutoSci governs a wiki with schemas and an LLM reviewer.
- [AutoResearchClaw](../autoresearchclaw/index.md): the stage-pipeline rival with citation verification; AutoSci trades the stage count for the persistent wiki and the hosted space.
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md): the keep-or-revert loop AutoSci's evolve module echoes at project scale rather than single-script scale.

## Bottom line

**Recommended for engineers who want the full lifecycle with memory that survives the project, whether through the hosted research space or the paper's open-source build on Claude Code.**
Not for anyone needing a self-hosted multi-harness release: the preview branches returned only as stale refs, and the platform side is closed.

## Changes

- 2026-10-11 - Created.
- 2026-10-25 - Volatile re-verification: recorded the repository's October transfer from the skyllwt personal account into the PKU-DAIR organization (Bin Cui's Peking University DAIR lab), the October 21 push, the chart's move to the canonical PKU-DAIR path, and the README's new works-produced section with three sample papers.
- 2026-11-05 - Reworded the internal-beta sentence (banned-term cleanup); the October 30 WeChat QR push remains the repository's newest main commit.
- 2026-11-20 - Rotation re-verification: all references re-fetched and live, with the push unchanged at November 13, and recorded the README's 30-plus-skill roster and the September 28 `/hiera-experiment` guided method-iteration skill (proposal, review, and run of method variants against an existing experiment, candidate history under `runs/hiera/`).
- 2026-12-05 - Rotation re-verification: all seven references re-fetched and live, with the push still the November 22 WeChat QR refresh, no release, the README's internal-beta badge and 30-command roster unchanged, and the Hacker News search returning only other projects' threads; the works-produced titles read from the README's table.
- 2026-12-09 - Recorded the December restructure: the autosci-codex and autosci-opencode preview branches were removed (the branches API now lists only main and paper), so the OpenCode adaptation this note originally covered no longer exists in the repository, and the llm-review MCP confirmation-gate description died with it; the main README was rewritten around the new hosted web platform (autosci.pkudair.site, with docs and research pages, a persistent research space, a Research Tree, live LaTeX and PDF preview, remote compute, and Claude Code, Codex, Kimi Code, and Antigravity subscriptions brought in); the first release v1.5.0 published December 9 as the paper version on the arxiv-v1 tag; the works-produced table, internal-beta badge, and a 28-entry skills roster (without the September `/hiera-experiment` skill) re-sourced to the paper-branch README; and the dead OpenCode-README citation replaced by the branches and release APIs and the platform and documentation pages.
- 2026-12-12 - Recorded the December 9 documentation commit at 09:06 UTC removing the scheduled daily-arXiv workflow from main, the December 12 pushed_at traced to a pull request and a discussion event with no commit behind them, and the open count re-read at one.
- 2026-12-16 - Volatile re-verification: the push unchanged at the December 14 Feishu QR commit (#106) and v1.5.0 still the latest release, so the Status reading stands.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live, with the push unchanged at the December 14 Feishu QR commit (#106), v1.5.0 still the latest release, and the Hacker News search still returning only other projects' threads; the December 9 branch-removal reading expired, the branches API listing seven branches again with the autosci-codex and autosci-opencode refs back at heads predating the removal (July 12 and September 28) beside Morrow-Yang-patch-1, dev-dcy-biology, and hiera-opencode-dev, so the What-it-is, Status, caution, and bottom-line readings moved to the stale-ref state with the restored OpenCode README fetched live.

- 2026-12-28 - Rotation re-verification: every cited URL re-fetched and live (the four api.github.com references re-read through the authenticated API), the push unchanged at the December 14 Feishu QR commit (#106), v1.5.0 still the latest release, the seven-branch list unchanged with the codex and opencode preview refs at their July 12 and September 28 heads (re-read from the commits API), and the platform pages still up.

## See also

- [Kapso](../kapso/index.md) - the other cross-project memory design in the category
- [AutoResearchClaw](../autoresearchclaw/index.md) - the stage-pipeline idea-to-paper rival
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md) - the keep-or-revert loop at single-run scale
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/PKU-DAIR/AutoSci - repository (the skyllwt/AutoSci URL redirects here), MIT license, 1,698 stars, last push 2026-10-30 (as of 2026-10-30; fetched 200, 2026-11-20, 2026-12-05 and 2026-12-09, 2026-12-28)
- https://api.github.com/repos/PKU-DAIR/AutoSci - pushed_at 2026-12-08 (the README BibTeX and community-group commits), zero open issues, license MIT, and the repository state behind the 2026-12-09 status line (fetched 200 through the GitHub API, 2026-11-14, 2026-11-20, 2026-12-03, 2026-12-05 and 2026-12-09, 2026-12-28)
- https://api.github.com/repos/PKU-DAIR/AutoSci/branches - the branch list: main and paper only at the 2026-12-09 read, seven branches at the 2026-12-18 re-read with the autosci-codex and autosci-opencode refs back at July 12 and September 28 heads beside Morrow-Yang-patch-1, dev-dcy-biology, and hiera-opencode-dev (fetched 200, 2026-12-09 and 2026-12-18, 2026-12-28)
- https://api.github.com/repos/PKU-DAIR/AutoSci/releases/latest - v1.5.0, published 07:30 UTC December 9, 2026, the paper version with the arxiv-v1 tag at the same commit, its notes naming SciMem, SciFlow, SciDAG, and SciEvolve and Claude Code as the runtime (fetched 200, 2026-12-09, 2026-12-28)
- https://api.github.com/orgs/PKU-DAIR - the organization: Data and Intelligence Research (DAIR) Lab at Peking University, email bin.cui@pku.edu.cn (fetched 200, 2026-10-25, 2026-11-20, 2026-12-05 and 2026-12-09, 2026-12-28)
- https://raw.githubusercontent.com/PKU-DAIR/AutoSci/main/README.md - the rewritten portal-facing README: the platform table, the four-subscription line, the feedback channels (issues for public bugs, the private in-platform button for unpublished material), the Feishu and WeChat QR groups, and the citation BibTeX (fetched 200, 2026-10-25, 2026-11-20, 2026-12-05 and 2026-12-09, 2026-12-28)
- https://raw.githubusercontent.com/PKU-DAIR/AutoSci/paper/README.md - the open-source project's README: the internal-beta badge, the works-produced table, the 28-entry skills table with `/research` human gates, `/exp-eval`'s verdict gate, and `/reset`'s scoped cleanup, the `/daily-arxiv` inform and auto-ingest modes, the cross-model review line, and the OmegaWiki origin (fetched 200, 2026-12-09, 2026-12-28)
- https://raw.githubusercontent.com/PKU-DAIR/AutoSci/autosci-opencode/README.md - the restored OpenCode-build README, with the llm-review MCP server and the confirmation gates back on disk (fetched 200, 2026-12-18, 2026-12-28)
- https://autosci.pkudair.site - the hosted research space (fetched 200, 2026-12-09, 2026-12-28)
- https://docs.autosci.pkudair.site - the platform documentation site (fetched 200, 2026-12-09, 2026-12-28)
- https://arxiv.org/abs/2605.31468 - the paper: authors and the four-module memory-centric design (fetched 200 via the arXiv API, 2026-10-11, 2026-11-20 and 2026-12-05; the abs page fetched 200, 2026-12-09, 2026-12-28)
- https://hn.algolia.com/api/v1/search?query=AutoSci - the search returning no threads for this project (fetched 200, 2026-10-11, 2026-11-20, 2026-12-05 and 2026-12-09, the last with tags=story and the hits other projects, 2026-12-28)
