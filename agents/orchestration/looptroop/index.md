---
title: LoopTroop
created: 2026-09-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, llm=glm-5.3-flash, llm=glm-5.4, orchestration, planning, worktrees, opencode]
readability: 3
audience_notes: >
  Engineers tackling large, multi-file coding tickets who want planning and recovery structure rather than a chat loop.
  Assumes you run OpenCode and are comfortable with git worktrees.
---

LoopTroop is an MIT-licensed local GUI orchestrator for repo-scale coding tickets that turns a ticket into a planned, reviewable, agent-executed pull request through multi-model council planning, atomic beads, isolated OpenCode worktrees, and fresh-context recovery loops.

**LoopTroop's bet is "slow and perfect": for long, high-correctness feature work it sacrifices chat speed for multi-model planning, minimal per-stage context, and a strict-manager retry that throws away a contaminated agent session instead of arguing with it.**

## What it is

A local web app (installed by curl, npm, Homebrew, Scoop, Bun, pnpm, yarn, or Docker) from looptroop-ai that runs on top of OpenCode.
The pipeline has three layers: planning, where an adaptive interview produces a PRD that an LLM council drafts, anonymously scores, and refines into atomic "beads" (independent units with acceptance criteria and target files); execution, where OpenCode implements each bead in its own git worktree; and shipping, where a final verification pass hands off to your main branch.
Its context engineering rebuilds minimal per-status context for each phase rather than passing a bloated transcript, and its Ralph-style retry preserves a compact error trace, discards the degraded workspace, and retries in a fresh worktree, which the site claims sustains ten or more hours of unattended execution.
A human approval gate sits before any code is committed, and the README and docs cover the ticket state machine, prompts, API, and CLI.

## Status

**Active.**
Default branch pushed 2026-12-31 (GitHub API, as of 2027-01-01).
Latest release v0.6.5, published 2026-11-24.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=looptroop-ai/LoopTroop&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=looptroop-ai/LoopTroop&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=looptroop-ai/LoopTroop&type=date&legend=top-left" />
</picture>

## Strengths

- Multi-model council planning with independent drafting, anonymous voting, and winner refinement attacks the single-model bias problem directly.
- Atomic bead decomposition with explicit acceptance criteria and per-bead isolation prevents cascading failures across a large change.
- Minimal, rebuilt per-phase context is a principled answer to context rot in long autonomous runs.
- Fresh-context recovery (the Ralph loop) is more robust than retrying inside a degraded session.
- Free, MIT, 100% local, with a complete DOCUMENTED lifecycle and per-bead diff review before merge.

## Cautions

- Early alpha, 154 stars, single vendor, and one active ticket per project, so it is not a parallel fan-out tool.
- OpenCode is the only execution backend; no Claude Code, Codex, or others.
- Agents run with full local user privileges, and the docs themselves recommend running inside a disposable VM or cloud sandbox.
- Planning is deliberately slow: the interview can take over an hour, which is a poor fit for small tasks.
- The local GUI plus Node and OpenCode prerequisites make setup heavier than a CLI tool.

## Pricing

Free and open source under MIT, with no telemetry.
You pay only for the model providers OpenCode is configured to use.

## Compared to

- [Crewplane](../crewplane/index.md): a CLI-first Markdown workflow runner; choose LoopTroop when you want council planning and a GUI rather than repo-owned workflow files.
- [Sandcastle](../sandcastle/index.md): a TypeScript library that sandboxes and merges agents; choose LoopTroop when the problem is planning and recovery for big tickets, not sandbox plumbing.
- [Conductor](../conductor/index.md): the polished Mac dashboard for many small parallel sessions; choose LoopTroop for fewer, long, high-correctness feature runs.

## Bottom line

**Recommended for engineers who want a local, MIT, planning-first orchestrator for large OpenCode tickets with human approval and strong recovery.**
Not for anyone who needs multi-harness support, parallel tickets, or a mature tool.

## Changes

- 2026-09-27 - Created.
- 2026-10-02 - Recorded v0.6.0 (October 1, OpenCode v2 support, traceable skip reasons, and a doubled test suite) as the new latest release and refreshed counts.
- 2026-10-07 - Added the looptroop-ai/LoopTroop star history chart to the Status section.
- 2026-10-26 - Re-verified in rotation: all cited sources re-fetched and live (repo, site, docs, HN thread, openorchestrators.org); the commits-through date refreshed to 2026-10-26, v0.6.1 still latest.
- 2026-11-01 - Recorded v0.6.2 (2026-10-30) as the latest release and pushes through 2026-11-01.
- 2026-11-08 - Re-verified in rotation: all cited sources re-fetched and live (repo API, site, docs, openorchestrators.org, the Show HN thread at 2 points); claims hold, v0.6.4 (2026-11-06) still the latest release with commits through 2026-11-07 and a push on 2026-11-08.
- 2026-11-16 - Re-verified in rotation: all cited sources re-fetched and live (repo API, site, docs, openorchestrators.org, the Show HN thread at 2 points); claims hold, v0.6.4 (2026-11-06) still the latest release with the week's pushes deps-only.
- 2026-11-25 - Recorded v0.6.5 (published 2026-11-24): AI tasks recover unfinished background commands and pending permissions after crashes, restarts, or lost OpenCode connections, and background commands from previous AI tasks are stopped before new work begins; refreshed the push date to 2026-11-24.
- 2026-12-01 - Rotation re-verified: every cited URL re-fetched live; commits through 2026-11-30 with v0.6.5 still the latest release, MIT and free unchanged.
- 2026-12-07 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the release list still at v0.6.5 with main pushed 2026-12-07.
- 2026-12-14 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the release list still at v0.6.5 with main pushed 2026-12-14.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the release list still at v0.6.5 with the default branch pushed 2026-12-13.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); the repository pushed 2026-12-22 (main's head commit 2026-12-22) with v0.6.5 (2026-11-24) still the latest release.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Crewplane](../crewplane/index.md) - the Markdown-workflow counterpart
- [Sandcastle](../sandcastle/index.md) - the sandboxed-library alternative
- [Conductor](../conductor/index.md) - the parallel, small-session incumbent
- [OpenCode](../../harnesses/opencode/index.md) - the single execution backend LoopTroop drives

## References

- https://github.com/looptroop-ai/LoopTroop - repository, feature set, license, and release data
- https://www.looptroop.ovh/ - product positioning, LLM council, beads, Ralph loop, and human approval gate
- https://www.looptroop.ovh/docs/ - architecture, workflow, context engineering, and the early-alpha status statement
- https://openorchestrators.org/ - the curated directory's LoopTroop entry
- https://news.ycombinator.com/item?id=48643477 - the author's Show HN post introducing the local orchestrator
