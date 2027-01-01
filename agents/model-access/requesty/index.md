---
title: Requesty
created: 2026-09-26
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, model-access, ai-gateway, llm-routing, eu-data-residency]
readability: 3
audience_notes: >
  For engineers deciding how to route and pay for LLM traffic in production.
  Assumes you know OpenAI-compatible APIs and per-token model pricing.
---

Requesty is an EU-hosted managed AI gateway that puts 600+ models behind one OpenAI-compatible endpoint and charges a flat 5% markup on upstream model spend.

**The 5% markup is the whole business model: keep your OpenAI SDK code, point the base URL at router.requesty.ai/v1, and pay model cost plus 5% for routing, caching, and governance.**

## What it is

I read it as pass-through billing with a gateway attached: hosted-only, no subscription tiers, no seat fees, no minimum spend.
You get routing policies, fallback chains, semantic caching, budget caps, PII detection, and an MCP gateway over one key.
Their own June 2026 comparison post said the gateway is built in Rust (the page was rebuilt on 2026-10-28 and no longer carries that claim as fetched), and EU residency in Frankfurt is central to their positioning.

## Status

- Alive and funded: a $3M seed led by 20VC was announced 2025-09-26, with Tapestry VC, Insiders Ventures, and Tiny Supercomputer, and Business Insider covered the pitch deck.
- The site footer reads © 2026 Requesty Ltd, their blog kept shipping through October 2026 (an Auto Routing beta launched 2026-10-27 with a decision model that reads the first message, picks a route, and pins it for 60 minutes, and their own routing comparison was rebuilt around it on 2026-10-28), and an hn.algolia.com search for "requesty.ai" surfaced a first story about the company on 2026-10-28 at 1 point; three more HN stories surfaced in December 2026, all pointing at the company's own blog posts (a Claude-versus-GPT prompt-cache comparison that reached 464 points on 2026-12-01 and a token-price decline piece at 2 points on 2026-12-06, and a DeepSeek Flash coding-benchmark piece at 239 points on 2026-12-16), so the footprint now includes two large HN discussions of Requesty's own content while a direct story about the company stays at the single 1-pointer.

## Strengths

- Pricing is one line long: a $10/1M token model costs $10.50 through them, and the free tier gives 200 requests/day on free models with no credit card.
- EU (Frankfurt) data residency is included on every plan.
- Enterprise adds SSO, RBAC, audit logs, guardrails, and service accounts for CI/CD.

## Cautions

- The 5% scales with your spend, so the fee grows exactly when your usage does, unlike flat-priced access.
- A competitor-authored guide (TrueFoundry, which sells a rival gateway) notes Requesty is hosted-only with no self-hosting, had SOC 2 Type II still in progress (expected Q3 2026), and keeps self-service prompt logging on for up to 30 days by default, with organization-wide zero retention available only on written request.
- Their own catalog figures disagreed: 600+ on the pricing page versus 400+ in their June 2026 comparison; the comparison was rebuilt on 2026-10-28 into Auto Routing content and now reads 600+ like the pricing page, so the disagreement is closed on the cited page (the older figure stands as the June read).
- The "caching makes us net-negative on cost" claim (40-60% hit rates) is vendor math I could not verify independently.

## Pricing

- Free: $0, free models only, 200 requests/day, routing, caching, spend tracking, and EU residency included.
- Pay as you go: flat 5% markup on upstream model cost, all 600+ models, budget caps, and MCP gateway, with BYOK carrying 0% markup per their docs (as of 2026-11-01, re-verified against the pricing page and the competitor guide).
- Enterprise: custom, with SSO (Okta, Azure AD, Google Workspace, custom OIDC), RBAC, approved-model policies, and custom SLAs.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-26 | Pay as you go | Baseline: flat 5% markup on upstream spend, free tier at 200 requests/day | requesty.ai/pricing |

## Compared to

- [OpenRouter](../openrouter/index.md): a 5.5% fee on credit purchases plus a $0.80 minimum and 365-day credit expiry per Requesty's own comparison; pick OpenRouter for catalog breadth and instant start, Requesty for governance and EU residency.
- [LiteLLM](../litellm/index.md): a free self-hosted proxy with zero markup; pick it if you have DevOps capacity and want no vendor in the billing path.
- Synthetic ([Synthetic](../synthetic/index.md)): a flat subscription for open-weight coding models, not a general gateway; pick it for agent coding at a fixed monthly cost.

## Bottom line

Recommended for teams routing production multi-provider traffic who want EU residency, budget governance, and a bill finance can read as a percentage.
Not for solo developers who only want cheap model access, or anyone who needs self-hosting.
My most contestable claim: without repetitive traffic that actually hits the cache, you are just paying 5% for a proxy.

## Changes

- 2026-09-26 - Created.
- 2026-10-18 - Rotation re-verification: every cited source re-fetched live (the pricing page, the $3M seed post, the June routing comparison, the TrueFoundry competitor guide, and the HN search) with the 5% markup, the free tier, the 400-plus-versus-600-plus catalog disagreement, the retention terms, and the SOC 2-in-progress status all unchanged; Compared-to cross-references converted to links.
- 2026-11-01 - Rotation re-verification with two footprint moves: the company's own routing comparison was rebuilt 2026-10-28 into Auto Routing content (the beta launched 2026-10-27) and now reads 600+ models like the pricing page, closing the 400-versus-600 catalog disagreement this note recorded, and a first HN story about the company appeared 2026-10-28 at 1 point; the 5% markup, free tier, retention terms, and SOC 2-in-progress status re-verified unchanged on every other source.
- 2026-11-17 - Rotation re-verification: every cited source re-fetched live and unchanged (the 5% markup, the free tier's 200 requests per day, the 600-plus catalog, EU residency, and the MCP gateway on the pricing page; the seed post's investor list and SOC 2-in-progress status; the routing comparison still in its Auto Routing form at 600+ models; the TrueFoundry guide's BYOK 0%, 30-day retention, and hosted-only findings; the HN search still returning only the 1-point October 28 story).
- 2026-12-02 - Rotation re-verification: every cited source re-fetched live with the 5% markup, the free tier's 200 requests per day, the 600-plus catalog, EU residency, and the MCP gateway on the pricing page unchanged; the routing comparison now carries an updated date of 2026-11-18 while staying in its Auto Routing form; the seed post's investor list and SOC 2-in-progress status unchanged; the TrueFoundry guide's hosted-only, BYOK 0%, 30-day retention, and SOC 2-in-progress findings unchanged, both pages read in full past the fetch cap; the HN search still returning only the 1-point October 28 story.
- 2026-12-10 - Rotation re-verification with a footprint move: the hn.algolia.com search now returns two stories beyond the 1-pointer, both pointing at the company's own blog posts (a Claude-versus-GPT prompt-cache comparison at 464 points, 2026-12-01, and a token-price decline piece at 2 points, 2026-12-06), recorded in Status; the 5% markup, the free tier's 200 requests per day, the 600-plus catalog, EU residency, the Auto Routing comparison form, and the TrueFoundry guide's hosted-only and BYOK-0% findings re-verified unchanged; the direct company footprint stays at the single 1-point story.

- 2026-12-14 - Rotation re-verification: every cited URL re-fetched live (all 200), the pricing page reading the same state as the 2026-11-01 re-verification (the plus-5% markup stated with the $10-to-$10.50 example, Free at 200 requests/day with routing, caching, fallbacks, spend tracking, and EU residency, and no per-seat pricing or minimum spend); no price change, so no price history row.

- 2026-12-22 - Rotation re-verification with a footprint move: every cited URL re-fetched live (all 200), the pricing page reading the same state as the 2026-11-01 and 12-14 re-verifications (the plus-5% markup with the $10-to-$10.50 example, Free at 200 requests per day with routing, caching, fallbacks, spend tracking, and EU residency, no per-seat pricing or minimum spend), and the HN search returning a third company-blog story, a DeepSeek Flash coding-benchmark piece at 239 points on 2026-12-16, recorded in Status; no price change, so no price history row.

- 2026-12-27 - Rotation re-verification: every cited URL re-fetched live (all 200), the pricing page reading the same state as the 2026-11-01, 12-14, and 12-22 re-verifications (the plus-5% markup with the $10-to-$10.50 example, Free at 200 requests per day, 600+ models, EU residency, no per-seat pricing or minimum spend), and the HN search returning the same four stories with the direct company footprint still at the single 1-point story; no price change, so no price history row.

## See also

- [Synthetic](../synthetic/index.md) - the flat-subscription alternative for open-weight coding models.
- [OpenCode](../../harnesses/opencode/index.md) - an agent harness commonly pointed at gateways like this one.
- [Model provider feature matrix](../../model-provider-feature-matrix/index.md) - the cross-provider comparison this note feeds.

## References

- https://requesty.ai/pricing - 5% markup quote, tier table, 200 requests/day free tier, EU residency (re-verified unchanged 2026-10-06, 2026-10-11, 2026-10-14, 2026-10-16, 2026-10-17, and 2026-10-18; re-verified unchanged 2026-11-01; re-fetched 2026-11-17 unchanged; re-fetched 2026-12-02 unchanged; re-fetched 2026-12-10 with the 5% markup, 200 requests/day free tier, 600-plus catalog, and EU residency unchanged; re-fetched 2026-12-27 with the same state unchanged; re-fetched 2027-01-01 with the same state unchanged)
- https://www.requesty.ai/blog/requesty-raises-3m - $3M seed led by 20VC, investor list, EU positioning (published 2025-09-26; re-fetched 2026-10-18 unchanged; re-fetched 2026-11-01 unchanged; re-fetched 2026-11-17 unchanged; re-fetched 2026-12-02 unchanged, the investor list and SOC 2-in-progress status read on a full page; re-fetched 2026-12-10 with the 20VC lead readable and unchanged; re-fetched 2026-12-27 at 200 unchanged; re-fetched 2027-01-01 at 200 unchanged)
- https://www.requesty.ai/blog/best-llm-routing-platforms-compared-2026-requesty-portkey-litellm-openrouter - their own marketing comparison; Rust, 8ms P50 claim, OpenRouter's 5.5% credit fee (published 2026-06-23; re-fetched 2026-10-18 unchanged, still listing 400+ models in its own table; re-fetched 2026-11-01 with the page updated 2026-10-28 into Auto Routing content, now reading 600+ models and no longer carrying the 400+ table or the Rust/8ms claims as fetched; re-fetched 2026-11-17 unchanged in that form; re-fetched 2026-12-02 with the page's updated date now 2026-11-18, still in its Auto Routing form; re-fetched 2026-12-10 still in its Auto Routing form with the updated date reading Nov 18, 2026; re-fetched 2026-12-27 at 200, still in its Auto Routing form; re-fetched 2027-01-01 still in its Auto Routing form with the updated date reading Nov 18, 2026)
- https://www.truefoundry.com/blog/requesty-ai-pricing - competitor-authored critical guide; BYOK 0%, 30-day prompt retention, SOC 2 in progress (published 2026-09-11; re-fetched 2026-10-18 unchanged; re-fetched 2026-11-01 unchanged; re-fetched 2026-11-17 unchanged; re-fetched 2026-12-02 with the hosted-only, BYOK 0%, 30-day retention, and SOC 2-in-progress findings confirmed on a full-page read; re-fetched 2026-12-10 with the hosted-only and BYOK-0% findings readable and unchanged; re-fetched 2026-12-27 at 200; re-fetched 2027-01-01 with the page's updated date now December 3, 2026 and the hosted-only, BYOK 0%, 30-day retention, and SOC 2-in-progress findings standing)
- https://hn.algolia.com/api/v1/search?query=requesty.ai&tags=story - HN footprint check (no meaningful story found, queried 2026-09-26; re-queried 2026-10-16, 2026-10-17, and 2026-10-18, still no story about the company; re-queried 2026-11-01 returning a first story, "Requesty: AI Gateway and LLM Router for 600 Models in EU Datacenters", 1 point, 2026-10-28; re-queried 2026-11-17 with the same single 1-point story; re-queried 2026-12-02 with the same single 1-point story; re-queried 2026-12-10 with two more stories pointing at the company's own blog posts: the prompt-cache comparison at 464 points (2026-12-01) and a token-price piece at 2 points (2026-12-06); re-queried 2026-12-22 with a fourth company-blog story, the DeepSeek Flash coding-benchmark piece at 239 points (2026-12-16), beside them; re-queried 2026-12-27 with the same four stories and the direct footprint unchanged; re-queried 2027-01-01 with the same four stories, a fifth unrelated 2025 Show HN hit surfacing at 3 points, and the direct footprint unchanged)
