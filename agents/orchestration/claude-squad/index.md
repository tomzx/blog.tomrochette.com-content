---
title: Claude Squad
created: 2026-08-24
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, orchestration, git-worktrees, terminal]
readability: 3
audience_notes: >
  Engineers who live in a terminal and want to run several coding agents at once without a GUI.
  Assumes you already use at least one CLI agent such as Claude Code or Codex and are comfortable with tmux.

---

Claude Squad is a free, AGPL-3.0 terminal app (command `cs`) that manages multiple coding agents in tmux sessions, each isolated in its own git worktree.

**It is the minimal, single-binary version of the parallel-agent pattern, and at about 8.5k GitHub stars it became the default terminal recommendation despite almost no launch buzz.**

## What it is

A Go TUI from the smtg-ai organization, installed with `brew install claude-squad` (it is in homebrew-core, v1.0.20 as of 2026-08-24).
**The whole architecture is three primitives you already know: tmux for sessions, git worktrees for isolation, and a TUI for navigation.**
Each task runs in the background (an experimental auto-accept "yolo" mode included), you review diffs in a preview tab, and you commit, push, checkout, or resume from a keyboard menu.
Profiles let you launch any program per session, with Claude Code as the default and Codex, Aider, and Gemini as documented alternatives.
Prerequisites are just tmux and the GitHub CLI.

## Status

Active but slow-burning.
The repository was created in March 2025, was last pushed to on 2026-11-13, a single fix commit (removing a failing `gh repo sync` call before push) that broke an eighty-five-day quiet spell since the 2026-08-20 push, and shows 223 commits, 8,607 stars, and 625 forks as of 2026-10-15.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=smtg-ai/claude-squad&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=smtg-ai/claude-squad&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=smtg-ai/claude-squad&type=date&legend=top-left" />
</picture>

Homebrew reports 5,032 installs over the last 365 days as of 2026-12-25 (5,110 as of 2026-11-14, 5,142 as of 2026-10-29), modest usage for its star count.
**Its Hacker News footprint is nearly empty (a 5-point launch thread in April 2025), so adoption spread through GitHub and word of mouth, not press.**

## Strengths

- Smallest dependency footprint in the category: one Go binary plus tmux and gh.
- Packaged in homebrew-core, so installation and updates are boring in the good way.
- Agent-agnostic through profiles despite the Claude-centric name.
- Background completion with a diff-review tab covers the core loop of dispatch, wait, review, merge.

## Cautions

- AGPL-3.0 is a hard no for many corporate environment policies.
- Development cadence is modest for such a popular repo, and the bus factor looks small.
- Onboarding is do-it-yourself compared with the GUI dashboards (no account, no wizard, just tmux and gh), and there is no Windows story because tmux is a hard requirement.
- Worktree isolation does not copy untracked files like `.env`, a direct consequence of how git worktrees work, so bring your own env setup.

## Pricing

Free and open source under AGPL-3.0.
No paid tier, hosting, or subscription exists.

## Compared to

- [dmux](../dmux/index.md): also tmux-based but multi-select fan-out and MIT; choose dmux for breadth, Claude Squad for a single static binary.
- [Emdash](../emdash/index.md): a full desktop app with SSH remoting; choose it when you want a GUI and issue tracking.
- Plain tmux plus a worktree script: still viable, and what Claude Squad automates is only about 200 lines of shell away.

## Bottom line

**Recommended as the lowest-commitment way to try worktree-parallel agents in a terminal.**
Not for AGPL-averse companies or anyone who wants a supported product.
For most engineers, Claude Squad plus a small setup script covers 90 percent of what the funded dashboards sell, because the dashboards' real product is review ergonomics, not parallelism.

## Changes

- 2026-08-24 - Created in the Orchestration category seed.
- 2026-08-26 - Converted Compared-to paths to markdown links, rewrote two unsourced ecosystem claims as sourced facts, and added the updated field.
- 2026-10-07 - Added the smtg-ai/claude-squad star history chart to the Status section.
- 2026-10-18 - Re-verified in rotation: all cited sources re-fetched and live (repository, docs site, Homebrew formula at 1.0.20, the 5-point launch thread); no factual drift, still quiet since the 2026-08-20 push.
- 2026-10-29 - Re-verified in rotation: all cited sources re-fetched and live; Homebrew install-on-request figure refreshed to 5,142 over 365 days as of 2026-10-29, still quiet since the 2026-08-20 push.
- 2026-11-06 - Re-verified in rotation: all cited sources re-fetched and live; Homebrew install-on-request figure refreshed to 5,117 over 365 days as of 2026-11-06, still quiet since the 2026-08-20 push.
- 2026-11-14 - Re-verified in rotation: all cited sources re-fetched and live; Homebrew refreshed to 5,110 over 365 days, and the eighty-five-day quiet spell broken by a single 2026-11-13 fix commit (a failing pre-push `gh repo sync` call removed), recorded in Status.
- 2026-11-21 - Rotation re-verification (every cited URL re-fetched live: repository, Homebrew formula, docs site, the launch thread); claims hold, v1.0.20 still the latest release and the push date still 2026-11-13.
- 2026-12-10 - Re-verified in rotation: every cited URL re-fetched (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through gh api: pushed 2026-11-13, not archived); the dormant record stands unchanged, v1.0.20 still the latest release.
- 2026-12-16 - Re-verified in rotation: every cited URL re-fetched (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through gh api: pushed 2026-11-13, not archived); the dormant record stands unchanged, v1.0.20 still the latest release.
- 2026-12-25 - Rotation re-verified: every cited URL re-fetched (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through gh api: pushed 2026-11-13, not archived; the homebrew formula re-read at 1.0.20 with 5,032 installs over the last 365 days); the dormant record stands unchanged, v1.0.20 still the latest release.
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched live (repository, the homebrew formula through its JSON API, still at 1.0.20 with the 30-day install analytics present); the repository quiet since 2026-11-13.

## See also

- [dmux](../dmux/index.md) - the feature-rich MIT successor question to this same tmux-plus-worktrees design
- [Claude Code](../../harnesses/claude-code/index.md) - the harness most Claude Squad sessions drive
- [OpenCode](../../harnesses/opencode/index.md) - a lean harness that pairs well with terminal multiplexing
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where orchestration tools sit relative to harnesses and surfaces

## References

- https://github.com/smtg-ai/claude-squad - README, features, profiles, install options
- https://api.github.com/repos/smtg-ai/claude-squad - creation and push dates, stars, AGPL license
- https://smtg-ai.github.io/claude-squad/ - official site and prerequisites
- https://formulae.brew.sh/formula/claude-squad - homebrew-core packaging, version 1.0.20, install analytics
- https://news.ycombinator.com/item?id=43575127 - the small April 2025 launch thread
