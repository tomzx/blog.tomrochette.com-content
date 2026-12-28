---
title: Vercel AI Gateway
created: 2026-10-06
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, ai-gateway, pay-per-token, byok]
readability: 3
audience_notes: >
  Engineers choosing a hosted gateway to route coding-agent traffic, and the bill that comes with it.
  Assumes you know per-token provider pricing and what a routing fallback does.
---

Vercel AI Gateway is Vercel's managed model gateway: one API key and one endpoint over 200+ provider models, billed per token at provider list prices with zero markup, plus budgets, fallback, and policy controls that coding agents route through.

**It sells the gateway at 0% and moves the monetization to the platform around it, credits, add-on metering, and the Vercel account, which makes it the cheapest token path here on paper and the least flat one.**

## What it is

A hosted gateway from Vercel, generally available August 21, 2025 after a May 2025 beta, speaking OpenAI Chat Completions, OpenAI Responses, and Anthropic Messages formats, with text, image, video, speech, embeddings, and reranking behind one balance (the docs' coding-agent benefit table now reads 400+ models from 70+ providers, as of 2026-11-07).
You top up AI Gateway Credits and call `ai-gateway.vercel.sh/v1`, Vercel routes to a provider at list price with automatic provider and model fallback, or you bring your own provider keys (BYOK) and pay no fee at all.
The coding-agent surface is the sharpest part: `vercel ai-gateway setup` detects the agents on your machine and writes configs for 29 documented harnesses (Claude Code, Codex, Cursor, OpenCode, Cline, Aider, Crush, Goose, Pi, Zed, and more), stores the key in the macOS Keychain, and migrates desktop sessions.
Team budgets per team, project, key, or member, zero-data-retention routing, and provider allowlists are enforced at the gateway on every request.

## Status

Active and pushed hard into the coding-agent space: the one-command coding-agent setup shipped August 12, 2026 for nine agents, and by mid-September 2026 the docs table covered 29.
It is the same system that serves v0.app, built on the AI SDK (2M+ downloads per week as of the GA post), and changelog entries keep landing (Claude Sonnet 5.5 and Fable 5.1 availability, MiniMax H3 discounts, capacity expansions through September 2026).
Its Hacker News footprint is thin (only 2-to-5-point stories in an Algolia search as of 2026-10-06), so the adoption evidence is the changelog cadence and the integration count, not community debate.

## Strengths

- **On the token path the zero-markup claim checks out: list price on credits and BYOK at no fee, where every other hosted gateway here takes 5% to 5.5% somewhere.**
- One command configures nearly thirty coding agents at once, with budget flags in the same command.
- Team-wide ZDR and provider allowlists hold for every agent request without touching agent configs, which no consumer ladder in this category offers.
- The competitive effect is documented: OpenRouter cut its BYOK fees in October 2025 in response to this gateway.

## Cautions

- There is no flat tier at all: pay-per-token only, so the predictability half of this category sells does not exist here.
- The zero-fee headline excludes add-on metering: team-wide ZDR and provider allowlists bill $0.10 per 1,000 requests, custom reporting $0.075 per 1,000 writes plus $5 per 1,000 queries, trace drains $0.05 per 1,000 traces plus $0.50 per GB, regional hosting (beta) 5% of the request's inference cost, and a $0.20-per-1,000 BYOK-without-fallback fee (the last two new to the 2026-11-22 read).
- In December 2025 a $0 credit balance blocked every request including BYOK ones (issue 11280, since closed), and the docs now disclose that a failed BYOK request falls back to system credentials billed to your credits, so the balance gate still sits in front of everything.
- Free credits are $5 every 30 days per the GA post (the current pricing page no longer states the amount), the free tier covers a model subset, and the first payment ends free credits permanently.

## Pricing

Tokens bill at each provider's list price with no markup and no platform fee; payment-processing fees on top-ups are yours, as of 2026-11-22 (re-verified unchanged from the 2026-10-14 read).
Free tier: $5 of credits every 30 days per the GA announcement, a free-tier model subset, and per-model rate limits.
Paid tier: AI Gateway Credits top-ups (manual or auto), BYOK free but paid-tier only, volume discounts on request, and Enterprise invoicing without processing fees.
Add-on surcharges, deducted from credits: team-wide provider allowlist $0.10 per 1,000 billed requests and team-wide ZDR $0.10 per 1,000 requests (per-request ZDR free, Pro and up), custom reporting at $0.075 per 1,000 writes plus $5 per 1,000 queries, trace drains at $0.05 per 1,000 traces plus $0.50 per GB billed on the plan rather than credits, regional hosting (beta) at 5% of the request's inference cost on the eu/us regional endpoints (Pro and Enterprise), and a BYOK-without-fallback fee of $0.20 per 1,000 requests while Fallback to Vercel Keys is off (also on private-model requests without a Vercel-provided fallback), the last two new to the 2026-11-22 read.
The page also documents API credits claimed through eligible ChatGPT and Claude subscriptions riding BYOK with the grants staying in the linked provider organization and not topping up AI Gateway Credits.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-06 | PAYG / BYOK / add-ons | Baseline: tokens at provider list price with 0% markup, BYOK free on the paid tier, free tier $5 of credits per 30 days per the GA post, add-on surcharges published (allowlist and team ZDR $0.10/1k requests, reporting $0.075/1k writes and $5/1k queries, traces $0.05/1k plus $0.50/GB) | https://vercel.com/docs/ai-gateway/pricing |
| 2026-11-22 (observed) | Add-ons | The pricing page's add-on list carries two surcharges new to the record: Regional Hosting (beta) at 5% of the request's inference cost on the eu/us regional endpoints (Pro and Enterprise) and a BYOK-without-fallback fee at $0.20 per 1,000 requests while Fallback to Vercel Keys is off (also on private-model requests without a Vercel-provided fallback), with provider-subscription API credits (ChatGPT and Claude) documented as riding BYOK; token prices, the free tier, and the recorded $0.10/$0.075/$5/$0.05/$0.50 surcharges unchanged | https://vercel.com/docs/ai-gateway/pricing |

## Compared to

[OpenRouter](../openrouter/index.md) is the same breadth play with rankings and a community, but it takes 5.5% on credit purchases where Vercel takes 0% on tokens; choose Vercel for the fee, OpenRouter for the ecosystem data.
[LLM Gateway](../llm-gateway/index.md) is the other low-fee challenger at 5% on top-ups plus a flat DevPass; Vercel beats it on fee and agent setup tooling, loses on the flat-rate option.
[LiteLLM](../litellm/index.md) is the self-hosted zero-fee incumbent; pick it when keys and logs cannot sit inside a vendor at all.

## Bottom line

Recommended for teams running several coding agents who want one list-price bill, enforced ZDR and provider policy, and setup in one command.
Not for anyone who needs a predictable monthly ceiling (no flat tier exists) or who refuses a Vercel account around their inference.
My disagreeable claim: zero markup here prices the gateway, not the product, because the margin reappears as per-request surcharges, platform gravity, and the data of knowing what every agent spends.

## Changes

- 2026-10-06 - Created when this run's entrant scan surfaced the gateway's coding-agent setup documentation.
- 2026-10-28 - Rotation re-verification: every cited source re-fetched live (the two docs pages, the GA post, the changelog entry, the coplay.dev competitive post, and the closed BYOK issue) with the zero-markup and surcharge figures ($0.10/$0.075/$5/$0.05/$0.50), the 29-agent table, the $5-every-30-days and 2-million-download GA lines, and the issue's closed state all unchanged; the coplay.dev URL updated to its canonical apex path after a redirect.
- 2026-11-07 - Rotation re-verification: every cited source re-fetched live (the three docs pages, the GA post, the changelog entry, the coplay.dev competitive post, and the closed BYOK issue, via the web page after the API endpoint returned 403) with every figure held: the zero-markup and surcharge tables ($0.10/$0.075/$5/$0.05/$0.50), the 29-agent setup table, the $5-every-30-days and 2-million-download GA lines, the issue's closed-as-not-planned state, and the coplay fee-cut story all unchanged; the docs' benefit table's catalog count recorded at 400+ models from 70+ providers (2026-11-07), which the 200+ launch figure understated, and the What-it-is line moved with it.
- 2026-11-22 - Rotation re-verification with add-on additions: every cited source re-fetched live (the three docs pages, the GA post, the changelog entry, the coplay.dev post, and the BYOK issue via the API) with the zero-markup headline, the $5-every-30-days and 2-million-download GA lines, the 29-agent setup table, the 400+/70+ benefit table, the coplay fee-cut story, and the issue's closed-as-not-planned state all unchanged; the pricing page's add-on list now carries two surcharges new to the record (Regional Hosting beta at 5% of inference cost on the eu/us regional endpoints, and a $0.20-per-1,000 BYOK-without-fallback fee) plus provider-subscription API credits documented as riding BYOK, recorded in the Pricing section and the price table with every recorded figure held.
- 2026-12-08 - Rotation re-verification: every cited source re-fetched live (the three docs pages, the GA post, the changelog entry, the coplay.dev post, and the BYOK issue through the authenticated API) with the no-markup headline, the recorded surcharge figures, the regional hosting row, the setup table's agent names, the 400+/70+ benefit table, the $5-every-30-days and 2-million-downloads GA lines, the coplay fee-cut story, and the issue's closed-as-not-planned state all present; nothing moved, so no price history row.
- 2026-12-12 - Rotation re-verification: every cited source re-fetched live with the no-markup headline, the recorded surcharge figures ($0.10/$0.075/$5/$0.05/$0.50/$0.20 and the 5% regional-hosting row), the 400+ models from 70+ providers benefit table, the $5-every-30-days and 2-million-downloads GA lines, the one-command changelog framing, the coplay fee-cut story, and the BYOK issue's closed-as-not-planned state (re-read through the authenticated API) all present; nothing moved, so no price history row.
- 2026-12-19 - Rotation re-verification: every cited source re-fetched live with the no-markup headline, every recorded surcharge figure ($0.10/$0.075/$5/$0.05/$0.50/$0.20) and the 5% regional-hosting row, the 400+ models from 70+ providers benefit table and the setup table's agent names, the $5-every-30-days and 2-million-downloads GA lines, the one-command changelog framing, the coplay fee-cut story, and the BYOK issue's closed-as-not-planned state (re-read through the authenticated API) all present; nothing moved, so no price history row.
- 2026-12-28 - Rotation re-verification: every cited source re-fetched live with the no-markup headline, every recorded surcharge figure ($0.10/$0.075/$5/$0.05/$0.50/$0.20) and the 5% regional-hosting row, the 400+ models from 70+ providers benefit table and the setup table's agent names, the $5-every-30-days and 2-million-downloads GA lines, the one-command changelog framing, the coplay fee-cut story, and the BYOK issue's closed-as-not-planned state (re-read through the API) all present; nothing moved, so no price history row.

## See also

- [OpenRouter](../openrouter/index.md) - the incumbent gateway whose BYOK fees this one undercut.
- [LLM Gateway](../llm-gateway/index.md) - the other low-fee hosted gateway, with the flat DevPass plans.
- [Requesty](../requesty/index.md) - the governance gateway at a flat 5% with EU residency.
- [LiteLLM](../litellm/index.md) - the self-hosted zero-fee counterpoint.
- [Model Provider Feature Matrix](../../model-provider-feature-matrix/index.md) - the vendors billed at list price underneath.

## References

- https://vercel.com/docs/ai-gateway - gateway overview, zero-markup claim, BYOK, budgets, fallback (200, page last updated 2026-09-14, re-fetched 2026-10-21; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 unchanged; re-fetched 2026-10-26 unchanged; re-fetched 2026-10-28 unchanged; re-fetched 2026-11-07 unchanged; re-fetched 2026-11-22 unchanged); re-fetched 2026-12-08 with the zero-markup line present; re-fetched 2026-12-12 with the zero-markup line present; re-fetched 2026-12-19 with the zero-markup line present; re-fetched 2026-12-26 with the zero-markup line present; re-fetched 2026-12-28 with the zero-markup line present
- https://vercel.com/docs/ai-gateway/pricing - no markup, free and paid tiers, credits, add-on surcharge tables (200, page last updated 2026-09-08, re-fetched 2026-10-11 and 2026-10-14 unchanged, re-fetched 2026-10-19 with every surcharge figure verified in the page text, re-fetched 2026-10-21 with the zero-markup, BYOK, free-credit, and surcharge figures all confirmed again; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 with the zero-markup rows and every surcharge figure re-confirmed in the page text; re-fetched 2026-10-26 with the no-markup and zero-markup rows and the $0.10/$0.075/$0.05 surcharge figures confirmed again; re-fetched 2026-10-28 with the no-markup rows and every surcharge figure confirmed again; re-fetched 2026-11-07 with the no-markup headline, BYOK paid-tier terms, and every surcharge figure confirmed again; re-fetched 2026-11-22 with the no-markup headline and recorded surcharges confirmed and two new surcharge tables on the page, Regional Hosting at 5% of inference cost and the $0.20-per-1,000 BYOK-without-fallback fee, plus the provider-subscription API-credits section); re-fetched 2026-12-08 with the no-markup line and the $0.10/$0.075/$0.05/$0.50/$0.20 surcharge figures present in the page text; re-fetched 2026-12-12 with the no-markup line and every recorded surcharge figure present in the page text; re-fetched 2026-12-19 with the no-markup lines and every recorded surcharge figure ($0.10/$0.075/$0.05/$0.50/$0.20 and the 5% regional-hosting row) present in the page text; re-fetched 2026-12-26 with the no-markup lines and every recorded surcharge figure present in the page text; re-fetched 2026-12-28 with the no-markup line and every recorded surcharge figure present in the page text
- https://vercel.com/docs/ai-gateway/coding-agents - the 29-agent setup table, the one-command CLI, per-agent endpoints (200, page last updated 2026-09-13, re-fetched 2026-10-21 with the setup table still listing 29 agents; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 unchanged; re-fetched 2026-10-26 with the agent table still holding 29 body rows, Aider through Zed; re-fetched 2026-10-28 with the setup table and agent names unchanged; re-fetched 2026-11-07 with the table still 29 rows and the benefit table reading 400+ models from 70+ providers; re-fetched 2026-11-22 with the table still 29 rows and the benefit table unchanged); re-fetched 2026-12-08 with the setup table's agent names present and the benefit table still 400+ models from 70+ providers); the setup table re-counted 2026-12-09 at 29 agent rows; re-fetched 2026-12-12 with the benefit table still reading 400+ models from 70+ providers; re-fetched 2026-12-19 with the benefit table still reading 400+ models from 70+ providers and the setup table's agent names present; re-fetched 2026-12-26 with the setup table still 29 agent rows and the benefit table still reading 400+ models from 70+ providers; re-fetched 2026-12-28 with the setup table's agent names present and the benefit table still reading 400+ models from 70+ providers
- https://vercel.com/blog/ai-gateway-is-now-generally-available - GA announcement of August 21, 2025: $5 free credits per 30 days, hundreds of models, v0 pedigree, AI SDK at 2M weekly downloads (200, re-fetched 2026-10-21; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 unchanged; re-fetched 2026-10-26 with the $5-every-30-days and 2-million-downloads lines confirmed in the page text; re-fetched 2026-10-28 with both lines confirmed again; re-fetched 2026-11-07 with both lines confirmed again; re-fetched 2026-11-22 with both lines confirmed again); re-fetched 2026-12-08 with both lines present; re-fetched 2026-12-12 with both lines present; re-fetched 2026-12-19 with the $5-every-30-days and 2-million-downloads lines present; re-fetched 2026-12-26 with the $5-every-30-days and 2-million-downloads lines present; re-fetched 2026-12-28 with the $5-every-30-days and 2-million-downloads lines present
- https://vercel.com/changelog/set-up-coding-agents-in-one-command-with-ai-gateway - the August 12, 2026 coding-agent setup launch, 200+ models, budgets on agent keys (200, re-fetched 2026-10-21; re-fetched 2026-10-23 unchanged; re-fetched 2026-10-25 unchanged; re-fetched 2026-10-26 unchanged; re-fetched 2026-10-28 unchanged; re-fetched 2026-11-07 unchanged; re-fetched 2026-11-22 unchanged); re-fetched 2026-12-08 with its one-command coding-agent setup framing present; re-fetched 2026-12-12 with the one-command framing present; re-fetched 2026-12-19 with the one-command coding-agent framing present; re-fetched 2026-12-26 with the one-command framing present; re-fetched 2026-12-28 with the one-command framing present
- https://coplay.dev/blog/openrouter-drops-fees-in-response-to-vercels-ai-gateway - competitive response: OpenRouter's October 2025 BYOK fee cut attributed to this gateway (200; the www URL with the vercel-s slug now 308-redirects here; re-fetched 2026-10-21 and 2026-10-23, 2026-10-25, 2026-10-26 unchanged; re-fetched 2026-10-28 at the canonical URL, content unchanged; re-fetched 2026-11-07 unchanged; re-fetched 2026-11-22 unchanged); re-fetched 2026-12-08, the fee-cut story present; re-fetched 2026-12-12, the fee-cut story present; re-fetched 2026-12-19, the fee-cut story present; re-fetched 2026-12-26, the fee-cut story present; re-fetched 2026-12-28, the fee-cut story present
- https://github.com/vercel/ai/issues/11280 - critical: a $0 credit balance blocked BYOK requests in December 2025, closed with the system-credential fallback documented (fetched via the GitHub API, re-fetched 2026-10-21, still closed; re-fetched 2026-10-23, still closed; re-fetched 2026-10-25, still closed; re-fetched 2026-10-26, still closed; re-fetched 2026-10-28, still closed; re-fetched 2026-11-07 via the issue page after the API endpoint returned 403, still closed as not planned, with the maintainer's intended-behavior rationale in the thread; re-fetched 2026-11-22 via the API, still closed as not planned); re-read 2026-12-08 through the authenticated API, still closed as not planned; re-read 2026-12-12 through the authenticated API, still closed as not planned; re-read 2026-12-19 through the authenticated API, still closed as not planned; re-read 2026-12-26 through the API, still closed as not planned; re-read 2026-12-28 through the API, still closed as not planned
