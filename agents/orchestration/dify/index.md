---
title: Dify
created: 2026-09-29
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, multi-agent, workflow, low-code]
readability: 3
audience_notes: >
  Teams picking a self-hostable platform for agentic business apps who need the license and cost picture.
  Assumes you know what a visual LLM workflow builder is and why the Flowise shutdown matters to the genre.
---

Dify is LangGenius's open-source platform for building agentic workflows and RAG pipelines on a visual collaborative workspace, deployable on cloud, VPC, or self-hosted, and at 158,517 stars it is the largest repository in this category (GitHub API, as of 2026-10-15).

**Scale is Dify's moat: it is the surviving giant of the visual LLM-workflow genre, the same genre whose weakest incumbent, Flowise, just archived itself.**

## What it is

A visual workflow studio plus knowledge pipeline, agent strategies, and a marketplace of tools and models, shipped as a TypeScript and Python application by LangGenius.
Deployment is a choice of Dify Cloud (hosted SaaS), Enterprise (private deployment), or Community Edition (self-hosted with Docker).
The license is a modified Apache 2.0: commercial use is allowed, but multi-tenant SaaS and some other conditions require a commercial license from LangGenius.

## Status

**Active.**
Pushed 2026-12-25 (GitHub API, as of 2026-12-25).
Latest release 1.21.1, published 2026-12-25.
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=langgenius/dify&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=langgenius/dify&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=langgenius/dify&type=date&legend=top-left" />
</picture>

## Strengths

- **The community is the deepest in the genre**: 157k stars and 24.8k forks give it a durability none of its visual-workflow rivals can match.
- Breadth under one roof: agentic workflows, RAG pipelines, knowledge bases, a marketplace, and enterprise deployment options.
- Self-hosting with Docker is first-class, and the cloud tier exists for teams that do not want to operate it.
- Multi-agent coordination is inside the product (agent strategies in workflows), so it overlaps this category's subject matter without being a coding-agent tool.

## Cautions

- **The license is not plain Apache**: multi-tenant SaaS use needs a commercial license, so check the conditions before building a product on it.
- It is a business-app platform, not a coding-agent orchestrator; nothing here manages worktrees, sessions, or parallel coding agents.
- Cloud pricing moved to annual billing with message-credit metering, which is a cost model that punishes experimentation.
- The Flowise shutdown argument, that reasoning models plus coding agents beat rigid visual workflows as tasks get complex, is the genre's standing strategic risk.

## Pricing

Community Edition is free and self-hosted (open source under the modified Apache 2.0).
Dify Cloud bills annually per workspace: Professional at $590 per workspace per year (5,000 message credits per month) and Team at $1,590 per workspace per year (10,000 message credits per month).
Enterprise is custom private deployment.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-29 | Professional (Cloud) | observed at $590 per workspace per year, annual billing | https://dify.ai/pricing |
| 2026-09-29 | Team (Cloud) | observed at $1590 per workspace per year, annual billing | https://dify.ai/pricing |

## Compared to

- [Sim](../sim/index.md): the younger Apache-2.0 rival; Dify wins on ecosystem depth and enterprise options, Sim on license cleanliness and building modes.
- [Flowise](../flowise/index.md): the archived predecessor in the genre; Dify is the migration target its self-hosters need.
- [AutoGPT](../autogpt/index.md): the other platform member of this category; AutoGPT sells autonomous workflows, Dify sells a broader app-building workspace.

## Bottom line

Recommended for teams building conversational and agentic business applications with RAG on a self-hosted or cloud platform, at scales where community depth matters.
Not for coordinating parallel coding agents, and not for multi-tenant SaaS builders who cannot accept the commercial-license conditions.

## Changes

- 2026-09-29 - Created when the deferred framework-tier pile from the 2026-09-27 triage resolved.
- 2026-10-07 - Added the langgenius/dify star history chart to the Status section.
- 2026-10-18 - Re-verified in rotation: all cited sources re-fetched and live (repository, pricing page with Professional $590 and Team $1,590 per workspace per year unchanged, docs, modified-Apache LICENSE, releases still topping at 1.17.1, the 185-point launch thread).
- 2026-10-31 - Re-verified in rotation: all cited sources re-fetched and live (repository pushed 2026-10-31, pricing page still $590 and $1,590 per workspace per year, license, docs, the 1.18.0 release line, the launch thread).
- 2026-11-04 - Recorded 1.19.0 (2026-11-04) as the latest release, the push date refreshed to 2026-11-04.
- 2026-11-08 - Fully re-verified out of rotation on the 1.19.0 signal: all cited sources re-fetched and live (repository pushed 2026-11-08, pricing page still $590 and $1,590 per workspace per year annual, license, docs, the 185-point launch thread).
- 2026-11-08 - Recorded 1.19.0's material capabilities in Status from the release notes: nested workflow tracing, portable Workflow Tools in `.ifpkg` app packages, batch agent file uploads, and skill management through OpenAPI and difyctl.
- 2026-11-17 - Re-verified in rotation (every cited URL re-fetched live: repo API, site, pricing page still $590 and $1,590 per workspace per year annual, docs (now 308-redirecting to docs.dify.ai/en/home), the modified-Apache LICENSE, releases still topping at 1.19.0, and the 185-point launch thread); the push date refreshed to 2026-11-17, claims hold.
- 2026-11-19 - Volatile refresh: Recorded 1.20.0 (2026-11-18, OpenTelemetry trace export with Langfuse kept working, knowledge-upload malware scanning, live Agent tool activity in chatflows, and OpenAPI personal access tokens) as the latest release, the push date refreshed to 2026-11-19.
- 2026-11-25 - Volatile refresh: the push date refreshed to 2026-11-25, 1.20.0 still the latest release; main's unreleased batch recorded (a Continue agent session switch on Chatflow Agent nodes, hosted AI credit usage attributed to evaluation runs).
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-27, 1.20.0 still the latest release; main's unreleased batch recorded (batched and cached hosted moderation, zero-credit hosted models kept available when credits run out, a Coachmark tour component).
- 2026-12-11 - Volatile refresh: recorded 1.21.0 (2026-12-11) as the latest release.
- 2026-12-20 - Rotation re-verified: every cited URL re-fetched and live; main pushed 2026-12-20 with 1.21.0 (2026-12-11) still the latest release (GitHub API).
- 2026-12-25 - Volatile refresh: recorded 1.21.1 (2026-12-25) as the latest release with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched live (repository, docs); the pricing page re-read through the Chromium read per the 2026-12-03 ruling, Professional still $590 and Team still $1,590 per workspace per year annual billing beside Sandbox (Free), Community (Free), and Enterprise (Custom), the 2026-09-29 table unchanged; 1.21.1 (2026-12-25) still the latest release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the star and fork counts, the repository-creation date, and the license-detection aside; the facts and the references that still ground claims are unchanged.

## See also

- [Flowise](../flowise/index.md) - the archived genre-mate whose shutdown names the category's risk
- [Sim](../sim/index.md) - the Apache-2.0 challenger for the same visual-workflow builders
- [AutoGPT](../autogpt/index.md) - the other workflow-platform member of this category
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this column joins

## References

- https://api.github.com/repos/langgenius/dify - GitHub API (200): 157,458 stars, 24,813 forks, pushed 2026-09-29, created 2023-04-12 (as of 2026-09-29)
- https://dify.ai - official site (200): products, deployment options
- https://dify.ai/pricing - pricing page (200): Professional $590 and Team $1590 per workspace per year, annual billing
- https://docs.dify.ai - official documentation, live (200)
- https://raw.githubusercontent.com/langgenius/dify/main/LICENSE - license text (200): modified Apache 2.0 with multi-tenant commercial conditions <!-- preflight-license: unknown -->
- https://api.github.com/repos/langgenius/dify/releases/latest - the releases API grounding the latest release, 1.21.1 published 2026-12-25 (as of 2026-12-25)
- https://api.github.com/repos/langgenius/dify/releases/tags/1.19.0 - 1.19.0 release notes (200): nested workflow tracing, portable Workflow Tools (.ifpkg package format v2), batch agent file uploads, six difyctl skill commands
- https://hn.algolia.com/api/v1/items/40121318 - launch thread (200): 185 points, 38 comments, 2024-04-22
