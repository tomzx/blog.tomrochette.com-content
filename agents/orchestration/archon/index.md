---
title: Archon
created: 2026-10-07
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, workflow-engine, worktrees]
readability: 3
audience_notes: >
  Engineers who want a coding-agent pipeline that runs the same way every time, and anyone comparing workflow runners.
  Assumes you already run Claude Code or Codex and know what a git worktree is.
---

Archon is Cole Medin's MIT workflow engine for AI coding agents: you define a development process as a YAML graph of deterministic and AI nodes, and it runs that graph reliably, each run in its own git worktree, from the CLI, web UI, Slack, Telegram, GitHub, or Discord.

**Archon's README rebranded it between the 2026-11-17 verification and the 2026-11-22 re-fetch: the October line calling it the first open-source harness builder is gone, replaced by a factory-builder framing (software the first factory, build any factory), and the framing fits what shipped, the bundled SDLC pack taking an issue to a merged pull request while the harnesses stay yours (Claude Code SDK, Codex SDK, or local models via Pi) and Archon owns the structure around them, which is exactly the job Crewplane and Bernstein do with less ambition.**

## What it is

A Bun-built CLI and web application, MIT licensed, installed by script, Homebrew, or Docker, with the docs at archon.diy (23,636 stars, pushed 2026-10-07, as of 2026-10-07).
Workflows live as YAML files in `.archon/workflows/`, committed to your repo: nodes form a DAG with dependencies, loops, and conditional logic; deterministic nodes run bash scripts, tests, and git operations; AI nodes do planning, implementation, and review; a loop node iterates until a condition with fresh context per iteration.
Every workflow run gets its own git worktree, so parallel runs do not collide, and a kicked-off run completes on its own and returns a finished PR with review comments.
Setup runs through Claude Code itself (the guided wizard is a Claude Code session, and compiled binaries want a `CLAUDE_BIN_PATH`), with multi-provider support for the Claude Code SDK, Codex SDK, and local models via Pi.

## Status

Active: created 2025-02-07, 23,687 stars as of 2026-10-15, pushed 2026-11-30 on the dev branch, and the release line woke on 2026-10-17 with v0.12.0 and v0.12.1 after three weeks on v0.11.1, then moved to v0.13.0 on 2026-10-28 (Slack demoted to a plugin, pre-run validation of declared MCP servers, completed runs cleaning up their own worktrees, a faster SDLC merge queue), to v0.13.1 and v0.13.2 on 2026-10-29 (v0.13.1 broke the provider plugin protocol to version 3 with exact-name workflow matching, and v0.13.2 shipped the same day to repair the 0.13.0 upgrade path that break refused), and to v0.15.0 on 2026-11-25, v0.16.0 on 2026-11-26, v0.16.1 on 2026-11-27, and v0.17.0 and v0.17.1 on 2026-11-28 and v0.17.2 on 2026-11-30 (a release install a coding agent can set up end to end: no sudo for the installer, pack bindings from the repository alone, and stages that wait for a pull request's checks to settle), after v0.14.0 on 2026-11-07 (Archon CLI v0.14.0, breaking: the bundled SDLC pack reaches GitHub only through the forge plugin, and `archon metrics` measures the factory) (GitHub API, as of 2026-11-17). The default branch, dev, was pushed 2026-11-30 (GitHub API, as of 2026-12-01).
The v0.12.0 release notes name providers becoming separate installs for release binaries, SDLC-pack intake, build, and merge queues, runs that wait out usage and rate limits, and workflows that run without a database while keeping durable state.
The README rebrand landed in this window: the pitch now opens "Archon is a factory builder" with the bundled SDLC pack named as the first factory and "build any factory" as the general claim, while the 363-of-524 self-measurement sentence stands unchanged (README re-fetched 2026-11-22), and development continues on the default branch without a release since v0.14.0, the pushes carrying pull-request merge-state reporting, worktree runs for local repositories with no remote, and native schedule log paths.
Two releases then followed the quiet stretch: v0.15.0 (2026-11-25, runs belonging to items, a stage handing off to the next through a binding instead of pausing, an install with no server or webhooks running the whole loop, and the provider plugin protocol moving to 4) and v0.16.0 (2026-11-26, an item recording when it is done, a failure with an unknown outcome stopping its run instead of repeating it, a stage able to wait for a review on a pull request, and `returns.final` removed), per the GitHub releases feed as of 2026-11-27.

As of 2026-12-19 the latest release is v0.20.2 (2026-12-19, a patch on the 0.20 line: `archon chat` exits 1 when its message fails, commands work from the home directory again, scheduled runs work on Windows, and a reply cut off at the output limit can no longer pass as a node's structured output) after v0.20.1 (2026-12-18, the first 0.20 release with working binaries: v0.20.0 was tagged but its release build failed, so it shipped none), per the GitHub releases feed.

As of 2026-12-29 the line stands at v0.21.0 (2026-12-28, a breaking release: event sources and bindings became their own files under `~/.archon/events` and no label or webhook starts work until `archon event move` runs, a plugin marketplace arrived, events apply without a restart, and Archon keeps running when PostgreSQL, a plugin, or one project fails) past v0.20.2 (2026-12-19), per the GitHub releases feed.
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=coleam00/Archon&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=coleam00/Archon&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=coleam00/Archon&type=date&legend=top-left" />
</picture>

The project restarted on this workflow-engine concept in 2026 after an earlier life as an agent-building platform, which the repo's created date predates; the current line is the one this note covers.
Trendshift carried its badge during the 2026 surge, and its HN footprint is minimal (a single 1-point submission), so the adoption case is the star curve and the docs, not independent coverage.

As of 2026-12-03 v0.18.0 (2026-12-02) is the latest release: ended runs' files are removed after 14 days by default (`retention.days: false` turns retention off, the release's one breaking change), the home reports what it holds, item merges are recorded however a change was merged, an install can limit who starts work with a label, and the software factory pack 0.18.0 needs this version, per the GitHub releases feed.
As of 2026-12-11 v0.19.0 (2026-12-10, Pi and ChatGPT subscriptions reaching providers as request data and Claude, Codex, and Pi running on their latest SDKs) is the latest release, per the GitHub releases feed.
As of 2026-12-29 the repository reads pushed 2026-12-29 with the dev default branch's head commit the same day, v0.21.0 (2026-12-28) still the release head (GitHub API).
As of 2026-12-30 the release head reads v0.21.2 (2026-12-29), past v0.21.1 (2026-12-29) and v0.21.0 (2026-12-28), the two 2026-12-29 cuts having followed the same-day reading that still named v0.21.0 (GitHub releases feed).

## Strengths

- The determinism pitch is the category's sharpest: the workflow owns phases, gates, and artifacts, and the model fills in intelligence only inside nodes, so the same input walks the same path.
- Worktree-per-run isolation is native rather than a recommendation, which is what makes five parallel fixes safe.
- Workflow files are versioned in the repo and portable across triggers, so the process survives tool changes and travels with the code.
- Trigger breadth (CLI, web, Slack, Telegram, GitHub, Discord) covers the fire-and-forget and the delegate-from-chat cases in one engine.

## Cautions

- The engine currently assumes the Claude Code ecosystem for setup and binaries, so non-Claude shops start with friction despite the Codex and Pi support.
- One lead maintainer's project with fast star growth, the profile that has produced most of this category's orphaned tools.
- YAML workflow graphs re-introduce the configuration surface that plain-Python runners avoid, and complex DAGs will need debugging tools the young web UI may not have yet.
- The retired "first open-source harness builder" primacy claim was marketing over a category that already holds a dozen workflow runners, and its factory-builder successor (2026-11-22) widens the promise further, to any process you can describe, well beyond the issue-to-PR pipeline that actually ships; the differentiator remains the worktree-per-run isolation and trigger breadth.

## Pricing

Free and open source under MIT; there is no paid tier, so pricing does not apply.
Costs are your harness subscriptions and tokens, plus the compute for parallel worktrees.

## Compared to

- [Crewplane](../crewplane/index.md): the minimal CLI workflow runner that turns agent stages into resumable Markdown; Archon adds worktree isolation, triggers, and a UI at the cost of a heavier install.
- [Bernstein](../bernstein/index.md): the governance layer running parallel agents behind merge gates on a deterministic scheduler; Archon is the developer-facing sibling where Bernstein is the audit-facing one.
- [Ruflo](../ruflo/index.md): the meta-harness with 100-plus agents and swarms; Archon bets on fewer, structured workflows instead of many agents.

## Bottom line

**Recommended for engineers who keep re-explaining their process to agents and want it encoded once as a repo-committed workflow with parallel worktree runs.**
Not for teams outside the Claude Code ecosystem today, and not for anyone who needs a governance-grade audit trail, where Bernstein's lane is stronger.

## Changes

- 2026-10-07 - Created.
- 2026-10-18 - Re-verified in rotation (all cited URLs re-fetched, none dead); recorded the release line waking: v0.12.0 and v0.12.1 on 2026-10-17, provider installs split from release binaries, SDLC-pack queues, rate-limit-aware runs, and database-optional durable workflows.
- 2026-10-31 - Re-verified in rotation (all cited URLs re-fetched live); recorded v0.13.1 and v0.13.2 (both 2026-10-29), the provider-plugin protocol 3 break and its same-day repair.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-03; v0.13.0 still the latest release.
- 2026-11-08 - Re-verified in rotation (every cited URL re-fetched live); recorded v0.14.0 (2026-11-07, the breaking forge-plugin-only SDLC delivery plus `archon metrics`) as the latest release, with the dev-branch push refreshed to 2026-11-07.
- 2026-11-17 - Re-verified in rotation (every cited URL re-fetched live: repository, repo API, docs, releases, README); claims hold, v0.14.0 still the latest release, the dev-branch push refreshed to 2026-11-17 (an item-scoped run-context change).
- 2026-11-22 - Volatile refresh: recorded the README's factory-builder rebrand out of rotation on the people-and-publications worker's handoff (the October first-open-source-harness-builder line retired, the 363-of-524 claim kept), with default-branch development continuing and no release since v0.14.0.
- 2026-11-25 - Volatile refresh: the push date refreshed to 2026-11-25, v0.14.0 still the latest release; main's unreleased batch recorded (attention rows for refused, dead-preparer, and newest-failed runs, forge operation help).
- 2026-11-27 - Volatile refresh: recorded v0.15.0 (2026-11-25, runs belong to items, provider plugin protocol 4) and v0.16.0 (2026-11-26, items record completion, `returns.final` removed) ending the release gap after v0.14.0.
- 2026-11-29 - Volatile refresh: recorded the release line running to v0.17.1 (2026-11-28) through v0.15.0, v0.16.0, and v0.16.1.
- 2026-12-01 - Volatile refresh: recorded v0.17.2 (2026-11-30, a coding agent can set up a release install end to end) and the dev branch push to 2026-12-01; the 2026-11-25 unreleased-batch reading was dropped as predating the v0.15.0 through v0.17.2 releases.
- 2026-12-03 - Volatile refresh: recorded v0.18.0 (2026-12-02, 14-day run-file retention on by default as the breaking change) as the latest release.
- 2026-12-11 - Volatile refresh: recorded v0.19.0 (2026-12-10) as the latest release.
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched live; v0.19.0 as recorded above still the release head, the repository pushed 2026-12-11.
- 2026-12-20 - Rotation re-verified: every cited URL re-fetched and live; v0.20.2 (2026-12-19) still the latest release, the dev default branch pushed 2026-12-19 (GitHub API).
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-23 (repo-level, GitHub API).

- 2026-12-29 - Volatile refresh: recorded the breaking v0.21.0 release (2026-12-28: event files under ~/.archon/events requiring `archon event move`, a plugin marketplace, crash isolation for PostgreSQL, plugins, and projects).
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through gh api behind the shared unauthenticated limit); the dev default branch pushed 2026-12-29 with v0.21.0 (2026-12-28) still the latest release, no factual drift past the volatile record above.

## See also

- [Crewplane](../crewplane/index.md) - the minimal workflow runner sharing this category seat
- [Bernstein](../bernstein/index.md) - the deterministic parallel-agent sibling with the audit focus
- [Ruflo](../ruflo/index.md) - the many-agent alternative to Archon's structured workflows
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/coleam00/Archon - repository, MIT license, the workflow YAML model, worktree isolation, and the trigger list (fetched 200, 2026-10-07 and 2026-10-18)
- https://api.github.com/repos/coleam00/Archon - stars, created date, and push date for the as-of status (fetched 200, 2026-10-07 and 2026-10-18)
- https://archon.diy/docs/ - the docs hub: workflow engine definition, portability claims, multi-provider support (Claude Code SDK, Codex SDK, Pi), and install paths (fetched 200, 2026-10-07 and 2026-10-18)
- https://api.github.com/repos/coleam00/Archon/releases - the v0.11.1 release of 2026-09-25 (fetched 2026-10-07); v0.12.0 and v0.12.1 of 2026-10-17 (re-fetched 2026-10-18); v0.13.0 of 2026-10-28 and v0.13.1/v0.13.2 of 2026-10-29 (re-fetched 2026-10-31); v0.14.0 of 2026-11-07 (re-fetched 2026-11-08)
- https://raw.githubusercontent.com/coleam00/Archon/HEAD/README.md - the setup flow through Claude Code, the CLAUDE_BIN_PATH requirement, and the deterministic-versus-mood argument (fetched 200, 2026-10-07 and 2026-10-18; re-fetched 2026-11-22 with the factory-builder rebrand in place and the 363-of-524 sentence unchanged)
