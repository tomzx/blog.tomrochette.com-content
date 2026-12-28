---
title: Agent Manager
created: 2026-10-06
updated: 2026-12-28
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

A single Go binary that attaches to a private tmux server named `agentmgr` and lays out sessions for Claude Code, OpenCode, Codex, Grok Build, Gemini CLI, Pi, Command Code, Hermes Agent, and Muse Code.
Status detection is per-CLI: the TUI reads each pane the way a person would and reports the agent's state.
You can send a prompt without attaching, spawn an agent into a worktree, open full-file diffs, leave review comments that go back into the agent's conversation, and kill or revive a session on its own conversation.
It is distributed as brew, an install script, an AUR package, mise, go install, and release binaries; Apache-2.0 since v0.19.0 (2026-08-04), MIT before, which is why older write-ups state the wrong license.

## Status

Active and young: 595 stars and 60 forks as of 2026-10-15, created 2026-07-15, pushed 2026-12-10 (GitHub API, as of 2026-12-10), with 29 contributors and v0.50.0 (2026-11-24) the latest release, after v0.49.0 (2026-11-14), v0.48.1 (2026-11-07), v0.47.1 (2026-11-02), v0.47.0 (2026-11-01), v0.46.0 (2026-10-31), v0.45.0 (2026-10-30), and v0.44.0 (2026-10-25) (GitHub API, as of 2026-11-15).
As of 2026-11-27 the default branch's latest commit is 2026-11-26, v0.50.0 still the latest release, and main's unreleased batch reads: session actions shown on the row at once, alt+Enter sending and keeping the text in the quick view, cached palette colors resolved once (GitHub API).
As of 2026-12-18 the default branch pushed 2026-12-18, v0.50.0 (2026-11-24) still the latest release, with the nightly tag train publishing through nightly-16ee1c64 (2026-12-15), per the GitHub API and releases feed.
As of 2026-12-20 the repository reads pushed 2026-12-20 with main's head commit 2026-12-19 (side branches), v0.50.0 (2026-11-24) still the latest release, with the nightly tag train publishing through nightly-60f66a38 (2026-12-20), per the GitHub API.
As of 2026-12-23 v0.51.0 (2026-12-22) is the latest release past v0.50.0, with the nightly tag train publishing through nightly-501c040b (2026-12-21), per the GitHub releases feed.
The README and the v0.50.0 release body list fourteen CLIs with status detection (Claude Code, OpenCode, Codex, Grok Build, Gemini CLI, Antigravity CLI, Pi, Command Code, Hermes Agent, Muse Code, Oh My Pi, Cursor CLI, Kiro CLI, and GitHub Copilot CLI), and the manager runs on macOS, Linux, Windows through psmux, and WSL2, with a Windows install script, a Scoop bucket, and prebuilt Windows binaries attached to the release (README and release body, as of 2026-11-25).

**The repository moved from YoanWai's account to the wainmann account by 2026-11-07, the old path a 301 redirect, the same identity churn this section records wherever it appears.**

As of 2026-12-22 the nightly tag train publishes through nightly-501c040b (2026-12-21), v0.50.0 (2026-11-24) still the latest release, per the GitHub releases feed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=wainmann/agent-manager&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=wainmann/agent-manager&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=wainmann/agent-manager&type=date&legend=top-left" />
</picture>

Releases run roughly weekly: v0.41.0 shipped 2026-10-09, three days after v0.40.0 (2026-10-06), which itself capped a September with five releases.
The Show HN thread from 2026-07-30 reached 98 points and about 80 comments, dominated by the genre question: one commenter argued submissions like it should be filtered automatically "since there are dozen of these and they are barely distinguishable except for couple of opinioned choices".

As of 2026-12-25 the repository reads pushed 2026-12-24 (repo-level) (GitHub API).
As of 2026-12-28 the repository reads pushed 2026-12-28 (repo-level) (GitHub API).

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

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Claude Squad](../claude-squad/index.md) - the minimal tmux incumbent
- [dmux](../dmux/index.md) - the worktree-per-task tmux TUI
- [cmux](../cmux/index.md) - the macOS terminal rival
- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the tracker this category extends

## References

- https://api.github.com/repos/wainmann/agent-manager - stars, forks, Apache-2.0 license, creation date, and push date as of 2026-10-05
- https://agent-manager.dev - the FAQ: license history, the "Nothing" pricing answer, distribution, the CLI list, and the cost-tracking gap
- https://raw.githubusercontent.com/wainmann/agent-manager/main/README.md - status detection, review mode, kill and revive, worktree spawning, and the private tmux server
- https://api.github.com/repos/wainmann/agent-manager/releases - v0.39.0 (2026-09-26) and the weekly cadence, continuing through v0.45.0 (2026-10-30)
- https://news.ycombinator.com/item?id=49107749 - the Show HN thread (98 points, about 80 comments) and the distinguishability debate
