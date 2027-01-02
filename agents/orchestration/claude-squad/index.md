---
title: Claude Squad
created: 2026-08-24
updated: 2027-01-02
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

Claude Squad is a Go terminal app that manages multiple coding agents in tmux sessions, each isolated in its own git worktree.
Tasks run in the background while you review diffs in a preview tab, and profiles let you launch any coding program per session, with Claude Code as the default.
It needs only tmux and the GitHub CLI, is free and open source under AGPL-3.0, is packaged in Homebrew, and is made by the smtg-ai organization.

## Status

**Dormant.**
Last pushed 2026-11-13, a single fix commit after an eighty-five-day quiet spell since the 2026-08-20 push.
Latest release v1.0.20.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=smtg-ai/claude-squad&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=smtg-ai/claude-squad&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=smtg-ai/claude-squad&type=date&legend=top-left" />
</picture>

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
- [Emdash](../../agentic-development-environments/emdash/index.md): a full desktop app with SSH remoting; choose it when you want a GUI and issue tracking.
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
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install command and version, the prerequisites restatement, and the tool enumeration; the facts and the references that still ground claims are unchanged.

## See also

- [dmux](../dmux/index.md) - the feature-rich MIT successor question to this same tmux-plus-worktrees design
- [Claude Code](../../harnesses/claude-code/index.md) - the harness most Claude Squad sessions drive
- [OpenCode](../../harnesses/opencode/index.md) - a lean harness that pairs well with terminal multiplexing
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where orchestration tools sit relative to harnesses and surfaces

## References

- https://github.com/smtg-ai/claude-squad - README, features, profiles, install options
- https://api.github.com/repos/smtg-ai/claude-squad - creation and push dates, AGPL license
- https://smtg-ai.github.io/claude-squad/ - official site and prerequisites
- https://formulae.brew.sh/formula/claude-squad - homebrew-core packaging, version 1.0.20
- https://news.ycombinator.com/item?id=43575127 - the small April 2025 launch thread behind the launch-buzz claim
