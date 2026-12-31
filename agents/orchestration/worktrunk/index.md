---
title: Worktrunk
created: 2026-08-30
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, git-worktrees, cli, open-source]
readability: 3
audience_notes: >
  Engineers who run parallel coding agents in git worktrees and want the worktree lifecycle automated from the shell they already use.
  Assumes you know git worktrees and basic shell hooks.
---

Worktrunk (`wt`) is a Rust CLI that makes git worktrees as easy as branches so you can run many coding agents in parallel, with lifecycle hooks, LLM commit messages, and a one-command merge pipeline.

**Worktrunk wins by staying out of the way: no TUI to learn, no daemon to run, just worktrees addressed by branch name plus hooks that automate the boring 80 percent of the parallel-agent workflow.**

## What it is

A single native binary around five verbs: `wt switch` (create a branch, worktree, and launch an agent in one command, `-x claude -c feature-a -- 'prompt'`), `wt list` (a status table with staged files, ahead/behind, CI status, and LLM summaries), `wt merge` (squash, rebase, fast-forward, and clean up in one pipeline), `wt remove`, and `wt config`.
Ten hook types (pre/post across switch, start, commit, merge, remove) are defined in a project `.config/wt.toml` or your user config, with pre-hooks blocking on failure and post-hooks running in background; a first-run approval prompt guards project hooks.
Extras include `pr:123` checkout, an interactive picker with diff previews, cache sharing between worktrees for `node_modules`-style directories, and LLM-generated commit messages.
Dual MIT or Apache-2.0 license, Homebrew, cargo, winget, and Arch (pacman) distribution, by Maximilian Roos as the dominant maintainer.

## Status

The leading worktree manager of the agent wave: about 9.2k stars, 328 forks, 55 open issues and PRs as of 2026-10-11, created 2025-10-17, more than 5,000 commits on main, a push on 2026-11-27 (GitHub API, as of 2026-11-25), latest release v0.83.0 (2026-11-21, experimental PyPI wheels publishing the same binaries as the GitHub releases so `uv tool install worktrunk` or `pip install worktrunk` installs `wt` and `git-wt`, and JSON Schemas for the user and project config files published under worktrunk.dev/schema/) after v0.82.0 (2026-11-14) after v0.81.0 (2026-10-20), which made foreground hooks interactive (they inherit wt's stdin and can prompt), added `wt merge --branch`, and routed OpenCode 2 worktrees through the plugin, with breaking changes to how hooks receive context. Main, pushed 2026-11-27, carries an unreleased shell fix that uninstalls only files opening with worktrunk's header, beside dependency and documentation chores (GitHub API, as of 2026-11-25).
As of 2026-11-27 the default branch's latest commit is 2026-11-27, v0.83.0 still the latest release, and main's unreleased batch reads: a bare root's missing default-branch worktree reported without a panic, a failed directory change reported by the PowerShell wrapper (GitHub API).

As of 2026-12-14 the release line stands at v0.85.1 (2026-12-13), per the GitHub releases feed.
As of 2026-12-18 the default branch pushed 2026-12-18, v0.85.1 (2026-12-13) still the latest release, per the GitHub API.
As of 2026-12-20 main pushed 2026-12-20 with v0.85.1 (2026-12-13) still the latest release (GitHub API).
As of 2026-12-09 Worktrunk's release line stands at v0.84.0 (2026-12-08), per the GitHub releases feed.
As of 2026-12-31 the release line stands at v0.86.0 (2026-12-30) past v0.85.1 (2026-12-13) recorded here, with the repository pushed 2026-12-31 (repo-level) (GitHub API and releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=max-sixty/worktrunk&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=max-sixty/worktrunk&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=max-sixty/worktrunk&type=date&legend=top-left" />
</picture>

About 150 releases in eleven months; still pre-1.0 with breaking changes per release, and effectively a single-maintainer project.

As of 2026-12-30 the repository reads pushed 2026-12-30 (repo-level) with v0.85.1 (2026-12-13) still the latest release (GitHub API).

## Strengths

- Purpose-built loop for parallel agents: the `-x` flag plus hooks covers dev servers, dependency installs, and per-worktree databases, not just worktree creation.
- Exceptional documentation, including agent-integration guides, and a status surface (`wt list`) that answers what all my agents are doing at a glance.
- Polished cross-platform distribution with signed Windows binaries and an answer to the Windows Terminal `wt` collision (`git-wt`).
- Fast cadence with community bug reports fixed within days.

## Cautions

- Bus factor approximately one: nearly all human commits are from the maintainer.
- Pre-1.0 churn is real; v0.75 raised the git minimum and broke both the list JSON schema and the library API, v0.76 changed `-x` from a shell string to a single program name, v0.78 renamed the hook context keys, v0.79 changed what `wt switch --no-cd -x` does (the launched program now starts in the worktree, so scripts that relied on the invoking directory need an explicit `cd`), and v0.80 made squash-time git commit hooks run on a detached HEAD and changed the hook-log JSON's `branch` field to hold the unsanitized branch name, so scripts that read the hook JSON or wrap `-x` need updating (config templates migrate on load, raw scripts do not).
- Hooks execute arbitrary shell from project config; the approval system mitigates it, but review `.config/wt.toml` in unfamiliar repos.
- No independent critical review exists yet, and the tool assumes you are comfortable in your own shell and editor.

## Pricing

Free and open source, dual MIT or Apache-2.0, no paid tiers and no hosted component.

## Compared to

- [Claude Squad](../claude-squad/index.md): a TUI that hosts agents inside tmux with a review surface; choose it for one app that supervises agents, Worktrunk to keep your own shell and editor with hooks automating the lifecycle.
- [dmux](../dmux/index.md): a tmux pane per task with AI-named worktrees; choose it for an opinionated tmux flow, Worktrunk for a lighter native binary and deeper git plumbing.
- Plain `git worktree`: zero dependencies and fully standard; fine for occasional use, Worktrunk pays off once you juggle several agents and branches at once.

## Bottom line

**Recommended for terminal-first engineers running two or more parallel agents in one repo who want the worktree lifecycle automated without adopting a dashboard.**
Not for GUI-first workflows, and not for anyone who needs a project to promise stability before 1.0.

## Changes


- 2026-08-30 - Created as an Orchestration note with the single-maintainer risk flagged.
- 2026-09-02 - Recorded the v0.76.0 release with its breaking -x flag change.
- 2026-09-18 - Recorded v0.78.0 (September 16) and its breaking hook-context-key rename.
- 2026-09-20 - Corrected the release count to about 150 (the earlier 78 was an undercount) and refreshed stars and tracker counts; v0.78.0 remains latest.
- 2026-09-21 - Recorded v0.79.0 (September 21) and its breaking `--no-cd -x` semantics change, and refreshed stars and tracker counts.
- 2026-09-29 - Recorded v0.80.0 (September 27), a performance-and-fixes release with breaking changes to squash-time commit hooks and the hook-log JSON `branch` field.
- 2026-10-07 - Added the max-sixty/worktrunk star history chart to the Status section.
- 2026-10-26 - Re-verified in rotation: all cited sources re-fetched and live (repo, v0.80.0 release tag, site, hook docs, README, the Claude Squad cross-link); the push date refreshed to 2026-10-26, v0.81.0 still latest.
- 2026-11-04 - Re-verified in rotation: all cited sources re-fetched and live (repo API, site, hook docs, README, the v0.81.0 release tag, the Claude Squad cross-link); the push date refreshed to 2026-11-04 and the release reference moved to the v0.81.0 tag, still latest.
- 2026-11-13 - Rotation re-verification (every cited URL re-fetched live); no factual drift.
- 2026-11-15 - Volatile refresh: Recorded v0.82.0 (2026-11-14) as the latest release, the push date refreshed to 2026-11-15.
- 2026-11-22 - Rotation re-verification (every cited URL re-fetched live: repository, README, worktrunk.dev, the hook documentation, the v0.81.0 release page, the Claude Squad comparison) with v0.83.0 (2026-11-21, experimental PyPI wheels and JSON Schemas for the config files) recorded as the latest release, the push date refreshed to 2026-11-21.
- 2026-11-25 - Volatile refresh: the push date refreshed to 2026-11-25, v0.83.0 still the latest release; main's unreleased shell uninstall fix recorded.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-27, v0.83.0 still the latest release; main's unreleased batch recorded (a bare root's missing default-branch worktree reported without a panic, a failed directory change reported by the PowerShell wrapper).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v0.84.0 (2026-12-08).
- 2026-12-14 - Recorded the v0.85.1 release (2026-12-13).
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through `gh api`); the default branch pushed 2026-12-18, v0.85.1 still the latest release.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api: pushed 2026-12-30, repo-level, not archived); v0.85.1 (2026-12-13) still the latest release with the default branch at 2026-12-30, and the README re-read still carrying the worktree-and-hooks model.
- 2026-12-31 - Recorded the release line moving to v0.86.0 (2026-12-30) past v0.85.1 (GitHub API and releases feed).

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Claude Squad](../claude-squad/index.md) - the TUI-supervisor alternative
- [dmux](../dmux/index.md) - the tmux-centric alternative
- [OpenChamber](../../surfaces/openchamber/index.md) - the session-cockpit layer above the same worktrees

## References

- https://github.com/max-sixty/worktrunk - repository, README, commands, license
- https://worktrunk.dev - documentation and agent-integration guides
- https://worktrunk.dev/hook/ - hook types, blocking semantics, and the approval security model
- https://github.com/max-sixty/worktrunk/releases/tag/v0.81.0 - latest release, cadence, and breaking changes
- https://github.com/max-sixty/worktrunk/releases/tag/v0.83.0 - the PyPI-wheel and config-schema release notes (fetched 2026-11-22)
- https://raw.githubusercontent.com/max-sixty/worktrunk/HEAD/README.md - quick start and the maintainer's own positioning
- https://github.com/smtg-ai/claude-squad - comparison data for the TUI alternative
