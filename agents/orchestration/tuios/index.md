---
title: tuios
created: 2026-10-28
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, terminal, go, worktrees]
readability: 3
audience_notes: >
  Engineers who live in the terminal and run several coding-agent CLIs, deciding whether a terminal multiplexer can replace their agent dashboard.
  Assumes you know tmux and git worktrees.
---

tuios is a MIT-licensed Go terminal window manager that knows what the coding agents in its panes are doing, with per-pane agent state, one Inbox for everything the agents wait on, agent-to-agent mail, and worktree fan-out.

## What it is

A Go terminal window manager maintained solo by Gaurav Gosain that knows what the coding agents in its panes are doing: per-pane agent state, one inbox for everything the agents wait on, agent-to-agent mail, and worktree fan-out that runs one prompt in several agents side by side.
It detects about two dozen agent CLIs, with roughly twenty harnesses reporting state directly, and reaches beyond the local terminal through a daemon that keeps sessions alive, SSH and web modes, phone pairing, and compatibility with tmux and herdr tooling.
Free and open source under MIT.

## Status

**Active.**
Pushed 2026-12-31 (repo-level, GitHub API).
Latest release v0.14.0, published 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Gaurav-Gosain/tuios&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Gaurav-Gosain/tuios&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Gaurav-Gosain/tuios&type=date&legend=top-left" />
</picture>

## Strengths

- The deepest agent-state integration in the terminal family: five detection tiers (hook, OSC 7501, herdr protocol, screen rules, process) and an `unknown` state that refuses to call a silent pane idle.
- Worktree fleets with side-by-side attempts, per-pane grants that bound what an agent's pane may do, and per-turn checkpoints that make agent work reviewable and reversible.

## Cautions

- Solo-maintained and pre-1.0; the release log is a steady stream of self-found terminal-emulation bugs, which shows diligence but also churn.
- Zero independent coverage: no HN thread above 5 points and no press beyond a directory badge.
- Isolation is per-pane grants, not sandboxing; agents still run as full terminal programs on your machine.

## Pricing

Does not apply: MIT, free, supported by a Ko-fi link.

## Compared to

dmux gives each task pane its own worktree but has no agent state or Inbox; tuios is that idea with the agent layer built in.
herdr owns terminals and reports agent state for 18 CLIs, and tuios deliberately answers herdr's socket protocol instead of fighting it; pick herdr for the daemon-first design and tuios for tiling, graphics, and fleets.
Claude Squad runs agents in tmux sessions with worktrees but without the state detection, mail, review, and ship surfaces.

## Bottom line

Recommended for terminal-first engineers running several agent CLIs who want one screen, one inbox, and worktree fan-out with review built in.
Not for GUI-first teams, and not for anyone whose threat model needs sandboxed isolation rather than grants.

## Changes


- 2026-10-28 - Created.
- 2026-11-01 - Recorded v0.12.1 (2026-10-31) as the latest release.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; v0.12.1 still the latest release.
- 2026-11-13 - Rotation re-verification (every cited URL re-fetched live); no factual drift, the push date already refreshed to 2026-11-13 in the volatile pass.
- 2026-11-15 - Volatile refresh: Recorded v0.13.1 (2026-11-15) as the latest release, the push date refreshed to 2026-11-15.
- 2026-11-16 - Recorded v0.13.2 (2026-11-15, agents-view polish for many-agent runs, with a live daemon upgrade) as the latest release.
- 2026-11-17 - Recorded v0.13.3 (2026-11-16, four privately reported security issues closed and the focus-keys regression fixed) as the latest release, the push date refreshed to 2026-11-17.
- 2026-11-25 - Volatile refresh: the push date refreshed to 2026-11-25, v0.13.3 still the latest release; main's unreleased batch recorded (the sim daemon no longer reloading XDG paths, scratch panes counted and named in tuios ls).
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v0.13.3 still the latest release, the push date refreshed to 2026-11-27, main's unreleased batch recorded (git marks, changes, and review in the Files view, named holds that every session of a daemon sees, a crew skill topic for the state a lead keeps).
- 2026-12-12 - Rotation re-verified: every cited URL re-fetched live (the repo API behind the shared unauthenticated limit re-read through gh api); main pushed 2026-12-12, v0.13.3 (2026-11-16) still the latest release, no factual drift.
- 2026-12-22 - Rotation re-verified: every cited URL re-fetched live (the repo API behind the shared unauthenticated limit re-read through gh api); main pushed 2026-12-20 with v0.13.3 (2026-11-16) still the latest release, no factual drift.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api: pushed 2026-12-30, repo-level, not archived); v0.13.3 (2026-11-16) still the latest release with the default branch at 2026-12-29, and the AGENT_STATE.md guide re-read still grounding the agent-state and Inbox claims.
- 2026-12-31 - Recorded the release head moving to v0.14.0 (2026-12-30) past v0.13.3 (GitHub releases feed).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the command names, the harness enumerations, and the protocol and feature detail; the facts and the references that still ground claims are unchanged.

## See also

- [herdr](../herdr/index.md) - the terminal-runtime member whose socket protocol tuios answers.
- [dmux](../dmux/index.md) - the worktree-per-pane tmux TUI that tuios extends with the agent layer.
- [Claude Squad](../claude-squad/index.md) - the minimal tmux-and-worktree seat in the same family.
- [hcom](../hcom/index.md) - the pure messaging fabric behind tuios's built-in agent mail.

## References

- https://github.com/Gaurav-Gosain/tuios - repository, README feature tables, and license (as of 2026-10-28).
- https://tuios.dev/ - the documentation site grounding the agents, worktrees, ship, and release-history claims.
- https://raw.githubusercontent.com/Gaurav-Gosain/tuios/main/docs/AGENT_STATE.md - the agent-state guide grounding the detection tiers and mail verbs.
- https://api.github.com/repos/Gaurav-Gosain/tuios - repository metadata, counts, and dates (as of 2026-10-28).
- https://hn.algolia.com/api/v1/search?query=tuios&tags=story - the 5-point 2025 thread grounding the missing-footprint signal.
