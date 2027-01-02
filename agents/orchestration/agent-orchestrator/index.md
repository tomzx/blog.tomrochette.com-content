---
title: Agent Orchestrator
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, kanban, worktrees, multi-harness, desktop]
readability: 3
audience_notes: >
  Engineers shortlisting a free, open, cross-platform kanban workspace that supervises many coding CLIs from one desktop.
  Assumes you run at least one CLI coding agent and know what a git worktree is.
---

**Agent Orchestrator (AO) is the category's quiet volume leader: a free, Apache-2.0 desktop kanban workspace that supervises the 44 coding CLIs its README's supported-agents grid names, from one daemon, and it reached 12.8k stars on a 15-point launch thread.**

## What it is

AO is a local desktop workspace (macOS Apple silicon and Intel, Windows, Linux AppImage/deb/rpm) built on a Go backend daemon with an Electron frontend and a SQLite change-data-capture layer that streams session state to the UI.
A worker is its unit of execution: one task, one coding agent, and one isolated workspace with its own branch and git worktree, with the conversation, terminal, changed files, browser preview, pull request, CI state, and review state attached to that session from start to finish.
A project-aware orchestrator plans and delegates larger outcomes, a live kanban groups workers by status, and CI or review feedback routes back to the same worker instead of a new session.
It drives Claude Code, Codex, and the rest of the README's supported-agents tile grid, 44 named (re-checked 2026-12-17; the grid carried 15 names at the 2026-12-09 read and 21 at 2026-12-16, while the repo description still reads "35+ coding agents", re-checked 2026-12-17; 23 counted in Starlog's July review), runs web and mobile access plus account-gated cloud agent sessions, and ships under the Apache-2.0 license.
The product is branded Orchestrator.inc, the name its docs site docs.orchestrator.inc and main site publish under.

## Status

**Active.**
Pushed 2026-12-31 (GitHub API, as of 2026-12-31).
821 open issues and pull requests as of 2026-10-11, and pull requests still landing, the v0.16.0 cut alone aggregating 456 fixed ones (2026-12-12).
Latest release v0.16.3, published 2026-12-28.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=OrchestratorInc/agent-orchestrator&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=OrchestratorInc/agent-orchestrator&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=OrchestratorInc/agent-orchestrator&type=date&legend=top-left" />
</picture>

## Strengths

- Free and open source (Apache-2.0) across all three desktop OSes, with the daemon watching agent and git state so the kanban stays live.
- Per-worker branch and worktree isolation with PR, CI, and review state carried on the session and fed back to the same agent.
- Broad harness coverage (44 named agents in the README's supported-agents grid) without waiting on the orchestrator to reimplement harness features.

## Cautions

- Four organization renames in eight months (ComposioHQ to AgentWrapper to Untrivial-ai to OrchestratorInc) make every badge, mirror, and historical reference a moving target.
- A 15-point launch thread, no field reports, and a self-issued "Top 6k repositories" badge, so the 12.8k stars are uncorroborated by independent discussion.
- Cloud agent sessions sit behind account access with no public price page (the docs pricing path 404s), and the repo's "pricing catalog" is a LiteLLM-derived model-price list for display, not product pricing.

## Pricing

Free and open source under Apache-2.0.
Cloud agent sessions exist behind account access, and no public price page exists as of 2026-10-06.

## Compared to

- [Multica](../multica/index.md): the board rival that casts agents as teammates; Multica carries a custom license and a caveated star count, AO carries Apache-2.0 and an uncorroborated one.
- [Orca](../orca/index.md): the bigger, better-funded ADE at 86k stars; choose Orca for polish and mobile depth, AO for the kanban-plus-review-loop design on a plain Apache-2.0.
- [Vibe Kanban](../vibe-kanban/index.md): the kanban design AO extends, now vendor-less; Vibe Kanban is the caution, AO the live iteration.

## Bottom line

Recommended for engineers who want a free, open, cross-desktop kanban that supervises many harnesses and routes CI and review feedback back into the same worker.
Not for anyone who needs a stable identity to standardize on (four renames and counting), vendor support, or independently corroborated adoption.

## Changes

- 2026-10-06 - Created after the entrant scan surfaced the OrchestratorInc repository at 12.8k stars with no note in the section.
- 2026-10-07 - Added the OrchestratorInc/agent-orchestrator star history chart to the Status section.
- 2026-10-08 - Recorded v0.13.4 promoted from the nightly train to the stable line (October 7) and 12.9k stars as of 2026-10-08.
- 2026-10-09 - Recorded v0.13.5 (October 8) as the stable release and refreshed the star count to 12,970 as of 2026-10-09.
- 2026-10-10 - Recorded v0.13.6 (October 9) as the stable release and refreshed the star count to 13,014 as of 2026-10-10.
- 2026-10-20 - Recorded v0.14.3 (2026-10-19, full-screen artifact viewer and copyable workspace paths) on the nightly-to-stable train.
- 2026-10-25 - Recorded v0.14.6 (2026-10-24) as the newest stable promoted from the nightly train.
- 2026-10-31 - Re-verified in rotation: every cited URL re-fetched live; recorded v0.14.8 (2026-10-30) as the newest stable promoted from the nightly train and the 2026-10-31 push.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; v0.14.8 still the latest stable release.
- 2026-11-06 - Volatile refresh: Recorded v0.14.9 (2026-11-04) as the new latest stable release.
- 2026-11-07 - Recorded the Orchestrator.inc product name, the branding the awesome-agent-orchestrators listing and the docs site publish under.
- 2026-11-14 - Coordinator correction from the section-root pass: the supervised-CLI count reads 35-plus on the repository's own description (fetched 2026-11-14, was 26-plus on the note), thesis and harness-coverage bullet updated.
- 2026-11-15 - Volatile refresh: Recorded v0.15.1 (2026-11-14) as the latest stable release.
- 2026-11-16 - Recorded v0.15.2 (2026-11-15, a stable hotfix rotating the desktop and daemon DSNs) and corrected the stable-line sentence, which had lagged at v0.14.x.
- 2026-11-17 - Recorded v0.15.3 (2026-11-16, session-inspector PR details and actions, pane title bars) as the latest stable, the push date refreshed to 2026-11-17.
- 2026-11-24 - Re-verified in rotation: every cited URL re-fetched live (repository, docs index, the cloud guide, both third-party articles, the Show HN thread, the old ComposioHQ path still redirecting); recorded v0.15.4 (2026-11-22, the Sentry error-message hotfix) and v0.15.5 (2026-11-23, the Sentry error-grouping backport) as the latest stables, the cloud guide still showing no public price page, the push date refreshed to 2026-11-24.
- 2026-11-25 - Volatile refresh: recorded v0.15.6 (2026-11-24, remote-host artifacts listed and published from the desktop, review runs as an explicit state machine with a run supervisor, large attachments streamed to the daemon) as the latest stable, the stable-line sentence corrected from v0.15.3 to v0.15.6, the push date refreshed to 2026-11-25.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-27, v0.15.6 still the latest release; main's unreleased batch recorded (a session moved to AO Cloud and back, bypass-permissions kept for Cline in TUI mode with --auto-approve, mobile screen usage and launch timing reported).
- 2026-11-29 - Recorded v0.15.7 (2026-11-28) and v0.15.8 (2026-11-29) on the stable line with v0.15.8 latest.
- 2026-12-03 - Volatile refresh: recorded v0.15.9 (2026-12-02, the stable hotfix with 44 fixes from main) as the latest stable and the nightlies past it; the matrix status cell caught up from v0.15.6.
- 2026-12-09 - Handoff re-checks: the supervised-CLI count stands at 35-plus on the repository's own description (re-fetched 2026-12-09) while the awesome-agent-orchestrators listing reads 30-plus harnesses, so the count is kept and the What-it-is line's older 25-more phrasing aligned to the description; recorded v0.15.10 (2026-12-06, the stable telemetry, mobile, cloud, CLI, and onboarding picks carrying 57 pull requests) as the latest stable, published after the 2026-12-03 verification and carried only by the pushed signal; the matrix status cell moved with it.
- 2026-12-13 - Volatile refresh: recorded v0.16.0 (2026-12-12, 310 added, 89 changed, and 456 fixed pull requests) as the latest release.
- 2026-12-17 - Coordinator correction from the section-root pass: the README's supported-agents tile grid names 44 agents (fetched 2026-12-17, up from the 15 named at the 2026-12-09 read and 21 at 2026-12-16, Claude Code and Codex leading, Stakpak last) while the repository description still reads 35-plus, so the thesis, What-it-is, and harness-coverage lines moved to the grid count with the description count kept beside it.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit, repo state and releases re-read through `gh api`); recorded v0.16.1 (2026-12-17) as the latest stable, the nightlies on to the v0.16.2 train, the default branch pushed 2026-12-18.
- 2026-12-20 - Volatile refresh: recorded v0.16.2 (2026-12-19) as the latest stable release past v0.16.1.
- 2026-12-22 - Volatile refresh: recorded the nightly train at v0.16.3-nightly.202612212145 (2026-12-21), v0.16.2 still the latest stable.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-28 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api); the push refreshed to 2026-12-28 (repo-level) with v0.16.2 (2026-12-19) still the latest release.
- 2026-12-31 - Recorded the stable head moving to v0.16.3 (2026-12-28) past v0.16.2 (GitHub releases feed).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Multica](../multica/index.md) - the other high-star board-style workspace, with the license caveat AO avoids
- [Orca](../orca/index.md) - the scale leader of the desktop ADE family AO competes with
- [Vibe Kanban](../vibe-kanban/index.md) - the kanban-for-agents design and its vendor-loss record
- [Conductor](../conductor/index.md) - the funded, closed Mac session manager at the polished end of the genre

## References

- https://github.com/OrchestratorInc/agent-orchestrator - repository, description, harness count, and license (GitHub API, as of 2026-10-06)
- https://docs.orchestrator.inc/ - documentation index, daemon install model, and platform list
- https://docs.orchestrator.inc/guides/cloud - cloud sessions behind account access
- https://starlog.is/articles/ai-agents/untrivial-ai-agent-orchestrator - the July 2026 technical review grounding the architecture cells (SQLite CDC, Electron, worktree per agent)
- https://www.tembo.io/blog/ai-agent-orchestration-tools - the June 2026 roundup tracking it as Composio's coding-native open-source orchestrator
- https://news.ycombinator.com/item?id=47562440 - the 15-point Show HN launch (2026-03-29) grounding the community-footprint claim
- https://github.com/ComposioHQ/agent-orchestrator - the 301 redirect that grounds the rename chain
- https://api.github.com/repos/OrchestratorInc/agent-orchestrator/releases?per_page=6 - the release feed grounding the latest-release claim (v0.16.3, 2026-12-28)
- https://raw.githubusercontent.com/andyrewlee/awesome-agent-orchestrators/main/README.md - the curated listing's entry reads Claude Code, Codex, and 30-plus harnesses (2026-12-09 re-check), below the repository description's 35-plus count.
