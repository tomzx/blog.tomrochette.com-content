---
title: LiteLLM
created: 2026-09-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, llm-gateway, self-hosted, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  For engineers deciding whether to self-host a gateway in front of their model providers.
  Assumes you know OpenAI-compatible APIs and per-token billing.
---

LiteLLM is the dominant self-hosted AI gateway, a Python SDK plus proxy server that exposes one OpenAI-compatible endpoint over 100+ provider APIs with routing, budgets, and spend tracking.

**Self-hosting the gateway means you own its availability, its config surface, and (since March 2026) its supply-chain risk, and that ownership is the entire trade.**

## What it is

BerriAI's gateway ships in two pieces: a Python SDK, a drop-in OpenAI-format client for 100+ providers, and a self-hosted proxy server with virtual keys, per-key budgets, rate limits, an admin UI, and spend tracking.
The Router adds retries, fallbacks, and load balancing across deployments, so an agent survives a single provider's outage or rate limit.
The proxy now also fronts MCP servers and A2A agents, making one deployment the gateway for models, tools, and agents at once.
The docs now sell a Decisions API on one /v1/decisions endpoint over decision models, and a leaner litellm-core SDK install without the bundled dashboard.
A Rust core is in beta, and the repo description now reads "Rust core with Python SDK".
The core is MIT licensed; the `enterprise/` directory ships under a separate commercial license.

## Status

**Active.**
Pushed 2027-01-01, with PRs still landing, the latest #60083 (2026-12-23).
Latest stable release v1.116.0, published 2026-12-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=BerriAI/litellm&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=BerriAI/litellm&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=BerriAI/litellm&type=date&legend=top-left" />
</picture>

## Strengths

- One OpenAI-compatible surface over 100+ providers, with the Router handling retries, fallbacks, and load balancing.
- Virtual keys, per-key and per-team budgets, rate limits, and spend tracking are in the free self-hosted tier, not gated.
- The MCP and A2A gateways converge into the same endpoint, so one deployment fronts models, tools, and agents.
- The observability surface is broad, with callbacks for Langfuse, MLflow, Helicone, and OpenTelemetry.
- Day-0 support for new providers is effectively weekly, which matters when an agent stack adopts a fresh model fast.

## Cautions

- **March 2026: compromised 1.82.7/1.82.8 PyPI wheels stole SSH keys, cloud credentials, and Kubernetes tokens, exfiltrating to a lookalike domain; TechCrunch later tied the Mercor breach to the same compromise.**
- A gateway aggregates every provider credential you own, so it is a single high-value theft target; pin versions and verify tags before pulling.
- The config surface moves fast: minor lines ship weekly and older lines lose support within four releases, so an unpinned deployment drifts.
- Community pushback exists: a September 2026 "LiteLLM without the bloat" fork hit 177 points on Hacker News, with commenters arguing the SDK has outgrown its size and dependency budget.
- SSO above 5 users, audit logs, and most built-in moderation guardrails require the enterprise license.
- No public enterprise pricing; everything beyond OSS is quote-based, with no published floor.

## Pricing

Self-hosted OSS: free, MIT licensed (excluding the `enterprise/` directory).
Enterprise: quote-based license scoped to deployment size, adding SSO/SCIM, audit logs, organization RBAC, IP allowlists, multi-region deployment, and secret-manager integration; SSO is free for up to 5 users.
Standard enterprise support is included with the license, and 24/7 SLAs (Sev 0 in 1 hour) cost extra.
No model-access fees: providers bill tokens directly and LiteLLM takes no cut, as of 2026-10-02.

## Compared to

[OpenRouter](../openrouter/index.md) is the hosted counterpart: the same multi-provider idea, but someone else runs it and takes a 5.5% credit fee; choose LiteLLM when data residency or key custody rules out a third party.
[OpenCode Zen](../opencode-zen/index.md) sells curation of benchmarked endpoints; LiteLLM sells control, with no curation guarantee.
[Requesty](../requesty/index.md) is the category's other hosted gateway, lighter to adopt; LiteLLM wins on self-hosting and enterprise controls.

## Bottom line

Recommended for platform teams that must keep provider keys and logs inside their own perimeter, or that need per-team budgets across many providers.
Not for a single-provider setup or a small project, where the gateway is operational overhead without a payoff.
My disagreeable claim: below three providers, self-hosting LiteLLM is negative value, because you are running a stateful service to avoid editing a base URL.

## Changes

- 2026-09-27 - Created when the owner's GitHub-stars scan surfaced it.
- 2026-10-06 - Converted the Compared-to cross-references from plain-text paths into working links.
- 2026-10-07 - Added the BerriAI/litellm star history chart to the Status section.
- 2026-10-16 - Release train refresh: the v1.105 line went stable with PyPI latest at 1.105.1 (2026-10-14), the first stable minor past 1.104.2, and the GitHub train advanced to v1.106.0-rc.4 (2026-10-15) and v1.107.0-dev.3 (2026-10-16); stars refreshed to 61,356.
- 2026-10-18 - Release train refresh: v1.106.0 left pre-release and went stable on 2026-10-18 (v1.103.5 patched 2026-10-17 behind it) with v1.107.0-dev.3 still on the train; stars stand at their 2026-10-16 verification.
- 2026-10-19 - Release train refresh: v1.107.0-rc.1 published 2026-10-18, the first rc on the v1.107 line, and PyPI latest moved to 1.106.0; stars stand at their 2026-10-16 verification.
- 2026-10-21 - Release train refresh: v1.106.1 went stable 2026-10-20 with v1.105.2, v1.104.4, and v1.103.6 patched the same day and v1.107.0-rc.2 on the train; PyPI latest moved to 1.106.1; stars stand at their 2026-10-16 verification.
- 2026-10-23 - Release train refresh: v1.106.2 went stable 2026-10-21 with v1.105.3, v1.104.5, and v1.103.7 patched the same day and v1.107.0-rc.2 still the train head; PyPI latest moved to 1.106.2 and the repo pushed 2026-10-23; stars stand at their 2026-10-16 verification.
- 2026-10-25 - Release train refresh: v1.106.3 went stable 2026-10-24 with v1.105.4, v1.104.6, and v1.103.8 patched the same day and v1.107.0-rc.2 still the train head; PyPI latest moved to 1.106.3 and the repo pushed 2026-10-25; stars stand at their 2026-10-16 verification.
- 2026-10-26 - Release train refresh: v1.106.4 went stable 2026-10-25 with v1.105.5, v1.104.7, and v1.103.9 patched the same day and v1.107.0-rc.2 still the train head; PyPI latest moved to 1.106.4 and the repo pushed 2026-10-26; stars stand at their 2026-10-16 verification.
- 2026-10-28 - Release train refresh: v1.106.5 went stable 2026-10-27 with v1.105.6, v1.104.8, and v1.103.10 patched the same day; PyPI latest moved to 1.106.5 and the train head jumped two lines to v1.109.0-dev.1 (2026-10-28), the v1.107 line never having passed rc.2 and no v1.108 tag existing at all; the repo pushed 2026-10-28; stars stand at their 2026-10-16 verification.
- 2026-10-29 - Release train refresh: v1.106.6 went stable 2026-10-28 with v1.105.7 patched the same day; PyPI latest moved to 1.106.6 and the v1.108 line, which had never been tagged, got its first rc with v1.108.0-rc.1 published 2026-10-29, so the train now carries both a v1.108 rc and the v1.109 dev tag; the repo pushed 2026-10-29; stars stand at their 2026-10-16 verification.
- 2026-11-01 - Release train refresh: v1.109.0-dev.2 published 2026-10-30 as the new train head, with v1.106.6 stable still the latest release and PyPI latest at 1.106.6; the repo pushed 2026-11-01; stars stand at their 2026-10-16 verification.
- 2026-11-04 - Release train refresh: v1.108.0 went stable on 2026-11-04, the line that had sat at rc.1 since 2026-10-29, with the v1.107 line never reaching stable at all, v1.106.7 patched the same day, and v1.109.0-rc.1 published as the train head; PyPI latest moved to 1.108.0 and the repo pushed 2026-11-04; stars stand at their 2026-10-16 verification.
- 2026-11-07 - Release train refresh: v1.108.1 (2026-11-05) and v1.108.2 (2026-11-06) patched the stable line with PyPI latest moving to 1.108.2, the never-stable v1.107 line got v1.107.0-rc.3 (2026-11-05) carrying two GitHub Copilot per-user fixes, and v1.110.0-dev.1 (2026-11-07) became the train head with the v1.109 line still holding at rc.1; the release notes also record that after "the Oct 21 incident (#47826)" the project replaced the cosign key signing its Docker images, so releases now carry pinned-key cosign verification; the repo pushed 2026-11-07; stars stand at their 2026-10-16 verification.
- 2026-11-08 - Release train refresh: v1.108.3 (2026-11-07) patched the stable line as an LTS release (11 PRs, 3 fixed, an AWS Bedrock request failure among them) with PyPI latest moving to 1.108.3, and v1.110.0-dev.2 (2026-11-08) became the train head with the v1.109 line still holding at rc.1; the repo pushed 2026-11-08; stars stand at their 2026-10-16 verification.
- 2026-11-12 - Release train refresh: v1.108.5 (2026-11-10) patched the stable line while v1.104.9 and v1.103.11 patched lines outside the four-recent-minors window, the v1.109 line went stable on 2026-11-11 with v1.109.0 (v1.106.8 patched the same day and v1.110.0-rc.1 published), and 2026-11-12 brought v1.109.1, v1.108.6, and v1.106.9 patches with v1.110.0-rc.2 as the train head; PyPI latest moved to 1.109.1 and the repo pushed 2026-11-12; stars stand at their 2026-10-16 verification.
- 2026-11-14 - Release train refresh: v1.108.7 landed later on 2026-11-12, the train head jumped the never-stable v1.110 line to v1.111.0-dev.1 (2026-11-13) and v1.111.0-dev.2 (2026-11-13) while v1.108.8 patched the v1.108 line that evening, and v1.106.10 landed 2026-11-14; PyPI latest held at 1.109.1 and the repo pushed 2026-11-14; stars stand at their 2026-10-16 verification.
- 2026-11-15 - Release train refresh: v1.108.9 (2026-11-14 evening) patched the stable line with a v1.107.0-rc.4 published behind it, then 2026-11-15 brought v1.110.0-rc.3 (the v1.110 line's first rc after its two dev tags) and v1.111.0-dev.3 and v1.111.0-dev.4 taking the train head; PyPI latest held at 1.109.1 and the repo pushed 2026-11-15; stars stand at their 2026-10-16 verification.
- 2026-11-17 - Release train refresh: v1.108.10 (2026-11-16) patched the v1.108 line, PyPI latest held at 1.109.1, and the repo pushed 2026-11-17; stars stand at their 2026-10-16 verification.
- 2026-11-21 - Release train refresh: the v1.110 line went stable on 2026-11-19 (v1.110.1: the GPT-6.2 prompt-caching fix for system prompts sent with `store: false`, a slim-nginx UI image, and a Wolfi base bump) with v1.109.2, v1.108.12, and v1.106.11 patched the same day and v1.111.0-rc.2 on the train, then 2026-11-20 brought v1.110.2, v1.109.3, v1.108.13, v1.106.12, v1.111.0-rc.3, and a v1.112.0-dev.1 train head, with v1.108.14 landing that evening; PyPI latest moved to 1.110.2 (2026-11-20) and the repo pushed 2026-11-21; stars stand at their 2026-10-16 verification.
- 2026-11-22 - Release train refresh: v1.112.0-dev.2 (2026-11-21) took the train head and v1.108.15 (2026-11-21) patched the v1.108 line as an LTS release (9 PRs, 1 added, 2 fixed: the ResetData provider, a Groq and Meta transcription $0-spend fix, and keyless JSON-configured deployments now returning 401 until an api_key is set, marked action required); PyPI latest held at 1.110.2 and the repo pushed 2026-11-22; stars stand at their 2026-10-16 verification.
- 2026-11-24 - Release train refresh: v1.108.16 (2026-11-23) patched the v1.108 LTS line (44 PRs, among them litellm_proxy decision support, Bedrock runtime endpoint routing, Gemini prompt-caching and batch-embedding billing fixes, and the gateway DCR opt-in marked breaking), v1.110.3 (2026-11-24, 5 PRs) and v1.109.4 (2026-11-24, 2 PRs) carried the same DCR backport to their lines with audit log fixes and router fallback by routed group on v1.110.3, the train head held at v1.112.0-dev.2, PyPI latest moved to 1.110.3, and the repo pushed 2026-11-24; rotation re-verification with all nine cited URLs re-fetched live and nothing else moved; stars stand at their 2026-10-16 verification.
- 2026-11-26 - Release train refresh and rotation re-verification: v1.112.0-rc.1 (2026-11-24, 760 PRs, one action-required note on FOCUS export queries reading ServiceProviderName in place of the removed ProviderName or PublisherName columns) took the train head, v1.108.17 (2026-11-24, LTS) patched the v1.108 line, v1.109.5 and v1.110.4 (2026-11-25, 4 PRs each) patched their lines, and v1.111.0 (2026-11-25) took the v1.111 line stable, with PyPI latest at 1.111.0 and a 1.108.18 upload dated 2026-11-25 that the GitHub feed does not yet list; the 11-26 default-branch pushes carry the cost-map series (the bundled cost map served at import and refreshed in the background, marked breaking), stored MCP auth profiles, request-body checks before /v1/messages and /ocr reads, and slot, TPM, and budget holds kept while a request runs MCP tools; every cited URL re-fetched live (nine, the HN threads at 938 and 177 points, the enterprise docs' four-line support window and 5-user free SSO unchanged); the repo pushed 2026-11-26; stars stand at their 2026-10-16 verification.
- 2026-11-27 - Release train refresh: the v1.108 LTS line patched twice more with v1.108.18 (2026-11-25, 18 PRs) and v1.108.19 (2026-11-26, 19 PRs), both now on the GitHub feed with no action needed to upgrade, v1.113.0-dev.1 (2026-11-26) took the train head as the v1.113 line's first dev build while v1.112.0-rc.1 stays the newest rc with v1.112.0 not yet stable, and PyPI latest holds at 1.111.0; the 11-26 and 11-27 default-branch pushes bill a client-cancelled native Responses stream with the usage the provider reports, preserve caller trace context on opted-in HTTP pass-through routes, load the realtime and provider cost modules on first use, add auth-store reads that return users, teams (by alias), team memberships, projects, end users, and organizations as the auth cache holds them, fix cost-map rows (Flex image output prices on four Vertex Gemini image models, the lowercase together_ai Inkling row's removal date, baseten DeepSeek-V4.1-Flash-Fast response-schema support), and localize the zh-CN dashboard; the repo pushed 2026-11-27; stars stand at their 2026-10-16 verification.
- 2026-11-29 - Release train refresh: the v1.108 LTS line patched to v1.108.20 (2026-11-27, 7 PRs, 3 fixed) and v1.108.21 (2026-11-28, 6 PRs, 1 fixed), v1.111.1 (2026-11-29, 3 PRs, 1 fixed) patched the stable line with PyPI latest moving to 1.111.1, and v1.113.0-dev.2 (2026-11-28) and v1.112.0-rc.2 (2026-11-29) hold the prerelease train with v1.112.0 not yet stable; the 11-29 default-branch pushes carry native JWT auth in the Rust gateway (a caller's JWT read for team, membership, and user through the auth store and mapped to a key), the standard logging payload delivered natively, native streams cut short by client or provider charged as Python does, thinking and web search priced on the native messages route, and a key's max budget named in x-litellm-key-max-budget; the repo pushed 2026-11-29; stars stand at their 2026-10-16 verification.
- 2026-12-02 - Release train refresh: v1.112.0 went stable 2026-12-01 and took PyPI latest (1.112.0 of 2026-12-01), v1.108.22 patched the LTS line 2026-12-02, v1.113.0-rc.1 holds the prerelease train, and the 12-02 default-branch pushes carry an image attachment in the guardrail test playground, store_prompts_in_spend_logs served natively, a cross-spawn bump clearing osv-scan, and the together_ai MiniMax-M3 removal date moved to 2026-11-07 in the cost map; the repo pushed 2026-12-02; stars stand at their 2026-10-16 verification.
- 2026-12-04 - Release train refresh: v1.112.1 (2026-12-02) is the latest stable release and PyPI latest, v1.108.23 (2026-12-02) and v1.108.24 (2026-12-03) patched the LTS line, and v1.114.0-dev.1 (2026-12-04) is the newest prerelease published beside v1.113.0-rc.1; the repo pushed 2026-12-04; stars stand at their 2026-10-16 verification.
- 2026-12-05 - Release refresh: v1.112.2 (2026-12-04) is the latest stable release, v1.108.25 (2026-12-04) patched the LTS line, and v1.113.0-rc.2 (2026-12-05) is the newest prerelease; the repo pushed 2026-12-05.
- 2026-12-08 - Release refresh: v1.112.3 (2026-12-07) is the latest stable release, v1.108.26 (2026-12-05) and v1.108.27 (2026-12-07) patched the LTS line, and v1.114.0-dev.2 (2026-12-05) is the newest prerelease; the repo pushed 2026-12-08.
- 2026-12-09 - Release train refresh: the v1.113 line went stable with v1.113.0 published 2026-12-08 evening, the newest stable release past v1.112.3, and v1.108.28 patched the LTS line the same day; the 12-09 default-branch pushes carry forwarded-caller-token checks against per-server MCP audiences and scopes, the 503 preserved when an IdP JWKS is unavailable during the forwarded-token check, request transforms as an ordered step list, a Fireworks rerank billing fix, DB guardrails and policies loading with store_model_in_db off, and the Endpoint-to-ConnectOptions rename in the Rust gateway's DB resolve; the repo pushed 2026-12-09; stars stand at their 2026-10-16 verification.
- 2026-12-10 - Release refresh: v1.113.1 (2026-12-09 late) patched the stable line and took PyPI latest to 1.113.1, v1.114.0-rc.1 (2026-12-10) took the train head, and v1.112.4 (2026-12-10) patched the v1.112 line; the repo pushed 2026-12-10; stars stand at their 2026-10-16 verification.
- 2026-12-11 - Release refresh: v1.113.2 (2026-12-11 00:01 UTC) patched the stable line, v1.114.0-rc.2 (2026-12-11) took the train head beside v1.115.0-dev.1 (2026-12-10 late), and v1.108.30 (2026-12-11) patched the LTS line; the repo pushed 2026-12-11; stars stand at their 2026-10-16 verification.
- 2026-12-12 - Release refresh: v1.113.3 (2026-12-12 04:39 UTC) patched the stable line and took PyPI latest to 1.113.3, v1.112.5 (2026-12-12) patched the v1.112 line, and v1.114.0-rc.3 (2026-12-12) took the train head; the repo pushed 2026-12-12; stars stand at their 2026-10-16 verification.
- 2026-12-13 - Release refresh: v1.113.4 (2026-12-13) patched the stable line and took PyPI latest to 1.113.4 (the spend ledger delivering on one pod at once with a per-pod opt-out, fips_mode following the build), v1.112.6 and v1.108.31 (2026-12-13) patched their lines, and v1.115.0-dev.2 (2026-12-13) took the train head; the repo pushed 2026-12-13; stars stand at their 2026-10-16 verification.
- 2026-12-14 - Added the canonical repository URL (https://github.com/BerriAI/litellm, fetched 200 this run) as the first reference, so membership greps and citation liveness resolve the note by its repo page rather than only API URLs.
- 2026-12-15 - Rotation re-verification and release refresh: v1.113.5 (2026-12-15 04:05 UTC) patched the stable line and took PyPI latest to 1.113.5 (979 releases) with v1.112.7 patching the v1.112 line the same morning and the train head held at v1.115.0-dev.2 (2026-12-13); every cited URL re-fetched live with the standing claims held (SSO free for up to 5 users, the four-recent-minors support window with one image and one version number, 100+ providers on the OpenAI format), and the docs' new Decisions API banner and litellm-core lean SDK install recorded in What it is.
- 2026-12-16 - Push refresh: the 2026-12-16 default-branch batch served client-specific OAuth resource metadata for delegated MCP, forwarded provider_affinity_header on native /v1/messages, hardened /key/regenerate under grace periods (races keeping the old key usable, unparseable grace_period rejected without revoking), applied charges an earlier release left pending when use_spend_logs_ledger is unset, kept Bedrock Converse cited text and search_results through orphaned tool neutralization, counted grok-4.6, Kimi K2.5, and DeepSeek R1 tokens like their bills, and added azure/gpt-6.3-astra with Data Zone rows to the cost map, with v1.113.5 (2026-12-15) still the newest release; the repo pushed 2026-12-16; stars stand at their 2026-10-16 verification.
- 2026-12-17 - Release train refresh: v1.114.0 went stable 2026-12-16 19:32 UTC (661 PRs, 9 action-required, headed by the gpt-sol-latest and gpt-astra-latest alias cost note), v1.115.0-rc.1 (2026-12-16 22:12) took the train head, v1.112.8 (2026-12-17) patched the v1.112 line, and v1.113.6 (04:34) patched the v1.113 line, with PyPI latest at 1.114.0 (984 releases); the 12-17 pushes billed the provider's returned total over a deployment's custom price by default (a breaking cost change, #59332), lowered the Baseten DeepSeek V4.1 Flash 1214 prices to the Models API's, added Fireworks MiniMax M4 serverless and TypeSafe AI Jev 1.16.0 on Databricks Unity Gateway cost-map rows, renamed custom_pricing_overrides_provider_cost to custom_pricing_overrides_provider_rate, refreshed cached Skills Hub skills on a schedule, returned the response cost header on bridged google_genai calls, dropped deleted agents and MCP servers from access groups, and saved Admin UI settings without STORE_MODEL_IN_DB; the repo pushed 2026-12-17; stars stand at their 2026-10-16 verification.
- 2026-12-18 - Release train refresh: v1.115.0-rc.2 (2026-12-18 04:42 UTC) took the train head, v1.114.1 (05:02 UTC) patched the stable line as the newest stable release with v1.113.7 (04:55), v1.112.9 (03:45), and the v1.108.33 LTS patch (02:45) published beside it, and PyPI latest moved to 1.114.1 (989 releases); v1.114.1's notes carry five action-required MCP items gating OAuth sign-in and outbound calls behind user_url_allowed_hosts (user_url_validation: false restoring the old behavior), and the 12-18 pushes aligned request checks, guardrail billing, spend logs, and MCP sign-in in one security change (#59546), added the fal_ai pixelcut expand and Together DeepSeek-V4.1-Flash-1214-fast cost-map rows, ran the rolling model-metadata audit, removed LiteLLM Wrapped from the UI, and added typed model and provider config objects for cost map rows; the repo pushed 2026-12-18; stars stand at their 2026-10-16 verification.
- 2026-12-19 - Release train refresh: v1.114.2 published 2026-12-19 02:37 UTC (6 PRs) as the newest stable release and PyPI latest, its action-required item moving the experimental spend-reconciliation and prompt-cache-alert features behind their LITELLM_ENABLE_EXPERIMENTAL_* flags, with v1.116.0-dev.1 (2026-12-18) taking the train head; the 12-19 pushes added Claude subscription routing with account failover, supported_endpoints on /v1/models, and decisions-mode models as safeguards_classifier_model; the repo pushed 2026-12-19; stars stand at their 2026-10-16 verification.
- 2026-12-22 - Push refresh: the 12-22 pushes let a user read their own permissions in roles (#59965), added Vertex AI Claude Opus 5.6 and Claude Sonnet 5.6 plus databricks Unity Gateway Claude Opus 5.6, Sonnet 5.6, and Gemini Helium cost-map rows, added strip_base64_files_from_logs to drop attachments from every payload logger, treated realtime HTTP calls as payloadless in spend and prometheus callbacks, and bounded rag ingest chunks to chunk_size with the default overlap scaled down for small chunks, with v1.114.2 (2026-12-19) still the newest stable release; the repo pushed 2026-12-22; stars stand at their 2026-10-16 verification.
- 2026-12-23 - Release and push refresh: v1.115.0 published 2026-12-22 21:49 UTC as the latest stable release, and the 12-23 pushes carried the cloud-agents feature train, a breaking-change 404 on model-access denials over the Anthropic routes, and a Fireworks DeepSeek V4.1 Flash 1214 flex cost-map reprice (as of 2026-12-23).
- 2026-12-27 - Push refresh: the 12-27 pushes fixed the token counter on replayed reasoning items, Redis serving of cached replies over 1 MB, the 60-second MCP tool-list return when one server hangs, LangSmith trace timing, repeated unfiltered spend reports, Vertex transcriptions over 30 minutes, and the team member spend counter across a rolling upgrade, with v1.115.1 (2026-12-25) still the latest stable release (as of 2026-12-27); stars stand at their 2026-10-16 verification.
- 2026-12-28 - Push refresh: the 12-27 evening and 12-28 pushes fixed context-window-fallback retry billing, final-chunk provider fields, wildcard auto-router answers, and fallback-key matching, added team-level MCP server permissions and role templates, and moved the together_ai DeepSeek-V4.1-Flash-1214-spot cost-map row to Together's new API price, with v1.115.1 (2026-12-25) still the latest stable release (as of 2026-12-28); stars stand at their 2026-10-16 verification.
- 2026-12-30 - Release and push refresh: v1.116.0 released 2026-12-29 evening (virtual key model aliases in Key Info, streamed refusal chunks kept, tool call names rejoined across deltas, Terraform zero limits and clear_fields on litellm_team, and allowed_tools plus AWS SigV4 on litellm_mcp_server), the v1.108.36 LTS patch (2026-12-30) observed on the older line as a recorded fact, and the 12-30 pushes kept admin connector tool names working, counted tokens once on Redis answers, showed key identifiers and prices in hosted admin results, and moved session retries off just-failed pods, with v1.116.0 the latest stable release (as of 2026-12-30); stars stand at their 2026-10-16 verification.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [OpenRouter](../openrouter/index.md) - the hosted gateway most teams compare against this one.
- [OpenCode Zen](../opencode-zen/index.md) - the curated-endpoint counterpoint to uncurated self-hosting.
- [Requesty](../requesty/index.md) - the category's other hosted gateway.
- [OpenCode](../../harnesses/opencode/index.md) - a coding harness that consumes gateways like this one.
- [Model provider feature matrix](../../model-provider-feature-matrix/index.md) - where LiteLLM sits among access providers.

## References

- https://github.com/BerriAI/litellm - the subject repository's canonical page, the page membership greps and liveness checks resolve the note by.
- https://api.github.com/repos/BerriAI/litellm - the repository API: pushed 2027-01-01, grounding the Status activity line.
- https://docs.litellm.ai/docs/ - the docs: the SDK and proxy feature claims, 100+ providers, the MCP and A2A gateway, the Rust beta, the Decisions API, and the litellm-core lean SDK install.
- https://docs.litellm.ai/docs/enterprise - the enterprise feature gates: SSO free up to 5 users and the four-recent-minors support window.
- https://raw.githubusercontent.com/BerriAI/litellm/main/LICENSE - the MIT license text with the enterprise/ directory carve-out. <!-- preflight-license: unknown -->
- https://futuresearch.ai/blog/litellm-attack-transcript/ - the minute-by-minute discovery of the March 2026 PyPI compromise, its payload behavior, and PYSEC-2026-2.
- https://hn.algolia.com/api/v1/search?query=LiteLLM&tags=story&hitsPerPage=8 - the 938-point compromise thread, the Mercor/TechCrunch story, and the bloat-fork coverage.
- https://hn.algolia.com/api/v1/items/49662767 - the 177-point bloat-criticism thread behind the Cautions pushback line.
- https://api.github.com/repos/BerriAI/litellm/releases?per_page=15 - the release feed behind the Status release line and the weekly minor-line cadence the Cautions cite.
