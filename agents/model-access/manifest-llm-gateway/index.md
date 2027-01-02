---
title: Manifest LLM Gateway
created: 2026-12-12
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, model-access, gateway, self-hosted, llm-routing, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers running coding agents against several model providers who want one endpoint,
  dollar-capped harnesses, and fallbacks without a percentage fee, and who can run a Docker
  stack with PostgreSQL. Assumes you know what an OpenAI-compatible endpoint is.
---

Manifest LLM Gateway is an open-source (MIT) gateway that puts provider API keys, consumer subscriptions, and local models behind one OpenAI- and Anthropic-compatible endpoint, with per-harness spend limits, routing rules, and fallbacks.

## What it is

A Docker-stack gateway (application plus PostgreSQL, dashboard on port 2099) from mnfst, with a hosted cloud at app.manifest.build.
You connect API keys, reuse paid subscriptions through 18 flows (ChatGPT Plus/Pro, Claude Pro/Max, Gemini, Grok, GitHub Copilot, the GLM, Kimi, MiniMax, and Qwen coding plans among them), or point at local Ollama, LM Studio, and llama.cpp endpoints.
Each request authenticates with a mnfst_ harness key, passes a limit check, resolves a model through your routing rules or the literal model id, and walks a fallback chain (one model plus up to five fallbacks on the default tier) when a provider fails.
Autofix repairs a malformed request and resends it once before fallback, full-body request logs record every attempt, and a CLI plus a remote MCP server (OAuth 2.1) manage routing and logs outside the dashboard.
Routing resolves in-process with no added provider-side network call, per the docs.

## Status

**Active.**
Repo pushed 2026-12-31 (as of 2027-01-01), with PRs still landing, the latest #3267 (2026-12-19).
Latest release manifest@6.38.1, published 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=mnfst/llm-gateway&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=mnfst/llm-gateway&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=mnfst/llm-gateway&type=date&legend=top-left" />
</picture>

## Strengths

- Subscription reuse is the differentiator: one endpoint that can spend your existing ChatGPT, Claude, and coding-plan quotas, with OAuth, device-code, or token auth per provider.
- Per-harness hard dollar limits block with M200 before any provider is called, so an over-budget agent spends nothing.
- Full-body request logs for successes and failures, per-agent spend breakdowns and alerts, and privacy controls (recording off per agent, images stripped from stored logs, logs in your own S3).
- Self-host is free with no request limits and reaches local models the cloud cannot; one-click templates cover eleven platforms.
- OpenAI- and Anthropic-compatible surfaces plus MCP, so coding agents and chat clients attach without code changes.

## Cautions

- The vendor's own deprecation post is the strongest caution in this space: prompt-only complexity routing produced mixed results across 7,000 cloud users, so treat auto-routing promises accordingly.
- Subscription credentials are a maintained surface, not a set-and-forget one: the docs carry a dedicated M102 error for subscription credentials that cannot be refreshed or used.
- PostgreSQL is required (no SQLite path), and volume-backed deployment templates stay single-instance until request recordings move to S3-compatible storage.
- The first account on a fresh self-host becomes admin, so an internet-reachable install has a sign-up window to close (manifest@6.32.0 now refuses new sign-ups once the admin exists unless SIGNUPS_ENABLED is set).
- The observability docs describe dashboard tracking of cost, latency, models, providers, and failures, with no export targets named in the docs index.

## Pricing

Self-host: free, MIT, no request limits; your providers bill you directly.
Manifest Cloud: $19/month with unlimited routed requests and 365 days of request history; a workspace without a subscription does not route (M204).
Enterprise: SSO, roles, audit logs, and a set-up service with SLA, unpublished price.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-12 | Cloud | Introduced at $19/month (unlimited routed requests, 365-day history) at note creation | https://manifest.build/llm-gateway/docs/introduction/ |

## Compared to

OpenRouter when you want zero infrastructure and the broadest catalog at passthrough-plus-fee prices; it hosts everything, while Manifest rides your own keys and subscriptions on your own box.
LiteLLM when you want an embeddable Python gateway with team governance across 100+ provider APIs; it has no consumer-subscription reuse story.
Bifrost when routing performance in the hot path matters more than subscription flows; it is the Go challenger, keyed by API key alone.

## Bottom line

Recommended for engineers running several agents against multiple providers who already pay for consumer plans or coding subscriptions and want them behind one dollar-capped endpoint they host. Not for single-provider setups (the gateway overhead buys nothing there) or teams needing horizontal scale and observability export out of the box.

## Changes

- 2026-12-12 - Created.
- 2026-12-15 - Push refresh: the 12-15 default-branch pushes added Kimi K3.1 Pro support on the Kimi Coding Plan (#3211), patched Docker image vulnerabilities (#3233), standardized the open-source LLM gateway description across the repo (#3234), and fit the Docker README under Docker Hub's 25 KB limit, with manifest@6.32.0 (2026-12-10) still the latest release; the repo pushed 2026-12-15.- 2026-12-16 - Release refresh: manifest@6.33.0 released 2026-12-15 (21:26 UTC), offering the plan models listed on modelparams.dev through subscription connections with their context window and input types so a new plan model no longer waits for a Manifest release (retired, deprecated, and blocked models still excluded), beside the Kimi K3.1 Pro and K3.1 Pro Highspeed patches from the day's pushes, Ollama Cloud receiving reasoning_effort, and the distroless Node 24 Docker runtime move with minimatch 11.0.13, and the repo pushed 2026-12-16 on dependency bumps.
- 2026-12-17 - Push refresh: the 12-16 daytime pushes fixed a provider-modal crash on custom provider links (#3250), made self-hosted the default dev mode in the docs (#3246), made cloud deploys manual (#3249), and stopped Dependabot opening Nest and Changesets major bumps (#3251), and the 12-17 push added key tags splitting spend by project, team, or user (#3257), with manifest@6.33.0 (2026-12-15) still the latest release; the repo pushed 2026-12-17.
- 2026-12-18 - Release refresh: manifest@6.34.0 released 2026-12-17 15:23 UTC, the key-tags minor (keys carrying tags with every request counting against its key's tags, limits targeting a tag, Overview and Requests grouping and filtering by tag, a page per tag, tagging from the dashboard, CLI, and MCP server, the dashboard renamed to harnesses keys with old links redirecting, and new accounts starting with a key named default), arriving after the 12-17 push refresh had read manifest@6.33.0 still latest; the repo pushed 2026-12-17.
- 2026-12-22 - Release refresh: manifest@6.34.1 released 2026-12-18 (a new provider connection enabled only on the key it connected for plus the Playground instead of every key, enableForAllAgents restoring the old behavior), arriving after the 12-18 read had recorded manifest@6.34.0; the default-branch listing shows one 2026-12-19 merge while the repo pushed 2026-12-22 per the API.
- 2026-12-23 - Release refresh: manifest@6.34.2 released 2026-12-22 15:05 UTC (Bedrock Runtime GPT profiles receiving `content: null` on assistant tool-call turns, and named copy buttons plus an Agent instructions card on the Connect-a-platform screen), so manifest@6.34.2 is the latest release (as of 2026-12-23).
- 2026-12-27 - Release refresh: manifest@6.35.1 through 6.35.4 released 2026-12-26 and 12-27 (Bedrock Runtime inference profiles for Claude Opus 5.6, Sonnet 5.6, GLM 5.4, and Amazon Ergo 1.0, dashboard accessibility, thinking-trace preservation on Ollama and OpenRouter reasoning models, and the bound-thinking-block resend with connection-pinned fallbacks), so manifest@6.35.4 is the latest release (as of 2026-12-27).
- 2026-12-28 - Release refresh: manifest@6.35.5 through 6.35.7 released 2026-12-27 (streaming disconnects before the first token recorded as cancelled, API keys hashed once per five minutes, and a crash-restarting Docker Compose file) and manifest@6.35.8 released 2026-12-28 (the alert test email sent as an actual alert is), so manifest@6.35.8 is the latest release (as of 2026-12-28).
- 2026-12-30 - Release refresh: manifest@6.36.0 through 6.36.2 released 2026-12-28 (arrangeable Overview page blocks with an `mnfst layout` path, the Routing page showing older auto-assigned routes with bulk key creation fixed, and the CLI repackaged as the npm `manifest` package while `mnfst-gateway-cli` keeps shipping), so manifest@6.36.2 is the latest release (as of 2026-12-30).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [OpenRouter](../openrouter/index.md) - the hosted aggregator alternative when self-hosting is off the table.
- [LiteLLM](../litellm/index.md) - the self-hosted Python gateway family member without subscription reuse.
- [Bifrost](../bifrost/index.md) - the performance-first self-hosted gateway this one competes with on routing, not on subscription flows.
- [LLM Gateway](../llm-gateway/index.md) - the similarly named hosted-percentage gateway; a different project with a different model.
- [OpenCode Go](../opencode-go/index.md) - one of the coding-plan subscriptions Manifest can route through.

## References

- https://github.com/mnfst/llm-gateway - README: feature set, $19/month cloud line, deployment paths, provider table, npm self-host discontinued
- https://manifest.build/llm-gateway/docs/introduction/ - cloud $19/month with 365-day history, M204 for unsubscribed workspaces, self-host free with local-model reach
- https://manifest.build/llm-gateway/docs/llm-gateway.md - request flow: harness auth, M200 limit block, routing tiers, one model plus five fallbacks, Autofix then fallback
- https://manifest.build/llm-gateway/docs/providers/subscription-based-providers.md - the 18 subscription flows and their auth mechanics
- https://manifest.build/blog/why-we-deprecated-our-llm-router/ - the vendor's account of the auto router's March 2026 launch, June deprecation, and September 1 shutdown after mixed results across 7,000 cloud users
- https://hub.docker.com/r/manifestdotbuild/manifest - the Docker distribution for the self-host stack
- https://news.ycombinator.com/item?id=49126630 - the 132-point, 86-comment discussion of the deprecation post
- https://andrew.ooo/posts/manifest-smart-llm-router-personal-ai-agents/ - independent April 2026 review from the auto-router era
