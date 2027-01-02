---
title: AutoGPT
created: 2026-09-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, agent-platform, workflows, source-available]
readability: 3
audience_notes: >
  Engineers evaluating hosted or self-hosted platforms for running long-running AI agent workflows on schedules and triggers.
  Assumes you remember the 2023 AutoGPT phenomenon and know what a workflow block is.
---

AutoGPT is the platform, frontend plus server, that Significant Gravitas rebuilt from the 2023 autonomous-agent phenomenon: today it is a hosted and self-hostable workflow runner where you describe an agent in plain English through AutoPilot or assemble it from blocks in a visual builder, then run it on demand, on a schedule, or from a trigger.

**The star count says museum, the commit log says startup: AutoGPT is one of the few 2023 phenomena that survived by shipping a genuinely different product, and the accurate reading of its 187k stars is that they measure the meme, not the platform.**

## What it is

Four surfaces on one platform per the README: AutoPilot (chat a job into a working agent), Agents (mission control for every run, cost, and approval), Marketplace (ready-made community agents), and Build (the visual canvas).
The hosted product's current emphasis layers Experts (specialist agents such as an AI SDR or SEO writer) and Otto chat on top of those surfaces, with workflow runs pay-as-you-go behind them.
The stack is TypeScript and Python under the `autogpt_platform` directory, deployable on their cloud at platform.agpt.co or self-hosted from the repo.
The old classic agent, Forge, and the AG Benchmark remain in the repo under MIT, but the platform is where development happens.
It positions itself as "AI agents that finish the work", with file-aware agents, scheduled and event-based triggers, and an integration block library.

## Status

**Active.**
Pushed 2026-12-31 (repo-level, as of 2026-12-31).
Latest release autogpt-platform-beta-v0.12.30, published 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Significant-Gravitas/AutoGPT&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Significant-Gravitas/AutoGPT&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Significant-Gravitas/AutoGPT&type=date&legend=top-left" />
</picture>

## Strengths

- **It is the rare zombie-brand resurrection that actually shipped**: the same repo now runs a maintained platform with a real release cadence rather than a frozen meme.
- The block-based builder plus chat-based creation covers both the control-hungry and the conversation-first users in one product.
- Scheduling, triggers, and run visibility are first-class, which is what separates an agent platform from a demo.
- Self-hosting is real and documented, so the Polyform Shield license does not lock out internal deployments.

## Cautions

- **The name is now false advertising in both directions**: people who remember AutoGPT 2023 expect an autonomous loop, and people who want an MIT platform will find Polyform Shield instead.
- The 2023 heritage invites the old critique, and the "Auto-GPT Unmasked" thread's production-pitfall skepticism still reads correctly today: hype compounds faster than reliability.
- Platform folder under Polyform Shield means a competitor cannot build on it, which limits community forks of the part that matters.
- A Team plan listed as "coming soon" with contact-sales pricing signals an enterprise motion still under construction.

## Pricing

Hosted plans restructured around monthly billing as of 2026-10-11: Pro at $50.00 per month (1x usage, 7-day free trial) and Max at $320.00 per month (8.5x usage), with a yearly toggle saving 15 percent (the annual-effective rates return to $42.50 and $272.00).
The billing model now reads: the subscription covers Otto and Expert chat, while workflow runs are pay-as-you-go through the credit wallet on every plan, with a per-Expert spending cap.
A Team plan is contact-sales and marked coming soon; self-hosting the platform is free under the licenses above.
An instant demo with no signup is offered.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-27 | Pro / Max | Baseline recorded: $42.50 / $272.00 per month billed annually | https://agpt.co/pricing |
| 2026-10-11 | Pro / Max | Monthly billing now leads at $50.00 / $320.00; yearly billing (15 percent off, $42.50 / $272.00 effective) became the toggle; subscription reframed as covering Otto and Expert chat with workflow runs pay-as-you-go | https://agpt.co/pricing |

## Compared to

- [LobeHub](../lobehub/index.md): the other hosted agent-operations platform; LobeHub grew out of a chat client toward scheduling, AutoGPT grew out of an autonomous loop toward structure, and they will meet in the middle.
- [Vibe Kanban](../vibe-kanban/index.md): choose it for developer-centric parallel coding agents; choose AutoGPT for non-coding business workflows with schedules and triggers.
- [Omnara](../omnara/index.md): the open control plane that supervises agents you already run, where AutoGPT wants to own the whole build-and-run loop.

## Bottom line

Recommended for teams that want hosted, scheduled, observable agent workflows and accept a source-available license for the platform.
Not for developers who need an OSI-licensed foundation to build a product on, and not for anyone expecting the 2023 autonomous experience.
My disagreeable claim: the 187k stars are a liability now, because they attract nostalgia traffic the product cannot serve and bury the platform it became.

## Changes

- 2026-09-27 - Created when the owner's GitHub-stars scan surfaced it.
- 2026-09-30 - Recorded beta v0.8.2 (September 30, AutoPilot action gating modes) as the new latest release and refreshed star and push counts.
- 2026-10-07 - Added the Significant-Gravitas/AutoGPT star history chart to the Status section.
- 2026-10-08 - Recorded platform beta v0.8.3 (October 8) and the star count as of 2026-10-08.
- 2026-10-11 - Recorded the hosted-pricing restructure: monthly billing now leads at $50 and $320 per month, yearly (15 percent off, $42.50 and $272 effective) became the toggle, and the subscription covers Otto and Expert chat while workflow runs are pay-as-you-go.
- 2026-10-27 - Re-verified in rotation: all cited sources re-fetched and live (repo API, README, license, releases, pricing, docs, blog post, both HN threads); the push date refreshed to 2026-10-27, platform beta v0.9.0 still the newest tag.
- 2026-11-04 - Re-verified in rotation: all cited sources re-fetched and live (repo API, README, license, releases, pricing, docs, blog post, both HN threads); recorded platform beta v0.11.0 (November 4) as the newest tag, and noted the hosted product's current Experts-plus-Otto emphasis atop the four surfaces; pricing tiers unchanged since the October restructure.
- 2026-11-06 - Volatile refresh: Recorded the platform beta advancing to v0.11.1 (2026-11-06).
- 2026-11-14 - Re-verified in rotation: every cited URL re-fetched and live (repo API, README, license, releases, pricing, docs, blog post, both HN threads); v0.11.2 still the newest tag, the hosted pricing tiers re-fetched unchanged at $50 and $320 monthly, the push date refreshed to 2026-11-14.
- 2026-11-16 - Recorded the platform beta advancing to v0.11.3 (2026-11-15, privately reported security fixes with advisories pending).
- 2026-11-21 - Volatile refresh: Recorded the platform beta advancing to v0.12.0 (2026-11-19, breaking `TRUST_X_FORWARDED_FOR` removal in favor of `TRUSTED_PROXIES`).
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); recorded the platform beta advancing to v0.12.1 (2026-11-26, sign-in connecting email, files, and calendar for Otto).
- 2026-12-03 - Volatile refresh: recorded the platform beta advancing to v0.12.2 (2026-12-02, Otto driving the desktop browser and the Local PC companion installers).
- 2026-12-10 - Volatile refresh: recorded the platform beta advancing to v0.12.3 (2026-12-09, more model and block options with the AI Text Generator reading images and PDFs).
- 2026-12-17 - Recorded the platform beta advancing to v0.12.4 (2026-12-16) past v0.12.3 (2026-12-09).
- 2026-12-20 - Volatile re-verification: every cited URL re-fetched and live (repo API, README, LICENSE, releases, pricing, docs, blog post, both HN threads); the platform beta head stands at v0.12.4 (2026-12-16), the push readings restated (default branch 2026-12-18, repository timestamp 2026-12-20), and the hosted pricing re-read unchanged at $50 and $320 monthly with Team still coming soon (the Team and Max sections read through the Chromium session after the scripted fetch returned them unreadable).
- 2026-12-22 - Volatile refresh: recorded the platform beta at v0.12.6 (2026-12-21).
- 2026-12-23 - Volatile refresh: recorded the platform beta at v0.12.9 (2026-12-23) past v0.12.7 (2026-12-22) and v0.12.8 (2026-12-23).
- 2026-12-25 - Volatile refresh: recorded autogpt-platform-beta-v0.12.20 (2026-12-25) as the platform beta head with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-26 - Volatile refresh: recorded autogpt-platform-beta-v0.12.24 (2026-12-26) as the platform beta head past v0.12.23 (2026-12-25) (GitHub API).
- 2026-12-28 - Volatile refresh: recorded autogpt-platform-beta-v0.12.27 (2026-12-28) as the platform beta head (GitHub releases feed).
- 2026-12-31 - Recorded the platform beta head moving to v0.12.30 (2026-12-31) (GitHub releases feed).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [LobeHub](../lobehub/index.md) - the hosted rival converging on the same agent-operations pitch
- [Vibe Kanban](../vibe-kanban/index.md) - the developer-side counterpart for parallel agent work
- [Omnara](../omnara/index.md) - the supervise-what-you-run alternative to owning the loop
- [Assistant runtimes](../../assistant-runtimes/_index.md) - the self-hosted platform category this sits beside

## References

- https://api.github.com/repos/Significant-Gravitas/AutoGPT - GitHub API (200): 187,582 stars, pushed 2026-09-27, Python, created 2023-03-16 (as of 2026-09-27)
- https://raw.githubusercontent.com/Significant-Gravitas/AutoGPT/master/README.md - four surfaces (AutoPilot, Agents, Marketplace, Build), platform pitch (200)
- https://raw.githubusercontent.com/Significant-Gravitas/AutoGPT/master/LICENSE - Polyform Shield for autogpt_platform, MIT for the rest (200) <!-- preflight-license: unknown -->
- https://github.com/Significant-Gravitas/AutoGPT/releases - platform beta releases (200): autogpt-platform-beta-v0.12.30 published 2026-12-31
- https://agpt.co/pricing - Pro $42.50 and Max $272.00 per month billed annually, Team coming soon (200, 2026-09-27)
- https://docs.agpt.co - AutoGPT Platform documentation (200)
- https://agpt.co/blog/introducing-the-autogpt-platform - the platform introduction post the LICENSE points to (200)
- https://hn.algolia.com/api/v1/items/35413054 - launch thread (200): 153 points, 174 comments, 2023-04-02
- https://hn.algolia.com/api/v1/items/35562821 - "Auto-GPT Unmasked: The Hype and Hard Truths of Its Production Pitfalls" (200): 90 points, 2023-04-13 (critical source)
