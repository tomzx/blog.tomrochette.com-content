---
title: Jean
created: 2026-10-12
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, agentic-development-environments, llm=glm-5.4, worktrees, dev-environment, self-hosted]
readability: 3
audience_notes: >
  Engineers who want one workspace for parallel coding agents across a laptop and their own servers.
  Assumes you know what a git worktree is and run at least one CLI coding agent.
---

Jean is an Apache-2.0 dev environment for AI agents from the coolLabs team behind Coolify: a Tauri desktop app (or a headless `jean-server`) that gives every task its own git worktree, runs nine coding CLIs in parallel, and shows local and remote projects in one sidebar.

**Its bet is that local and remote belong in the same window: a server project is not a second tool, it is the same sidebar entry, and closing your laptop does not stop the work.**

## What it is

Jean is a free Apache-2.0 desktop app, with a headless server mode for Linux boxes, from coolLabs Solutions Kft., the team behind the self-hosting platform Coolify.
Every task gets its own git worktree with agents running in parallel, and projects on remote servers you add over SSH appear next to local ones in the same sidebar, with the work continuing when your laptop closes.
It supports nine coding-agent backends, each task choosing its own backend, model, and thinking level.

## Status

**Active.**
Pushed 2026-12-28 (GitHub API, as of 2026-12-30), with 130 open issues as of 2026-11-25.
Latest release v1.1.6, published 2026-12-17.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=coollabsio/jean&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=coollabsio/jean&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=coollabsio/jean&type=date&legend=top-left" />
</picture>

## Strengths

- **Local and remote projects in one sidebar, with work continuing on the server when your laptop closes**: the headless server is an install target from inside the app, not a separate deployment.
- Worktree automation is the core loop: create, archive, restore, delete, labels, filters, multiple sessions per worktree, and checkpoints of GitHub issues or PRs as new worktrees.
- The integration surface is wide for a 1.0: GitHub issues, PRs, security alerts, advisories, Dependabot, checkout-as-worktree, auto-archive on merge, plus Linear and Sentry intake.
- Mr. Robot (beta) polls open GitHub issues, creates one worktree per issue, and drafts plans for approval, the issue-to-agent loop without a separate queue product.
- The opinionated plugins attack the token bill directly: RTK claims 60 to 90 percent cuts on tool output, and every Magic prompt is editable per backend and mode.

## Cautions

- The desktop app is tested on macOS only; Windows and Linux builds are explicitly marked "testers needed" on jean.build, and glibc Linux runs from source.
- 131 open issues against 161 forks says the 1.0.x line is absorbing its first working user base, and the project is eight months old.
- The opinionated defaults are behavior changes by design: RTK rewrites tool output and Caveman makes replies terse, so agents run differently than their stock CLIs.
- One vendor shares velocity with Coolify, so Jean's roadmap competes with a 62.9k-star flagship for the same team's attention.

## Pricing

Pricing does not apply: the app and server are free and Apache-2.0, with jean.build promising "free forever" and sponsorships as the support model.
The costs are the coding-CLI subscriptions and model tokens your backends already bill.

## Compared to

- [Emdash](../emdash/index.md): the other local-plus-remote workspace; Emdash is SSH-first with credentials in the OS keychain, Jean adds the server-as-sidebar model and deeper tracker integrations.
- [Conductor](../conductor/index.md): the polished closed-source Mac incumbent; Jean is open source, cross-platform-bound, and self-hostable.
- [Helmor](../helmor/index.md): the local-first workbench carrying a task through review, test, merge, and one-click PR; Jean's loop stops at PR and relies on the backends' own flows.

## Bottom line

**Recommended for engineers who run several coding CLIs, keep projects on more than one machine, and want worktree-per-task discipline in one Apache-2.0 window.**
Not for Windows or Linux desktop users who need a proven build today, or for anyone who wants a vendor-neutral plugin ecosystem rather than one team's opinions.

## Changes

- 2026-10-12 - Created from the 2026-10-12 candidate scan, with the no-HN-footprint record and the one-vendor risk recorded as the critical angle.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup (the light source carried the dark-theme parameter; the theme parameter now sits only on the dark source).
- 2026-11-03 - Re-verified in rotation: all cited sources re-fetched and live (repo, README, releases, site, Coolify repo, HN search); the push date refreshed to 2026-11-03, v1.0.13 (2026-10-28) still the latest release.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; v1.0.13 still the latest release.
- 2026-11-12 - Rotation re-verification (every cited URL re-fetched live: repository, README, releases, site, Coolify repo, HN search); the push date refreshed to 2026-11-12, v1.0.14 (2026-11-06) still the latest release, the no-HN-footprint record standing.
- 2026-11-13 - Volatile refresh: Recorded v1.0.15 (2026-11-12) as the latest release, the push date refreshed to 2026-11-13.
- 2026-11-16 - Recorded v1.0.16 (2026-11-15, auto-compact window options across backends) as the latest release, the push date refreshed to 2026-11-15.
- 2026-11-25 - Rotation re-verified, every cited URL re-fetched and live; v1.0.16 still the latest release, the push date refreshed to 2026-11-24 with main's unreleased coordinator batch recorded (worktrees removed automatically after their pull request merges, delegated session updates reported reliably).
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-27, v1.0.16 still the latest release; main's unreleased batch recorded (context size and session token totals in the Details menu, stuck self-update loading states cleared, false Cursor auth timeouts on Windows stopped).
- 2026-11-29 - Volatile refresh: recorded v1.0.17 and v1.0.18 (both 2026-11-28) as the latest releases.
- 2026-12-01 - Volatile refresh: recorded v1.0.19 (2026-11-30, the UI and UX release) as the latest release and main's three commits past it.
- 2026-12-03 - Volatile refresh: recorded v1.0.20 (2026-12-02, the worktree tabs and dark-mode default release) as the latest release.
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v1.1.0 (2026-12-08).
- 2026-12-14 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v1.1.0 (2026-12-08) still the latest release with main pushed 2026-12-14.
- 2026-12-15 - Recorded the v1.1.1 release (2026-12-15).
- 2026-12-16 - Recorded the v1.1.3 release (2026-12-15) after v1.1.2.
- 2026-12-17 - Recorded the v1.1.4 release (2026-12-16).
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-24 (repo-level, GitHub API).
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api`); the push refreshed to 2026-12-28 with v1.1.6 (2026-12-17) still the latest release, and the Algolia query still returns zero threads, the no-HN-footprint record standing.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the stack and backend enumerations, the fetch trail, and the command mention; the facts and the references that still ground claims are unchanged.
- 2027-01-02 - Moved to the agentic development environments category on the owner's instruction; See-also links repointed and the category tag swapped.

## See also

- [Orchestration Feature Matrix](../agentic-development-environments-feature-matrix/index.md) - the category comparison this note joins
- [Emdash](../emdash/index.md) - the SSH-first ADE at the adjacent point of the local-remote axis
- [Conductor](../conductor/index.md) - the closed Mac incumbent this undercuts on license
- [Helmor](../helmor/index.md) - the local-first workbench with the deeper merge loop

## References

- https://github.com/coollabsio/jean - repository, issue count, dates, Apache-2.0 license, and the nine-backend list, as of 2026-10-15 (fetched through the GitHub API)
- https://github.com/coollabsio/jean/blob/main/README.md - architecture (Tauri, React, Rust), jean-server model, integrations, Mr. Robot, and the opinionated plugins
- https://jean.build - product site, "free forever" positioning, macOS-tested caveat, 20k-plus community claim, and the coolLabs Solutions Kft. ownership
- https://api.github.com/repos/coollabsio/jean/releases - the release feed behind the latest-release line
- https://api.github.com/repos/coollabsio/coolify - the 62.9k-star Coolify repository grounding the vendor-identity claim, as of 2026-10-12
