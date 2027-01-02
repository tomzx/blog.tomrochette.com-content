---
title: OpenCode Go
created: 2026-09-26
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, model-access, coding-subscription, open-models, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  For engineers choosing how to pay for coding models.
  Assumes you know what an LLM API provider is and how coding agents consume one.
---

OpenCode Go is a subscription from the OpenCode (Anomaly) team that bundles access to a curated set of open coding models at $10/month, with a $40/month Go Plus tier and a $20-per-member Go Teams tier above it, usable from OpenCode or any compatible coding agent.

## What it is

Go sells model access, not an editor or a harness.
You subscribe, copy an API key, and point any agent at OpenAI-compatible, Anthropic-compatible, or Responses endpoints under `opencode.ai/inference/go/...` (the docs' current bases, since the Console rename moved paths off `zen/`, with the older `zen/go/v1` URLs still accepted by third-party integrations).
The product page's model table reads 34 entries as of 2026-12-29 (Kimi K3, Kimi K3.1 Pro, and Kimi K3.2 Flash with a Kimi K3.1 Pro Fast variant, GLM-5.3 and GLM-5.3-Flash with a GLM-5.3 Fast variant, Claude Haiku 5.5, Gemini 4 Argon, Grok 4.7, GLM-5.4, Step 5, the GPT 6 and 5.6 Luna pair, Qwen4 Max, Qwen3.8 Max/Flash and Qwen3.7 Plus, DeepSeek V4 Pro and V4.1 Flash 1214 with a Fast variant, MiniMax M4, M3 and M3.1 Flash, the MiMo-V2.6 Pro and Flash pair, Muse Ember 1.1 paid, LongCat-2.5, Hy4 and Hy4 flash paid, with Beam Contributor, Iceman Contributor Free, and SubQ Savant 1.5 (New, Limited regions) joined beside SubQ Savant 1.4 Free the free models), where the docs' privacy table carries 30 rows with the three Fast rows and GLM-5.2 absent, and only one member per workspace holds a personal subscription.

## Status

**Active.**
The product docs were still changing as of 2026-12-29, the model table at 34 entries with SubQ Savant 1.5 (New, Limited regions) joining beside SubQ Savant 1.4.

## Strengths

- The $60 monthly usage value costs $10, up to 6x leverage if you max it.
- Models are benchmarked for agentic coding before inclusion, per the team.
- Works with any agent; Claude Code, Codex, Hermes, Pi, jcode, ZCode, Kilo Code CLI, OpenClaw, and MiMo Code are validated clients.
- Dollar-denominated windows make the bill predictable, free models stay available after limits, and "Use balance" falls back to your Zen balance instead of hard-stopping requests.
- Most models run with zero retention and no training on your data.

## Cautions

- **This is no longer general API access.**
- Since September 2026, clients must send coding-agent traffic, a genuine user agent, and an `x-opencode-session` header, which the community reads as whitelisting non-agent use; the docs' problematic-clients table now lists Kimi Code (its session-header request closed as not planned) beside DeepSeek Harness and GitHub Copilot Chat.
- Limits are dollar-value, so flagship tiers (Grok, Kimi K3, GLM-5.3, GPT 6 Luna) include only $15/month, with a $3 5-hour window.
- The catalog and limits change monthly, the $5 first-month promo is gone, and usage estimates assume heavy prompt caching, so your actual request counts will not match.
- Muse Spark Contributor models train on your prompts and are region-limited.

## Pricing

Go: $10/month, cancel any time, re-verified 2026-12-08.
Go Plus: $40/month, same models with 2x to 4x the per-model monthly dollar limits (GPT 6 Luna $15 to $60, Kimi K3.1 Pro $60 to $120, GLM-5.3-Flash $60 to $180, DeepSeek V4.1 Flash $100 to $200).
Go Teams: $20 per member per month with no member minimum as of 2026-12-12 (the two-member minimum that set a $40 floor is gone, the docs now stating it starts from one member), every member carrying Go's 5-hour and weekly windows with a monthly limit $5 higher per model (Kimi K3 $20 versus Go's $15), and Extra Usage (overflow into the Zen balance) on by default.
The docs now also state decision and embedding models come at list price with no Go discount, their monthly limit matching what you pay ($10 on Go, $40 on Go Plus, $15 on Teams), with Jev 1.16 listed at 50% off through December 31, 2026 beside Jev 1.14, Gemini Decision 1, and the GPT 6 Luna Decision rows, and the DeepSeek zero-retention renewal still running through December 31, 2026.
The docs also added 3-, 6-, and 12-month terms for Go and Go Plus at 5%, 7.5%, and 10% off monthly (Go $28.50, $55.50, and $108; Go Plus $114, $222, and $432) beside a Gift Go section selling the same term lengths at the same prices, and the docs now list OpenClaw and MiMo Code among the validated clients while Kimi Code sits in the problematic-clients table with its session-header request closed as not planned.
Each model carries a monthly dollar limit on Go ($15 to $100 standing for every model but GLM-5.3, which reads $200 as of 2026-12-08, mostly $60, $15 for flagships, DeepSeek V4.1 Flash 1017 and Hy4 flash at the $100 ceiling), with windows at 20% per rolling 5 hours (so $12 on a $60 model), 50% weekly ($30), and 100% monthly.
The docs also state DeepSeek's zero-retention agreement renews monthly and currently runs through December 31, 2026.
Exceeded limits fall back to free models, or to your Zen balance if you enable it.
Top-ups draw on the shared Zen balance, where card fees are passed at cost.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-03-12 | Go (Beta) | Baseline: $10/month, three models (GLM-5, Kimi K2.5, MiniMax M2.5), $60 usage value | https://help.apiyi.com/en/opencode-go-subscription-worth-it-review-en.html |
| 2026-08-24 | Go | First-month $5 promo removed, flat $10/month | https://codingplan.org/en/plans/opencode-go |
| 2026-09-02 | Go | $15 monthly limit became the standard for several flagship models (community-reported) | https://www.reddit.com/r/opencode/comments/1vo9j8l/opencode_go_15_is_now_the_standard/ |
| 2026-09-24 | GLM-5.3-Flash | Monthly limit doubled to $60 (docs confirm $60 by 2026-09-25) | https://www.reddit.com/r/opencode/comments/1wc1cwe/glm_53_flash_now_gets_twice_the_limits_on/ |
| 2026-09-29 | Go Plus | New $40/month plan added above the $10 Go plan, with 2x to 4x the per-model monthly dollar limits; docs republished 2026-09-28 | https://opencode.ai/docs/go |
| 2026-10-07 | Catalog | Space Bunny added as a priced model at $0.15/$0.60 per 1M tokens with a $30 monthly limit on Go, taking the docs list to 30 entries while the product page still says "View all 29 models" | https://opencode.ai/docs/go |
| 2026-10-10 | Catalog | Claude Haiku 5.5 added at $0.10/$0.50 per 1M tokens under 100K context with the $15 monthly limit, and Step 5 Preview Free added as a limited-time free model; docs list at 32 entries while the product page says 31 | https://opencode.ai/docs/go |
| 2026-10-14 | Catalog | Cat Jam Free, a stealth model, joined as a third limited-time free model (free-period training disclosed per the privacy table); docs list at 33 entries while the product page says 32; $10/$40 tiers and every per-model dollar limit re-verified unchanged | https://opencode.ai/docs/go |
| 2026-10-29 | Go Teams | Third plan added: $20 per member per month, each member carrying Go's 5-hour and weekly windows with a monthly limit $5 higher per model and Extra Usage on by default; Go and Go Plus prices unchanged | https://opencode.ai/docs/go |
| 2026-11-08 | Catalog | Hy4 joined as its own paid model at $0.834/$2.501 per 1M tokens under a $60 monthly limit on Go ($240 Plus, $65 Teams) with a product-page launch banner, and Crouton Alpha Free joined as a limited-time, region-limited stealth free model; the docs list moved to 32 entries against the product page's 31, and DeepSeek V4.1 Flash's monthly limit read $100 on Go ($200 Plus) against the $80/$160 recorded 2026-10-29 | https://opencode.ai/docs/go |
| 2026-11-22 | Catalog | Qwen4 Max, MiMo-V2.6-Pro, LongCat 2.5 Free, and Hy4 flash Free joined while Crouton Alpha Free and the MiMo-V2.5 rows left; the product table reads 32 entries against the docs privacy table's 31 (GLM-5.2 absent there), Gemini 4 Argon's Go monthly limit moved to $30, MiniMax M3.1 Flash carries $20, Qwen3.8 Flash $30, MiMo-V2.6-Flash $60, the Muse Spark Contributor rows $60 each, and GLM-5.3 carries a promotional $500 Go limit marked through November 22, 2026; plan prices ($10/$40/$20 per member, two-member minimum on Teams) unchanged | https://opencode.ai/go |
| 2026-12-08 | Catalog | GLM-5.4, MiniMax M4, and SubQ Savant 1.4 Free joined while GLM-5.2, Kimi K2.7, LongCat-2.0, Hy3, and Hy4 preview left; LongCat 2.5 and Hy4 flash turned paid ($60 and $100 on Go); GLM-5.3's Go limit reads $200 after the November promotional $500, Gemini 4 Argon $15, Kimi K3.1 Pro $60/$120, MiniMax M3.1 Flash $20/$80; the product table reads 30 against the docs privacy table's 30; plan prices unchanged; the DeepSeek zero-retention statement moved to December 31, 2026 | https://opencode.ai/go |
| 2026-12-12 | Go Teams / Catalog | The docs drop Go Teams's two-member minimum (now starting from one member), halving the plan's effective floor from $40 to $20 a month, and DeepSeek V4.1 Flash Fast joins as a limited-time model at $20 on Go and $80 on Plus, the product table reading 31 entries | https://opencode.ai/docs/go |
| 2026-12-15 | Terms / Catalog | 3-, 6-, and 12-month terms added to Go and Go Plus at 5%, 7.5%, and 10% off monthly ($28.50/$55.50/$108 on Go, $114/$222/$432 on Plus) with a Gift Go section at the same term prices, and the catalog renamed its DeepSeek V4.1 Flash row to V4.1 Flash 1017 at the standing $100/$200 limits while the temporary V4.1 Flash Fast row left, the product table reading 30 entries; plan prices unchanged | https://opencode.ai/docs/go |
| 2026-12-23 | Catalog | Kimi K3.2 Flash joined at $15/$60 under a page banner and a Fast family joined (GLM-5.3 Fast, Kimi K3.1 Pro Fast, DeepSeek V4.1 Flash 1214 Fast, $20/$80 each) while the standing V4.1 Flash row renamed 1017 to 1214 at $100/$200, Muse Spark 1.2 and 1.3 Contributor left, Muse Ember 1.1 turned paid at $60/$240 and joined the product table, and Step 5 returned to $15/$60 with its banner gone; the product table reads 33 entries against the docs privacy table's 30; plan prices unchanged | https://opencode.ai/go |
| 2026-12-29 | Catalog | SubQ Savant 1.5 joined beside SubQ Savant 1.4 under New and Limited regions tags, taking the product table to 34 entries (from 33); plan prices unchanged | https://opencode.ai/go |

## Compared to

[OpenCode Zen](../opencode-zen/index.md) is the sibling pay-per-use gateway: no subscription, huge catalog including Claude and GPT, but per-token prices that can exceed OpenRouter's.
Choose Go when you want a capped, predictable bill for open models.
[OpenRouter](../openrouter/index.md) has hundreds of models with routing and fallback at passthrough prices plus a 5.5% credit fee; choose it when you need frontier or long-tail models Go does not carry.
Direct DeepSeek API beats Go unless you fully use the $60 cap, per a community breakdown that pegs Go at 33% cheaper only at full usage.

## Bottom line

Recommended for heavy users of open coding models who will actually burn the $60 monthly value.
Not for anyone needing general-purpose API access, closed frontier models, or light usage.
My disagreeable claim: at roughly 50% usage Go is about break-even with direct API pricing, so most subscribers are partly paying for slack they never consume.

## Changes

- 2026-09-26 - Created.
- 2026-09-29 - Go Plus added at $40/month with 2x to 4x the per-model monthly dollar limits, the catalog moved from 32 to 29 models (LongCat, Hy3, Hy4 preview, Qwen3.8, and GPT 5.6 Luna joined the roster), and the docs republished 2026-09-28; price history row appended.
- 2026-10-03 - Corrected the model-count claim from 30 to 29, matching the product page's own count and the 2026-09-29 catalog bullet, with the $10/$40 tiers re-verified unchanged.
- 2026-10-06 - Converted the Compared-to cross-references from plain-text paths into working links.
- 2026-10-06 - Docs check (republished 2026-10-06): the DeepSeek V4 family gained peak and off-peak token pricing (off-peak half price, peak 01:00-04:00 and 06:00-10:00 UTC Mon-Fri), while the $10/$40 tiers, the 29-model product-page count, and the per-model dollar limits re-verified unchanged.
- 2026-10-07 - Catalog check: the docs model list moved to 30 entries with Space Bunny newly priced ($0.15/$0.60 per 1M tokens, $30 monthly limit on Go), while the product page still says "View all 29 models"; the $10/$40 tiers and the per-model dollar windows re-verified unchanged, and the repo star figure moved to about 208K on the product page footer.
- 2026-10-10 - Catalog check: Claude Haiku 5.5 joined as the first Anthropic model on Go ($0.10/$0.50 per 1M under 100K context, $15 monthly limit) and Step 5 Preview Free joined the limited-time free roster, taking the docs list to 32 while the product page says 31; the $10/$40 tiers and all per-model dollar windows re-verified unchanged.
- 2026-10-11 - Docs re-check (last updated 2026-10-10): the 32-docs-versus-31-product-page mismatch and the $10/$40 tiers hold, Hermes and ZCode joined the validated-clients table, and the docs state DeepSeek's zero-retention agreement renews monthly (currently through October 31, 2026).
- 2026-10-14 - Catalog check: Cat Jam Free joined as a third limited-time free model, moving the docs list to 33 entries against the product page's 32, with the free-period training disclosure added to the privacy table; the $10/$40 tiers and all per-model dollar windows re-verified unchanged; price history row appended.
- 2026-10-29 - Rotation re-verification with a plan addition and heavy catalog churn: Go Teams joined at $20 per member per month (own limits plus $5 more per model, Extra Usage on by default), Kimi K3.1 Pro and Gemini 4 Argon (50% off through November 30) joined the catalog while Space Bunny Free and Cat Jam Free left and Step 5 Preview turned paid, the docs list settled at 30 entries matching the product page, and the DeepSeek zero-retention renewal statement still runs through October 31; every cited URL re-fetched live this run (the two Reddit threads stay search-read), price history row appended.
- 2026-11-08 - Rotation re-verification with catalog churn: Hy4 joined as its own paid row at $0.834/$2.501 under a $60 Go monthly limit with a product-page launch banner, Crouton Alpha Free joined as a third limited-time stealth free model (region-limited, 30-day retention), the docs list moved to 32 entries against the product page's 31 (the 30-on-30 match lasted two weeks), the endpoint bases moved to opencode.ai/inference/go/... on the docs, DeepSeek V4.1 Flash's monthly limit read $100 on Go and $200 on Plus where the note carried $80/$160, and the DeepSeek zero-retention renewal statement moved to November 30, 2026; plan prices ($10/$40/$20 per member) and the 20%/50%/100% windows re-verified unchanged; price history row appended.
- 2026-11-22 - Rotation re-verification with catalog churn: Qwen4 Max, MiMo-V2.6-Pro, LongCat 2.5 Free, and Hy4 flash Free joined while Crouton Alpha Free and the MiMo-V2.5 rows left, the product table reads 32 entries against the docs privacy table's 31 (GLM-5.2 absent there), Gemini 4 Argon's Go monthly limit moved to $30 with MiniMax M3.1 Flash at $20, Qwen3.8 Flash at $30, MiMo-V2.6-Flash at $60, the Muse Spark rows at $60 each, and GLM-5.3 at a promotional $500 Go limit marked through November 22, recorded in the Pricing section per the promotional-price ruling without moving the standing $15-$100 range; Go Teams's two-member minimum named; plan prices and the 20%/50%/100% windows re-verified unchanged; price history row appended.
- 2026-12-08 - Rotation re-verification with catalog churn: GLM-5.4, MiniMax M4, and SubQ Savant 1.4 Free joined while GLM-5.2, Kimi K2.7, LongCat-2.0, Hy3, and Hy4 preview left, LongCat 2.5 and Hy4 flash turned paid, Beam Free now reads Beam Contributor, GLM-5.3's Go monthly limit reads $200 with the November promotional $500 gone, Gemini 4 Argon reads $15, Kimi K3.1 Pro $60 with $120 on Plus, MiniMax M3.1 Flash $20 with $80 on Plus, and the product table reads 30 entries against the docs privacy table's 30; the DeepSeek zero-retention renewal moved to December 31, 2026; plan prices ($10/$40/$20 per member, two-member minimum on Teams) re-verified unchanged; every cited URL re-fetched (the Reddit threads 403 to direct fetches again); price history row appended.
- 2026-12-12 - Rotation re-verification with a plan-terms change and catalog churn: the docs drop Go Teams's two-member minimum (now starting from one member), halving the effective floor from $40 to $20 a month, DeepSeek V4.1 Flash Fast joined as a limited-time row ($20 on Go, $80 on Plus) taking the product table to 31 entries, and Step 5's monthly limits read $60 and $180 under the page's Step 5 gets higher usage limits banner; every cited URL re-fetched live (the Reddit threads 403 again); price history row appended.
- 2026-12-15 - Rotation re-verification with catalog churn and a terms addition: the temporary DeepSeek V4.1 Flash Fast row left and the standing V4.1 Flash row renamed DeepSeek V4.1 Flash 1017 at the standing $100/$200 limits, the product table reading 30 entries against the docs privacy table's 31 (Muse Ember 1.1 Free on the docs only), the docs added 3-, 6-, and 12-month terms at 5%/7.5%/10% off and a Gift Go section, OpenClaw and MiMo Code joined the validated clients, and Kimi Code moved to the problematic-clients table with its session-header request closed as not planned; plan prices ($10/$40/$20 per member starting from one member) and the 20%/50%/100% windows re-verified unchanged; every cited URL re-fetched live (the four Reddit threads 403 again); price history row appended.
- 2026-12-23 - Rotation re-verification with catalog churn: Kimi K3.2 Flash joined under a page banner ($15/$60) and a Fast family joined (GLM-5.3 Fast, Kimi K3.1 Pro Fast, DeepSeek V4.1 Flash 1214 Fast at $20/$80), the standing V4.1 Flash row renamed 1017 to 1214 at $100/$200, Muse Spark 1.2 and 1.3 Contributor left, Muse Ember 1.1 turned paid at $60/$240 and joined the product table, and Step 5's higher-limits banner left with Step 5 back at $15/$60, the product table reading 33 entries against the docs privacy table's 30 (the Fast rows absent from the docs table); the docs added decision and embedding models at list price with plan-matching monthly limits (Jev 1.16 at 50% off through December 31, 2026); plan prices and the 20%/50%/100% windows re-verified unchanged; every cited URL re-fetched live (the Reddit threads 403 again); price history row appended.
- 2026-12-29 - Rotation re-verification with a catalog addition: SubQ Savant 1.5 joined beside SubQ Savant 1.4 under New and Limited regions tags, taking the product table to 34 entries (from 33), with the Kimi K3.2 Flash banner still up; the docs privacy table's condensed fetch served navigation only, so the docs side stands at its 30-row reading; plan prices ($10/$40/$20 per member starting from one member) and the 20%/50%/100% windows re-verified unchanged; every cited URL re-fetched (the Reddit threads 403 again); price history row appended.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [OpenCode Zen](../opencode-zen/index.md) - the sibling pay-per-use gateway sharing the same balance and free models.
- [OpenRouter](../openrouter/index.md) - the largest general gateway and the main price competitor for the same open models.
- [OpenCode](../../harnesses/opencode/index.md) - the harness Go is bundled with and defaults to.
- [Model provider feature matrix](../../model-provider-feature-matrix/index.md) - cross-provider comparison of access features.

## References

- https://opencode.ai/go - product page: the model table (34 entries as of 2026-12-29), the Go $10 and Go Plus $40 cards, the 20%/50%/100% windows FAQ
- https://opencode.ai/docs/go - the full model/limit table for all three tiers, the 20%/50%/100% windows, the validated and problematic clients, the decision and embedding list-price statement, and the DeepSeek zero-retention renewal (through December 31, 2026)
- https://codingplan.org/en/plans/opencode-go - the $5 first-month promo removal on 2026-08-24 and a third-party tracker snapshot that lags the official pages
- https://help.apiyi.com/en/opencode-go-subscription-worth-it-review-en.html - March 2026 Beta state, dollar-window mechanics, critical take (price history baseline)
- https://www.reddit.com/r/opencode/comments/1w9pyvq/opencode_go_is_no_longer_general_api_access/ - community reaction to the session-header requirement (content read via search)
- https://www.reddit.com/r/opencodeCLI/comments/1tqx9u1/why_opencode_gos_deepseek_v4_pro_is_33_cheaper/ - the full-usage price math versus the DeepSeek API behind the break-even claim (content read via search)
