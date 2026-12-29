---
title: Trae
created: 2026-08-24
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, surfaces, ai-editors, bytedance, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers weighing a cheap, capable AI IDE against the data-flow questions of a ByteDance product.
  Assumes you know what telemetry is and what a cloud agent task costs elsewhere.
---

Trae is ByteDance's AI IDE, a closed-source VS Code fork with SOLO agent mode and TraeWork cloud tasks, priced from free to $200/month.

**Trae's September 2026 repricing roughly doubled every paid tier and erased the price edge that justified the telemetry trade, so the decision is now purely about whether your code can live inside that trade.**

## What it is

**A VS Code fork with an agent stack**: SOLO mode runs autonomous multi-step work, TraeWork runs concurrent cloud tasks (2 on the free tier up to 20 on Ultra), and autocomplete is unlimited on every paid tier.
An associated open-source project, trae-agent (MIT, about 12k stars), provides ByteDance's general-purpose agent framework separately from the IDE itself.
Enterprise sales run through BytePlus, ByteDance's enterprise arm.

## Status

**Active.**
Launched January 2025, shipping continuously since, with a free tier plus a three-run paid ladder after the September 2026 repricing and enterprise availability via BytePlus, as of 2026-10-11 (re-verified, unchanged).
The open-source sidecar went quiet: trae-agent's last commit landed February 5, 2026, with no tagged release ever published, as of 2026-10-19 (12,143 stars).
The July 2025 telemetry analysis thread kept it in the discussion, not always favorably.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=bytedance/trae-agent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=bytedance/trae-agent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=bytedance/trae-agent&type=date&legend=top-left" />
</picture>

## Strengths

- **The post-reprice ladder still meters usage dollars equal to the subscription fee**: Pro at $20/month includes $20 of usage, unlimited autocomplete, and 10 concurrent cloud tasks, with 15 tasks at Pro+ and 20 plus model early access at Ultra.
- SOLO mode and TraeWork cloud tasks remain the differentiators, and concurrency is gated by tier (10 on Pro, 15 on Pro+, 20 on Ultra) rather than by a new product wall.
- The separate trae-agent framework is open source under MIT, but its February 2026 stall means it is a snapshot, not a maintained dependency.
- The free tier still includes 5,000 completions a month and 2 concurrent cloud tasks, so the trial remains real.

## Cautions

- **A 954-point independent analysis of Trae's performance and telemetry is the required pre-adoption reading**, and its existence tells you the community's trust question was serious enough to instrument the editor.
- Closed-source fork of an open editor, from a vendor whose data practices are the explicit concern of that analysis.
- Usage is metered in "Basic usage" dollars with model-dependent burn, a second meter to watch on top of the subscription.
- Enterprise path via BytePlus adds procurement friction outside ByteDance's existing footprint.

## Pricing

Free: limited usage with limited autocomplete, Auto mode only; the 5,000-autocompletions-a-month and 2-concurrent-cloud-tasks figures, absent from the 2026-12-07 and 2026-12-11 fetches, are back in the page's Compare Plans table on the 2026-12-16 re-fetch.
Pro $20/month ($20 usage, unlimited autocomplete, 10 tasks), Pro+ $60/month ($60 usage, 15 tasks), Ultra $200/month ($200 usage, 20 tasks, model early access), as of 2026-10-11 (re-verified, unchanged).
A September 2026 repricing roughly doubled every paid tier and dropped the $3 Lite tier; as of 2026-09-16 the ladder was Lite $3 ($5 usage), Pro $10 ($20 usage, 10 tasks), Pro+ $30, Ultra $100.
Annual billing prices the same three paid tiers at $16.67, $50, and $166.67 a month (about $200, $600, and $2,000 a year), read 2026-12-17.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-16 | All tiers | Prior ladder: Lite $3 ($5 usage), Pro $10 ($20 usage, 10 tasks), Pro+ $30, Ultra $100. | [trae.ai/pricing](https://www.trae.ai/pricing) |
| 2026-09-18 | All tiers | September 2026 repricing roughly doubled every paid tier and dropped Lite: Pro $20 ($20 usage, 10 tasks), Pro+ $60 ($60 usage, 15 tasks), Ultra $200 ($200 usage, 20 tasks). | [trae.ai/pricing](https://www.trae.ai/pricing) |

## Compared to

- [Cursor](../cursor/index.md): the direct rival at matching tier prices since the reprice; pick Cursor for ecosystem and trust surface, Trae only where the telemetry question is settled.
- [Kiro](../kiro/index.md): both meter usage; Kiro brings specs and AWS gravity, Trae brings a plain VS Code fork without the spec ceremony.
- [Void](../void/index.md): the open-source fork route when trust rules out both.

## Bottom line

**Recommended for cost-tolerant work on code where the telemetry question is settled.**
Not for proprietary or regulated codebases, full stop.

## Changes

- 2026-08-24 - Created in the owner-requested Surfaces expansion, recording the ByteDance tiers, SOLO mode, and the telemetry analysis.
- 2026-08-25 - Recorded the trae-agent stall (last commit February 2026, no tagged release) and reframed the sidecar as a snapshot.
- 2026-09-18 - Recorded the September 2026 repricing: the $3 Lite tier is gone and paid tiers doubled (Pro $10 to $20, Pro+ $30 to $60, Ultra $100 to $200), with usage dollars raised to match.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-27 - Re-confirmed the $20/$60/$200 ladder and the trae-agent stall; unchanged.
- 2026-10-07 - Added the bytedance/trae-agent star history chart to the Status section.
- 2026-10-19 - Rotation re-verification, all cited URLs re-fetched live: the $20/$60/$200 ladder, the free tier's 5,000 completions and 2 concurrent tasks, and the trae-agent stall (last push February 5, 2026) stand unchanged.
- 2026-10-31 - Rotation re-verification, all cited URLs re-fetched live: the pricing page re-fetched with the ladder, the 5,000 free completions, the 2 free cloud tasks, and the BytePlus enterprise path all standing unchanged, the trae-agent repository still stalled at its February 5, 2026 push with no tagged release, and both HN threads live.
- 2026-11-07 - Rotation re-verification, all cited URLs re-fetched live: the pricing page re-fetched with the $20/$60/$200 ladder, the 5,000 free completions, the 2 free cloud tasks, and the BytePlus enterprise path all standing unchanged, the trae-agent repository still stalled at its February 5, 2026 push with no tagged release (12.2k stars displayed, the note's baseline untouched), and both HN threads live (954 points and 85 points).
- 2026-11-15 - Rotation re-verification, all cited URLs re-fetched live: the pricing page re-fetched with the $20/$60/$200 ladder, the 5,000 free completions, the 2 free cloud tasks, and the BytePlus enterprise path all standing unchanged, the trae-agent repository still stalled at its February 5, 2026 push with no tagged release, and both HN threads live (954 points and 85 points).
- 2026-11-21 - Rotation re-verification, all cited URLs re-fetched live: the pricing page re-fetched with the $20/$60/$200 ladder, the 5,000 free completions, the 2 free cloud tasks, and the BytePlus enterprise path all standing unchanged, the trae-agent repository still stalled at its February 5, 2026 push with no tagged release ever published, and both HN threads live (954 points and 85 points).
- 2026-12-07 - Rotation re-verification, all cited URLs re-fetched live: the pricing page re-fetched with the $20/$60/$200 ladder and the BytePlus enterprise path standing unchanged while the free tier reads Auto mode only, limited usage, and limited autocomplete with its 5,000-completion and 2-cloud-task figures absent from this fetch, the trae-agent repository still stalled at its February 5, 2026 push with no tagged release ever published, and both HN threads live (954 points and 85 points); the Pricing line carries the figures with their last verified date.
- 2026-12-11 - Rotation re-verification, all cited URLs re-fetched live: the pricing page re-fetched with the $20/$60/$200 ladder and the BytePlus enterprise path standing unchanged while the free tier still reads Auto mode only, limited usage, and limited autocomplete with the 5,000-completion and 2-cloud-task figures absent again from this fetch, the trae-agent repository still stalled at its February 5, 2026 push with no tagged release ever published, and both HN threads live (954 points and 85 points).
- 2026-12-16 - Rotation re-verification, all cited URLs re-fetched live: the pricing page's Compare Plans table is back, the 5,000-completion and 2-cloud-task figures visible again after two fetches without them, with the tier ladder and usage dollars unchanged, the trae-agent repository still stalled at its February 5, 2026 push with no tagged release ever published, and both HN threads live (954 points and 85 points).
- 2026-12-17 - Rotation re-verification, all cited URLs re-fetched live: the pricing page re-fetched with the Compare Plans table present and the free tier's 5,000-completion figure back in the page data (rendered without the comma this fetch) beside the unchanged $20/$60/$200 ladder, and annual billing exposed at $16.67, $50, and $166.67 a month for Pro, Pro+, and Ultra, the trae-agent repository still stalled at its February 5, 2026 push with no tagged release ever published, and both HN threads live (954 points and 85 points).

- 2026-12-22 - Rotation re-verification, cited URLs re-fetched live: the pricing page re-read with the monthly ladder unchanged (Free Auto-mode-only with limited usage and limited autocomplete, Pro $20 with 10 concurrent cloud tasks, Pro+ $60 with 15, Ultra $200 with 20 and model early access), and the dormant trae-agent record standing with no commit since February 5, 2026.

- 2026-12-29 - Rotation re-verification, cited URLs re-fetched live: the pricing page re-read with the monthly ladder unchanged (Free Auto mode only with limited usage and limited autocomplete, Pro $20 with $20 usage and 10 concurrent cloud tasks, Pro+ $60 with 15, Ultra $200 with 20 and model early access) and the Compare Plans table present with the 5,000-completions and 2-cloud-task free-tier figures back in it, and the dormant trae-agent record standing with no commit since February 5, 2026 and no tagged release ever published.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the surface layer this note belongs to
- [ai-tools-i-have-used](../../../ai-tools-i-have-used/index.md) - how fast cheap-editor bets rotate
- [Cursor](../cursor/index.md) - the priced-up comparison

## References

- https://www.trae.ai/ - product and download entry point, re-fetched 2026-11-15, re-fetched again 2026-11-21 (the page now also surfaces TRAE Web)
- https://www.trae.ai/pricing - tiers, usage dollars, cloud task concurrency, as of 2026-10-11, re-verified 2026-11-15 unchanged, re-verified again 2026-11-21 unchanged, re-verified once more 2026-12-11 unchanged, re-fetched 2026-12-16 with the Compare Plans table back (Autocompletion 5,000/month on Free, 2 concurrent cloud tasks, the $20/$60/$200 usage ladder unchanged)
- https://github.com/bytedance/trae-agent - the MIT-licensed agent framework, last commit February 5, 2026, 12,143 stars as of 2026-10-16, re-fetched 2026-11-15 (still stalled, no tagged release), re-fetched again 2026-11-21 unchanged, re-fetched once more 2026-12-11 (still stalled)
- https://news.ycombinator.com/item?id=44703164 - the independent performance and telemetry analysis, re-fetched 2026-11-21 (954 points), re-fetched again 2026-12-11 (954 points)
- https://news.ycombinator.com/item?id=42811502 - the January 2025 launch thread, re-fetched 2026-11-21 (85 points), re-fetched again 2026-12-11 (85 points)
