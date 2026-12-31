---
title: Flowise
created: 2026-09-29
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, orchestration, multi-agent, workflow, low-code]
readability: 3
audience_notes: >
  Engineers who used or were considering Flowise, and anyone tracking why the visual LLM-workflow genre is contracting.
  Assumes you know what a drag-and-drop LLM builder is.
---

Flowise was the drag-and-drop visual builder for LLM applications that reached 55,492 stars, was acquired by Workday in August 2025, and was archived in August 2026 (GitHub API, as of 2026-10-02).

**Flowise's shutdown note is the clearest public post-mortem of the visual-workflow genre: its own team wrote that coding agents made rigid low-code workflows obsolete.**

## What it is

A visual builder that wrapped LangChain and LlamaIndex into chatflows and agentflows you could assemble on a canvas and self-host from Node (`flowise` 3.1.4 on npm).
It launched publicly in April 2023, was built by FlowiseAI Inc, and claimed millions of downloads and 42,000+ GitHub stars by the time Workday announced the acquisition on 2025-08-14 (Workday newsroom).
The license was Apache 2.0 with the enterprise directory under a commercial license.

## Status

Dead, archived by its maintainers.
The README carries the banner "Flowise has been archived. Refer to Future of Flowise discussion 6727", and that discussion states the reason: developers increasingly rely on coding agents for complex tasks, and "the typical rigid workflow low-code approach quickly hits the limit when it comes to complexity" (GitHub API, 2026-08).
The last release was flowise@3.1.4 on 2026-07-29 and the last push 2026-08-13; the HN thread "Flowise is shutting down" drew 58 points on 2026-08-05.
npm recorded 28,814 downloads in the month ending 2026-11-21 (npm downloads API, fetched 2026-11-22), residual installs from a user base with nowhere to go.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=FlowiseAI/Flowise&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=FlowiseAI/Flowise&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=FlowiseAI/Flowise&type=date&legend=top-left" />
</picture>

## Strengths

- At its peak it was the easiest on-ramp to LangChain and LlamaIndex, which is how it accumulated 55k stars.
- Self-hosting was genuinely simple (one npm package, one command), so a long tail of internal tools still runs on it.
- The acquisition price of attention (a Workday newsroom announcement) validated how many enterprises had built on it.

## Cautions

- **Archived means unmaintained**: no fixes, no releases, and security issues like the exploited RCE from 2026-04 will never receive a patch.
- Workday absorbed the team and the roadmap toward HR and finance agent building; the OSS is a stranded asset.
- The stated shutdown reason is a strategic warning for every visual-workflow tool in this category, not just this one.
- The community is still installing a dead package, which is exactly how unpatched deployments accumulate.

## Pricing

No active pricing: the project is archived, so its historical free self-host and paid cloud plans no longer exist as offerings.
Existing self-hosted deployments carry only their own model and infrastructure bills.

## Compared to

- [Dify](../dify/index.md): the natural migration target in the genre, with a bigger community and active releases.
- [Sim](../sim/index.md): the younger Apache-2.0 alternative for visual agent workflow building.
- [AutoGPT](../autogpt/index.md): the category's other workflow platform, alive and rebuilding; choose it for autonomous workflows rather than canvas building.

## Bottom line

Not recommended for anything new; this note is a death record in the same register as Crystal and Gas Town.
Recommended only for existing self-hosters planning an exit to Dify or Sim, and for anyone studying why the lowest-code end of the workflow genre died first.

## Changes

- 2026-09-29 - Created when the deferred framework-tier pile from the 2026-09-27 triage resolved.
- 2026-10-07 - Added the FlowiseAI/Flowise star history chart to the Status section.
- 2026-10-26 - Re-verified in rotation: all cited sources re-fetched and live (repo still archived at the 2026-08-13 push, discussion 6727, shutdown thread at 58 points, Workday announcement, npm registry, downloads API); npm downloads refreshed to 10,271 in the month ending 2026-10-26.
- 2026-11-01 - Rotation re-verification (every cited URL re-fetched live); the archive, discussion 6727, the shutdown record, and the Workday announcement all stand with the repository still archived at the 2026-08-13 push, and npm downloads refreshed to 11,853 in the month ending 2026-10-29.
- 2026-11-07 - Re-verified in rotation: every cited URL re-fetched live (repository API, README, the shutdown discussion, three HN threads, the Workday announcement, npm registry and downloads, license); no factual drift, the archive flag still set and pushes still stopped at 2026-08-13.
- 2026-11-16 - Re-verified in rotation: every cited URL re-fetched live (repository API, README, the shutdown discussion, three HN threads, the Workday announcement, npm registry and downloads, license); the archive and the stopped push stand, npm downloads refreshed to 28,216 in the month ending 2026-11-15.
- 2026-11-22 - Re-verified in rotation: every cited URL re-fetched live (repository API, README, the shutdown discussion, three HN threads, the Workday announcement, npm registry and downloads, license); the archive and the stopped push stand, npm downloads refreshed to 28,814 in the month ending 2026-11-21.
- 2026-12-10 - Re-verified in rotation: every cited URL re-fetched (the repository API re-confirmed archived, the Workday press release behind an intermittent bot wall: 200 to the morning preflight, 403 to scripted clients including a browser user agent at midday, citation kept with the state recorded); the dead record stands unchanged.
- 2026-12-16 - Re-verified in rotation: every cited URL re-fetched (the repository API re-confirmed archived, the Workday press release 403 to every scripted client again, citation kept under its standing preflight-allow with the Wayback snapshot of 2026-11-23 beside it); the dead record stands unchanged.
- 2026-12-25 - Re-verified in rotation: every cited URL re-fetched (the repository API re-confirmed archived through gh api, the Workday press release 403 to scripted clients again, citation kept under its standing preflight-allow); the dead record stands unchanged.

## See also

- [Dify](../dify/index.md) - the active giant of the genre Flowise led
- [Sim](../sim/index.md) - the clean-license challenger inheriting its use cases
- [AutoGPT](../autogpt/index.md) - the surviving workflow-platform peer
- [Crystal](../crystal/index.md) - the category's other kept death record

## References

- https://api.github.com/repos/FlowiseAI/Flowise - GitHub API (200): 55,489 stars, 25,049 forks, pushed 2026-08-13, created 2023-03-31 (as of 2026-09-29)
- https://raw.githubusercontent.com/FlowiseAI/Flowise/main/README.md - README (200): "Flowise has been archived" banner (critical source)
- https://api.github.com/repos/FlowiseAI/Flowise/discussions/6727 - shutdown discussion via GitHub API (200): stated reason, coding agents versus rigid low-code (critical source)
- https://hn.algolia.com/api/v1/items/49176920 - "Flowise is shutting down" thread (200): 58 points, 45 comments, 2026-08-05
- https://hn.algolia.com/api/v1/items/47703569 - exploited max-severity RCE thread (200): 3 points, 2026-04-09 (critical source)
- https://newsroom.workday.com/2025-08-14-Workday-Acquires-Flowise,-Bringing-Powerful-AI-Agent-Builder-Capabilities-to-the-Workday-Platform - Workday acquisition press release (intermittent: 403 to every scripted client including a browser user agent on 2026-12-10 and again 2026-12-31, citation kept) <!-- preflight-allow: https://newsroom.workday.com/2025-08-14-Workday-Acquires-Flowise,-Bringing-Powerful-AI-Agent-Builder-Capabilities-to-the-Workday-Platform -->
- http://web.archive.org/web/20261123025615/https://newsroom.workday.com/2025-08-14-Workday-Acquires-Flowise,-Bringing-Powerful-AI-Agent-Builder-Capabilities-to-the-Workday-Platform - the Wayback Machine snapshot (2026-11-23 capture) of the press release above, carrying the same acquisition announcement
- https://hn.algolia.com/api/v1/items/44905403 - acquisition thread (200): 10 points, 2025-08-14
- https://registry.npmjs.org/flowise - npm metadata (200): flowise 3.1.4, license "SEE LICENSE IN LICENSE.md"
- https://api.npmjs.org/downloads/point/last-month/flowise - npm downloads API (200): 28,814 downloads, month ending 2026-11-21 (re-fetched 2026-11-22)
- https://raw.githubusercontent.com/FlowiseAI/Flowise/main/LICENSE.md - license text (200): Apache 2.0 plus commercial-license portions <!-- preflight-license: unknown -->
