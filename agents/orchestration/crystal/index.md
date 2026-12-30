---
title: Crystal
created: 2026-08-24
updated: 2026-12-30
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

An Electron desktop app (macOS first, Linux later) where each agent session got its own worktree, with built-in git operations (rebase, squash, diff viewer) and the ability to build and run the application inside its worktree.
The author pitched it as the first "IVE (Integrated Vibe Environment)" rather than an IDE.
**On deprecation, the README now points all users to Nimbalyst, which keeps worktree isolation but adds visual editors for markdown, mockups, diagrams, spreadsheets, and data models, a session kanban, and an iOS companion app.**
Nimbalyst's desktop and iOS apps are MIT-licensed and free for individuals.

## Status

Dead, superseded by design.
The repository README says "Deprecated: February 2026", and the last push landed 2026-02-26, which matches.
The last release is v0.3.5 (2026-02-26), whose notes recommend migrating to Nimbalyst, the successor product, and say Crystal "will not be updated in the future" (GitHub release, as of 2026-12-07).
As of 2026-10-02 the repo showed 3,123 stars, 196 forks, and 672 commits, with 68 open issues that will not be worked on; 3,130 stars as of 2026-10-15.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=stravu/crystal&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=stravu/crystal&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=stravu/crystal&type=date&legend=top-left" />
</picture>

Nimbalyst itself is actively marketed, with team collaboration free during its beta and SOC-2 positioning on its site.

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

- [Conductor](../conductor/index.md): the counterexample, a funded pure session manager that kept shipping until it joined Meta with a wind-down announced 2026-11-04.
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

## See also

- [Conductor](../conductor/index.md) - the funded counterexample that stayed a session manager
- [Vibe Kanban](../vibe-kanban/index.md) - the other 2026 exit in this category, a shutdown instead of a pivot
- [Claude Squad](../claude-squad/index.md) - the still-active minimal terminal alternative
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map showing where this layer sits

## References

- https://github.com/stravu/crystal - deprecation notice, migration links, feature history
- https://api.github.com/repos/stravu/crystal - last push 2026-02-26, stars, MIT license
- https://api.github.com/repos/stravu/crystal/releases/tags/v0.3.5 - the v0.3.5 release of 2026-02-26, the last one, whose notes name Nimbalyst the successor (as of 2026-12-07)
- https://nimbalyst.com/ - successor product, licensing, feature set
- https://news.ycombinator.com/item?id=44259353 - author's June 2025 launch thread
- https://news.ycombinator.com/item?id=44594584 - Conductor thread where users recommended Crystal
