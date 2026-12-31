---
title: Crewplane
created: 2026-09-27
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=deepseek-v4.1-flash, llm=glm-5.3-flash, orchestration, workflows, cli, markdown]
readability: 3
audience_notes: >
  Engineers who want their agent process versioned in the repository and auditable on disk.
  Assumes you already run at least one agent CLI and are comfortable editing Markdown and YAML front matter.
---

Crewplane is an Apache-2.0, CLI-first orchestrator that turns coding-agent CLI calls into structured, resumable Markdown workflows and keeps every run record on disk.

**Crewplane's bet is that the agent workflow, not the agent session, should be the durable artifact: define the stages in Markdown, run each stage through whichever CLI fits, and keep rendered inputs, outputs, logs, and final results as inspectable build outputs.**

## What it is

A Python 3.13+ tool (installed with `uv tool install crewplane`, pip, or npm) from crewplaneai that runs a workflow DAG described in Markdown plus YAML front matter.
Each node names a provider, so one workflow can hand off across Claude Code, Codex, Gemini CLI, GitHub Copilot CLI, Kilo Code, Pi, DeepSeek Harness, OpenCode, or any other command, and nodes run sequentially or in parallel with explicit stage artifacts between them.
Crewplane invokes provider CLIs directly rather than wrapping a vendor SDK, and it neither installs nor manages those CLIs or their credentials.
A run writes a full record under `.crewplane/`: rendered inputs, per-stage outputs and logs, manifests, and final results, so a failed later stage can resume from validated boundaries instead of replaying everything.
Optional features include a tmux dashboard, Git-backed workspace isolation, review loops with findings artifacts, and reusable workflow composition; a companion crewplane-lab publishes reproducible multi-agent experiments with the workflow, responses, telemetry, and logs.

## Status

Very early but shipping: about 43 stars and 6 forks as of 2026-10-15, created 2026-06-24, and active development through v0.4.3 on 2026-11-16 (saved-run inspection commands for the CLI, after v0.4.2 on 2026-11-12, after v0.4.1 on 2026-10-30, a workflow-execution safety fix, after v0.4.0 on 2026-10-29, after v0.3.9 on 2026-10-27, an experimental Dots host plugin with protocol tests and a shared-runtime-helpers refactor) with default-branch commits through November 16 (GitHub API, as of 2026-11-16).

As of 2026-12-07 the latest release is v0.4.4 (2026-12-07, the CLI discovering projects from descendant directories plus a python-dependencies bump).
As of 2026-12-20 main pushed 2026-12-20 with v0.4.4 (2026-12-07) still the latest release (GitHub API).
As of 2026-12-22 the latest release is v0.4.5 (2026-12-21) past v0.4.4 (2026-12-07), per the GitHub releases feed.
As of 2026-12-28 the latest release is v0.4.6 (2026-12-28) past v0.4.5 (2026-12-21), per the GitHub releases feed.
As of 2026-12-31 the release head reads v0.4.7 (2026-12-31) past v0.4.6 (2026-12-28), with the repository pushed 2026-12-31 (repo-level) (GitHub API and releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=crewplaneai/crewplane&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=crewplaneai/crewplane&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=crewplaneai/crewplane&type=date&legend=top-left" />
</picture>

The repository is Python, passes an OpenSSF Best Practices badge, and documents an install-to-inspect path that runs a mock invoker before any real provider call.
**At roughly three months old and 41 stars, Crewplane is a cohort-of-one tool from a single vendor; its value depends on whether the Markdown-as-workflow idea outlives the project.**

As of 2026-12-25 the repository reads pushed 2026-12-24 (repo-level) (GitHub API).

## Strengths

- The whole process is versioned in the repo, which makes agent work reviewable and diffable like any other code artifact.
- Provider-agnostic and CLI-first: if a tool has a command line, Crewplane can sequence it, with no SDK lock-in.
- Resumable at validated stage boundaries, and idempotent by default (an identical rerun reuses the saved result unless `--force`).
- Every run leaves an inspectable record on disk, addressing the terminal-scrollback problem that makes multi-stage agent work hard to audit.
- A safe first run with a mock invoker, so you can validate a workflow without spending tokens.

## Cautions

- 41 stars, pre-1.0, and a single vendor; bus factor is the main risk.
- No GUI: the tmux dashboard is optional and the primary surface is the terminal.
- You install and authenticate every provider CLI yourself; Crewplane does not manage credentials or models.
- Run artifacts behave like build output, so deciding what belongs in version control is left to you.
- The per-node `cwd` defaults to the project root; worktree isolation is opt-in, so careless workflows can edit your working tree.

## Pricing

Free and open source under Apache-2.0.
No hosted tier and no per-token fee; you pay only for the provider CLIs you route stages through.

## Compared to

- [Sandcastle](../sandcastle/index.md): a TypeScript library with sandbox providers; choose Crewplane when the workflow should live in Markdown and survive failures on disk rather than in a process.
- [LoopTroop](../looptroop/index.md): a local GUI that also decomposes work into stages; choose Crewplane when you want CLI-first, repo-owned workflows instead of a council-planning GUI.
- A hand-rolled shell script plus CI: the zero-dependency option; Crewplane earns its keep once stages need provider handoffs, resumability, and an auditable record.

## Bottom line

**Recommended for teams who want their coding-agent process expressed as versioned Markdown with resumable, inspectable runs across several CLIs.**
Not for anyone who wants a visual board, and not for shops that need a mature, multi-vendor-backed tool.

## Changes

- 2026-09-27 - Created.
- 2026-10-07 - Added the crewplaneai/crewplane star history chart to the Status section.
- 2026-10-18 - Re-verified in rotation: all cited sources re-fetched and live (repository, docs, the lab repo, its openorchestrators.org player page, PyPI at 0.3.7); v0.3.7 remains the latest release with default-branch commits through October 18.
- 2026-10-19 - Recorded v0.3.8 (2026-10-19) on the release train.
- 2026-10-27 - Recorded v0.3.9 (2026-10-27, experimental Dots host plugin with protocol tests, shared runtime helpers refactor).
- 2026-11-01 - Recorded v0.4.1 (2026-10-30) as the latest release and commits through November 1.
- 2026-11-07 - Re-verified in rotation: every cited URL re-fetched live (repository, docs index, the lab repository, openorchestrators.org, PyPI); no drift beyond the push date, still shipping through v0.4.1.
- 2026-11-15 - Re-verified in rotation: every cited URL re-fetched live (repository, the lab repository, docs index, openorchestrators.org, PyPI, chart); refreshed the default-branch commit line to 2026-11-15, v0.4.2 still the latest release.
- 2026-11-16 - Recorded v0.4.3 (2026-11-16, saved-run inspection commands for the CLI).
- 2026-11-22 - Re-verified in rotation: every cited URL re-fetched live (repository, lab repository, PyPI, the docs, openorchestrators.org; one star-history chart fetch 403'd once and served on retry, a transient rate limit); claims hold, v0.4.3 (2026-11-16) still the latest release.
- 2026-12-07 - Volatile refresh: recorded Crewplane advancing to v0.4.4 (2026-12-07, project discovery from descendant directories).
- 2026-12-13 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v0.4.4 (2026-12-07) still the latest release with the default branch pushed 2026-12-08, no factual drift..
- 2026-12-22 - Volatile refresh: recorded v0.4.5 (2026-12-21).
- 2026-12-22 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit re-read through gh api); v0.4.5 (2026-12-21) the latest release as recorded above, no factual drift.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-24 (repo-level, GitHub API).
- 2026-12-28 - Volatile refresh: recorded v0.4.6 (2026-12-28) as the latest release (GitHub releases feed).
- 2026-12-31 - Recorded the release head moving to v0.4.7 (2026-12-31) past v0.4.6 (GitHub releases feed).

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Sandcastle](../sandcastle/index.md) - the TypeScript library counterpart
- [LoopTroop](../looptroop/index.md) - the GUI workflow orchestrator
- [The Perfect Orchestrator](../the-perfect-orchestrator/index.md) - the tmux, plain-file alternative
- [OpenCode](../../harnesses/opencode/index.md) - one of the CLIs Crewplane can route stages through

## References

- https://github.com/crewplaneai/crewplane - repository, architecture, workflow syntax, license, stars, and release data
- https://raw.githubusercontent.com/crewplaneai/crewplane/master/docs/index.md - documentation map, first-project path, and the mock-validation flow
- https://github.com/crewplaneai/crewplane-lab - reproducible multi-agent comparison with workflow, responses, telemetry, and logs
- https://openorchestrators.org/players/crewplane/ - the curated directory's profile of Crewplane
- https://pypi.org/project/crewplane/ - package description and install surface
