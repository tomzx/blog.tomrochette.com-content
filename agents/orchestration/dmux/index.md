---
title: dmux
created: 2026-08-24
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, orchestration, git-worktrees, terminal, open-source]
readability: 3
audience_notes: >
  Terminal-first engineers juggling several coding-agent CLIs who want worktree and merge plumbing without a GUI.
  Assumes familiarity with tmux, npm global installs, and at least one supported agent CLI.

---

dmux is an MIT-licensed terminal multiplexer for coding agents: a tmux-based TUI where each task pane gets its own git worktree and branch, from the standardagents project led by Justin Schroeder (FormKit) and Boyd.

**It is the terminal-native answer to the GUI worktree dashboards, with the widest agent fan-out in the category, and a community footprint that is still an order of magnitude smaller than its ambition.**

## What it is

Install with `npm install -g dmux`, run `dmux` in a repo, press `n`, type a prompt, and pick one or more agents.
**Each pane is a full working copy: dmux creates the worktree, names the branch with an AI-generated label, launches the chosen CLIs, and later merges or opens a GitHub PR from a pane menu.**
It supports Claude Code, Codex, OpenCode, Cline, Gemini, Qwen, Amp, pi, Cursor, Copilot, and Crush CLIs, plus plain terminal panes that restore their last directory and even resume interrupted agent conversations.
Requirements are Node 18+, tmux 3.0+, and git 2.20+.
Extras include lifecycle hooks (worktree create, pre-merge, post-merge), macOS notifications, a file browser, pane hiding, and multi-project sessions.

## Status

Quiet and on the watch list.
The repository was created 2025-08-20, was last pushed 2026-08-16, ninety days before this check, and shows 747 commits, about 1,794 stars, and 138 forks as of 2026-10-06.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=standardagents/dmux&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=standardagents/dmux&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=standardagents/dmux&type=date&legend=top-left" />
</picture>

npm recorded 861 downloads in the month ending 2026-11-13, down from the 970 of the month ending 2026-10-29 though a step up from the 791 of the week-earlier window, against the silent repo.
**Ninety days without a push keeps dmux on the watch list, and the installs sit under their October level over the same window: its own historical cadence (747 commits in roughly one year) makes the gap stand out more with every quiet week, and the next move to watch is either a release or an abandonment notice.**
Community discussion is thin: the August 2025 launch thread got 3 points and the February 2026 thread got 9 points with zero comments on Hacker News.
That gap between repo activity and discussion footprint is the main signal to watch.

## Strengths

- Multi-select launches run two or three different agents on the same prompt in isolated worktrees, which is the cheapest A/B evaluation of models I have seen in any tool here.
- Durable terminals that resume agent conversations after restart solve a real annoyance of raw tmux.
- Wrapping native CLIs means new harness features appear without waiting for dmux to reimplement them.
- MIT license, no subscription, no account.

## Cautions

- Effectively a small-maintainer project (two named authors), so bus factor is low.
- The docs site (dmux.ai) is JavaScript-heavy and rendered nearly empty for me, so the README is the real documentation.
- AI naming, summaries, and pane analysis require configuring an inference provider, which adds a setup dependency the core loop does not need.
- No cloud or remote execution mode; everything runs on your machine inside tmux.

## Pricing

Free and open source under MIT.
No paid tiers; the site credits FormKit, Inc. for sponsorship.

## Compared to

- [Claude Squad](../claude-squad/index.md): simpler, single Go binary, AGPL; choose it when you want less machinery.
- [Conductor](../conductor/index.md): the polished, funded Mac GUI covering the same workflow; choose it when you want review ergonomics over terminal control.
- Raw tmux plus worktree aliases: free forever, but you rebuild naming, merge, and PR plumbing yourself.

## Bottom line

**Recommended for terminal-first engineers who want merge plumbing and multi-agent fan-out without leaving the keyboard.**
Not for anyone who needs a supported product, documentation depth, or remote execution.
My disagreeable claim: multi-agent fan-out is mostly a gimmick, and dmux's genuinely durable idea is resumable agent terminals, which every GUI dashboard should copy.

## Changes

- 2026-08-24 - Created in the Orchestration category seed.
- 2026-10-06 - Status moved from active to the watch list: the default branch has been quiet for fifty-one days (last push 2026-08-16), a stand-out gap against the project's own cadence, while npm installs ticked up to 1,124 for the month ending 2026-10-04.
- 2026-10-07 - Added the standardagents/dmux star history chart to the Status section.
- 2026-10-18 - Re-verified in rotation: all cited sources re-fetched and live (repository still quiet since 2026-08-16, site, the 9-point February thread, npm at 1,149 downloads for the month ending 2026-10-18); watch-list status stands.
- 2026-10-31 - Re-verified in rotation: all cited sources re-fetched and live; the quiet stretch reached seventy-six days and npm installs eased to 970 for the month ending 2026-10-29, so the watch-list status stands with a weaker trickle.
- 2026-11-06 - Re-verified in rotation: all cited sources re-fetched and live; the quiet stretch reached eighty-two days and npm installs eased to 791 for the month ending 2026-11-06 (dated-range query per the stale-point-window ruling), so the watch-list status stands.
- 2026-11-14 - Re-verified in rotation: all cited sources re-fetched and live; the quiet stretch reached ninety days and npm installs read 861 for the month ending 2026-11-13 (dated-range query), a small rebound inside a still-quiet repo, so the watch-list status stands.
- 2026-11-21 - Rotation re-verification (every cited URL re-fetched live: repository, site, the launch thread, and the npm dated window re-queried at the same 861); claims hold, still no push since 2026-08-16 and v5.11.1 still the latest release.
- 2026-12-10 - Re-verified in rotation: every cited URL re-fetched (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through gh api: pushed 2026-08-16, not archived); the quiet record stands unchanged, v5.11.1 still the latest release.
- 2026-12-16 - Re-verified in rotation: every cited URL re-fetched (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through gh api: pushed 2026-08-16, not archived); the quiet record stands unchanged, v5.11.1 still the latest release.
- 2026-12-25 - Re-verified in rotation: every cited URL re-fetched (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through gh api: pushed 2026-08-16, not archived); the quiet record stands unchanged, v5.11.1 still the latest release.
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched live (repository, site, the npm dated-window query re-read at 1006 for the month ending 2026-11-13 against the 861 recorded); the repository quiet since 2026-08-16 with v5.11.1 still the latest release.

## See also

- [Claude Squad](../claude-squad/index.md) - the leaner tmux alternative in the same niche
- [Claude Code](../../harnesses/claude-code/index.md) - the primary agent most dmux panes run
- [Crush](../../harnesses/crush/index.md) - one of the eleven supported agent CLIs
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the layer map this tool belongs to

## References

- https://github.com/standardagents/dmux - README, agent list, requirements, hooks
- https://api.github.com/repos/standardagents/dmux - stars, commits, push dates, MIT license
- https://dmux.ai - official site, authors, license and sponsorship credit
- https://news.ycombinator.com/item?id=47075312 - February 2026 thread (9 points) showing the small discussion footprint
- https://api.npmjs.org/downloads/point/2026-10-14:2026-11-13/dmux - 861 downloads in the month ending 2026-11-13 (dated-range query)
