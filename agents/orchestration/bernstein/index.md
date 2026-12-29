---
title: Bernstein
created: 2026-10-06
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, deterministic-scheduling, policy-as-code, worktrees, audit]
readability: 3
audience_notes: >
  Engineers who want parallel coding agents under a deterministic scheduler with policy gates and an auditable run record, and who can weigh a beta tool against that promise.
  Assumes you know git worktrees and what a merge gate is.
---

**Bernstein is the deterministic-scheduler answer to LLM-in-the-loop orchestration: policy as code, a planner-free coordination loop, parallel agents in worktrees behind merge gates, and a run record you can verify offline, at Apache-2.0 and v3.21.0.**

## What it is

Bernstein is a Python 3.12+ orchestration and governance layer for AI agents from sipyourdrink-ltd: you write the policy (who may do what, what needs approval, what must be recorded), and a plain-Python scheduler with no model in the coordination loop runs agents in parallel, gates their output, and records every step.
Coding tasks each get their own git worktree behind merge gates, artifact tasks (reports, datasets, audit evidence packs) get a workspace under `.sdd/workspaces/` and complete on signed lineage receipts instead of commits.
A replay journal records every run, a lineage spine records every lineage-bearing step, and an opt-in HMAC-chained audit log produces receipts a reviewer verifies offline without rerunning anything.
It ships as a CLI, TUI, and web UI on PyPI (`bernstein`), drives 50-plus CLI agent adapters plus a generic `--prompt` wrapper, and offers cluster mode and an air-gap install profile with no SaaS hop.

## Status

Active and fast-releasing: 1,249 stars as of 2026-10-15, 30 contributors, and a push on 2026-11-25, created 2026-03-22, with v4.0.0 published 2026-11-20 after v3.24.1 (2026-11-05) and v3.23.0 (2026-10-24) (GitHub API, PyPI, as of 2026-11-21).
v4.0.0 is a governance-tightening major with a 3.24-to-4.0 migration guide: a failed workflow node now skips later layers including independent branches, a detached SSH task's nonzero remote exit fails the whole run, `bernstein govern audit --strict` gives CI distinct exit codes for failed checks versus unmeasurable prerequisites, run close seals the final delegation digest with the install audit key, and previously ignored `quality_gates` settings now apply.
Two patches followed: v4.0.1 (2026-11-25, packaged `bernstein demo` execution from wheels, offline receipt verification hints, fractional-weight stalls in `FairScheduler`) and v4.0.2 (2026-11-26, server access gates, default loopback `Host` header checks, adapter and journal fixes, and conformance tests, with the loopback change flagged for review before upgrading), per the GitHub releases feed as of 2026-11-27.
v3.22.0 fixed a recovery-watchdog loop in which a run stopped on purpose could be restarted by its own watchdog, re-queueing retries an earlier process had already made; a quiescent run now stays stopped, which matters for a tool whose pitch is auditable determinism.
The star count fell from the 1,404 recorded on 2026-10-06 to about 1,200 by 2026-10-10, a roughly 200-star drop in four days that GitHub sometimes produces when it removes bot-starred accounts, and the note records it because a falling count on a governance tool is itself a signal.

As of 2026-12-19 the latest release is v4.1.1 (2026-12-19, worktree garbage collection re-checking each selected path under its lock immediately before removal and a failed skills-install rename restoring the whole set) after v4.1.0 (2026-12-17, retry approvals separated from recovery refreshing the board, plus dashboard and demo polish), per the GitHub releases feed.
As of 2026-12-20 the latest release is v4.1.2 (2026-12-19, an idempotency-key retry for self-created subtasks: a stable non-secret key sent on task self-create lets a timed-out or 503'd call be retried with the same body) past v4.1.1 (2026-12-19), with the repository pushed 2026-12-20 (GitHub API), per the GitHub releases feed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=sipyourdrink-ltd/bernstein&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=sipyourdrink-ltd/bernstein&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=sipyourdrink-ltd/bernstein&type=date&legend=top-left" />
</picture>

The README calls the project beta and solo-maintained, and warns that minor versions may change interfaces, so pinning is advised.
**The community footprint is thin for the ambition: a 1-point Show HN in August 2026 and a 3-point story in May are the whole independent record, and the strongest third-party coverage is a commercial roundup (Augment Code, updated 2026-08-12) whose hands-on test praised the design, calling it the most architecturally interesting tool in its survey and noting its Janitor verification caught a type error before the merge queue.**
The governance framing puts it next to control-plane products, but its unit of work is the parallel coding-agent session in a worktree, which is this category's daily work.

As of 2026-12-03 v4.0.3 (2026-12-02, a patch on v4.0.2 covering multi-tenant route and stream scope isolation, MCP URL path containment, and authenticated task actor binding) is the latest release, per the GitHub releases feed.
As of 2026-12-07 the latest release is v4.0.4 (2026-12-05, a dependency patch keeping FastAPI installs inside the supported OpenTelemetry API range).
As of 2026-12-29 the repository reads pushed 2026-12-29 with main's head commit the same day, v4.1.3 (2026-12-24) still the release head on GitHub and PyPI past v4.1.2 and v4.1.1 (both 2026-12-19) (GitHub API).

## Strengths

- The no-LLM coordination loop makes runs reproducible: replay yesterday's plan and get the same task graph, with non-determinism surfacing as a hash mismatch at the exact step.
- Verification is an artifact, not a vibe: merge gates, lineage receipts, and the opt-in HMAC audit chain are checkable offline after the fact.
- Broad and local: 50-plus agent adapters, file-based state, no SaaS dependency, and an air-gap profile for restricted environments.

## Cautions

- Beta software with a version number that counts releases, not maturity, and a solo maintainer by its own description.
- Deterministic scheduling buys reproducibility by giving up LLM-driven planning flexibility, the same trade LoopTroop and Crewplane make, and teams that want an LLM to decompose goals will find the planner layer thin.
- The 1.4k-star count has almost no independent discussion behind it, so the governance claims rest on the project's own documentation and one commercial review.

## Pricing

Free and open source under Apache-2.0, installable from PyPI with `uv tool install bernstein` or `pipx`; no hosted tier or paid plan exists.

## Compared to

- [Foremerge](../foremerge/index.md): the other deterministic layer above Git, but advisory (it flags intent collisions) where Bernstein enforces policy and gates merges.
- [The Perfect Orchestrator](../the-perfect-orchestrator/index.md): the adversarial-verification counterpart; both distrust worker self-report, but Bernstein encodes the distrust in policy and receipts while TPO encodes it in a second agent's refutation attempt.
- [Crewplane](../crewplane/index.md): the closest determinism-first runner; Crewplane versioning Markdown runs, Bernstein adding policy gates, lineage, and audit to the same instinct.

## Bottom line

Recommended for teams that must be able to prove what their agents did, after the fact, from artifacts alone, and accept beta-grade tooling to get it.
Not for teams that want LLM-driven planning, a GUI-first experience, or a project with community depth behind it.

## Changes

- 2026-10-06 - Created after the entrant scan surfaced the active v3.21.0 repository with no note in the section.
- 2026-10-07 - Added the sipyourdrink-ltd/bernstein star history chart to the Status section.
- 2026-10-10 - Corrected the star count from the 1,404 recorded on 2026-10-06 to 1,200 as of 2026-10-10 and recorded the roughly 200-star drop in the Status section.
- 2026-10-25 - Recorded v3.23.0 (2026-10-24) as the latest release.
- 2026-10-31 - Re-verified in rotation: every cited URL re-fetched live (PyPI at 3.23.0, README still advertising 50-plus adapters); repaired the HN reference, whose bernstein.run query had stopped matching the two threads, to the query that returns them.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; v3.23.0 still the latest release.
- 2026-11-06 - Volatile refresh: Recorded v3.24.1 (2026-11-05) as the new latest release.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched live (PyPI at 3.24.1, the Show HN search returning the August thread); v3.24.1 stands as the latest release and the push date refreshed to 2026-11-14.
- 2026-11-21 - Rotation re-verification (every cited URL re-fetched live: site, docs, repository, the Show HN search still returning the August thread, the AugmentCode listing) with v4.0.0 (2026-11-20, the governance-tightening major with a migration guide) recorded on GitHub and PyPI, the push date refreshed to 2026-11-20.
- 2026-11-25 - Volatile refresh: the push date refreshed to 2026-11-25, v4.0.0 still the latest release, main's newest commits fixes only.
- 2026-11-27 - Volatile refresh: recorded v4.0.1 (2026-11-25) and v4.0.2 (2026-11-26, server access gates and default loopback `Host` header checks) as patches on v4.0.0.
- 2026-12-03 - Volatile refresh: recorded v4.0.3 (2026-12-02, multi-tenant scope isolation and MCP URL containment patches) as the latest release.
- 2026-12-07 - Volatile refresh: recorded Bernstein advancing to v4.0.4 (2026-12-05, a dependency patch keeping FastAPI installs inside the supported OpenTelemetry API range).
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit, their facts re-grounded through the authenticated API); v4.0.4 (2026-12-05) still the latest release.
- 2026-12-20 - Volatile refresh: recorded v4.1.2 (2026-12-19, the self-create idempotency-key retry) past v4.1.1.
- 2026-12-20 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit, their facts re-grounded through the authenticated API); v4.1.2 (2026-12-19) recorded as the latest release past v4.1.1, the repository pushed 2026-12-20.
- 2026-12-25 - Volatile refresh: recorded v4.1.3 (2026-12-24) as the release head with the push refreshed to 2026-12-25 (repo-level, GitHub API); the Status prose had lagged the cell's v4.1.2.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through gh api behind the shared unauthenticated limit); the push refreshed to 2026-12-29 with v4.1.3 (2026-12-24) still the release head on GitHub and PyPI.

## See also

- [Foremerge](../foremerge/index.md) - the advisory deterministic-coordination counterpart
- [The Perfect Orchestrator](../the-perfect-orchestrator/index.md) - the other verification-first design in the category
- [Crewplane](../crewplane/index.md) - the Markdown-run determinism instinct Bernstein extends
- [Agent Swarm](../agent-swarm/index.md) - the intake-to-PR lead/worker platform, LLM-led where Bernstein is policy-led

## References

- https://github.com/sipyourdrink-ltd/bernstein - repository, README positioning, status banner, license, and stars (GitHub API, as of 2026-10-06)
- https://bernstein.run - the project website and tagline
- https://docs.bernstein.run/en/latest/ - documentation root (install, glossary, known limitations)
- https://pypi.org/project/bernstein/ - PyPI version 3.21.0 and summary
- https://www.augmentcode.com/tools/open-source-agent-orchestrators - the hands-on commercial roundup with the Janitor verification anecdote
- https://hn.algolia.com/api/v1/search?query=bernstein&tags=show_hn - the near-empty HN record grounding the thin-footprint claim (the 1-point Show HN of 2026-08-15; the 3-point May story sits outside the show_hn filter)
