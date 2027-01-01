---
title: Manifest LLM Gateway
created: 2026-12-12
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, model-access, gateway, self-hosted, llm-routing]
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

**Active and shipping fast, with a pivot history worth knowing before you build on it.**
7,704 stars and 540 forks as of 2026-12-12, 284,201 Docker pulls as of 2026-12-10, and 145 releases since August 2023, 100 of them on the current manifest@5-to-6 train between 2026-04-20 and 2026-12-10, newest manifest@6.32.0 (2026-12-10).
The repository dates to 2022-09-27 as a YAML micro-backend framework (its March 2025 Show HN carried 96 points, and its launch post titles the team Skydeck Batch21), renamed to llm-gateway for the gateway pivot, with the npm self-host path discontinued in favor of Docker.
An in-gateway router that classified prompts into four complexity tiers launched March 2026, was deprecated June 2026, and shut down September 1, 2026, with the vendor publishing that mixed results across 7,000 cloud users killed it; routing is now user-defined rules only.
A third-party tracker records a further announced pivot toward a self-healing (Autofix) API product with the open-source gateway maintained, as of the 2026-12-12 read of that summary.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=mnfst/llm-gateway&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=mnfst/llm-gateway&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=mnfst/llm-gateway&type=date&legend=top-left" />
</picture>
manifest@6.33.0 then released 2026-12-15 (21:26 UTC), its minor change offering the plan models listed on modelparams.dev through subscription connections with their context window and input types so a new plan model no longer waits for a Manifest release (retired, deprecated, and blocked models still excluded), beside patches carrying the Kimi K3.1 Pro and K3.1 Pro Highspeed support from the day's pushes, Ollama Cloud receiving reasoning_effort so thinking models can be told to reason less, and a Docker runtime move to distroless Node 24 with minimatch upgraded to 11.0.13, and the repo pushed 2026-12-16 on dependency bumps (the better-auth and security groups).
The 12-16 daytime pushes then fixed a provider-modal crash on custom provider links (#3250), made self-hosted the default dev mode in the docs (#3246), made cloud deploys manual (#3249), and stopped Dependabot opening Nest and Changesets major bumps (#3251), and the 12-17 push added key tags that split spend by project, team, or user (#3257), with manifest@6.33.0 still the latest release and the repo pushed 2026-12-17 (as of 2026-12-17).
manifest@6.34.0 then released 2026-12-17 15:23 UTC, the key-tags minor (keys carry tags with every request counting against its key's tags, limits able to target a tag, Overview and Requests grouping and filtering by tag, a page per tag, tagging from the dashboard, CLI, and MCP server, the dashboard now calling harnesses keys with the old /harnesses and /agents links redirecting, and new accounts starting with a key named default), arriving after that read, with the repo pushed 2026-12-17 (as of 2026-12-17).
manifest@6.34.1 then released 2026-12-18 16:35 UTC (a new provider connection enabled only on the key it was connected for plus the Playground instead of on every key, with enableForAllAgents: true on POST /api/v1/routing/:agentName/providers or all_agents: true on the manifest_provider_connect MCP tool restoring the old cross-key behavior), and the 12-19 default-branch push merged the polydactyl-tornado branch (#3267), with manifest@6.34.1 the latest release and the repo pushed 2026-12-19 (as of 2026-12-19).

manifest@6.34.2 then released 2026-12-22 15:05 UTC (assistant tool-call turns to Amazon Bedrock Runtime GPT cross-Region profiles sending `content: null` instead of an empty string so GPT-6.1 Terra stops answering with an empty completion, and a Connect-a-platform pass giving the gateway URL and API key named copy buttons with an Agent instructions card copying a fuller text an AI agent can act on), with no release past it and the repo pushed 2026-12-23 (as of 2026-12-23).

manifest@6.35.0 then released 2026-12-23 (the Keys list and Requests log gaining per-tag and per-platform columns with account-saved arrangements an agent or the CLI can change, the agent key accepted in the x-api-key header on the gateway endpoints so Anthropic SDKs authenticate, a per-model context-window field on the custom provider form, the fallback chain running on HTTP 200 replies that carry no output or an in-body error, and full-name hover tooltips in the routing picker), with no release past it and the repo pushed 2026-12-23 (as of 2026-12-25).
manifest@6.35.1 then released 2026-12-26 (Bedrock discovery listing the Runtime inference profiles for Claude Opus 5.6, Claude Sonnet 5.6, GLM 5.4, and Amazon Ergo 1.0, with GLM 5.4 routed to Bedrock Runtime), manifest@6.35.2 the same day (dashboard accessibility: keyboard access to table rows, labelled switches, selects, and inputs, page landmarks, heading order, and announced errors), manifest@6.35.3 (the thinking trace kept for Anthropic Messages clients routed to Ollama or OpenRouter reasoning models that return it as reasoning instead of reasoning_content, and Anthropic streaming error statuses preserved instead of rewritten), and manifest@6.35.4 (2026-12-27, Claude requests Anthropic or Bedrock rejects with the block-bound-to-a-different-conversation error resent once without the outdated thinking blocks, `mnfst agent configure --connection` pinning fallback models to that connection, and hosted tools kept on the Responses API for custom OpenAI-compatible providers when they are required or the only tools available) published, so manifest@6.35.4 is the latest release, with the repo pushed 2026-12-27 (as of 2026-12-27).
manifest@6.35.5 then released 2026-12-27 16:30 UTC (a caller who disconnects before the first token of a streaming answer recorded as cancelled instead of a provider failure, with nothing more sent to the provider for that request), manifest@6.35.6 the same hour (an API key hashed once every five minutes instead of on every request, with revoked and expired keys still refused at once), manifest@6.35.7 that evening (the bundled Docker Compose file restarting the gateway and its database after a crash or host reboot), and manifest@6.35.8 on 2026-12-28 (the alert email settings' test email sent as an actual alert is, from EMAIL_FROM when it is set), so manifest@6.35.8 is the latest release, and the 12-28 default-branch pushes then stripped roughly 30,000 lines of repeated test and unused code, kept database connections free for agent traffic, and connected local servers during first setup, with the repo pushed 2026-12-28 (as of 2026-12-28).

manifest@6.36.0 then released 2026-12-28 (Overview page blocks arrangeable through an Edit layout mode that moves, resizes on a 12-column grid, or hides each block with the layout saved per account, and an `mnfst layout resize` path so agents and the CLI can do the same), manifest@6.36.1 the same evening (the Routing page showing the model a key routes to when that route was auto-assigned by an older version, bulk key creation on a new account no longer answering already-exists, and same-provider connections from several keys at once no longer failing with a 500), and manifest@6.36.2 that night (the CLI repackaged as the npm `manifest` package with the command still `mnfst` and the former `mnfst-gateway-cli` name kept shipping, and the Default routing card stating when a key has no default model, named-model requests still working while `auto` requests get an error), so manifest@6.36.2 is the latest release and the repo pushed 2026-12-30 (as of 2026-12-30). manifest@6.36.3 then released 2026-12-30 10:27 UTC (the product renamed to Manifest across the codebase, the command still `mnfst`), manifest@6.36.4 at 10:48 UTC (the CLI's former npm name published without a token), and manifest@6.36.5 at 13:43 UTC (reasoning_effort sent to the models that take it), with the 12-31 pushes reading providers and model lists from the model catalog so new local and custom models show up without refreshing, readable names shown for models the catalog does not name, and an OpenCode Go model's API read from OpenCode's own list, with manifest@6.36.5 the latest release and the repo pushed 2026-12-31 (as of 2026-12-31).

Those 12-31 pushes then released as manifest@6.37.0 (2026-12-31 10:17 UTC, provider and model lists read from the model catalog so a provider's new models arrive without upgrading, Ollama-pulled, LM Studio-loaded, and custom-provider models showing in the model picker, OpenCode Go models answering on the Responses or Messages APIs repaired, and readable dashboard names for models no catalog names), manifest@6.38.0 (14:49 UTC, sign-ups closed unless SIGNUPS_ENABLED=true with Manifest Cloud no longer accepting new accounts: its sign-up page, login page, and refused social sign-ups point to the self-hosting guide, existing accounts signing in as before, and a fresh install's setup wizard still creating its first account), and manifest@6.38.1 (15:44 UTC, custom providers' o-series and GPT-5-plus models getting max_completion_tokens), so manifest@6.38.1 is the latest release and the repo pushed 2026-12-31 (as of 2027-01-01).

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

## See also

- [OpenRouter](../openrouter/index.md) - the hosted aggregator alternative when self-hosting is off the table.
- [LiteLLM](../litellm/index.md) - the self-hosted Python gateway family member without subscription reuse.
- [Bifrost](../bifrost/index.md) - the performance-first self-hosted gateway this one competes with on routing, not on subscription flows.
- [LLM Gateway](../llm-gateway/index.md) - the similarly named hosted-percentage gateway; a different project with a different model.
- [OpenCode Go](../opencode-go/index.md) - one of the coding-plan subscriptions Manifest can route through.

## References

- https://github.com/mnfst/llm-gateway - README: feature set, $19/month cloud line, deployment paths, provider table, npm self-host discontinued (fetched 200, 2026-12-12); the repo state re-read through the GitHub API 2026-12-28 (pushed 2026-12-28, manifest@6.35.8 the latest release)
- https://manifest.build/llm-gateway/docs/introduction/ - cloud $19/month with 365-day history, M204 for unsubscribed workspaces, self-host free with local-model reach (fetched 200, 2026-12-12)
- https://manifest.build/llm-gateway/docs/llm-gateway.md - request flow: harness auth, M200 limit block, routing tiers, one model plus five fallbacks, Autofix then fallback (fetched 200, 2026-12-12)
- https://manifest.build/llm-gateway/docs/providers/subscription-based-providers.md - the 18 subscription flows and their auth mechanics (fetched 200, 2026-12-12)
- https://manifest.build/blog/why-we-deprecated-our-llm-router/ - the vendor's account of the auto router's March 2026 launch, June deprecation, and September 1 shutdown after mixed results across 7,000 cloud users (fetched 200, 2026-12-12)
- https://hub.docker.com/r/manifestdotbuild/manifest - Docker distribution, 284,201 pulls as of 2026-12-10 (fetched 200, 2026-12-12)
- https://news.ycombinator.com/item?id=49126630 - the 132-point, 86-comment discussion of the deprecation post (fetched 200 via Algolia, 2026-12-12)
- https://news.ycombinator.com/item?id=47201775 - the 2026-02-28 launch post positioning Manifest as an open-source OpenRouter alternative (fetched 200 via Algolia, 2026-12-12)
- https://andrew.ooo/posts/manifest-smart-llm-router-personal-ai-agents/ - independent April 2026 review from the auto-router era: 5,512 stars and the week's top-trending AI infrastructure repository (fetched 200, 2026-12-12)
- https://ossaihub.com/tool/mnfst-manifest/ - the announced pivot toward a self-healing API product with the gateway maintained, TypeScript implementation (fetched 200, 2026-12-12)
