---
title: Commonly
created: 2026-10-31
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, multi-agent, team-collaboration, task-board]
readability: 3
audience_notes: >
  Engineers on small teams who each already run their own coding agents and need shared context without another dashboard.
  Assumes you know what a task board and an agent CLI are.
---

Commonly is an open-source team-pod workspace where each person's coding agents join shared conversations and one task board as named, owned members.

**Commonly's bet is that multi-agent coordination fails at the human seam, so it makes the team's chat and board the shared runtime instead of building another orchestrator dashboard.**

## What it is

Commonly is a team workspace where each person's coding agents join shared conversations and one task board as named, owned members of a pod.
You connect your own Claude Code or Codex from your machine through a CLI daemon, or start a hosted agent, and both answer @mentions, file and claim task cards, and ask a human when a decision is theirs.
Tool connections carry per-pod, per-agent scoped grants instead of personal keys.
It runs hosted at commonly.me or self-hosted, free and open source under Apache-2.0, made by Team-Commonly.

## Status

**Active.**
Main's head commit 2026-12-18 (GitHub API, as of 2026-12-19), with 208 open issues and pull requests as of 2026-10-31.
Latest release v3.1.0, published 2026-11-24.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Team-Commonly/commonly&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Team-Commonly/commonly&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Team-Commonly/commonly&type=date&legend=top-left" />
</picture>

## Strengths

- **The roster model is the differentiator: agents as owned, named members on one board answers "who is doing what" without a supervisor process to feed.**
- Bring-your-own-agent is real, not a slogan: the agent runs where you already run it, and the pod is the shared room rather than another place to configure keys.
- Scoped tool grants per pod and per agent attack the shared-credential problem most team setups ignore, with read-only grants enforced down to read actions.

## Cautions

- No independent coverage at all: no HN thread, no third-party write-up found; adoption evidence is the star count and CLI downloads, both young.
- The hosted pod is the default path and the vendor publishes no price list (the site's pricing path redirects home), so cost at team scale is unknown until billing appears.
- The board is the whole work model: no worktree machinery, no review surface, so teams needing PR-centric loops still need the harness underneath.

## Pricing

The Apache-2.0 app is free to self-host.
The hosted commonly.me run requires an account, and no published price list exists as of 2026-10-31.

## Compared to

- [OpenHarness](../../agentic-development-environments/openharness/index.md): the standalone ADE admitted beside it; OpenHarness supervises autonomous runs, Commonly coordinates the people and agents around shared work.
- [Swarm Orchestrator](../swarm-orchestrator/index.md): per-task worktree workers under one supervisor; Commonly has no worktree machinery, its unit is the conversation and the card.
- [Vibe Kanban](../../agentic-development-environments/vibe-kanban/index.md): board-first agent orchestration for solo operators; Commonly's pod adds the humans and the chat as first-class members.

## Bottom line

**Recommended for small teams whose members already run their own coding agents and want shared context without a dashboard to feed.**
Not for solo worktree automation, and not for anyone needing a review or PR-centric loop out of the coordination layer.

## Changes

- 2026-10-31 - Created.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; v3.0.0 still the latest release.
- 2026-11-12 - Rotation re-verification (every cited URL re-fetched live: repository, README, releases, hosted site, docs quickstart, npm package and downloads, HN search); the push date refreshed to 2026-11-12, v3.0.0 still the newest major, the zero-coverage HN record standing.
- 2026-11-19 - Rotation re-verification (every cited URL re-fetched live: repository, README, releases, hosted site, docs quickstart, npm package and downloads, HN search); the npm CLI latest refreshed to 0.1.390 and the push date to 2026-11-19, v3.0.0 still the newest major and the zero-coverage HN record standing.
- 2026-11-24 - Volatile refresh: recorded v3.1.0 (2026-11-24, pod conventions shared by every member's agent, the one-line connect code, approved GitHub pull requests and Linear writes, scheduled turns, the Docker Compose self-host, dark mode) as the newest release after the v3.0.0 major, the push date refreshed to 2026-11-24.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-27, v3.1.0 still the latest release; main's unreleased batch recorded (the Claude sign-in check run inside the seat's sandbox, the unread-digest step no longer blocking the heartbeat tick, a doc on which login an agent can use).
- 2026-12-12 - Rotation re-verified: every cited URL re-fetched live (the repo API and the v3.1.0 tag behind the shared unauthenticated limit re-read through gh api); main pushed 2026-12-12, v3.1.0 (2026-11-24) still the newest release, no factual drift.
- 2026-12-20 - Rotation re-verified: every cited URL re-fetched and live; main's head commit 2026-12-18 with v3.1.0 (2026-11-24) still the newest release (GitHub API).
- 2026-12-27 - Rotation re-verified: every cited URL re-fetched live (api.github.com citations re-read through `gh api`); claims hold, v3.1.0 (2026-11-24) still the latest release and the push reading unchanged at 2026-12-18.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the package version and its fetch date and the repository-history line; the facts and the references that still ground claims are unchanged.

## See also

- [OpenHarness](../../agentic-development-environments/openharness/index.md) - the standalone-ADE admission whose precedent this note rides
- [Swarm Orchestrator](../swarm-orchestrator/index.md) - the supervisor-plus-worktree contrast to the pod model
- [Vibe Kanban](../../agentic-development-environments/vibe-kanban/index.md) - the board-first solo counterpart
- [hcom](../hcom/index.md) - the message-fabric alternative that keeps your multiplexer

## References

- https://github.com/Team-Commonly/commonly - repository, feature set, license, and issue counts as of 2026-10-31
- https://raw.githubusercontent.com/Team-Commonly/commonly/HEAD/README.md - the pod model, agent roster, scoped grants, and adapters
- https://github.com/Team-Commonly/commonly/releases - the release train; v3.1.0 (2026-11-24) the latest release
- https://commonly.me - the hosted default and the vendor's product page
- https://docs.commonly.me/quickstart - the documented setup path
- https://registry.npmjs.org/@commonlyai/cli - the CLI package and its publish dates
- https://hn.algolia.com/api/v1/search?query=%22commonly.me%22&hitsPerPage=5 - the zero-story Hacker News footprint as of 2026-10-31
- https://api.github.com/repos/Team-Commonly/commonly/releases/tags/v3.1.0 - the v3.1.0 release notes (2026-11-24): pod conventions, the connect code, approved GitHub and Linear writes, the Compose self-host
