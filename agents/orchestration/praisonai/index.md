---
title: PraisonAI
created: 2026-10-07
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, multi-agent, python, low-code]
readability: 3
audience_notes: >
  Engineers evaluating low-code multi-agent frameworks who know CrewAI and
  AutoGen by name and want to know what this third option adds and what its
  security record says. Assumes basic Python.
---

PraisonAI is a Python low-code framework that assembles multi-agent workforces with self-reflection loops, a dashboard UI, MCP support, and approval gates.

## What it is

PraisonAI, created 2024-03-19 and MIT-licensed, packages agents, tools, MCP servers, guardrails, and approval hooks behind a low-code surface with a dashboard, and ships both a Python package (`praisonaiagents`) and desktop builds.
Its own framing puts a harness around every agent ("Agent = Model + Harness"), with `run_on="docker"` for self-hosted isolation and `approval=True` for human gates before risky tools run.
It sits in this category's low-code family beside Dify and Sim, closer to the code-first end of that spectrum.

## Status

**Active.**
Pushed 2026-12-31 (repo-level, GitHub API).
Latest release v4.13.0, published 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=MervinPraison/PraisonAI&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=MervinPraison/PraisonAI&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=MervinPraison/PraisonAI&type=date&legend=top-left" />
</picture>

## Strengths

- Breadth under one roof: agents, MCP, tools, guardrails, approval gates, and Docker isolation with a dashboard on top.
- MIT license and an active release train across a v4 major line.
- The approval-gate and self-reflection abstractions map directly onto human-in-the-loop workflows.

## Cautions

- The 2026 sandbox-enforcement advisory is the reason to read the current sandbox documentation before trusting `sandbox=` in production.
- One dominant maintainer and a sprawling surface (Python package, desktop builds, dashboard, MCP servers, install script) concentrate bus risk.
- The v4 line and daily-level releases mean interfaces can move under a low-code promise of stability.

## Pricing

Free, open source under the MIT license; no self-serve paid tier, and praison.ai pitches Praison AI Enterprise Agents for banks, insurers, and hospitals through a Talk to us contact with no published price, as of 2026-12-01.

## Compared to

CrewAI is the role-and-crew framework with a funded enterprise platform; choose it for commercial support, PraisonAI for the wider built-in tool surface.
AutoGen and its AG2 fork are conversation-centric; PraisonAI is workflow-and-workforce-centric.
Dify and Sim are visual-first business-app builders; PraisonAI stays closer to the code.

## Bottom line

Recommended for Python teams that want a self-hosted, low-administration multi-agent stack with approval gates and MCP in one package, and that will verify the sandbox behavior against the advisory themselves.
Not for security-sensitive deployments that need a vendor's incident track record behind the isolation layer.

## Changes

- 2026-10-07 - Created.
- 2026-10-08 - Recorded v4.7.13 (October 7) and 9,200 stars as of 2026-10-08.
- 2026-10-09 - Refreshed the star count to 9,207 and the PyPI figure to `praisonaiagents` 1.7.11 as of 2026-10-09.
- 2026-10-20 - Recorded v4.7.16 (2026-10-19) on the release train.
- 2026-10-25 - Recorded v4.7.17 (2026-10-23) on the release train and `praisonaiagents` at 1.7.15 on PyPI.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup (the light source carried the dark-theme parameter; the theme parameter now sits only on the dark source).
- 2026-10-27 - Recorded v4.7.18 and v4.7.19 (both 2026-10-26, unannotated patch releases) and refreshed `praisonaiagents` on PyPI to 1.7.17.
- 2026-11-01 - Recorded v4.7.22 (2026-10-30) as the latest release and praisonaiagents 1.7.20 on PyPI.
- 2026-11-06 - Volatile refresh: Recorded v4.7.24 (2026-11-05) as the new latest release.
- 2026-11-15 - Re-verified in rotation: every cited URL re-fetched live (docs, site, PyPI, the security advisory, the HN thread, repo, releases); recorded v4.7.25 (2026-11-14) as the new latest release and `praisonaiagents` 1.7.23 on PyPI.
- 2026-11-19 - Volatile refresh: recorded v4.7.26 (2026-11-18, no release notes; the `praisonai connect` one-command MCP-client wiring sits unreleased on the default branch) as the latest release and `praisonaiagents` 1.7.24 on PyPI, the push date refreshed to 2026-11-19.
- 2026-11-21 - Volatile refresh: recorded v4.8.0 (2026-11-19, the security-hardening release) as the latest release and `praisonaiagents` 1.8.1 on PyPI.
- 2026-11-25 - Recorded v4.8.1 (published 2026-11-24, no release notes) as the latest release; refreshed the push date to 2026-11-24.
- 2026-11-27 - Volatile refresh: recorded v4.8.2 (2026-11-25, no release notes) as the latest release.
- 2026-11-29 - Volatile refresh: recorded v4.8.3 (2026-11-28) as the latest release.
- 2026-12-01 - Volatile refresh: recorded v4.8.4 (2026-11-30) as the latest release.
- 2026-12-01 - Rotation re-verified: every cited URL re-fetched live; recorded praison.ai's enterprise pitch (contact sales, no published price) beside the MIT framework, and the push to 2026-11-30 with main 8 commits past v4.8.4 (a thin `praisonai ui code` launcher and reused Responses conversation state).
- 2026-12-03 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v4.8.7 still the latest release and the repository pushed 2026-12-02 with no new tag.
- 2026-12-03 - Status line and matrix cell caught up to v4.8.7 (2026-12-02) after v4.8.6 and v4.8.5 (both 2026-12-01), three bodyless-note releases the 2026-12-01 volatile refresh preceded and the pushed-only signal carried; `praisonaiagents` 1.8.8 on PyPI.
- 2026-12-07 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the release list still at v4.8.7 (2026-12-02) with main pushed 2026-12-07 and no new tag.
- 2026-12-07 - Rotation depth re-read: the advisory page reads published 2026-06-25, critical, praisonai 4.6.77 and earlier affected and 4.6.78 patched (CVE-2026-60085), so the 2026-08-03 date the Status carried is corrected; the 2-point July 2024 threads, the harness framing (`run_on="docker"`, `approval=True`), the Elon Musk badge, and the Enterprise Agents pitch with no price stand; `praisonaiagents` 1.8.9 on PyPI.
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v4.8.10 (2026-12-08).
- 2026-12-11 - Volatile refresh: recorded v4.9.0 (2026-12-10) as the release head.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); recorded v4.9.1 (2026-12-14) at the release head and `praisonaiagents` 1.9.1 on PyPI.
- 2026-12-17 - Recorded v4.9.3 (2026-12-17) at the release head past v4.9.2 (2026-12-16) and `praisonaiagents` 1.9.4 on PyPI (up from 1.9.1).
- 2026-12-22 - Volatile refresh: recorded v4.9.12 (2026-12-21).
- 2026-12-25 - Volatile refresh: recorded v4.10.0 (2026-12-25) as the release head with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-26 - Volatile refresh: recorded v4.12.0 (2026-12-25) as the release head past v4.11.0 (2026-12-25) (GitHub API).
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api); v4.12.0 (2026-12-25) still the release head with `praisonaiagents` re-read at 1.12.0 on PyPI, and the advisory count expanded from the one cited critical to four (the two same-day June 2026 criticals on the Deploy API code injection and the AICoder file write, and the 2026-11-16 claw authentication bypass) across a 30-advisory page.
- 2026-12-31 - Recorded the release head moving to v4.13.0 (2026-12-30) past v4.12.0 (GitHub releases feed).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [CrewAI](../crewai/index.md) - the closest funded alternative in the Python multi-agent family.
- [AutoGen](../autogen/index.md) - the conversation-centric framework whose frozen state reshaped this whole family.
- [Dify](../dify/index.md) - the visual-first member of the low-code family this note sits in.
- [Sim](../sim/index.md) - the Apache-2.0 visual builder alternative.

## References

- https://github.com/MervinPraison/PraisonAI - the repository, README harness framing, and license.
- https://docs.praison.ai/ - the documentation site.
- https://pypi.org/project/praisonaiagents/ - the `praisonaiagents` Python package on PyPI.
- https://github.com/MervinPraison/PraisonAI/security/advisories/GHSA-5r6c-gj4g-r697 - the advisory on unenforced SecurityPolicy restrictions in the default SubprocessSandbox backend, published 2026-06-25 with critical severity, praisonai 4.6.77 and earlier affected and 4.6.78 patched (CVE-2026-60085; re-read 2026-12-07, when the earlier 2026-08-03 date did not match the page)
- https://github.com/MervinPraison/PraisonAI/security/advisories - the repository's advisory page (fetched through the API 2026-12-30): 30 advisories, four of them critical, including the 2026-11-16 claw authentication bypass and two same-day June 2026 criticals beside the one above.
- https://praison.ai - the install entry point the README's curl line uses.
- https://news.ycombinator.com/item?id=40885570 - the 2-point July 2024 launch thread, the measurable press footprint.
