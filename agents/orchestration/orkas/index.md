---
title: Orkas
created: 2026-10-12
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, multi-agent, desktop, commander, byok]
readability: 3
audience_notes: >
  Engineers and solo builders deciding whether a commander-and-specialist desktop belongs next to their coding CLIs.
  Assumes you run Claude Code or Codex and understand what BYO model keys mean.
---

Orkas is an MIT, local-first desktop app where a commander LLM breaks a goal into steps and dispatches specialist agents, nine shipped out of the box and thirty in the marketplace, alongside your installed coding CLIs as local sessions.

**Its bet is that the unit of work is a team, not a session: one conversation holds a commander, reusable specialists with their own skills and memory, and the coding CLIs you already pay for.**

## What it is

A desktop app for macOS and Windows (glibc Linux runs from source) from Orkas-AI, published under MIT with bring-your-own keys for Claude, OpenAI, Gemini, DeepSeek, Kimi, GLM, Qwen, MiniMax, and Doubao, or managed official models paid in credits (README and site, fetched 2026-10-12).
The commander plans, routes, tracks, and verifies; the shipped specialists cover research, writing, decks, office files, product development, video, images, UI, and SEO, and each agent carries private skills and memory and improves through reflection after each task.
It drives Claude Code, Codex, OpenCode, OpenClaw, and Hermes as local sessions inside the same workspace, and storage is local-first with encrypted credentials.
The vendor operates under a Chinese ICP filing (Guangdong, number in the site footer), which matters for anyone routing the managed-models path through it.

## Status

**Active with a steady release train, and no independent coverage yet.**
2,166 stars, 90 forks, 11 open issues, created 2026-04-29, pushed 2026-11-30, latest release v2026.11.16 (2026-11-16, create-and-recover work in the Content workbench, video-timeline revision, and layered-image, RAW, PDF, and Office inspection) after v2026.11.4 (2026-11-04), v2026.10.27 (2026-10-27), and v2026.10.1 (2026-10-01), a calendar-versioned train now two releases into November, as of 2026-11-25 (GitHub API). Main, pushed 2026-11-25, carries an unreleased batch: a Windows Startup folder write guard limited to the built-in rule, one quit listener shared across desktop startup services, and Turkish localization for the open-source settings (GitHub API, as of 2026-11-25).
As of 2026-12-01 the latest release is v2026.11.26 (2026-11-26, creating and refining videos with clearer timeline controls), with main 28 commits past it through 2026-11-30 (browser zoom kept after a fast reload, keyboard focus on visible choice labels, and capitalization changes for Library filenames), per the GitHub API.
As of 2026-12-10 the latest release is v2026.12.10 (2026-12-10, connector activity managed and reviewed on the device), per the GitHub API.
As of 2026-12-11 the latest release is v2026.12.11 (published 2026-12-10, bundled Agents kept working in existing projects across a Marketplace update and restart, and immediate feedback when a to-do is assigned to a disabled Agent), per the GitHub releases feed.
I found no Hacker News thread through 2026-10-12 searches, only orca-whale stories under the name, so the 2k-plus stars arrived without a public debate record.
The site claims thousands of users and 100-plus agents and skills; both figures are self-published.

As of 2026-12-19 the default branch's latest commit is 2026-12-18 with v2026.12.11 (published 2026-12-10) still the latest release (GitHub API).
As of 2026-12-20 main pushed 2026-12-19 with v2026.12.11 (published 2026-12-10) still the latest release (GitHub API).

As of 2026-12-30 the repository reads pushed 2026-12-29 (repo-level) with v2026.12.25 (2026-12-25) still the release head (GitHub API).
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Orkas-AI/Orkas&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Orkas-AI/Orkas&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Orkas-AI/Orkas&type=date&legend=top-left" />
</picture>

## Strengths

- **The specialists ship installed, ready on first launch**: nine working agents with their own skills and tools, not a framework you assemble, which no other column in this category offers.
- The self-evolution loop is a designed feature, reflection after each task plus skill crystallization, rather than a memory checkbox.
- Coding CLIs join the same conversation as the business-workflow specialists, so one goal can produce research, a deck, and a working repo change.
- Local-first storage with encrypted keys, and the open-source build is inspectable under MIT.

## Cautions

- **The paid tiers were not transacting as of 2026-10-12**: the pricing page's checkout runs in Stripe sandbox mode with test cards only, so the subscription product exists as UI, not revenue.
- The managed-official-models path routes through the vendor, whose ICP registration places it under Chinese jurisdiction; privacy-sensitive users should stay on BYO keys.
- Intro pricing with countdown framing ($11.99 marked from $17.99) and lifetime credit packs are early-monetization patterns, and "thousands" of users is unverified.
- Linux support is from-source only, and the coding-CLI session surface (five CLIs) is thinner than the board and workspace columns in this category.

## Pricing

Free to download at $0 a month with project collaboration for up to 5 shared projects and 100 MB of cloud storage; BYO keys are always available, and services on your own key use no Orkas credits.
Paid tiers buy monthly credits and collaboration features as of 2026-12-05: Lite 1,000 credits a month at $5.99 on the auto-renewing subscription or $6.99 for one month, Pro 5,000 credits at $16.99 or $17.99, and Max 10,000 credits at $29.99 or $30.99, each with up to 50 shared projects and 50 members per project and 1 GB, 5 GB, and 10 GB of cloud storage, plus lifetime credit packs from $3.99 per 1,000 credits down to $1.48 per 1,000 at the top pack, intermediate per-1,000 rates of $1.7 and $1.6 visible on the page, as of 2026-12-30.
A Lifetime credits pack sells 1,000 credits at $3.99 per thousand ($2.99 per thousand for members) outside the subscription as of 2026-12-20, and the Free plan now names 500 welcome credits claimed from the desktop app.
Checkout is still in Stripe sandbox dev mode, test cards only, no charges processed, as of 2026-12-01.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-12 | Lite, Pro, Max | observed at $11.99, $19.99, $79.99 per month intro pricing (regular $17.99, $29.99, $129.99), checkout in Stripe sandbox test mode | https://orkas.ai/pricing/ |
| 2026-12-01 | Lite, Pro, Max | tiers cut to 1,000, 5,000, and 10,000 credits a month at $5.99, $16.99, and $29.99 on subscription ($6.99, $17.99, and $30.99 for one month), down from 5,000 at $11.99, 10,000 at $19.99, and 50,000 at $79.99; lifetime packs from $3.99 to $1.54 per 1,000 credits; checkout still in Stripe sandbox | https://orkas.ai/pricing/ |
| 2026-12-20 | Lifetime credits | new pack: 1,000 credits at $3.99/k standard, $2.99/k for members, sold beside the unchanged Lite, Pro, and Max subscriptions | https://orkas.ai/pricing/ |
| 2026-12-30 | Lifetime credits | top-pack per-1,000 rate moved $1.54 to $1.48; intermediate pack rates read $1.7 and $1.6 per 1,000; the 1,000-credit packs ($3.99 standard, $2.99 member) and the Lite, Pro, and Max subscriptions unchanged | https://orkas.ai/pricing/ |

## Compared to

- [Agent Teams](../agent-teams/index.md): the AGPL boss-and-team desktop with the deepest review controls; Orkas trades review depth for shipped specialists and a marketplace.
- [Agentlas OS](../agentlas-os/index.md): the hub that spins up a temporary orchestrator inside your existing hosts; Orkas is a standalone desktop with its own specialist roster.
- [LobeHub](../lobehub/index.md): the Chief Agent Operator pivot around scheduled hires and reports; LobeHub is chat-workspace first, Orkas is deliverable-file first.

## Bottom line

**Recommended for solo builders and small teams who want a commander-dispatched specialist team, coding CLIs in the same desktop, and accept a young vendor with pre-revenue paid tiers.**
Not for engineering teams whose loop is worktree, review, and PR discipline, or anyone who needs the paid tier to actually transact and a public coverage record first.

## Changes

- 2026-10-12 - Created from the 2026-10-12 candidate scan, with the sandbox-checkout pricing page and the no-coverage star record as the critical angles.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup (the light source carried the dark-theme parameter; the theme parameter now sits only on the dark source).
- 2026-11-03 - Re-verified in rotation: all cited sources re-fetched and live (repo, README, releases, site, pricing, HN Algolia); the push date refreshed to 2026-11-03, v2026.10.27 (2026-10-27) still the latest release.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; v2026.10.27 still the latest release.
- 2026-11-06 - Volatile refresh: Recorded v2026.11.4 (2026-11-04), the train crossing into November.
- 2026-11-15 - Re-verified in rotation: all cited sources re-fetched and live (repo, site, pricing, releases API, HN search); pushed 2026-11-14, v2026.11.4 still the latest release, no coverage change.
- 2026-11-17 - Recorded v2026.11.16 (2026-11-16, the Content workbench and media inspections) as the latest release, the push date refreshed to 2026-11-17.
- 2026-11-25 - Volatile refresh: the push date refreshed to 2026-11-25, v2026.11.16 still the latest release; main's unreleased batch recorded (a Windows Startup folder write guard, one shared quit listener across desktop startup services, Turkish localization).
- 2026-11-27 - Volatile refresh: recorded v2026.11.26 (2026-11-26) as the latest release after v2026.11.16.
- 2026-12-01 - Rotation re-verified: every cited URL re-fetched live (README through a retry after one 503); recorded the repricing (Lite, Pro, and Max cut to 1,000, 5,000, and 10,000 credits at $5.99, $16.99, and $29.99 a month, down from 5,000 at $11.99, 10,000 at $19.99, and 50,000 at $79.99, with lifetime packs from $3.99 to $1.54 per 1,000 credits) with a Price history row and the Free tier's collaboration limits, and the push to 2026-11-30 with v2026.11.26 still the latest release.
- 2026-12-03 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the pricing page's tiers re-read and unchanged (Free, Lite at $5.99 a month, Pro at $16.99, and Max at 10,000 credits, checkout still in Stripe sandbox), v2026.11.26 still the latest release, the repository pushed 2026-12-02.
- 2026-12-05 - Rotation re-verified: every cited page re-read; the pricing page read with a browser repeats the 2026-12-01 cut (Lite 1,000 credits a month at $5.99, Pro 5,000 at $16.99, Max 10,000 at $29.99, and $6.99, $17.99, and $30.99 for one month, lifetime packs from $3.99), the Hacker News query still finds no thread, only orca stories, and the site still offers managed Orkas models beside BYO keys.
- 2026-12-10 - Volatile refresh: recorded the train advancing to v2026.12.10 (2026-12-10, connector activity managed on the device).
- 2026-12-11 - Volatile refresh: recorded v2026.12.11 (published 2026-12-10, the tag carrying the next calendar day) past v2026.12.10.
- 2026-12-20 - Rotation re-verified: every cited URL re-fetched and live; main pushed 2026-12-19 with v2026.12.11 (published 2026-12-10) still the latest release (GitHub API); the pricing page re-read through the Playwright Chromium and the new Lifetime credits pack recorded beside the unchanged tiers.
- 2026-12-25 - Volatile refresh: recorded v2026.12.25 (2026-12-25) as the release head with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api); the push refreshed to 2026-12-29 (repo-level) with v2026.12.25 (2026-12-25) still the release head, and the pricing page re-read recording the lifetime-pack ladder's re-cut ($1.54 to $1.48 per 1,000 at the top pack) with a Price history row.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Agent Teams](../agent-teams/index.md) - the boss-and-team desktop with the review controls Orkas lacks
- [Agentlas OS](../agentlas-os/index.md) - the in-host specialist hub at the adjacent coordination point
- [LobeHub](../lobehub/index.md) - the chat-workspace-first agent-operator comparison

## References

- https://github.com/Orkas-AI/Orkas - repository, 2,166 stars, forks, issues, dates, MIT license, and the five-CLI list, as of 2026-10-12 (fetched through the GitHub API)
- https://github.com/Orkas-AI/Orkas/blob/main/README.md - the commander-and-specialist model, shipped agent table, BYO-key list, and local-first claims
- https://orkas.ai - product site, managed-models positioning, comparison tables, and the ICP registration in the footer
- https://orkas.ai/pricing/ - plan tiers and credit prices as of 2026-12-01 (Lite, Pro, and Max at 1,000, 5,000, and 10,000 credits a month), checkout in Stripe sandbox dev mode
- https://api.github.com/repos/Orkas-AI/Orkas/releases - the release train v2026.9.11 through v2026.10.1, as of 2026-10-12
- https://hn.algolia.com/api/v1/search?query=Orkas&tags=story - the footprint scan finding no thread, only orca-whale stories (2026-10-12)
