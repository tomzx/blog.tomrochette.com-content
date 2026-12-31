---
title: Gas City
created: 2026-10-12
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, sdk, multi-agent, formulas, worktrees]
readability: 3
audience_notes: >
  Engineers who followed Gas Town and want to know what survived it, or who want to build a fleet orchestrator
  from primitives instead of adopting a product. Assumes you know git worktrees and what a merge queue is.
---

Gas City is the MIT orchestration-builder SDK extracted from Gas Town: six composable primitives (agents, beads, formulas, rigs, packs, events) that turn a written-once job description into a fleet of coding agents running outside your session, with zero roles hardcoded into the binary.

**Its bet is the opposite of its predecessor's: where Gas Town shipped a town with fixed roles, Gas City ships infrastructure, and every orchestration built on it, Gas Town included, inherits the improvements.**

## What it is

A Go binary (`gc`) plus the beads CLI that runs a declarative `city.toml`: rigs register projects, agents are configuration with prompt templates, and formulas compile into bead graphs the controller/supervisor loop reconciles to running state (README and docs, fetched 2026-10-12).
Runtime providers cover tmux, subprocess, exec, ACP, Kubernetes, and herdr, so a city can drive local terminals or a cluster.
The v1 model runs single-agent, in-session formulas; the v2 model decomposes a job into beads, fans ready work out in parallel across agents, gates each step on dependencies, and retries failures to completion.
It is maintained by the gastownhall org, the same lineage as Steve Yegge's Gas Town, with docs on Mintlify and Blacksmith as the visible sponsor.
Yegge's own Gas Town page names Gas City the retired build's successor, which splits Gas Town into parts reusable in an SDK for building orchestrators, and says Gas City is run by a company he advises; his homepage pairs Beads with Gas City and lists Gas City under the companies he advises (fetched 2026-11-25).

## Status

**Active, and the only living branch of the Gas Town lineage.**
1,390 stars, 446 forks, 1,538 open issues, created 2026-02-22, pushed 2026-11-27, as of 2026-11-25 (GitHub API).
As of 2026-11-27 the default branch's latest commit is 2026-11-27, v1.5.1 still the latest release, and main's unreleased batch reads: cooldown event fallback bounded to 30 days, missing base refs rejected before routing, routing targets distinguished from event metadata in the docs (GitHub API).
As of 2026-12-11 the stable line stands at v1.5.2 (2026-12-10, a bridge release whose one gc binary works with either Beads 1.3.x or 1.4.x, so a city can move to Beads 1.4 when ready), per the GitHub releases feed.
As of 2026-12-17 the stable line stands at v1.5.3 (2026-12-16) past v1.5.2 (2026-12-10), per the GitHub releases feed.
As of 2026-12-20 main pushed 2026-12-20 with v1.5.3 (2026-12-16) still the stable head (GitHub API), per the GitHub releases feed.
Yegge announced the direction in the May 2026 "Welcome to Gas City" essay, and the 33-point Hacker News thread on it (2026-05-04) is the project's main independent record.
Development continued after Gas Town itself was shut down in September 2026, and the migration doc maps every Town role, mechanism, and command onto City primitives.
The release list corrected this run: stable semver releases do exist, v1.4.2 (2026-09-18), v1.5.0 (2026-10-05), and v1.5.1 (2026-10-24), which its own notes call "the new stable release and supersedes v1.4.2", tagged from `release/v1.5.0`, installable with `brew install gascity`, and requiring Beads (`bd`) v1.3.1, which now owns the Dolt process of every new city; the rolling `edge` and Bazel toolchain tags sit beside that line, so the earlier "no stable-release marker" read was wrong (GitHub releases API, as of 2026-10-25).

As of 2026-12-30 the repository reads pushed 2026-12-30 (repo-level) with v1.5.3 (2026-12-16) still the stable head and the v1.6.0-rc1 and v1.6.0-rc2 prereleases (both 2026-12-29) past it (GitHub API).
As of 2026-12-31 the stable head reads v1.6.1 (2026-12-31) past v1.6.0 (2026-12-30), the first stable majors past the v1.6.0-rc1/rc2 prereleases (2026-12-29) and v1.5.3 (2026-12-16) recorded here, with the repository pushed 2026-12-31 (repo-level) (GitHub releases feed).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=gastownhall/gascity&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=gastownhall/gascity&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=gastownhall/gascity&type=date&legend=top-left" />
</picture>

## Strengths

- **The fleet-orchestration loop is the most complete workflow engine in this category**: decomposition, parallel fan-out, dependency gating, retries, and crash-safe bead units that survive a downed agent.
- The extraction is verifiable, not a rebrand: the mayor, deacon, witness, refinery, polecat, crew, and dog all became configuration, and the docs carry the full mapping tables.
- Providers include two category members, tmux and herdr, so the SDK can orchestrate over infrastructure you may already run.
- Packs make orchestration shareable: a city imports reusable behavior, and a feature added to the platform lifts every city built on it.

## Cautions

- **The lineage carries its own cautionary record**: Gas Town was shut down nine months in, with its author saying he never successfully built anything with it, and Gas City is the same org's second attempt at the same problem.
- 1,492 open issues against 445 forks is the highest fork-to-star ratio in this batch and a lot of open work for a stable-line SDK that is three weeks past its first stable release.
- The v2 formula model is young and the docs say host-enabled defaults are still settling, so expect churn in the core abstraction.
- The docs position Gas City as "the platform for building software factories", which makes it adjacent to the software-factory products tracked separately in this section; the SDK-versus-product difference is the reason it profiles here.

## Pricing

Pricing does not apply: the SDK is free and MIT-licensed, with Blacksmith sponsorship as the visible funding surface.
The costs are your agents' model tokens and whatever machines run the city.

## Compared to

- [Gas Town](../gastown/index.md): the shut-down town this was extracted from; choose Gas City if you want the coordination as composable infrastructure, and read both notes before investing.
- [Bernstein](../bernstein/index.md): the deterministic scheduler and policy layer; Bernstein owns governance and audit, Gas City owns decomposition and fan-out.
- [Archon](../archon/index.md): the YAML workflow engine over coding-agent SDKs; Archon is a product with triggers, Gas City is a toolkit you assemble a product from.

## Bottom line

**Recommended for engineers who want Gas Town's coordination as primitives, accept a stable line that is three weeks old, and will read the migration doc before porting any Town habit.**
Not for teams that need a release line with months of seasoning, or anyone unwilling to inherit a lineage whose first product its own author abandoned.

## Changes

- 2026-10-12 - Created from the 2026-10-12 candidate scan, with the lineage risk and the fork-and-issue load recorded as the critical angle.
- 2026-10-12 - Corrected the release-record claim: stable semver releases exist (v1.4.2 on September 18, v1.5.0 on October 5, self-described as the new stable release), so the earlier no-stable-release read was wrong.
- 2026-10-25 - Recorded v1.5.1 (2026-10-24) on the stable release line.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup (the light source carried the dark-theme parameter; the theme parameter now sits only on the dark source).
- 2026-11-03 - Re-verified in rotation: all cited sources re-fetched and live (repo, README, releases, migration doc, HN search); the push date refreshed to 2026-11-03, v1.5.1 (2026-10-24) still the latest release.
- 2026-11-08 - Re-verified in rotation: all cited sources re-fetched and live (repo, README, releases with v1.5.1 still the newest stable, the migration doc, the 33-point HN thread, and the Algolia query still matching it); the push date refreshed to 2026-11-08, and docs.gascityhall.com now 301s to docs.gascity.com (reference updated).
- 2026-11-17 - Re-verified in rotation: all cited sources re-fetched and live (repo, releases with v1.5.1 still the newest stable, README, the docs.gascityhall.com redirect to docs.gascity.com, the migration doc, the 33-point HN thread, and its Algolia query); the push date refreshed to 2026-11-17, claims hold.
- 2026-11-25 - Recorded Steve Yegge's own account of the lineage: his Gas Town page names Gas City the retired build's successor, run by a company he advises, and his homepage pairs Beads with Gas City; the push date refreshed to 2026-11-25.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-27, v1.5.1 still the latest release; main's unreleased batch recorded (cooldown event fallback bounded to 30 days, missing base refs rejected before routing, routing targets distinguished from event metadata in the docs).
- 2026-12-11 - Volatile refresh: recorded v1.5.2 (2026-12-10, the Beads 1.4 bridge release) as the stable head.
- 2026-12-17 - Recorded v1.5.3 (2026-12-16) as the stable head past v1.5.2 (2026-12-10).
- 2026-12-25 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api); the push refreshed to 2026-12-25 with v1.5.3 (2026-12-16) still the stable head.
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api); the push refreshed to 2026-12-30 with v1.5.3 (2026-12-16) still the stable head and the v1.6.0-rc1/rc2 prerelease line (2026-12-29) recorded past it; the migration doc re-read still carrying the Mayor, Polecat, and Refinery mapping tables.
- 2026-12-31 - Recorded the first stable v1.6.x landing: v1.6.0 (2026-12-30) and v1.6.1 (2026-12-31), past the rc pair recorded here (GitHub releases feed).

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Gas Town](../gastown/index.md) - the shut-down predecessor whose mechanisms this extracts
- [Bernstein](../bernstein/index.md) - the governance-first counterpoint in the same workflow-runner seat
- [Archon](../archon/index.md) - the workflow-as-committed-repo-files engine over the coding-agent SDKs

## References

- https://github.com/gastownhall/gascity - repository, 1,390 stars, forks, issues, dates, MIT license, and the provider list, as of 2026-10-15 (fetched through the GitHub API)
- https://github.com/gastownhall/gascity/releases - the stable line, v1.5.1 (2026-10-24) still the newest stable at re-verification, after v1.5.0 (2026-10-05) and v1.4.2 (2026-09-18) (fetched through the GitHub API, re-fetched 2026-11-08)
- https://github.com/gastownhall/gascity/blob/main/README.md - the extraction framing, city.toml model, dependency list, and the coming-from-Gas-Town pointer
- https://docs.gascityhall.com - the six primitives (Agent, Bead, Formula, Rig, Pack, Event) and the software-factory positioning (now a 301 to docs.gascity.com, where the content lives, re-followed 2026-11-08)
- https://docs.gascity.com/getting-started/coming-from-gastown - the role, mechanism, and command mapping tables grounding the extraction claims
- https://news.ycombinator.com/item?id=48015146 - the 33-point May 2026 thread on Yegge's "Welcome to Gas City" essay, the main independent record
- https://hn.algolia.com/api/v1/search?query=%22Welcome%20to%20Gas%20City%22&tags=story - the thread search confirming points and dates (2026-10-12); the Yegge Medium essay itself returned 403 to automated fetch this run
- https://yegge.ai/gastown.html - Steve Yegge's Gas Town page: the retired build, Gas City as its successor, run by a company he advises (fetched 2026-11-25)
- https://yegge.ai/ - his homepage, pairing Beads with Gas City and listing Gas City under the companies he advises (fetched 2026-11-25)
