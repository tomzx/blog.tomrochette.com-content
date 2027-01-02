---
title: Crystal
created: 2026-08-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, orchestration, git-worktrees, desktop-app]
readability: 3
audience_notes: >
  Engineers tracking the consolidation of worktree-manager tools, or evaluating Nimbalyst as a successor product.
  Assumes familiarity with running Claude Code or Codex sessions locally.

---

Crystal was an MIT-licensed desktop app from Stravu for running multiple Claude Code and Codex sessions in parallel git worktrees; it was deprecated in February 2026 and replaced by Nimbalyst, a broader visual workspace from the same team.

**Its pivot is the clearest signal in this category that a pure worktree-session manager is a feature, not a standalone product.**

## What it is

A deprecated MIT-licensed Electron desktop app from Stravu for running multiple Claude Code and Codex sessions in parallel git worktrees, each session isolated with built-in git operations like rebase, squash, and diff review.
It ran on macOS first and Linux later.
Deprecation points users to Nimbalyst, the successor from the same team, which keeps the worktree isolation and adds visual editors, a session kanban, and free MIT-licensed desktop and iOS apps for individuals.

## Status

**Dead.**
Quiet since a last push on 2026-02-26 (GitHub API).
68 open issues as of 2026-10-02 (GitHub API).
Latest release v0.3.5, published 2026-02-26.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=stravu/crystal&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=stravu/crystal&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=stravu/crystal&type=date&legend=top-left" />
</picture>

## Strengths

- While alive, it did one thing well and got praised for it in competitor launch threads, including Conductor's.
- Worked with existing local checkouts instead of requiring fresh clones through GitHub OAuth.
- The successor inherits the same worktree-isolation core, so the migration path is real rather than rhetorical.
- Full history remains open source for anyone who wants to fork the simpler product.

## Cautions

- The tool you can download today is unmaintained; treat any new install as a fork-first decision.
- Nimbalyst is a much broader bet (editors, teams, mobile) from a small team, and pivots this wide often thin out execution.
- Monetization for Nimbalyst rests on teams and enterprise tiers that are still forming.
- The category context matters: Conductor stayed a session manager, raised $22M, and then joined Meta with a wind-down announced 2026-11-04, which now reads as support for the pivot thesis rather than against it.

## Pricing

Crystal was free and MIT.
Nimbalyst is free for individuals with MIT-licensed desktop and iOS apps, and sells teams and enterprise tiers.

## Compared to

- [Conductor](../../agentic-development-environments/conductor/index.md): the counterexample, a funded pure session manager that kept shipping until it joined Meta with a wind-down announced 2026-11-04.
- [Claude Squad](../claude-squad/index.md): the terminal equivalent, still maintained, same minimal scope Crystal abandoned.
- [dmux](../dmux/index.md): a newer terminal tool betting the minimal scope still works.

## Bottom line

**Recommended only as a case study, not as a tool to adopt; if the idea appeals, evaluate Nimbalyst on its own merits.**
My disagreeable claim: Stravu read the market correctly, because harness CLIs were going to commoditize session multiplexing, and pivoting early beat competing head-on with Conductor's $22M.

## Changes

- 2026-08-24 - Created in the Orchestration category seed, kept as a death record for the February 2026 deprecation.
- 2026-10-07 - Added the stravu/crystal star history chart to the Status section.
- 2026-10-18 - Re-verified in rotation: all cited sources re-fetched and live (repository still public and not GitHub-archived, Nimbalyst's site, both HN threads); no factual drift in the death record.
- 2026-10-29 - Re-verified in rotation: all cited sources re-fetched and live (deprecation notice, repository, Nimbalyst site, both HN threads); no factual drift in the death record.
- 2026-11-06 - Re-verified in rotation: all cited sources re-fetched and live, no drift in the death record itself; the Conductor references updated now that Conductor announced it is joining Meta with a wind-down on 2026-11-04, which the Cautions read as support for the pivot thesis.
- 2026-11-14 - Re-verified in rotation: all cited sources re-fetched and live (deprecation notice, repository, Nimbalyst site, both HN threads); no drift in the death record.
- 2026-11-22 - Re-verified in rotation: all cited sources re-fetched and live (repository API, repository, Nimbalyst site, both HN threads); no drift in the death record.
- 2026-12-07 - Recorded the last release, v0.3.5 (2026-02-26), whose notes point to Nimbalyst as the successor and say Crystal will not be updated.
- 2026-12-13 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the repository still quiet since 2026-02-26 with v0.3.5 the last release and nimbalyst.com still carrying the Teams offering, no factual drift..
- 2026-12-22 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit re-read through gh api); the death record stands, repository quiet since 2026-02-26 with v0.3.5 the last release, no factual drift.
- 2026-12-27 - Rotation re-verified: every cited URL re-fetched live (api.github.com citations re-read through `gh api`); the dead record stands unchanged (v0.3.5, default branch quiet since 2026-02-26).
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations re-read through the authenticated client, v0.3.5 re-confirmed at 2026-02-26, the repository still quiet); nimbalyst.com still carrying the agent-management successor.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the marketing pitch, the README commentary, and the feature enumeration; the facts and the references that still ground claims are unchanged.

## See also

- [Conductor](../../agentic-development-environments/conductor/index.md) - the funded counterexample that stayed a session manager
- [Vibe Kanban](../../agentic-development-environments/vibe-kanban/index.md) - the other 2026 exit in this category, a shutdown instead of a pivot
- [Claude Squad](../claude-squad/index.md) - the still-active minimal terminal alternative
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map showing where this layer sits

## References

- https://github.com/stravu/crystal - deprecation notice, migration links, feature history
- https://api.github.com/repos/stravu/crystal - last push 2026-02-26, MIT license
- https://api.github.com/repos/stravu/crystal/releases/tags/v0.3.5 - the v0.3.5 release of 2026-02-26, the last one, whose notes name Nimbalyst the successor (as of 2026-12-07)
- https://nimbalyst.com/ - successor product, licensing, feature set
- https://news.ycombinator.com/item?id=44259353 - author's June 2025 launch thread
- https://news.ycombinator.com/item?id=44594584 - Conductor thread where users recommended Crystal
