---
title: OpenConnector
created: 2026-12-01
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, agent-governance, auth-gateway, mcp, integration, access-control, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers deciding where agent access to SaaS tools should be brokered, who know what OAuth, a scoped token, and an MCP tool call are.
---

OpenConnector (oomol-lab/open-connector) is a source-available auth gateway from OOMOL that sits between AI agents and 1,700-plus SaaS providers, holding every provider credential inside a runtime the agent never enters and exposing each provider's actions as governed tools over MCP, HTTP, OpenAPI, an SDK, and a CLI.

**Its thesis is connect once, govern at the boundary: the agent receives a revocable, scope-bound runtime token and an allow/block policy per action, never the underlying API key or OAuth grant.**

## What it is

A self-hosted auth gateway (Docker, a single binary, or serverless platforms, also offered hosted) that brokers SaaS credentials: providers connect once, and agents act through governed tools while the underlying API keys and OAuth grants never leave the runtime.
Its governance controls are per-tenant scopes, revocable runtime tokens minted with a fixed scope, per-action allow or block policies, and redacted run logs.
Source-available under a modified Apache-2.0 license (free to self-host, a commercial license required to offer it as a hosted service), published by OOMOL.

## Status

**Active.**
The default branch's newest commits landed 2027-01-01.
3 open issues and no open pull requests as of 2027-01-01.
Latest release v1.13.0, published 2026-12-23.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=oomol-lab/open-connector&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=oomol-lab/open-connector&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=oomol-lab/open-connector&type=date&legend=top-left" />
</picture>

## Strengths

- The credential boundary is structural: provider secrets stay in the runtime and the agent process only ever holds a runtime token.
- Scope isolation is enforced in the store itself, so a scoped token reads only the connections and history of its own scope.
- The same provider ids, action ids, schemas, and contracts run across the self-hosted and hosted deployments, which limits lock-in on the catalog.
- Action contracts are inspectable (request and response schemas, required scopes), so a policy can be written against a declared surface.

## Cautions

- The license is a modified Apache-2.0: releases after v1.9.4 add a clause requiring a commercial license from OOMOL to offer OpenConnector as a hosted or managed connector service, and the contributor terms let OOMOL tighten or relax the license later; it is source-available, not OSI open source.
- The connector catalog is the product and the governance controls are secondary to integration breadth, so a team adopting it only for policy enforcement gets a thinner gate than a dedicated control plane.
- Independent coverage is near zero relative to its stars, so the traction signal is mostly the repository's own.
- v1.11.0 moved three providers and required migration (for example remove_bg to a Leonardo.Ai connection), a reminder that the catalog shifts under you between releases.

## Pricing

The self-hosted runtime is free under the license.
A commercial license from OOMOL is required only when you provide OpenConnector as a hosted or managed connector service to third parties; embedding it in a product whose primary value lies elsewhere needs no such license.
OOMOL also runs a hosted runtime; I did not find a published price for it in the sources below.

## Compared to

- [Speakeasy Gram](../speakeasy-gram/index.md): Gram is an identity-and-policy MCP gateway over MCP servers; choose OpenConnector when the governed surface is SaaS provider access through a maintained connector catalog rather than MCP servers you register yourself.
- [Databricks Unity Gateway](../databricks-unity-gateway/index.md): the Unity Gateway governs model and MCP traffic inside Unity Catalog; choose it when your agents already live in Databricks.
- [Pipelock](../pipelock/index.md): Pipelock is an egress firewall deciding every HTTP, MCP, and A2A crossing under a signed receipt; choose it for network-boundary enforcement across arbitrary destinations, and OpenConnector for credentialed SaaS actions.

## Bottom line

**Recommended for teams that want agents to act on GitHub, Gmail, Notion, or BigQuery without handing credentials to the agent process, and that accept a source-available license with a hosted-service clause.**
Not for teams that need an OSI-approved license, a policy engine over arbitrary traffic, or evidence of independent adoption.

## Changes

- 2026-12-01 - Created.
- 2026-12-03 - Refreshed the Status counters to 3 open issues and pull requests and the default branch's newest commit of 2026-12-03, with v1.11.0 holding.
- 2026-12-07 - No release past v1.11.0; the default branch pushed 2026-12-07 with an Argo CD log filter fix (#1038) and the open counters down to 4 issues and pull requests (3 issues and 1 pull request) from 9 on 2026-12-05.
- 2026-12-11 - No release past v1.11.0; the default branch pushed 2026-12-11 with a Meshy provider addition (#1079); the counters down to 4 open issues and pull requests (3 issues and 1 pull request).
- 2026-12-15 - Release train moved to v1.12.0 (2026-12-15): 48 providers added, read-only resources from custom MCP servers exposed at `/mcp`, and fourteen v1.11.0 action IDs retired with the release note asking token grants and workflows to be updated (Figma among them); the first rotation re-verification re-fetched every cited URL, all live or answering their documented walls, and the counters refreshed by type (2 open issues and 2 open pull requests as of 2026-12-15).
- 2026-12-17 - Release train moved to v1.12.1 (2026-12-17): provider additions (the RuAPI, A7s Analytics, BillionVerify, and Fluence providers and Meituan Business AI Hub tools) beside Quo, Mattermost, Nextcloud, mail, Trello, weknora, and Kling feature and fix work, with no governance-surface change and no breaking token retirement, so no feature bullet; the default branch moved to the 2026-12-17 Kling 4.5 Preview commit (#1140); the counters holding (3 open issues and pull requests, 2 of them issues).
- 2026-12-23 - Volatile refresh: the default branch moved to the worker boot-invocation fix (#1191) and the connection read and write permission choice (#1189); the counters holding by type (2 open issues, 10 open pull requests as of 2026-12-23).
- 2026-12-27 - Volatile refresh: v1.13.0 (2026-12-23) carries the governance-surface work: shared grants and reusable OAuth clients behind migrations 0025-0027, a per-grant permission choice when connecting multiple services in one session, and the breaking provider migrations (TwitterAPI.io to Blipbird with ten actions without a direct replacement, HeyGen v3, and the AIsa X API) beside JSON request limits defaulting to 1 MiB; the default branch moved to the 2026-12-27 Ainestra Cloud provider addition (#1227) and the minimax empty-balance fix (#1225); the counters refreshed by type (4 open issues, 13 open pull requests as of 2026-12-27).
- 2026-12-29 - Volatile refresh: the default branch moved to the 2026-12-29 commits (the Slack list_channels cursor fix, #1260, beside the provider-test prune and the star-history chore); the counters refreshed by type (2 open issues, 10 open pull requests as of 2026-12-29).
- 2027-01-01 - Volatile refresh: the default branch moved to the ScreenshotRun, WatchCron, and SnapshotArchive provider additions (#1305 through #1307); the counters refreshed by type (3 open issues, no open pull requests as of 2027-01-01).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the release history and the OAuth-protocol enumeration; the facts and the references that still ground claims are unchanged.

## See also

- [Speakeasy Gram](../speakeasy-gram/index.md) - the identity-and-policy MCP gateway, the nearest neighbor when the governed tools are MCP servers.
- [Databricks Unity Gateway](../databricks-unity-gateway/index.md) - a managed governance gateway for model and MCP requests, the platform-bound alternative.
- [Pipelock](../pipelock/index.md) - the agent egress firewall, the network-boundary gate beside this credential gate.
- [IBM ContextForge](../ibm-contextforge/index.md) - the MCP gateway with guardrails and auth policies, the open-source governance gateway for self-managed MCP traffic.

## References

- https://github.com/oomol-lab/open-connector - README: the runtime's surfaces, credential handling, runtime controls, deployment options, and license badge
- https://raw.githubusercontent.com/oomol-lab/open-connector/main/LICENSE.txt - the modified Apache-2.0 terms: the hosted-service clause, the contributor terms, and the v1.9.4 Apache cutoff <!-- preflight-license: unknown (the LICENSE file is the OpenConnector License, a modified Apache-2.0 with the hosted-connector-service condition, as Cautions states; GitHub asserts none) -->
- https://raw.githubusercontent.com/oomol-lab/open-connector/main/docs/scopes.md - the scope model: immutable token scopes, per-scope connections, and store-level isolation
- https://raw.githubusercontent.com/oomol-lab/open-connector/main/docs/runtime-api.md - the access surfaces (MCP at /mcp, the /v1 HTTP runtime API, OpenAPI)
- https://raw.githubusercontent.com/oomol-lab/open-connector/main/docs/credentials.md - what the runtime stores (connections, OAuth state, runtime tokens, run logs) in SQLite, PostgreSQL, or D1
- https://api.github.com/repos/oomol-lab/open-connector - the open issue and pull request counts and the creation date
- https://api.github.com/repos/oomol-lab/open-connector/commits - the default branch's newest commit date (2027-01-01)
- https://api.github.com/repos/oomol-lab/open-connector/releases - release metadata, v1.13.0 (2026-12-23) the latest
- https://hn.algolia.com/api/v1/search?query=openconnector&tags=story - the community-footprint check (one 2-point self-submitted story of 2026-08-07)
