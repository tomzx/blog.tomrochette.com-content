---
title: Agent Teams
created: 2026-10-07
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, desktop, kanban, multi-cli, agpl]
readability: 3
audience_notes: >
  Engineers choosing a desktop app to run teams of coding agents across CLIs,
  who already know Agent Orchestrator and Emdash and want the newer AGPL option
  compared. Assumes familiarity with coding-agent CLIs.
---

Agent Teams is a free AGPL desktop app that runs a boss-and-team hierarchy of coding agents across CLIs on a kanban board, with agent-to-agent messages and peer review.

## What it is

Agent Teams, created 2026-02-21 and licensed AGPL-3.0, is a TypeScript desktop application distributed from its own site, agentteams.live, with a Discord as the community channel.
Its model puts you as the boss over an organization of agents with roles, runtimes, and models, who handle tasks autonomously, message each other, and review each other's work.
It connects Claude Code, Codex, OpenCode, Cursor, SuperGrok, GitHub Copilot, Z.AI, MiniMax, and Kiro, and ships a built-in free model that needs no signup, API key, or card.

## Status

Active and young: 2,254 stars, a push on 2026-11-25, and release v2.18.7 on 2026-11-11 after v2.18.6 (2026-11-05) as of 2026-11-25 (GitHub API), with a v2.19.0 tag cut on main on 2026-11-24 (a notification-channels batch: safe custom webhooks, Telegram onboarding, delivery diagnostics, and an atomic handoff after a clarification answer) that has no published GitHub release yet, a v2.18 line that followed v2.17.10 (2026-10-09, nine releases after v2.17.1 (2026-09-28)), on a repository created 2026-02-21.
As of 2026-11-27 that v2.19.0 tag carries a published release dated 2026-11-25 (GitHub releases API), so v2.19.0 is the latest release and v2.18.7 the one before it.

As of 2026-12-19 the default branch's latest commit is 2026-12-16, the repository reads pushed 2026-12-19, and v2.19.0 (2026-11-25) is still the latest release (GitHub API).
As of 2026-12-20 main pushed 2026-12-20 with v2.19.0 (2026-11-25) still the latest release (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=777genius/agent-teams-ai&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=777genius/agent-teams-ai&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=777genius/agent-teams-ai&type=date&legend=top-left" />
</picture>

**The independent record is empty so far: I found no Hacker News thread, no press coverage, and no third-party review this run, which makes 2.2k stars in eight months a bottom-up adoption signal that nothing yet corroborates.**
The screenshots document the feature set honestly (kanban with team messages, execution logs with tool calls, token and budget analytics, code review with file-level and hunk-level controls), and the product screenshots are the only evidence besides the repo itself.

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) (GitHub API).
As of 2026-12-28 the repository reads pushed 2026-12-28 (repo-level) (GitHub API).

## Strengths

- Built-in review tooling with file-level and hunk-level controls, deeper than most of the board genre ships.
- Token usage, cost, and budget analytics in the box.
- A free model with no auth lowers the first-run floor to zero.

## Cautions

- AGPL-3.0 is a real licensing consideration for anyone embedding it in a hosted product.
- A v2.17 version line within eight months says the interface is still moving fast.
- The 777genius organization publishes no visible company or maintainer identity, and with no independent coverage the project's accountability rests entirely on its repo.

## Pricing

Free, no paid tier found; the built-in free model requires no account, and bring-your-own providers carry their own costs.

## Compared to

Agent Orchestrator is the open-source kanban with the bigger star count and a nightly release train, but with a thinner review surface.
Emdash is the Apache-2.0 cross-platform alternative with 25-plus auto-detected CLIs and SSH-first execution.
Helmor is the local-first workbench that carries a task through merge and one-click PR rather than a team hierarchy.

## Bottom line

Recommended for engineers who want a zero-cost, review-first desktop for hierarchical agent teams and accept AGPL and an unverified adopter base.
Not for teams that need vendor accountability or a permissive license.

## Changes

- 2026-10-07 - Created.
- 2026-10-08 - Recorded v2.17.6 (October 8), five releases after v2.17.1.
- 2026-10-10 - Recorded v2.17.10 (October 9), nine releases after v2.17.1, and refreshed the star count to 2,251 as of 2026-10-10.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup (the light source carried the dark-theme parameter; the theme parameter now sits only on the dark source).
- 2026-11-01 - Rotation re-verification (every cited URL re-fetched live); the release record stands at v2.18.4 (2026-10-27) with pushes continuing through 2026-10-31, and the stale releases-reference description was corrected.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; v2.18.4 still the latest release.
- 2026-11-06 - Volatile refresh: Recorded v2.18.6 (2026-11-05) as the new latest release.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched live; v2.18.7 stands as the latest release and the push date refreshed to 2026-11-14.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched live (site, docs, repository, releases, README); claims hold, v2.18.7 still the latest release, the push date refreshed to 2026-11-20.
- 2026-11-25 - Volatile refresh: recorded the v2.19.0 tag cut on main on 2026-11-24 (notification channels with safe custom webhooks and Telegram onboarding, an atomic handoff after a clarification answer) with no published release for it, v2.18.7 still the latest release, the push date refreshed to 2026-11-25.
- 2026-11-27 - Recorded v2.19.0 as a published release (2026-11-25, the notification-channels batch logged on 2026-11-25 as an unreleased tag), making it the latest release ahead of v2.18.7; the matrix status cell moved with it.
- 2026-12-10 - Re-verified in rotation: every cited URL re-fetched (repo state through gh api: pushed 2026-12-10, not archived); the record stands unchanged, v2.19.0 still the latest release.
- 2026-12-20 - Rotation re-verified: every cited URL re-fetched and live; main pushed 2026-12-20, v2.19.0 (2026-11-25) still the latest release (GitHub API).
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-28 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api); the push refreshed to 2026-12-28 (repo-level) with v2.19.0 (2026-11-25) still the latest release.

## See also

- [Agent Orchestrator](../agent-orchestrator/index.md) - the category's kanban volume leader, the direct comparison for board-style multi-CLI orchestration.
- [Emdash](../emdash/index.md) - the Apache-2.0 cross-platform alternative with SSH-first execution.
- [Helmor](../helmor/index.md) - the local-first workbench alternative that owns the merge and PR step.
- [AgentGrid](../agentgrid/index.md) - the closed-source canvas counterpart at the same early stage.

## References

- https://github.com/777genius/agent-teams-ai - the repository, README provider list, stars, license, and releases.
- https://agentteams.live/ - the product site and download page.
- https://agentteams.live/docs - the documentation site.
- https://github.com/777genius/agent-teams-ai/releases - the release list, v2.19.0 (2026-11-25) latest, then v2.18.7 (2026-11-11) (re-fetched 2026-11-27; on 2026-11-25 the v2.19.0 tag had no published release).
- https://raw.githubusercontent.com/777genius/agent-teams-ai/main/README.md - the README's provider list and feature screenshots as fetched this run.
