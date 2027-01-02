---
title: Cursor
created: 2026-08-23
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, surfaces, ai-editors, anysphere]
readability: 3
audience_notes: >
  Engineers picking an AI-native editor who want to know what Cursor is now that SpaceX owns it.
  Assumes you have used an editor with an agent or a terminal harness, and know what a VS Code fork is.
---

Cursor is the AI-native editor by Anysphere: a VS Code fork grown into a platform with a CLI, cloud agents, and its own models, and since August 14, 2026 a part of SpaceX.

**Cursor stopped being an editor company in 2026: it is now a compute-distribution play, and a team that standardizes on it is buying SpaceX's GPU fleet with an IDE attached.**

## What it is

**A VS Code fork turned platform: the editor plus a CLI, cloud agents that run for hours or days, scheduled automations, a Slack integration, mobile, and Bugbot for agent code review.**
Model access spans Anthropic, Google, and xAI plus Cursor's own Composer models, with a marketplace for team rules, skills, and plugins and a rules system that also reads AGENTS.md files.
Closed source, made by Anysphere and owned by SpaceX, sold on subscriptions from a free tier to enterprise plans.

## Status

**Active.**
The Grok Build rebrand was live across cursor.com as of 2026-12-31, with the marketing root still reading Cursor.

## Strengths

- **The most complete agentic editor stack shipping**: local agent, cloud fleets, automations, review, CLI, mobile, and marketplace under one subscription.
- Composer and Grok models give it a first-party quality floor no plugin-based rival matches.
- Privacy mode carries a no-training guarantee, and enterprise controls cover SSO, audit logs, and MCP policy.
- The 2026 posts alone cover certification, analyst placement, and the acquisition, so the shipping cadence is visible from the blog index.

## Cautions

- **Ownership concentration is the caution, and it stopped being hypothetical on August 28, 2026**: the editor layer merging with the compute layer is the vertical integration antitrust language exists for, OpenAI invoked its contract's termination right within two weeks of closing, and customers have no seat at that table; the December 2, 2026 OpenAI-SpaceX agreement then kept the models in Grok Build, but the episode stands as the evidence for the caution.
- The April 2025 support incident, where a hallucinated lockout policy triggered cancellations, remains the canonical example of AI support gone wrong.
- Usage-based billing on top of subscriptions is where teams get hurt, and the limits are opaque ("extended limits", "20x Pro") until you hit them.
- It is a fork, and a closed one: the public getcursor/cursor repository is an issue tracker pointing at the website, with no product source and no license, so upstream VS Code work lands late or never and nothing about the editor is auditable.

## Pricing

The pricing page was restructured by 2026-10-13 into an X-fused ladder: Free $0 (limited AI usage, agent and chat), Plus $8/month (Grok models only, with the social-creator feature set), Premium $30/month (4x Plus usage, cloud agents and automations, Bugbot, third-party models at API list price), Super $100/month (15x Plus), and Ultra $200/month (50x Plus), with Teams from $30/user/month and Enterprise custom, as of 2026-10-13.
The usage pool is shared across the Cursor and Grok products and refreshes weekly rather than monthly, and third-party models bill at API list price on top of the subscription from Premium up.
Subscriptions are sold only through X Subscription Corp under the SpaceXAI bundled-subscription terms.
The docs still document the earlier request-based ladder as legacy: Pro $20/month, Pro+ $60/month, Ultra $200/month, Start (India only) at ₹649/month, and Teams Standard $40 and Premium $120 per user/month, with Max Mode marked legacy-only.
On Teams and Enterprise, third-party model usage carries a new Cursor Token Rate of $0.25 per million tokens on top of model API pricing.
The docs page carries the tier structure with no dollar figures, deferring to The X Subscription pricing page, so the $8, $30, $100, and $200 ladder stands dated 2026-11-29, with Plus's included own models at fixed settings and third-party usage from Premium up paid from prepaid credit, and the Teams and Enterprise surcharge reading the Grok Build Token Rate.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | All tiers | Baseline: Hobby free with limited agent requests, Individual Pro $20/mo (Pro+ at 3x, Ultra at 20x limits), Teams Standard and Premium $40/user/mo, Enterprise custom, on-demand usage billed in arrears. | [cursor.com/pricing](https://cursor.com/pricing) |
| 2026-10-05 | Teams Premium | Corrected: Teams Premium is $120/user/mo with 5x the Standard agent limits, where the baseline row carried it at $40 alongside Standard; Standard stays $40/user/mo. A Start plan for India (₹649/mo) sits outside the listed ladder. | [cursor.com/docs/models-and-pricing](https://cursor.com/docs/models-and-pricing) |
| 2026-10-13 | Consumer ladder | The pricing page was restructured into an X-fused ladder: Free $0, Plus $8 (Grok models only), Premium $30, Super $100, Ultra $200, Teams from $30/user/month, Enterprise custom, with the usage pool shared across Cursor and Grok and refreshed weekly, and sales routed through X Subscription Corp; the docs now mark the $20 Pro / $60 Pro+ / $200 Ultra request-based ladder (Start ₹649, Teams $40/$120) as legacy. | [cursor.com/pricing](https://cursor.com/pricing) |

## Compared to

- [VS Code + Copilot](../vscode-copilot/index.md): the default-path rival; pick VS Code for openness and price, Cursor for the integrated experience.
- [Zed](../zed/index.md): faster and cheaper with no platform ambitions; pick Zed when the editor is the product you want.
- [Windsurf](../windsurf/index.md): the cautionary tale of this market's volatility; read it before betting a team on any single AI editor.

## Bottom line

**Recommended for teams that want the strongest turnkey agentic editor and accept vendor concentration as the price.**
Not for anyone who needs an open, auditable toolchain or a predictable bill.

## Changes

- 2026-08-23 - Created in the Surfaces category seed.
- 2026-08-26 - Resolved the Grok ownership contradiction by tying Grok to the SpaceXAI partnership.
- 2026-09-02 - Recorded the OpenAI wind-down (notice August 28, 2026, model access shutoff November 12, 2026).
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-27 - Re-confirmed the November 12, 2026 OpenAI shutoff unrevised and the plan prices unchanged.
- 2026-10-05 - Corrected the Teams pricing (Premium is $120/user/mo with 5x Standard limits, not $40) per the models-and-pricing docs, added the India-only Start plan (₹649/mo), and recorded AGENTS.md support alongside Cursor's own rules; the November 12 OpenAI shutoff stands unrevised.
- 2026-10-10 - Re-verified the plan prices unchanged and the November 12, 2026 OpenAI shutoff unrevised (the models-and-pricing docs still list the OpenAI models without a removal notice).
- 2026-10-13 - Recorded the pricing page's restructure into the X-fused ladder (Free, Plus $8 Grok-only, Premium $30, Super $100, Ultra $200, Teams from $30/user) with the shared weekly usage pool and X Subscription Corp as the sole seller, the docs marking the $20/$60/$200 request-based ladder and the $40/$120 Teams prices as legacy, and the new $0.25/M Cursor Token Rate on Teams and Enterprise third-party usage (Price history row); the November 12 OpenAI shutoff stands unrevised with the OpenAI models still listed.
- 2026-10-23 - Rotation re-verification, all cited URLs re-fetched live: the X-fused ladder, the legacy ladder marking, the AGENTS.md rules docs, both HN threads, and the November 12 shutoff unrevised all stand, GPT-5.6 Sol still carrying promotional pricing through November 21; replaced the devops.com reference, now bot-blocked, with CNBC's wind-down report.
- 2026-11-01 - Rotation re-verification, all cited URLs re-fetched live: the X-fused pricing ladder and the legacy $20/$60/$200 marking stand, the models docs still list the OpenAI models without a removal notice eleven days before the proposed November 12 shutoff (GPT-5.6 Sol's promotional pricing through November 21 intact), the AGENTS.md rules docs, the acquisition post, the CNBC wind-down report, and both HN threads stand; prices unchanged.
- 2026-11-08 - Rotation re-verification, all cited URLs re-fetched live: the X-fused pricing ladder, the legacy ladder marking, the AGENTS.md rules docs, the acquisition post, the CNBC wind-down report, and both HN threads stand, and the models docs still list the OpenAI models (Sol, Luna, Terra) without a removal notice three days before the proposed November 12 shutoff; the GPT-5.6 Sol promotional-pricing callout is no longer on the fetched pages.
- 2026-11-08 - Recorded the closed distribution in Cautions (the public getcursor/cursor repository is an issue tracker pointing at the website, no product source, no license), correcting the matrix's Open source cell, which had carried an Apache-2.0 claim tracing to nothing.
- 2026-11-13 - Recorded the proposed November 12 shutoff passing: OpenAI's announcement gained a November 12 update temporarily extending Cursor's model access beyond the date, and the models docs on 2026-11-13 still list GPT-5.6 Sol, Luna, and Terra with rate-card rows and no removal notice; the wall on openai.com (403 including the domain root under a browser user agent) is recorded and the citation stands.
- 2026-11-14 - Coordinator correction from the section-root pass: the GPT-5.6 Sol promotional-pricing callout (through November 21) is back on the fetched models-and-pricing pages after the 2026-11-08 pass had recorded it gone; the Status line carries both readings dated.
- 2026-11-19 - Rotation re-verification, all cited URLs re-fetched live: the X-fused pricing ladder stands unchanged, the models docs still list GPT-5.6 Sol, Luna, and Terra with no removal notice (the promotional-pricing callout not re-readable in this fetch, so the 2026-11-14 back-on reading stands dated), the openai.com 403 wall stands, the AGENTS.md rules docs, the acquisition post, the CNBC wind-down report, the docs index, both HN threads, and the getcursor/cursor issue-tracker repository all stand.
- 2026-11-29 - Rotation re-verification, all cited URLs re-fetched live: the X-fused pricing ladder stands unchanged (Free $0, Plus $8 Grok-only, Premium $30 with cloud agents and automations), the models docs still list GPT-5.6 Sol, Terra, and Luna with no removal notice eleven days past the proposed shutoff (the promotional-pricing callout not re-readable in this fetch, so the 2026-11-14 back-on reading stands dated), and the AGENTS.md rules docs, the acquisition post, the CNBC wind-down report, the docs index, both HN threads, and the getcursor/cursor issue-tracker repository all stand; prices unchanged.
- 2026-12-09 - Rotation re-verification, all cited URLs re-fetched live: cursor.com/pricing now 308-redirects to grok.com/pricing (403 to automated fetchers, the wall recorded) and the models-and-pricing docs render under SpaceXSI and Grok Build branding with The X Subscription as the seller, the tier structure intact (Free, Plus, Premium 4x, Super 15x, Ultra 50x, Teams, Enterprise) and dollar figures gone from the page, so the $8, $30, $100, and $200 ladder stands dated 2026-11-29 (Price section updated); the roster still names GPT-6.2 Astra and Sol with no removal notice, while the marketing root still reads Cursor.
- 2026-12-12 - Rotation re-verification, all cited URLs re-fetched live: cursor.com/pricing still answers the 308 redirect to grok.com/pricing behind its 403 wall, and the models-and-pricing docs keep the SpaceXSI and Grok Build branding, the tier structure without dollar figures, and the seller statement; the roster gained Muse Wonder, Muse Ember 1.1, and GPT-6.3 Astra above GPT-6.2 Sol, the tier body now names Plus's included own models at fixed settings, third-party models state API list price paid from prepaid credit from Premium up, and the Teams and Enterprise surcharge reads the Grok Build Token Rate (Status and Pricing updated).
- 2026-12-19 - Rotation re-verification, all cited URLs re-fetched live: cursor.com/pricing still answers 403 behind the recorded wall (the ladder figures standing dated 2026-11-29), and the models-and-pricing docs keep the SpaceXSI and Grok Build branding with the roster adding Composer 2.5 beside Muse Wonder, Muse Ember 1.1, GPT-6.3 Astra, and GPT-6.2 Sol; the legacy-plan framing and the Grok Build Token Rate stand.
- 2026-12-20 - Recorded the Grok Build rebrand spreading across cursor.com: the site chrome now carries the "Cursor is now Grok Build" banner while the marketing root still reads Cursor, the docs open under SpaceXSI Docs on the Agents Window overview with Grok Build throughout the navigation, and the agent-tools Search page (dated November 23, 2026) names Grok Build in prose with the Instant Grep, Explore, and no-stored-embeddings text intact; the rebrand is recorded in place with the rename question queued for the owner, the note keeping the Cursor name.
On the December 26, 2026 re-read the openai.com wall is gone and the announcement page reads in full, carrying a December 2, 2026 update announcing a new agreement with SpaceX that keeps OpenAI models available in Grok Build and expands Astra-model access to more developers and businesses, which supersedes the wind-down this Status tracks, and the models docs sidebar now lists Claude Sonnet 5.6 and Claude Opus 5.6 where the December reads named the 5.5 pair.

- 2026-12-26 - Rotation re-verification, all cited URLs re-fetched live: the openai.com 403 wall lifted and the announcement now reads in full, carrying a December 2, 2026 update announcing a new OpenAI-SpaceX agreement that keeps OpenAI models available in Grok Build and expands Astra-model access, which supersedes the wind-down thread the Status tracked (Status and Cautions updated); the models docs roster lists Claude Sonnet 5.6 and Claude Opus 5.6 in place of the 5.5 pair; the pricing page still answers its redirect behind the grok.com 403 wall with the $8, $30, $100, and $200 ladder standing dated 2026-11-29.
- 2026-12-31 - Rotation re-verification, all cited URLs re-fetched live: the models docs roster unchanged from the 2026-12-26 read (Claude Sonnet 5.6 and Opus 5.6 beside the Grok 4.x line, Composer 2.5, Muse Wonder and Ember 1.1, and the GPT-6.3 Astra and GPT-6.2 Sol pair), cursor.com/pricing still answering its redirect behind the grok.com 403 wall, and the rebrand tracking unchanged.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the model-access arrival history and the OpenAI wind-down narrative; the facts and the references are unchanged.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the surface layer this note belongs to
- [ai-tools-i-have-used](../../../ai-tools-i-have-used/index.md) - how fast editor allegiances rotate in practice
- [The Shifting Bottleneck](../../../the-shifting-bottleneck/index.md) - why editor AI quality stopped being the constraint
- [Rolling Out the Unread Review](../../../rolling-out-the-unread-review/index.md) - what Bugbot-style review has to survive organizationally

## References

- https://cursor.com/pricing - the pricing page: the X-fused ladder (Free, Plus $8, Premium $30, Super $100, Ultra $200, Teams from $30/user, Enterprise custom) with the weekly shared usage pool and the X Subscription Corp seller statement, standing dated 2026-11-29; the URL answers a 308 redirect to grok.com/pricing, which serves 403 to automated fetchers
- https://cursor.com/docs/models-and-pricing - the legacy plan ladder (Pro $20, Pro+ $60, Ultra $200, Start ₹649, Teams Standard $40 and Premium $120), the per-model rate card, and the Grok Build Token Rate; the page renders under SpaceXSI and Grok Build branding with the tier structure intact and no dollar figures, the ladder figures standing dated 2026-11-29 (as of 2026-12-26)
- https://cursor.com/docs/agent/tools/search - the agent tools' Search page (page dated November 23, 2026): Instant Grep ("Grok Build ships with Instant Grep", a custom search engine claimed to outperform ripgrep), the Explore subagent running parallel searches in its own context window, and the statement that the product does not store embeddings of your codebase for search, all under the SpaceXSI Docs chrome branding the product Grok Build, fetched 2026-12-20
- https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/ - the wind-down announcement: the November 12, 2026 update temporarily extended Cursor's model access, and the December 2, 2026 update announced the new agreement with SpaceX keeping OpenAI models available in Grok Build and expanding Astra access
- https://cursor.com/docs/rules - the rules system and AGENTS.md support in project root and subdirectories, as of 2026-10-05
- https://cursor.com/blog/joining-spacex - the August 14, 2026 acquisition completion post
- https://www.cnbc.com/2026/08/29/openai-cursor-spacex-model-access.html - the OpenAI wind-down: the proposed November 12, 2026 shutoff, the terms-of-service rationale, Truell's 5 percent traffic statement, and the $60 billion completion, re-fetched 2026-10-23 (replaces the devops.com writeup, which now sits behind a bot-blocking challenge)
- https://cursor.com/docs - product surfaces and configuration; the docs root opens on the Agents Window overview under SpaceXSI Docs with Grok Build throughout the navigation (as of 2026-12-20)
- https://news.ycombinator.com/item?id=43683012 - the April 2025 support-hallucination incident thread
- https://github.com/getcursor/cursor - the public repository: an issue tracker pointing at the website for downloads, with no product source and no license field, the grounding for the closed-distribution caution, fetched 2026-11-08
