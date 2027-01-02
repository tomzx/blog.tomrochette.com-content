---
title: 1Code
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, orchestration, desktop, worktrees, dormant]
readability: 3
audience_notes: >
  Engineers who saw 1Code in its January 2026 launch wave and want to know whether it is maintained, and anyone studying how fast the coding-agent-client genre churns.
  Assumes you know what Claude Code and a git worktree are.
---

**1Code was the open-source "Cursor for Claude Code" that pulled 5.6k stars in two months and then went silent in March 2026, and it stays here because the silence is the information.**

## What it is

1Code is an open-source (Apache-2.0) coding agent client from the 21st.dev team, shipped as a macOS desktop app plus web, Windows, and Linux surfaces, wrapping Claude Code and Codex behind a Cursor-like UI.
Each chat runs in its own git worktree with diff previews and a built-in git client, sessions organize on a kanban board, and background agents run in cloud sandboxes when the laptop sleeps.

## Status

**Dead.**
Last push 2026-03-06 (GitHub API and repository page, as of 2026-10-31).
45 open issues and pull requests remain open (as of 2026-10-31).
Last release v0.0.84, published 2026-03-06.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=21st-dev/1code&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=21st-dev/1code&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=21st-dev/1code&type=date&legend=top-left" />
</picture>

## Strengths

- The January feature set matched or beat the closed Mac clients on paper: worktree-per-chat, kanban, background cloud agents, automations, phone access, and an API, all under Apache-2.0.
- The launch thread shows demonstrated demand for a GUI over the harness CLI, with the founders' CLI-struggle story drawing hundreds of thousands of views on social media.

## Cautions

- Archived read-only by the owner on 2026-07-07, with 45 open issues that will never be worked on.
- The hosted tier launched at $20/month against a free CLI, and the pricing objection in the launch thread was never resolved by traction evidence.
- The domain redirecting to the repo means there is no product to evaluate today, only a frozen codebase.

## Pricing

The desktop client is free and open source under Apache-2.0.
At launch, the hosted web tier cost $20 per month for remote sandboxes; the hosted surface is no longer verifiably available.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-01 | Hosted web | Baseline: $20/month for the hosted web tier (remote sandboxes) at launch; desktop client free | https://news.ycombinator.com/item?id=46637723 |

## Compared to

- [Emdash](../../agentic-development-environments/emdash/index.md): the open cross-platform client that kept shipping; choose Emdash for a maintained Apache-2.0 alternative to the closed Mac apps.
- [AgentGrid](../../agentic-development-environments/agentgrid/index.md): the closed canvas client that is still releasing near-daily; AgentGrid is what 1Code's momentum looks like when it continues.
- [Vibe Kanban](../../agentic-development-environments/vibe-kanban/index.md): the other vendor-lost project in this category, with the difference that its community kept committing after the shutdown, while 1Code has no recorded handoff at all.

## Bottom line

Recommended only as a study in the client genre's churn: strong launch, fast stars, silent spring.
Not for adoption; if the idea appeals, evaluate Emdash or the maintained closed clients on their own merits.

## Changes

- 2026-10-06 - Created after the entrant scan confirmed the repository has been silent since 2026-03-06; recorded as dormant with the launch-thread pricing record.
- 2026-10-07 - Added the 21st-dev/1code star history chart to the Status section.
- 2026-10-07 - Moved Status from dormant to dead: the repository page shows the owner archived it on 2026-07-07 and it is read-only, resolving the note's open question about a handoff or archive notice.
- 2026-10-15 - Rotation re-verification (every cited URL re-fetched live); refreshed the star and fork counts and clarified that the 45 open items are issues plus pull requests (26 and 19 on the repository page).
- 2026-10-31 - Rotation re-verification (every cited URL re-fetched live); the archive, the silent March push and release dates, and the domain redirect all stand, with the fork count refreshed to 606.
- 2026-11-06 - Rotation re-verification (every cited URL re-fetched live); the archive, the silent March push and release dates, and the domain redirect all stand, no factual drift.
- 2026-11-13 - Rotation re-verification (every cited URL re-fetched live); the archive and the silent March push stand, but the product domain stopped redirecting and now serves 503 errors, recorded in Status and References.
- 2026-11-19 - Rotation re-verification: repository, releases, API, and the launch thread re-fetched live; the archived-and-dead record unchanged, 1code.dev serving 503 again this run (citation kept per the server-trouble ruling).
- 2026-11-29 - Re-verified in rotation: every cited URL re-fetched live except 1code.dev, which answered 503 on the day (kept, an outage not a removal); the archive declaration stands (repo API, 2026-11-29).
- 2026-12-12 - Re-verified in rotation: every cited URL re-fetched live except 1code.dev, 503 again on the day (kept per the server-trouble ruling); the archive declaration stands (repo API re-read through gh api, 2026-12-12).
- 2026-12-20 - Rotation re-verified: every cited URL re-fetched live except 1code.dev, 503 again on the day (the same server-trouble condition recorded 2026-12-12, kept on purpose); the archive declaration stands (repo API re-read through gh api, 2026-12-20).
- 2026-12-27 - Re-verified in rotation: every cited URL re-fetched live except 1code.dev, 503 again this run (kept per the server-trouble ruling); the archived-and-dead record stands (repo API re-read through `gh api`).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the feature-list enumeration; the facts and the references that still ground claims are unchanged.

## See also

- [Emdash](../../agentic-development-environments/emdash/index.md) - the maintained open client in the same genre
- [Vibe Kanban](../../agentic-development-environments/vibe-kanban/index.md) - the vendor-loss comparison case with a living community
- [Flowise](../flowise/index.md) - the archived genre-mate whose post-mortem named coding agents as the cause
- [Conductor](../../agentic-development-environments/conductor/index.md) - the funded closed client that shows what continued investment looks like

## References

- https://github.com/21st-dev/1code - repository, feature list, license, and the March 2026 last push (GitHub API, as of 2026-10-06)
- https://news.ycombinator.com/item?id=46637723 - the 75-point launch thread and the $20/month pricing critique
- https://1code.dev - the product domain, which redirected to the GitHub repository when fetched 2026-10-06 and served 503 errors on the 2026-11-13 re-fetch
- https://github.com/21st-dev/1code/releases - release history stopping at v0.0.84 (2026-03-06)
- https://api.github.com/repos/21st-dev/1code - the API record of the 2026-03-06 push date (as of 2026-10-06)
