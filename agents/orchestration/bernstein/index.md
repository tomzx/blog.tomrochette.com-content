---
title: Bernstein
created: 2026-10-06
updated: 2027-01-02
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

**Active.**
Pushed 2026-12-29 with main's head commit the same day (GitHub API, as of 2026-12-29).
Latest release v4.1.3, published 2026-12-24.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=sipyourdrink-ltd/bernstein&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=sipyourdrink-ltd/bernstein&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=sipyourdrink-ltd/bernstein&type=date&legend=top-left" />
</picture>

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
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Foremerge](../foremerge/index.md) - the advisory deterministic-coordination counterpart
- [The Perfect Orchestrator](../the-perfect-orchestrator/index.md) - the other verification-first design in the category
- [Crewplane](../crewplane/index.md) - the Markdown-run determinism instinct Bernstein extends
- [Agent Swarm](../agent-swarm/index.md) - the intake-to-PR lead/worker platform, LLM-led where Bernstein is policy-led

## References

- https://github.com/sipyourdrink-ltd/bernstein - repository, README positioning, and license; pushed 2026-12-29 with v4.1.3 (2026-12-24) the release head (GitHub API, as of 2026-12-29)
- https://bernstein.run - the project website and tagline
- https://docs.bernstein.run/en/latest/ - documentation root (install, glossary, known limitations)
- https://pypi.org/project/bernstein/ - PyPI package and summary
- https://www.augmentcode.com/tools/open-source-agent-orchestrators - the hands-on commercial roundup with the Janitor verification anecdote
- https://hn.algolia.com/api/v1/search?query=bernstein&tags=show_hn - the near-empty HN record grounding the thin-footprint claim (the 1-point Show HN of 2026-08-15; the 3-point May story sits outside the show_hn filter)
