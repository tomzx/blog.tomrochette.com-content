---
title: Zep
created: 2026-08-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, agent-memory, knowledge-graphs]
readability: 3
audience_notes: >
  Engineers and platform leads evaluating memory infrastructure for production agents, assumed comfortable with graphs, retrieval, and compliance vocabulary.
  Skew toward teams with real governance requirements rather than solo builders.
---

Zep is an enterprise agent-memory service built on temporal knowledge graphs: facts carry validity windows, contradictions invalidate old facts instead of overwriting them, and everything traces back to source episodes.

**Zep is the only major memory vendor whose core claim is handling change over time, and the market is slowly conceding the point as rivals bolt on entity links and temporal retrieval.**

## What it is

Zep is an agent-memory service from Zep Software (founder Daniel Chalef): it keeps an agent's facts in a temporal knowledge graph that tracks what was true when, so memory stays correct as facts change and every fact traces back to its source for audit.
Applications reach it through APIs and SDKs, and coding agents through memory plugins.
It runs as a managed cloud service, with options to bring your own encryption keys or run it in your own cloud account under SOC 2 Type II and HIPAA agreements.
The product is proprietary; its underlying Graphiti graph engine is open source under Apache 2.0 and is the only part you can self-host.

## Status

**Active.**
Pushed 2026-12-04 (GitHub API), with Graphiti active beside it (pushed 2026-11-20).
Latest release zep-ingest-v0.4.1, published 2026-11-17.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=getzep/zep&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=getzep/zep&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=getzep/zep&type=date&legend=top-left" />
</picture>

## Strengths

- **Bi-temporal fact invalidation is the differentiator**: query what is true now or what was true on any past date, which vector stores cannot do.
- Provenance: every fact traces to the episode that produced it, which is what audit actually needs.
- Graphiti is a real OSS engine, not a crippleware teaser, with active commits and a usable MCP server.
- Compliance and deployment flexibility (BYOK, BYOC) that rivals at this price lack.

## Cautions

- **The benchmark war with Mem0 is unresolved and both sides fumbled**: Mem0's paper evaluated a misconfigured Zep, and Zep's rebuttal headline (outperforms by 24%) itself needed a correction to 10%.
- Self-hosting Zep-the-product is dead; the path is Graphiti plus your own graph database, structured-output-capable LLMs, and low default ingestion concurrency (10 concurrent operations out of the box).
- Entry pricing starts at $104/month (annual) for 50k credits versus $19 at Mem0, and credits meter by episode size.
- Community skeptics call the knowledge-graph stack heavy infrastructure for personal or small-scale memory.

## Pricing

Free: 10,000 credits per month, no rollover.
Flex $104/month billed annually ($125 monthly) with 50,000 credits; Flex Plus $312/month annually ($375 monthly) with 200,000; Enterprise custom, as of 2026-11-22 (the pricing page leads with monthly billing behind a Save-17-percent annual toggle).
A credit covers one episode up to 350 bytes; retrieval, storage, and users are unmetered.
Zep Agent Skills, the skill library the repository's examples serve, read as free on every plan until January 4, 2027 on the 2026-11-22 page; the page fetched 2027-01-01 lists Agent Skills as included on Flex and Flex Plus outright (600 and 1,000 requests per minute), the free-until notice no longer visible before its recorded date, with the paid plans' credit rollover now stated (Flex 30 days, Flex Plus 60 days; the free plan's credits still do not roll over).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Flex, Flex Plus | Baseline: Free (10k credits/mo, no rollover), Flex $104/mo annual or $125 monthly (50k credits), Flex Plus $312 annual or $375 monthly (200k), Enterprise custom. | [getzep.com/pricing](https://www.getzep.com/pricing) |

## Compared to

- [Mem0](../mem0/index.md): simpler, cheaper, wider adoption; choose Zep when temporal accuracy and governance are non-negotiable, Mem0 for speed to market.
- [Letta](../letta/index.md): memory inside a harness versus memory as a service; they compose more than they compete.
- Graphiti self-hosted: the free subset, at the cost of operating a graph database and losing the governance layer.

## Bottom line

**Recommended for production deployments where facts change (preferences, roles, prices, relationships) and where "why did the agent say that" must have an auditable answer.**
Not for solo builders or small budgets, and my disagreeable claim is that Mem0's April 2026 algorithm changelog (entity linking, temporal reasoning) reads as validation that Zep chose the right architecture first.

## Changes

- 2026-08-24 - Created in the Memory category seed.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-07 - Added the getzep/zep star history chart to the Status section.
- 2026-10-16 - Rotation re-verification: every cited URL re-fetched live, the ladder re-verified unchanged (Flex $125 monthly, annual saving 17 percent, overage $25 per 10,000 credits), and Graphiti refreshed to about 31.8k stars and 1,026 commits.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched live, the pricing page re-verified with the ladder unchanged on the fetched text (overage top-ups still $25 per 10,000 Flex credits and $75 per 40,000 Flex Plus credits), and the repository's only mid-October default-branch activity a dependency-security pin.
- 2026-10-28 - Rotation re-verification: every cited URL re-fetched live, no facts changed (the pricing page still shows the $125/$375 monthly figures and the 10,000/50,000/200,000 credit quotas in the fetched text), and Graphiti stays active on the default branch with documentation commits on 2026-10-27.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched live (product site, pricing page, Graphiti and Zep repositories, the paper, both blog posts), the pricing ladder re-verified unchanged on the fetched text (Flex $104 annual / $125 monthly, Flex Plus $312/$375, overage $25 per 10,000 and $75 per 40,000 credits, free tier 10,000 credits), the Community Edition deprecation and Mem0 rebuttal posts unchanged, and Graphiti's commit count refreshed to 1,054 as of 2026-11-01 while the star figure stays at its 2026-10-16 baseline.
- 2026-11-07 - Recorded the repository's 2026-11-04 turn: the legacy Community Edition code and its README section were removed outright, so the discontinued self-hostable server no longer exists even as code, and the repository's remaining surface is Agent Skills benchmark harnesses and examples across seven frameworks, a Context Lake description, and the removal of the zep-mcp-server example and Discord links.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched live (the pricing page and both blog posts through their redirects), the pricing ladder re-verified unchanged on the fetched text (monthly $125/$375 leading behind the Save-17-percent annual toggle, overage top-ups $25 per 10,000 Flex and $75 per 40,000 Flex Plus credits, the free tier's no-rollover); the zep repository's default branch sits quiet since the November 4 removals (the November 13 push a side branch), and Graphiti's commit count refreshed to 1,061 as of 2026-11-14 with CLA-bot commits since the October 28 dependency upgrades.
- 2026-11-19 - Volatile re-verification: the default branch's 2026-11-17 movement is the zep-ingest JSONL line-split fix, shipped with the zep-ingest-v0.4.1 release the same day (Go and certifi updated to distrust the eMudhra intermediates, and a PydanticAI banking Agent Skills example added); Graphiti stays active on its default branch with a 2026-11-17 release-job commit.
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched live (the product site, the pricing page through its trailing-slash redirect, Graphiti and Zep repositories, the paper, both blog posts through their blog.getzep.com to www.getzep.com/blog redirects), the pricing ladder re-verified unchanged on the fetched text (Flex $125 monthly with the Save-17-percent annual toggle matching the recorded $104, Flex Plus $375, overage $25 per 10,000 and $75 per 40,000 credits, free tier 10,000 credits with no rollover), and the pricing page's Agent Skills fact recorded (free on every plan until January 4, 2027); Graphiti stays active (pushed 2026-11-20) with the star figure at its 2026-10-16 baseline.
- 2026-12-05 - Volatile re-verification: the Status now carries the 2026-11-17 zep-ingest-v0.4.1 record its 2026-11-19 bullet logged, with no release and no default-branch commit after it (the pushed_at movement to 2026-12-04 is side branches).
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched live (the repository, Graphiti, the site and pricing page, both blog posts, the arXiv paper, the chart endpoints), no facts changed (the repository still pushed 2026-12-04 with no push movement since the 2026-12-05 check, and zep-ingest-v0.4.1 (2026-11-17) still the newest release object).
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live, no facts changed (the zep repository still pushed 2026-12-04 with zep-ingest-v0.4.1 (2026-11-17) still the newest release object, and the pricing ladder re-read unchanged on the fetched text: monthly $125/$375 behind the Save-17-percent annual toggle with the 10,000/50,000/200,000 credit quotas and the 350-byte episode unit standing); the stray blank line the 2026-12-12 append left inside Changes collapsed.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched live, no facts changed (the zep repository still pushed 2026-12-04 with zep-ingest-v0.4.1 (2026-11-17) still the newest release object, and the pricing ladder re-read on the fetched text with the monthly Flex figures standing: Flex $125 with 50,000 credits then $25 per 10,000, Flex Plus $375 with 200,000 then $75 per 40,000, Enterprise custom, and Agent Skills free until January 4, 2027).
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched live, no facts changed (the repository still pushed 2026-12-04 with zep-ingest-v0.4.1 (2026-11-17) still the newest release object, and the pricing ladder re-read on the fetched text with the monthly Flex figures standing: Flex $125 with 50,000 credits then $25 per 10,000, Flex Plus $375 with 200,000 then $75 per 40,000, Enterprise custom, and Agent Skills free until January 4, 2027).
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched live (the repository, Graphiti, the site and pricing page, both blog posts, the arXiv paper), the repository still pushed 2026-12-04 with zep-ingest-v0.4.1 (2026-11-17) still the newest release object, and the pricing ladder re-read unchanged on the fetched text (Flex $125 and Flex Plus $375 monthly, the 10,000/50,000/200,000 credit quotas, the $25 and $75 overage rates, free credits without rollover); recorded the page's copy move: Agent Skills listed as included on both self-serve plans with rate limits and the free-until-January-4 notice gone, paid-plan credit rollover (30 and 60 days) now stated.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the engine, database, and harness name lists, the retrieval-method, latency, and scale claims, and the founding-date detail.

## See also

- [Mem0](../mem0/index.md) - the adoption leader it benchmarks against
- [Letta](../letta/index.md) - the harness-side approach to the same problem
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map this infrastructure plugs into
- [Gemini CLI](../../harnesses/gemini-cli/index.md) - a harness whose GEMINI.md file conventions are the zero-cost counterpoint

## References

- https://www.getzep.com/ - product claims, retrieval latency, deployment models
- https://github.com/getzep/graphiti - engine architecture, self-host requirements
- https://github.com/getzep/zep - Community Edition deprecation and current repo role
- https://arxiv.org/abs/2501.13956 - the Zep paper (temporal knowledge graph for agent memory)
- https://www.getzep.com/pricing - plans and credit metering as of 2026-10-16, re-verified unchanged (Flex $104 annual / $125 monthly, overage $25 per 10,000 credits)
- https://blog.getzep.com/announcing-a-new-direction-for-zeps-open-source-strategy/ - the open-core retreat, April 2025
- https://blog.getzep.com/lies-damn-lies-statistics-is-mem0-really-sota-in-agent-memory/ - the benchmark rebuttal, with its own correction
