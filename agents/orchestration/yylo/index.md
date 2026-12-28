---
title: YYLO
created: 2026-10-21
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, workflows, git-worktrees, evidence]
readability: 3
audience_notes: >
  Engineers who want coding-agent work delegated as bounded tasks with proof: evidence receipts,
  validation at finish, and protected merges, all state kept in Git. Assumes you already run
  at least one agent CLI and read changelogs before upgrading.
---

YYLO is an MIT, Rust-native CLI that coordinates coding agents through a typed task lifecycle: each task records one bounded outcome, runs in its own worktree with session provenance preserved, passes delivery verification at finish, and lands through a merge under Git expected-old-ref protection, with task and kanban state kept in a separate Git-native ledger.

**YYLO's bet is that agent work needs receipts: a task is not done because the agent said so, but because tests, evidence, and a protected merge say so.**

## What it is

An open-source system from JUNO AI INC., rebuilt as a native Rust monorepo on 2026-12-27 (release v3: CLI 0.4.3, yylo-flow 0.2.1, yylo-ledger 1.0.5).
The launcher is the YYLO CLI (`yylo` / `yy`), a sub-1ms, zero-dependency Rust binary that drives harnesses such as Pi, Codex, and agy through `execve(2)` with no resident wrapper process, tracks sessions O(1) per terminal pane, and enforces config-driven safeguards: deny lists for paths and commands, confirm prompts, tool-output truncation receipts, native Git hooks, and one sub-500-token AGENTS.md across harnesses.
The task layer is `yylo-flow`, the optional Rust companion running parallel isolated task worktrees with Git-style task and merge commands over `git merge-tree`.
The memory layer is `yylo-ledger`, the optional Rust companion carrying the ledger, kanban, and wiki commands, so task truth stays Git-native instead of a database.
The npm package `@yylo/cli` still serves the older TypeScript line (0.2.21 as of 2026-12-28) and trails the Rust release line, so installing from npm does not get the rewrite.

## Status

Alive, tiny, and version-young: 65 stars and 11 forks as of 2026-10-21, repository created 2026-01-06 with default-branch pushes through 2026-11-24; npm serves `@yylo/cli` 0.2.16, and the GitHub releases page, which stopped at 0.2.1-rc.14 from 2026-09-02 through the 2026-11-19 check, now carries v0.2.15 and v0.2.16 (both published 2026-11-24, 0.2.16 routing and auditing its cleanup through the public controller launcher and requiring skills 2.1.2), so GitHub tags publish again beside npm, and the CLI pins the Ledger exactly (0.2.9 requires Ledger 0.4.0) (GitHub API, npm, and the Ledger README, as of 2026-11-25).

As of 2026-12-09 YYLO's release line stands at v0.2.17 (2026-12-09), per the GitHub releases feed.
As of 2026-12-17 npm serves `@yylo/cli` 0.2.18 with v0.2.17 (2026-12-09) still the newest GitHub release, per the npm registry and the GitHub releases feed.
As of 2026-12-20 main pushed 2026-12-18 with npm serving `@yylo/cli` 0.2.18 and v0.2.17 (2026-12-09) still the newest GitHub release, per the npm registry and the GitHub releases feed.
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=yylo-dev/yylo&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=yylo-dev/yylo&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=yylo-dev/yylo&type=date&legend=top-left" />
</picture>

No independent coverage exists: no HN thread and no third-party write-up found as of 2026-10-21.
**The README carries 55-plus awesome-list badges, mostly from small lists, which is curated reach without engagement, and the nine months of history are the only evidence there is.**

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) (GitHub API).
As of 2026-12-28 the release line stands at v0.4.3 (2026-12-28), the native Rust rewrite (release v3, published 2026-12-27: CLI 0.4.3, yylo-flow 0.2.1, yylo-ledger 1.0.5), with the repository pushed 2026-12-28 (repo-level) and npm trailing at 0.2.21 on the TypeScript line, per the GitHub releases feed and the npm registry.

## Strengths

- The bounded-task contract (one outcome, constraints, dependencies) plus evidence receipts makes agent work inspectable and stoppable at defined gates.
- Merge land under expected-old-ref protection is a genuine concurrency guard, rare at this layer of the category.
- The Ledger is Git-native, so task truth, dependencies, and receipts survive in the repository and review like code.
- The Benchmark layer turns attempts into comparable, retained evaluation evidence, with judge assessments separated from deterministic checks.
- Multi-agent by design: work routes to Pi, Codex, and other agents while session provenance stays attached.

## Cautions

- 65 stars and zero independent coverage; the badge wall is self-curated, not adoption.
- Exact-version pins across layers (the CLI admits exactly one Ledger version) make upgrades an all-or-nothing dance.
- The ecosystem is one Rust monorepo with the ledger and flow as companion submodules: every layer is one maintainer's bet.
- 0.2.x carried breaking changelog entries (autonomous run/resume refused without dispatch, watch demoted to read-only), and the v0.4 rewrite strands npm users on TypeScript 0.2.21 because the Rust binaries build from source.
- The company behind it (JUNO AI INC.) has no public funding record this note could find.

## Pricing

Free and open source: the CLI is MIT, and the Ledger and Benchmark are MIT as well.
No hosted tier and no paid plan found (as of 2026-10-21).

## Compared to

- [Crewplane](../crewplane/index.md): both make the workflow the durable artifact; Crewplane renders each stage to disk as Markdown, while YYLO enforces a task lifecycle with validation and merge protection.
- [Worktrunk](../worktrunk/index.md): owns the worktree lifecycle with hooks; YYLO adds task state, evidence, and protected merges on top of the worktree it creates per task.
- [The Perfect Orchestrator](../the-perfect-orchestrator/index.md): the adversarial answer to worker overconfidence; YYLO's verification is checklist- and evidence-based rather than worker-versus-worker.

## Bottom line

Recommended for solo engineers who want bounded, receipt-backed agent tasks with protected merges and a Git-native paper trail.
Not for teams wanting a GUI, and not without tolerance for 0.2.x churn and exact-pin upgrades.

## Changes


- 2026-10-21 - Created.

- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup (the light source carried the dark-theme parameter; the theme parameter now sits only on the dark source).
- 2026-11-04 - Re-verified in rotation: all cited sources re-fetched and live (repo API, site, docs, changelog, npm, releases, the Ledger README); npm refreshed to 0.2.13, pushes through 2026-11-03, the exact Ledger 0.4.0 pin and the GitHub train stopping at 0.2.1-rc.14 both unchanged.
- 2026-11-13 - Rotation re-verification (every cited URL re-fetched live); no factual drift (yylo.dev now canonicalizes to www.yylo.dev), the release train still stopped at 0.2.1-rc.14 (2026-09-02).
- 2026-11-19 - Rotation re-verification: every cited URL re-fetched live (repo API, site, docs, changelog, npm latest, releases, the Ledger README); npm moved to 0.2.14 and the default branch to pushes through 2026-11-13, the GitHub releases page still stopping at 0.2.1-rc.14.
- 2026-11-25 - Volatile refresh: npm moved to 0.2.16 and the GitHub releases page resumed with v0.2.15 and v0.2.16 (both 2026-11-24) after stopping at 0.2.1-rc.14, which corrects the moved-to-npm reading, default-branch pushes through 2026-11-24.
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v0.2.17 (2026-12-09).
- 2026-12-14 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v0.2.17 (2026-12-09) still the latest release with main pushed 2026-12-11.
- 2026-12-17 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v0.2.17 (2026-12-09) still the newest GitHub release with main pushed 2026-12-11, npm moved to 0.2.18, the Ledger 0.4.0 pin unchanged, and What it is's stale 0.2.13 npm version repaired.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-28 - Volatile refresh and preflight fix: the repository restructured into the native Rust monorepo (CLI 0.4.3, yylo-flow 0.2.1, yylo-ledger 1.0.5, release v3 of 2026-12-27) with npm trailing at 0.2.21 on the TypeScript line; What it is rewritten against the v0.4 README, and the dead CHANGELOG.md citation (the file was removed by the rewrite) re-grounded on the repository README.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Crewplane](../crewplane/index.md) - the Markdown-workflow runner in the same process-as-artifact seat
- [Worktrunk](../worktrunk/index.md) - the worktree lifecycle YYLO builds its task isolation on
- [The Perfect Orchestrator](../the-perfect-orchestrator/index.md) - the adversarial alternative to evidence-based verification
- [Bernstein](../bernstein/index.md) - the deterministic-scheduler governance layer with the same trust-the-artifact instinct

## References

- https://api.github.com/repos/yylo-dev/yylo - repository, license, counts, and dates (as of 2026-10-21)
- https://yylo.dev/ - the three-layer system, per-layer versions, and the product-direction disclaimers
- https://yylo.dev/docs/ - the documentation index and the ecosystem procedures
- https://github.com/yylo-dev/yylo - the v0.4 native Rust README (launcher, session continuity, zero-token safeguards, and the yylo-ledger and yylo-flow companions); the previously cited CHANGELOG.md was removed from the repository by the rewrite
- https://registry.npmjs.org/@yylo/cli/latest - the npm latest tag (0.2.12 at creation, 0.2.21 as of 2026-12-28), the launchers, and the MIT license
- https://api.github.com/repos/yylo-dev/yylo/releases - the GitHub release train: 0.2.1-rc.14 (2026-09-02) as the last tag through 2026-11-19, v0.2.16 (2026-11-24), v0.2.17 (2026-12-09), and v0.4.3 (2026-12-28, the Rust rewrite) on later re-fetches
- https://raw.githubusercontent.com/yylo-dev/yylo-ledger/main/README.md - the Git-native Ledger contract and the exact-version pin
