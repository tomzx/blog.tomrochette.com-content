---
title: Agent Manager
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, tmux, tui, multi-cli, worktrees]
readability: 3
audience_notes: >
  Terminal-first engineers choosing between the many tmux TUIs for coding agents, who want to know whether one more is worth installing.
  Assumes you live in tmux and run at least two coding CLIs.
---

Agent Manager is a free, Apache-2.0 Go TUI over tmux that runs fourteen coding CLIs side by side with per-CLI status detection, worktree spawning, and a review mode that delivers line comments back to the agent.

**Agent Manager is the best-executed member of the most crowded, least differentiated genre in this category, and the debate in its own launch thread named the genre's problem: dozens of tools, barely distinguishable.**

## What it is

A single free, Apache-2.0 Go binary that attaches to a private tmux server and lays out side-by-side sessions for fourteen coding CLIs, reading each pane the way a person would to report the agent's state.
You can send a prompt without attaching, spawn an agent into a worktree, open full-file diffs, leave review comments that go back into the agent's conversation, and kill or revive a session on its own conversation.
It is distributed through the usual package managers plus release binaries, with no account required.

## Status

**Active.**
Pushed 2026-12-28 (GitHub API, as of 2026-12-28).
Latest release v0.51.0, published 2026-12-22.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=wainmann/agent-manager&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=wainmann/agent-manager&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=wainmann/agent-manager&type=date&legend=top-left" />
</picture>

## Strengths

- Fourteen CLIs with per-CLI state detection is the deepest pane-reading integration among the tmux columns here.
- The review loop closes: comments travel back into the agent's conversation instead of stopping at a diff view.
- Kill and revive on the same conversation answers the lost-context fear that stops people from restarting agents.
- Sessions live on a private tmux server, so the tool's panes never mix with your own, and distribution breadth (brew, AUR, mise, go install, binaries) makes trying it a two-minute decision.

## Cautions

- The genre is saturated: the launch thread's own verdict was that these tools are barely distinguishable, and picking this one over Claude Squad or dmux is a preference, not a derivation.
- The site's own feature list ends with "Not here yet: cost tracking", so teams that bill per agent need another tool.
- The mid-stream license change (MIT through v0.18.0, Apache-2.0 from v0.19.0 on 2026-08-04) means older coverage misstates the license.
- 0.x versioning with weekly releases: expect churn, and 570 stars is the smallest maintained footprint among the tmux columns besides The Perfect Orchestrator.

## Pricing

Free, in the site FAQ's own word: "Nothing", under Apache-2.0, with no account.
No paid tier exists; sessions run on the CLIs and subscriptions you already have.

## Compared to

- [Claude Squad](../claude-squad/index.md): the minimal tmux-and-worktrees manager; choose Claude Squad for the smallest footprint, Agent Manager for status detection and the comment-back review loop.
- [dmux](../dmux/index.md): the TUI that gives every task pane its own worktree and branch; choose dmux for per-task isolation by default, Agent Manager for fourteen-CLI breadth.
- [cmux](../cmux/index.md): the macOS terminal built around attention routing; choose cmux on a Mac for notification rings and cloud tasks, Agent Manager anywhere tmux runs.

## Bottom line

**Recommended for terminal-first engineers who run three or more different coding CLIs and want one pane of glass with review comments that reach the agent.**
Not for teams that need cost tracking, per-task worktree defaults, or a GUI.

## Changes

- 2026-10-06 - Created.
- 2026-10-07 - Added the YoanWai/agent-manager star history chart to the Status section.
- 2026-10-09 - Recorded v0.41.0 (October 9) as the latest release and refreshed the star count to 578 as of 2026-10-09.
- 2026-10-25 - Recorded v0.43.2 (2026-10-24) as the latest release.
- 2026-10-31 - Re-verified in rotation: every cited URL re-fetched live; recorded v0.45.0 (2026-10-30) as the latest release and the 2026-10-31 push.
- 2026-11-01 - Recorded v0.46.0 (2026-10-31) as the latest release and the 2026-11-01 push.
- 2026-11-07 - Re-verified in rotation: every cited URL re-fetched live; recorded the repository's transfer from YoanWai to the wainmann account (old path a 301) and moved the star-history chart and repository references to the canonical wainmann/agent-manager paths.
- 2026-11-15 - Re-verified in rotation: every cited URL re-fetched live (site, repository API, releases, README, the Show HN thread); recorded v0.49.0 (2026-11-14) as the new latest release.
- 2026-11-22 - Re-verified in rotation: every cited URL re-fetched live (site, repository API, releases, README, the Show HN thread); claims hold, v0.49.0 still the latest release, with SSH session and group management landing unreleased on the default branch since the 2026-11-15 verification.
- 2026-11-25 - Recorded v0.50.0 (published 2026-11-24) as the latest release; refreshed the push date to 2026-11-24.
- 2026-11-25 - Corrected the harness count from nine to fourteen CLIs (Oh My Pi, Cursor CLI, Kiro CLI, and GitHub Copilot CLI added, each with status detection) and recorded Windows support through psmux with an install script, a Scoop bucket, and prebuilt binaries, verified against the README and the v0.50.0 release body.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-26, v0.50.0 still the latest release; main's unreleased batch recorded (session actions shown on the row at once, alt+Enter sending and keeping the text in the quick view, cached palette colors resolved once).
- 2026-12-10 - Re-verified in rotation: every cited URL re-fetched live (repo state through gh api); the push claim refreshed to 2026-12-10, v0.50.0 still the latest release.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through `gh api`); the default branch pushed 2026-12-18, v0.50.0 still the latest release, the nightly tag train through nightly-16ee1c64 (2026-12-15).
- 2026-12-22 - Volatile refresh: recorded the nightly train through nightly-501c040b (2026-12-21).
- 2026-12-23 - Volatile refresh: recorded the v0.51.0 release head (2026-12-22) past v0.50.0, with the nightly train through nightly-501c040b (2026-12-21).
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-24 (repo-level, GitHub API).
- 2026-12-28 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api); the push refreshed to 2026-12-28 (repo-level) with v0.51.0 (2026-12-22) still the latest release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the CLI-name list, the distribution-channel list, and the license-history narrative; the facts and the references that still ground claims are unchanged.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Claude Squad](../claude-squad/index.md) - the minimal tmux incumbent
- [dmux](../dmux/index.md) - the worktree-per-task tmux TUI
- [cmux](../cmux/index.md) - the macOS terminal rival
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this category extends

## References

- https://api.github.com/repos/wainmann/agent-manager - the Apache-2.0 license history and the push date (GitHub API)
- https://agent-manager.dev - the FAQ: license history, the "Nothing" pricing answer, distribution, the CLI list, and the cost-tracking gap
- https://raw.githubusercontent.com/wainmann/agent-manager/main/README.md - status detection, review mode, kill and revive, worktree spawning, and the private tmux server
- https://api.github.com/repos/wainmann/agent-manager/releases - the release feed grounding the latest-release claim (v0.51.0, 2026-12-22)
- https://news.ycombinator.com/item?id=49107749 - the Show HN thread (98 points, about 80 comments) and the distinguishability debate
