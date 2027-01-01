---
title: IBM ContextForge
created: 2026-10-11
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, control-planes, gateway, mcp, governance, open-source, ibm, llm=glm-5.4]
readability: 3
audience_notes: >
  Platform engineers who want one governed, authenticated door in front of the MCP servers, A2A agents, and REST APIs their agents call, and who can run the supporting infrastructure themselves.
  Assumes you know what an API gateway and RBAC are.
---

IBM ContextForge (IBM/mcp-context-forge) is an Apache-2.0 gateway, registry, and proxy from IBM that federates MCP servers, A2A agents, and REST/gRPC APIs behind one authenticated endpoint, with RBAC, rate limits, SSO, audit trails, and a plugin framework.

**Its governance is traffic governance, not verdict governance: identity, rate limiting, and audit land at the wire, content guardrails are delegated to plugins, and at 4,597 stars it is the most-adopted self-hosted gateway in this category, evidence that teams adopt the door before they adopt the verdicts.**

## What it is

A Python and FastAPI application you deploy from PyPI (`mcp-contextforge-gateway`), a GHCR container, Docker Compose, or Helm, over SQLite in development and PostgreSQL plus Redis in production, with Redis-backed federation scaling to multi-cluster Kubernetes.
It runs as a fully compliant MCP server: MCP servers, A2A agents, and legacy REST or gRPC services (translated to MCP on the fly) register through an admin UI, and clients see one unified endpoint with auth, retries, and rate limiting in front of everything.
The governance surfaces are enterprise identity ones: RBAC roles and teams, multi-tenant workspaces, SSO through Keycloak, Okta, Microsoft Entra ID, IBM Security Verify, GitHub, or Google, OAuth 2.0 with user-scoped tokens, and metadata tracking with audit trails.
Security defaults are strict for the category: the gateway fails fast at startup without configured secrets, requires JTI and expiry claims on tokens, keeps public registration off, and applies fail-closed SSRF allowlists to cross-gateway routing.
IBM announced it as the ContextForge MCP Gateway 1.0.0 Beta on December 15, 2025, and the same post named IBM Elite Support (24x7x365 with a 2-hour SLA) as the paid support path; the project is maintained by IBM, led by Mihai Criveti, a Distinguished Engineer.

## Status

Active and heavily adopted: 4,623 stars and 924 forks as of 2026-10-18, with 1,189 open issues and pull requests (839 issues and 350 pull requests by the search API) as of 2027-01-01 (1,179 with 829 issues and 350 pull requests on 2026-12-27, 1,174 with 829 issues and 345 pull requests on 2026-12-26, 1,172 with 828 issues and 344 pull requests on 2026-12-25) and the default branch's newest commit the Release/1.1.4 merge (#8006) of 2026-12-22, the 2026-12-24 and 2026-12-31 repository pushes landing off it, after the auth-cache eviction when a session token is revoked, #7989 of 2026-12-21, after the two A2A fixes honoring nested agent visibility (#7825) and returning per-state task counts on the task list (#7910) of 2026-12-18, after the 2026-12-15 chore follow-up for the #7915 work, #7937, beside the A2A OAuth create fix requiring client_id and client_secret for OAuth agents, #7673, and an NPM quarantine exception cleanup, #7900, with the 2026-12-16 repository push landing off it, after the 2026-12-14 commits A2A task access scoped to the task creator, #7838, the agent endpoint_url column aligned with its validated length, #7655, and a visibility check before attaching tools, resources, and prompts, #7708, after the 2026-12-11 internal merges #7908 and #7804 and the fix reporting A2A agent reachability from observed calls, #7751, after the 2026-12-09 v1.1.3 release merge, #7883, and the 2026-12-08 fix hardening cross-owner tool authorization, #7860), created 2025-05-08, with v1.1.4 (2026-12-22: A2A tasks scoped to their creators with per-state task counts and typed task responses, virtual-server component visibility and completion scoping tightened, session-token revocation hardened with cache eviction, and outbound connection pinning strengthened) published on GitHub and PyPI in step at 1.1.4, following v1.1.3 (2026-12-09: A2A Agent Card refresh gaining pending, apply, and reject steps, role management gated behind an admin.user_management permission, restricted tokens barred from platform administration, tools bound to a gateway now requiring gateway ownership, and API token lifecycle rules hardened) and v1.1.2 (2026-11-25) and v1.1.1 (2026-11-10) and v1.1.0 (2026-10-20).
v1.1.0 moves MCP protocol negotiation to the modern protocol by default, ships a redesigned web UI, federated completions, catalog pagination, and MCP Origin/Host transport security enforcement, consolidating 69 pull requests; v1.1.1 adds token exchange delegation with Admin UI support, CEL tool validation policies, A2A /v1 task and agent card routes, and upstream progress plus security hardening; v1.1.2 covers 78 pull requests: MCP `subscriptions/listen` streams for catalog and resource changes, A2A Agent Card fetch and storage with task follow-ups and an agent test endpoint, AWS Signature V4 signing for gateway and REST tool requests, Redis Cluster support, tool response filters moved to CEL, administrator approval for virtual-server OAuth, and the Rust MCP and A2A runtime sidecars removed in a deprecation.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ibm/mcp-context-forge&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ibm/mcp-context-forge&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ibm/mcp-context-forge&type=date&legend=top-left" />
</picture>

**The adoption is unusually organic for this category: 4,623 stars and 924 forks put it third here behind Paperclip and the Microsoft toolkit, and fetched third-party comparisons already treat it as the standing self-hosted MCP gateway rather than a curiosity.**
The open-issue backlog is the largest of any gateway in this category by an order of magnitude (1,001 open issues and pull requests as of 2026-11-08, against a next-largest in the dozens), which reads as day-to-day use at scale colliding with limited maintainer triage, not as abandonment.

## Strengths

- Fleet-scale plumbing with the adoption to match: multi-cluster federation, Helm, air-gapped deployment, OpenTelemetry, and 7,000-plus tests, at a scale no other self-hosted gateway here matches.
- Secure by default in the ways that bite: mandatory startup secrets, required token expiry and revocation claims, public registration off, and fail-closed SSRF allowlists for cross-gateway routing.
- Protocol breadth is the point: one door in front of MCP, A2A agents, and REST/gRPC services, with legacy APIs virtualized as MCP tools instead of rewritten.
- Enterprise identity comes built in: RBAC, teams, multi-tenant workspaces, and SSO against the providers enterprises already run.

## Cautions

- Guardrails are plugins, not built-in policy verdicts: the launch blog counts 35-plus security plugins, and a third-party comparison states plainly that guardrails are not built in, so out of the box this is an authenticated door, not a policy engine.
- It governs tools and agent traffic, not models: there is no LLM routing, cost attribution, or model policy, unlike the managed Unity Gateway, so most deployments still need a second gateway for model traffic.
- The thousand-open-issue backlog and self-hosted everything (Kubernetes, Redis, and your own Phoenix or Jaeger) add up to a platform-team commitment, not an install.
- Container images do not support arm64 in production, an Apple Silicon footnote that matters more every year.
- Competitor comparisons (TrueFoundry's is the most detailed) frame it as operationally heavy and under-supported; IBM's own Elite Support announcement contradicts the support half, but read every comparison in this space as positioning.

## Pricing

Apache-2.0 and free, self-hosted; your infrastructure is the cost.
IBM sells Elite Support for it (24x7x365 global support with a 2-hour SLA) by contact, with no public price.
No dollar prices are published, so there is no price history to track.

## Compared to

- [Databricks Unity Gateway](../databricks-unity-gateway/index.md): the managed counterpart, bundled into a platform and governing model plus MCP traffic with dollar-cost audit; choose it if you are on Databricks, ContextForge if you want the self-hosted door without buying a lakehouse.
- [LiteLLM](../../model-access/litellm/index.md): the model-traffic sibling one shelf over; ContextForge governs tool and agent traffic, LiteLLM governs provider calls, and teams that need both run both.
- [Cordum](../cordum/index.md): dispatch-time governance that holds a job until a human approves, where ContextForge authenticates and rate-limits whatever passes through; choose Cordum for approval workflows, ContextForge for access control at scale.

## Bottom line

**Recommended for platform teams that want one governed, authenticated endpoint in front of many MCP servers, A2A agents, and REST APIs, and can run PostgreSQL, Redis, and their own observability stack behind it.**
Not for model-cost governance, not for built-in policy verdicts without plugin work, and not for teams without the operations capacity to own a distributed gateway.

## Changes

- 2026-10-11 - Created from the awesome-ai-governance entrant scan, profiling IBM's gateway as the category's most-adopted request-boundary member.
- 2026-10-21 - Full rotation re-verification: every cited URL re-fetched and live, and the release train moved to v1.1.0 (2026-10-20), modern MCP protocol negotiation by default, a redesigned web UI, federated completions, catalog pagination, and Origin/Host transport security, with PyPI in step.
- 2026-10-28 - Full rotation re-verification: every cited URL re-fetched and live, no release since v1.1.0 with PyPI in step at 1.1.0, and the backlog holding near a thousand open issues.
- 2026-11-07 - Full rotation re-verification: every cited URL re-fetched and live (README, the docs site, the launch post, and the TrueFoundry comparison, last updated 2026-10-15 with its conclusions unchanged), no release since v1.1.0 with PyPI in step at 1.1.0, the backlog at 998 open issues, and the push date moved to 2026-11-06.
- 2026-11-11 - Release train moved to v1.1.1 (2026-11-10, PyPI in step): token exchange delegation with Admin UI support, CEL tool validation policies, A2A /v1 task and agent card routes, and upstream progress plus security hardening; the counters refreshed (991 open issues, pushed 2026-11-10).
- 2026-11-18 - Full rotation re-verification: every cited URL re-fetched and live (the README, the docs site, the launch post, and the TrueFoundry comparison), no release since v1.1.1 with PyPI in step at 1.1.1, unreleased default-branch work on OAuth token and audience validation for A2A agents (2026-11-17), and the counters refreshed (994 open issues and pull requests, default-branch push 2026-11-17).
- 2026-11-20 - Unreleased default-branch work on fetching and storing the A2A authenticated extended Agent Card and on trusting forwarded headers only from configured proxies; the counters refreshed (996 open issues and pull requests, pushed 2026-11-19).
- 2026-11-22 - Unreleased default-branch work moved to a security-hardening commit (2026-11-20, #7633) with the 2026-11-21 repo-level push beside it; the counters refreshed (988 open issues and pull requests).
- 2026-11-25 - Unreleased default-branch work moved through CEL evaluation of tool response filters, hardened outbound MCP connections in the LLM Chat client, URL user-info redaction, and a Release/1.1.2 merge (2026-11-24) with no v1.1.2 release published yet; the counters refreshed (992 open issues and pull requests).
- 2026-11-27 - Release train moved to v1.1.2 (2026-11-25, PyPI in step): MCP subscriptions/listen streams, A2A Agent Card fetch and storage with task follow-ups and an agent test endpoint, AWS Signature V4 signing, Redis Cluster support, tool response filters on CEL, administrator approval for virtual-server OAuth, and the Rust MCP and A2A runtime sidecars removed in a deprecation; the release references moved from v1.1.0 and 1.1.1 to v1.1.2; the counters refreshed (1,009 open issues and pull requests, pushed 2026-11-26).
- 2026-12-01 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com URLs read through the authenticated API after the anonymous check hit its hourly quota), v1.1.2 confirmed on the releases page with PyPI in step, the commits since 2026-11-27 adding no release; the counters refreshed (1,042 open issues and pull requests, pushed 2026-12-01).
- 2026-12-03 - Full rotation re-verification: every cited URL re-fetched and live (the README's 7,000-plus tests and arm64 note, the launch post's Elite Support line, the TrueFoundry comparison, PyPI, and the api.github.com URLs read through the authenticated API), v1.1.2 confirmed as the latest release with PyPI in step at 1.1.2, and the default branch's unreleased work since 2026-11-30 (holding a changed A2A Agent Card as pending until applied, A2A plugin-binding and OIDC discovery fixes, form hardening, and observability tracing fixes, newest main commit 8cd35d5 on 2026-12-02 with the repository-level push of 2026-12-03 landing off main); the counters refreshed (1,038 open issues and pull requests as of 2026-12-03).
- 2026-12-07 - No release past v1.1.2 and the default branch unchanged since the 2026-12-04 chore commit (#5935); the repository pushed 2026-12-06 off it, and the open counters moved to 1,070 issues and pull requests, 779 of them issues.
- 2026-12-10 - Release train moved to v1.1.3 (2026-12-09) with PyPI in step at 1.1.3: A2A Agent Card refresh with pending, apply, and reject steps, role management gated behind an admin.user_management permission, restricted tokens barred from platform administration, gateway-ownership checks on bound tools, and hardened API token lifecycle rules; the counters refreshed (797 open issues and 317 open pull requests).
- 2026-12-17 - No release past v1.1.3; the default branch's newest commit moved to the 2026-12-15 #7937 chore follow-up with the 2026-12-16 repository push landing off it; the counters refreshed (1,119 open issues and pull requests, 797 of them issues and 322 of them pull requests).
- 2026-12-18 - Full rotation re-verification: every cited URL re-fetched and live (the README's 7,000-plus tests and arm64 note unchanged, the docs site, the launch post, and the TrueFoundry comparison serving with its conclusions unchanged, PyPI in step at 1.1.3, and the api.github.com URLs read through the authenticated API), no release past v1.1.3, and the counters refreshed by type (798 open issues and 325 open pull requests as of 2026-12-18).
- 2026-12-23 - Release train moved to v1.1.4 (2026-12-22, PyPI in step at 1.1.4): A2A task scoping to creators with per-state task counts and typed responses, virtual-server component visibility and completion scoping tightened, session-token revocation backed by cache eviction, and outbound connection pinning hardened; the counters refreshed by type (822 open issues and 343 open pull requests as of 2026-12-23) with the default branch's newest commit the Release/1.1.4 merge (#8006) of 2026-12-22.
- 2026-12-27 - Volatile refresh: the counters refreshed by type (829 open issues, 350 open pull requests as of 2026-12-27) with the default branch holding at the Release/1.1.4 merge (#8006) and the 2026-12-24 repository push landing off it.

- 2027-01-01 - Volatile refresh: the counters refreshed by type (839 open issues, 350 open pull requests as of 2027-01-01) with the default branch holding at the Release/1.1.4 merge (#8006) and the 2026-12-31 repository push landing off it.

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [Databricks Unity Gateway](../databricks-unity-gateway/index.md) - the managed platform counterpart at the same request boundary
- [LiteLLM](../../model-access/litellm/index.md) - the model-traffic gateway this deliberately is not
- [Model Context Protocol (MCP)](../../protocols/mcp/index.md) - the protocol whose traffic this gateway governs
- [Cordum](../cordum/index.md) - the approval-first dispatch gate at a different enforcement point

## References

- https://github.com/IBM/mcp-context-forge - README: federation scope, deployment paths, security defaults, arm64 note, maintainers
- https://ibm.github.io/mcp-context-forge/latest/ - official documentation: RBAC, teams, SSO providers, OAuth, audit trails, plugins, multitenancy
- https://developer.ibm.com/blogs/context-forge-mcp-gateway-now-available/ - the December 15, 2025 launch post: 1.0.0 beta, 35-plus guardrail plugins, multi-tenant workspaces, IBM Elite Support with a 2-hour SLA
- https://api.github.com/repos/IBM/mcp-context-forge - stars, forks, issues, creation and push dates as of 2026-10-17
- https://api.github.com/repos/IBM/mcp-context-forge/releases - v1.1.4, published 2026-12-22
- https://pypi.org/pypi/mcp-contextforge-gateway/json - mcp-contextforge-gateway 1.1.4, uploaded 2026-12-22
- https://www.truefoundry.com/blog/ibm-contextforge-vs-truefoundry - the critical third-party comparison: guardrails not built in, no LLM routing, operational weight (a competitor's framing, read as positioning)
