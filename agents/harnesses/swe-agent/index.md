---
title: SWE-agent
created: 2026-10-28
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, swebench, research, terminal, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers and researchers who want the provenance of the ACI design idea and the reference
  harness behind early SWE-bench records. Assumes you know what SWE-bench is and why a
  maintenance-mode academic harness still matters to the category.
---

SWE-agent is the Princeton and Stanford research harness that introduced the agent-computer interface (ACI) idea, carried the model into a real repository through a constrained shell tool set, and became the reference agent of the early SWE-bench era.

## What it is

An open-source (MIT) Python terminal harness from the SWE-bench team, published with a NeurIPS 2024 paper arguing that interface design, not just model quality, decides agent performance.
It runs the model inside a containerized copy of a repository through a constrained, yaml-governed shell tool set, and carries an EnIGMA mode for offensive-security capture-the-flag work.
It is built and maintained by researchers from Princeton University and Stanford University, beside their SWE-bench, SWE-ReX, and SWE-smith projects.

## Status

**Dormant.**
The default branch has been quiet since 2026-07-16, with repository-level pushes continuing on side branches to 2026-12-21 (GitHub API, as of 2026-12-27).
Latest release v1.1.0, published 2025-05-22, with none since.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=SWE-agent/SWE-agent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=SWE-agent/SWE-agent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=SWE-agent/SWE-agent&type=date&legend=top-left" />
</picture>

## Strengths

- The ACI thesis is the field's clearest statement that harness design is a first-class variable, and the paper's ablations still anchor the argument.
- Everything is yaml: model, templates, history processors, demonstration trajectories, and tool bundles, which makes run configurations reproducible and shareable.
- Model routing through litellm covers essentially every provider including local Ollama-style endpoints, with a custom cost registry for unpriced models.
- Batch mode (`run-batch`) with per-thread API-key rotation was built for benchmark evaluation, and `.traj` outputs make every run auditable.
- Prompt-caching support for Claude via a `cache_control` history processor shows unusual attention to inference cost for an academic tool.

## Cautions

- The project recommends its own replacement: the supersession banner names mini-swe-agent as the going-forward choice, and maintenance-only means no release since May 2025.
- The SWE-bench numbers it rode on are themselves contested: the SWE-Bench+ analysis found solution leakage in 32.67 percent of SWE-Agent+GPT-4's successful patches and weak tests in another 31.08 percent, dropping its measured resolution rate from 12.47 to 3.97 percent.
- The 1.0 rewrite broke the 0.7 configuration surface, and EnIGMA (the security mode) still documents the old version as its supported line.
- No subagents, no MCP, no editor integration: the loop is one model over one shell, by design.

## Pricing

Free and open source under MIT; pricing does not apply.
The cost of running it is your model API spend, which the litellm registry tracks per run.

## Compared to

Mini-SWE-agent is the same team's successor, a deliberately tiny loop with matching SWE-bench performance, and the project's own recommendation for anything new.
OpenHands is the platform-scale research agent, with a self-hostable UI and cloud, where SWE-agent stays a scriptable command-line research instrument.
Claude Code and the other commercial members of this category are production harnesses; SWE-agent is the instrument the category's evaluation culture grew up around.

## Bottom line

Recommended for research on agent-harness design and for reproducible SWE-bench batch runs where the `.traj` records and yaml configs are the point.
Not for daily production coding, where the project itself points you to mini-swe-agent or a commercial harness.

## Changes

- 2026-10-28 - Created from the cross-category handoff resolving SWE-agent/SWE-agent into the harnesses category.
- 2026-11-04 - Rotation re-verification, re-fetching every cited reference (all live), and corrected the liveness reading against the default branch per the pushed-date ruling: the default branch has been quiet since 2026-07-16, the repository-level pushed date having moved on side branches; the supersession banner, maintenance-only notice, and v1.1.0-as-latest-release claims all re-confirmed unchanged.
- 2026-11-13 - Rotation re-verification, re-fetching every cited reference (all live): the maintenance-only banner, docs pages, both arXiv records, the 307-point launch thread, and v1.1.0-as-latest-release all re-confirmed unchanged, with the default branch quiet since 2026-07-16 and the repository-level pushed date still moving on side branches (2026-11-09 the latest, as of 2026-11-13).
- 2026-11-19 - Rotation re-verification, re-fetching every cited reference (all live): the maintenance-only banner, docs pages, both arXiv records, the 307-point launch thread, and v1.1.0-as-latest-release all re-confirmed unchanged, with the default branch quiet since 2026-07-16 and the repository-level pushed date still moving on side branches (2026-11-16 the latest, as of 2026-11-19).
- 2026-11-29 - Rotation re-verification, re-fetching every cited reference (all live): the maintenance-only banner, docs pages, both arXiv records, the 307-point launch thread, and v1.1.0-as-latest-release re-confirmed unchanged, with the default branch quiet since 2026-07-16 and the repository-level pushed date moving on side branches (2026-11-23 the latest, as of 2026-11-29).
- 2026-12-08 - Refreshed the repository-level pushed date to 2026-12-08 (side branches; the default branch's last commit is still July 16, 2026), with v1.1.0 still the newest release.
- 2026-12-12 - Rotation re-verification, re-fetching every cited reference (the repository API through the authenticated client, the rest all live): the default branch's last commit still July 16, 2026 with the repository-level pushed date at 2026-12-08 on side branches, v1.1.0 still the newest release, and the docs supersession banner, both arXiv records, and the 307-point launch thread all re-confirmed.
- 2026-12-16 - Rotation re-verification, re-fetching every cited reference (all live): the docs home still carrying the maintenance-only banner recommending mini-swe-agent, and the repository metadata re-read through the authenticated API (pushed 2026-12-14 on side branches, v1.1.0 still the newest release), against the GitHub API and the docs.
- 2026-12-22 - Rotation re-verification, re-fetching every cited reference (all live in the category's 58-URL liveness sweep): the default branch still quiet since July 16, 2026 (commits API), the repository-level pushed date moved to 2026-12-21 on side branches, and v1.1.0 still the newest release, against the GitHub API and the docs.
- 2026-12-27 - Rotation re-verification, re-fetching every cited reference (all live; the two api.github.com references answered the plain fetcher's 403 and were re-read through the authenticated API): the default branch still quiet since July 16, 2026 (commits API since query, zero commits), the repository-level pushed date still 2026-12-21 on side branches, and v1.1.0 still the newest release, against the GitHub API and the docs.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the tool-bundle pipeline walkthrough and the version-pinning detail; the facts and the references that still ground claims are unchanged.

## See also

- [Mini-SWE-agent](../mini-swe-agent/index.md) - the successor this project itself recommends, from the same team.
- [OpenHands](../openhands/index.md) - the platform-scale research agent that grew out of the same benchmark wave.
- [aider](../aider/index.md) - the other pre-2025 open-source harness still in the corpus, stalled for different reasons.
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the category-wide comparison this note feeds a column into.

## References

- https://api.github.com/repos/SWE-agent/SWE-agent - repository metadata: license, push date, and creation date (the default branch quiet since 2026-07-16, repository-level pushes on side branches to 2026-12-21; re-read through the authenticated API)
- https://github.com/SWE-agent/SWE-agent - README: the supersession banner, feature claims, EnIGMA, and the sibling projects
- https://swe-agent.com/latest/ - the documentation home: the maintenance-only banner, news, and doc structure
- https://swe-agent.com/latest/config/models/ - litellm model routing, local models, Claude prompt caching, and key rotation
- https://swe-agent.com/latest/faq/ - local model support, custom tools, multimodal configuration, and `.traj` outputs
- https://swe-agent.com/latest/usage/adding_custom_tools/ - the tool-bundle structure behind the tools row
- https://arxiv.org/abs/2405.15793 - the NeurIPS 2024 paper: the ACI thesis and the 12.5 percent SWE-bench result
- https://arxiv.org/abs/2410.06992 - SWE-Bench+: the critical analysis of SWE-Agent+GPT-4 resolution rates, leakage, and weak tests
