---
title: Squad
created: 2026-09-29
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, multi-agent, coding-agents, copilot]
readability: 3
audience_notes: >
  Developers already working in GitHub Copilot CLI who want persistent multi-agent teamwork without hosting a new runtime.
  Assumes you know what agent roles and routing mean.
---

Squad is Brady Gaster's MIT-licensed CLI that assembles persistent, human-led AI agent teams, frontend, backend, tester, lead, as files inside your repository and runs them through GitHub Copilot CLI.

**Squad's bet is that the right multi-agent primitive for coding is a roster of teammate files versioned in the repo, not a framework import, and 3,249 stars in eight months suggest the bet lands.**

## What it is

A CLI (`npm install -g @bradygaster/squad-cli`) whose `squad init` creates a `.squad/` directory holding `team.md`, member files, charters, and routing rules; each member runs in its own context, reads only its own knowledge, and writes back what it learned so the work stays inspectable (README).
Sessions run inside GitHub Copilot CLI (`copilot --agent squad`) by default, and `--client` projects the same team into Claude Code, Kiro, OpenCode, Cursor, OpenAI Codex, or Google Antigravity, each host getting a native coordinator file plus MCP wiring; GitHub authentication stays wired for issues and PRs, and a `--preset default` flag gives a configured team instantly (README, fetched 2026-12-30).
The repo sits at 3,282 stars with 507 forks, MIT, created 2026-02-06, TypeScript (GitHub API, as of 2026-10-15).
It entered this pile from the Awesome Multi-Agent Orchestrators directory's new entries.

## Status

Active: last push 2026-11-19 (default branch, GitHub API, as of 2026-11-25), v2.0.0 went stable on 2026-11-19 (a Fact Checker agent auto-scaffolded during init and cast, and the permission contract using approve-once for Copilot CLI v1.0.54 and later), after the v2.0.0 preview line opened 2026-10-24 and ran through v2.0.0-preview.4 (2026-11-09, all prereleases), with the latest 1.x stable v1.1.0 on 2026-10-20, a dev-to-main promotion riding the release train, after v1.0.1 (2026-10-04, a release-packaging fix for the Homebrew and WinGet publish credentials, one day after v1.0.0 promoted the dev line to main) (GitHub API, as of 2026-11-21).
**The identity record moved: the repository transferred from bradygaster's account into the github organization between the 2026-11-03 verification and 2026-11-07, the old path a 301 redirect, the same organization churn this section recorded on Agent Orchestrator and Ruflo.**
The 1.0.0 wave caps the alpha period: the README no longer carries the alpha badge that earlier releases warned about, though the project is still a solo-maintainer CLI and the API caveats deserve re-reading before you script against it.
Traction is concentrated: npm recorded 11,413 downloads of `@bradygaster/squad-cli` in the month ending 2026-11-15 (npm downloads API, fetched 2026-11-16), down from 13,000 in the window ending 2026-10-26 and 14,360 in the window ending 2026-10-09, with 3,020 in the week ending 2026-11-15.
  As of 2026-12-15 the week ending 2026-12-13 reads 3,342 downloads (npm downloads API), the default branch pushed 2026-12-04 with v2.0.0 (2026-11-19) still the latest release.
  As of 2026-12-20 the repository reads pushed 2026-12-17 with main's head commit 2026-12-04 (side branches) with v2.0.0 (2026-11-19) still the latest release (GitHub API).
  As of 2026-12-23 the repository reads pushed 2026-12-23 with main's head commit 2026-12-23 and v2.0.0 (2026-11-19) still the latest release (GitHub API).
Independent discussion is nearly absent: the largest HN thread I found has 2 points, so the footprint is GitHub plus npm alone, which is itself a signal.

As of 2026-12-30 the repository reads pushed 2026-12-30 (repo-level) with v2.0.0 (2026-11-19) still the latest release (GitHub API).
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=github/squad&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=github/squad&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=github/squad&type=date&legend=top-left" />
</picture>

## Strengths

- **Files-as-teammates is inspectable by design**: charters, routing rules, and member knowledge are versioned Markdown, so the multi-agent setup diffs and reviews like code.
- It rides GitHub Copilot CLI, so there is no new agent runtime to host, authenticate, or pay for separately beyond Copilot access.
- The human-led stance is explicit in the README: people keep accountability for priorities, approvals, and final changes.
- Fast iteration (v0.13.1 by month eight) and a one-flag preset lower the start cost to nearly nothing.

## Cautions

- No longer Copilot-only but multi-host by README claim: `--client` projects the team into six hosts beside Copilot, with a Claude Code plugin and a live `squad dashboard`, and the depth of each host's coverage is untested by third parties (README, fetched 2026-12-30).
- Alpha with documented breaking changes, so team files you build now may need migration later.
- **Community scrutiny is thin**: a 2-point HN thread and no third-party coverage I could find, so traction numbers rest on the maintainer's own channels.
- The teammate-files model is young and unproven at scale; it is a productivity experiment by a single known maintainer, not a supported product.

## Pricing

Free and open source under MIT; Squad itself has no paid tier.
It requires a GitHub Copilot subscription to run sessions, which is the real cost line.

## Compared to

- [MetaGPT](../metagpt/index.md): the role-company framework precedent; MetaGPT hard-codes a software company in Python, Squad keeps roles as editable repo files and runs on Copilot.
- [The Perfect Orchestrator](../the-perfect-orchestrator/index.md): the lead-plus-workers bash pattern; both keep a human lead in charge, but that one orchestrates raw Claude Code sessions while Squad structures teams as files.
- [LoopTroop](../looptroop/index.md): the local GUI orchestrator with council planning; LoopTroop is multi-model and GUI-first, Squad is Copilot-only and repo-first.

## Bottom line

Recommended for individual developers living in GitHub Copilot CLI or one of the six projected hosts who want persistent, reviewable multi-agent teamwork with a human in charge.
Not for anyone who needs a stable, community-validated API today or independent evidence the multi-host projections hold up.

## Changes

- 2026-09-29 - Created when the new-entries list from the Awesome Multi-Agent Orchestrators directory resolved.
- 2026-10-03 - Status move: v1.0.0 published October 3 (dev line promoted to main), the README no longer badges the project alpha, and star count refreshed to 3,251.
- 2026-10-05 - Recorded v1.0.1 (October 4, Homebrew and WinGet publish-auth fix) as the latest release and refreshed the npm monthly downloads.
- 2026-10-07 - Added the bradygaster/squad star history chart to the Status section.
- 2026-10-26 - Re-verified in rotation: all cited sources re-fetched and live (repo, releases, npm registry and downloads, HN thread); push refreshed to 2026-10-26 and npm traction refreshed to 13,000 downloads in the month ending 2026-10-26, down from 14,360 ending 2026-10-09.
- 2026-11-03 - Re-verified in rotation: all cited sources re-fetched and live (repo, README, releases, npm registry and download points, HN item); the push date refreshed to 2026-11-02, v1.1.0 (2026-10-20) still the latest release.
- 2026-11-07 - Recorded the repository's transfer from bradygaster's account into the github organization (old path a 301), moved the star-history chart and repository references to the canonical github/squad paths, and refreshed the push date to 2026-11-06.
- 2026-11-16 - Re-verified in rotation: every cited URL re-fetched live (repository API, README, releases, npm registry and download points, the HN thread); the v2 preview line advanced to v2.0.0-preview.4 (2026-11-09), npm traction refreshed to 11,413 in the month ending 2026-11-15, the push date refreshed to 2026-11-16.
- 2026-11-21 - Volatile refresh: recorded v2.0.0 going stable (2026-11-19, Fact Checker auto-scaffold, approve-once permission contract for Copilot CLI v1.0.54+).
- 2026-12-10 - Re-verified in rotation: every cited URL re-fetched (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through gh api: pushed 2026-12-07, repo-level, after the 2026-11-25 verification, not archived); the record stands unchanged, v2.0.0 still the latest release.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the npm week ending 2026-12-13 reads 3,342 downloads, v2.0.0 (2026-11-19) still the latest release with the default branch pushed 2026-12-04.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); the repository and main both pushed 2026-12-23 with v2.0.0 (2026-11-19) still the latest release.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-24 (repo-level, GitHub API).
- 2026-12-30 - Rotation re-verification with a product change: the README no longer locks Squad to Copilot CLI, projecting the same team files through `--client` into Claude Code, Kiro, OpenCode, Cursor, OpenAI Codex, and Google Antigravity beside Copilot, with a Claude Code plugin and a live `squad dashboard`; the Copilot-lock caution rewritten and the What-it-is and Bottom line updated (README re-read 2026-12-30); v2.0.0 (2026-11-19) still the latest release, the repository pushed 2026-12-30, and npm's trailing month re-read at 15,596 (to 2026-12-28).

## See also

- [MetaGPT](../metagpt/index.md) - the role-based software-company framework Squad echoes with files
- [The Perfect Orchestrator](../the-perfect-orchestrator/index.md) - the lead-and-workers adversarial pattern
- [LoopTroop](../looptroop/index.md) - the GUI-first multi-model alternative
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this column joins

## References

- https://api.github.com/repos/github/squad - GitHub API (200): 3,237 stars, 497 forks, MIT, TypeScript, pushed 2026-09-29, created 2026-02-06 (as of 2026-09-29)
- https://raw.githubusercontent.com/github/squad/main/README.md - README (200): squad init, .squad/team.md, preset, Copilot CLI usage, alpha warning, human-led stance
- https://registry.npmjs.org/@bradygaster%2Fsquad-cli - npm metadata for the package
- https://api.npmjs.org/downloads/point/last-month/@bradygaster/squad-cli - npm downloads API (200): 7,323 downloads, month ending 2026-09-27
- https://api.npmjs.org/downloads/point/last-week/@bradygaster/squad-cli - npm downloads API (200): 2,575 downloads, week ending 2026-09-27
- https://api.github.com/repos/github/squad/releases/latest - releases API (200): v0.13.1, published 2026-08-26
- https://hn.algolia.com/api/v1/items/47157294 - only substantive HN thread (200): 2 points, 2026-02-25 (critical source: near-absent independent discussion)
