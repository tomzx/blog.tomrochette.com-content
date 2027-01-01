---
title: cmux
created: 2026-08-24
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, orchestration, terminal, parallel-agents, macos]
readability: 3
audience_notes: >
  macOS engineers running several CLI coding agents who lose track of which terminal needs attention.
  Assumes you know what a terminal multiplexer is and what GPL-3.0 implies for your employer.
---

cmux is Manaflow's open-source macOS terminal built on libghostty for running many coding agents in parallel, with vertical tabs, workspaces, notification rings, and an open-core cloud tier.

**cmux's real product is attention routing, not multiplexing, and its real business is cloud execution: the terminal is the free, GPL-3.0 funnel, and the subscription is where the company actually lives.**

## What it is

**A native macOS terminal (built on libghostty, not an Electron app and not a Ghostty fork) whose features target the many-agents-at-once workflow**: vertical and horizontal tabs, workspaces, split panes, notification rings around panes that need you, a notification panel that jumps to the most recent unread agent, and an in-app browser with a scriptable API ported from agent-browser.
It is programmable through a socket API and a `cmux notify` CLI, ships local session history, and runs Claude Code, Codex, Gemini, and any CLI agent on your own keys.
A paid subscription (Pro or Max) adds Cloud VM agents and the iOS app; the CodeRouter pitch that was on the pricing page in August has since disappeared from it.
The LICENSE splits the tree: GPL-3.0-or-later for the project's material, with six server-side directories (web/, workers/ci-artifacts/, workers/iroh-v2/, workers/presence/, services/iroh-relay-minter/, and cmux-tui/relays/cloudflare-do/) instead under BUSL-1.1, which requires a commercial license from Manaflow for production use, including self-hosting (LICENSE file, read 2026-11-29).

## Status

**Active and remarkably fast.**
About 28.2k stars and 2.5k forks as of 2026-10-15, created January 28, 2026, with pushes and the commit-hash `cmux-app-ffi` build tags still landing daily as of 2026-11-29, joined since 2026-11-16 by a new `cmux-rd` prerelease line (a GPL-3.0-or-later remote-desktop binary, v0.2.6 on 2026-11-17) (the stable semver line's newest tag is v0.65.2.2, 2026-10-27, GitHub API, as of 2026-11-29).

As of 2026-12-19 the tags API reads v2.0.0, v1.38.1, v1.38.0, v1.37.0, v1.36.0, and v1.35.0 standing past the v0.65.2.2 semver head with none published as a release, bare tag cuts beside the daily `cmux-app-ffi` prerelease builds (newest 2026-12-19) (GitHub API).

As of 2027-01-01 the releases feed tops with cmux-mobile-ffi commit-hash build tags (2026-12-30) beside the cmux-app-ffi line, the tags API still reading v2.0.0 and v1.38.x unpublished past the v0.65.2.2 semver head, and the default branch pushed 2026-12-30 (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=manaflow-ai/cmux&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=manaflow-ai/cmux&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=manaflow-ai/cmux&type=date&legend=top-left" />
</picture>

The launch thread counted 18 releases in two days; the public changelog still tops out at v0.64.25 (2026-09-17) as of 2026-10-06, while the GitHub release line has moved to v0.65.2.2 (2026-10-27, bare patch releases after v0.65.2 on 2026-10-16 and v0.65.1 on 2026-10-12, the repair patch that fixed a window crash loop and Cloud port and team regressions after v0.65.0 on 2026-10-05), with a nightly channel alongside the release line.
Three contributors dominate the history (about 5.2k, 3.8k, and 1.2k contributions), so this is a small funded team (Manaflow, Inc.) moving very quickly, not a broad community.

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) (GitHub API).

## Strengths

- **Notification rings and the unread panel solve the actual pain of parallel agents**, knowing which terminal is waiting for you, better than any tmux setup.
- libghostty makes it a real native terminal with real performance, and the maintainer is responsive (launch-thread bugs fixed within releases).
- The scriptable socket API and notify CLI mean agents themselves can drive it, and third parties already teach Claude Code to do exactly that.
- The free tier is the full terminal: every CLI agent, BYOK, notifications, browser panels, no metering.

## Cautions

- **macOS only**, and the client is GPL-3.0-or-later (which GitHub labels "Other"), so copyleft-policy teams should check before adoption.
- Open-core: cloud execution sits behind Pro at $50/month (with a $200/month Max tier for bigger VMs), so the roadmap's center of gravity is the subscription, not the terminal.
- The pace is a risk profile: 0.x versions, a nightly channel, and a launch-era bug list mean churn.
- An August 2026 thread reports whole-app freezes of 2-10 seconds with SSH sessions open, so remote-heavy workflows should test first.
- **Name collisions are everywhere**: craigsc/cmux ("tmux for Claude Code", MIT, about 604 stars), a separate October 2025 Show HN "Cmux, Coding Agent Multiplexer" GUI, and an unrelated Go connection multiplexer; search carefully before citing.

## Pricing

Free $0: the full terminal, any CLI agent BYOK, notifications, browser panels, socket API, local history.
Plus $15/month is the entry cloud tier: one saved VM total including paused machines, 2-8 vCPU, 4-16 GiB RAM, and 16-128 GiB disk, with no monthly hour cap, as of 2026-11-12 (the tier was absent from the recorded plan table through the 2026-11-06 check).
Pro $50/month: cloud agents on isolated VMs, up to 5 Cloud VMs sharing 20 vCPUs and 40 GB RAM per user, plus unlimited workspaces, the iOS app, and email support, as of 2026-10-06.
Max $200/month raises the shared pool to 80 vCPUs and 160 GB RAM across up to 5 Cloud VMs, as of 2026-10-06.
Team $60/user/month gives each user the Pro allowance (5 VMs, 20 vCPUs and 40 GB RAM shared) plus centralized billing and priority support; Enterprise adds self-hosted, even air-gapped, cloud execution, SSO/SAML, audit logs, custom VM limits, and SOC 2 with an SLA, as of 2026-10-06.
The dollar tiers are unchanged since 2026-09-18, but the cloud packaging has now moved three times in three weeks: the shared pools of up to 50 VMs gave way to per-user counts with per-VM resource caps on 2026-10-04, and on 2026-10-06 the per-VM caps gave way to shared pools again (Pro and Team 20 vCPUs/40 GB, Max 80 vCPUs/160 GB across up to 5 Cloud VMs, "your VMs draw from one pool"), while the FAQ still describes Cloud VMs as persistent rather than cattle.
Yearly billing returned by 2026-10-11: Pro at $480/yr ($40/mo effective) and Max at $1,920/yr ($160/mo effective), with the monthly rates still $50 and $200.
The plan table observed 2026-10-12 also differentiates the tiers by largest single VM again inside the shared pools: a Pro or Team VM caps at 16 GB RAM / 8 vCPU (the 24 GB / 12 vCPU and 32 GB / 16 vCPU sizes require Max), while Max runs up to 64 GB RAM / 32 vCPU on one VM, so "one large VM or five small ones" now has a tier ceiling per size.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-05 | Pro | Shared-pool cloud VM resources, with totals differing from later descriptions. | [cmux.com/pricing](https://cmux.com/pricing) |
| 2026-09-09 | Pro | Listed per-VM resources with a 256 GB disk ceiling. | [cmux.com/pricing](https://cmux.com/pricing) |
| 2026-09-10 | Pro | Returned to shared-pool phrasing (up to 50 VMs sharing 24 GB RAM and 6 vCPUs). | [cmux.com/pricing](https://cmux.com/pricing) |
| 2026-09-16 | Pro | Priced $50/mo, or $40 billed yearly. | [cmux.com/pricing](https://cmux.com/pricing) |
| 2026-09-18 | All tiers | Yearly rate removed: Pro $50/mo monthly only; Max $200/mo adds 32 or 64 GB machines on 16 vCPUs; Team $60/user/mo; Free $0. | [cmux.com/pricing](https://cmux.com/pricing) |
| 2026-09-27 | Max | At $200/mo unchanged, the per-machine resources (32 or 64 GB VMs) were replaced by a shared pool of 64 GB RAM and 16 vCPUs across up to 50 Cloud VMs. | [cmux.com/pricing](https://cmux.com/pricing) |
| 2026-10-04 | Pro, Max, Team | Cloud packaging restructured at unchanged dollar tiers: up to 5 Cloud VMs per user with per-VM caps (Pro 4 vCPUs/8 GB, Max 16 vCPUs/32 GB, Team same as Pro) replaced the shared pools of up to 50 VMs (Pro 24 GB RAM/6 vCPUs, Max 64 GB/16 vCPUs). | [cmux.com/pricing](https://cmux.com/pricing) |
| 2026-10-06 | Pro, Max, Team | Cloud packaging moved again at unchanged dollar tiers: the per-VM caps were replaced by shared pools (Pro and Team: up to 5 Cloud VMs sharing 20 vCPUs and 40 GB RAM; Max: up to 5 Cloud VMs sharing 80 vCPUs and 160 GB RAM). | [cmux.com/pricing](https://cmux.com/pricing) |
| 2026-10-11 | Pro, Max | Yearly billing returned: Pro $480/yr ($40/mo effective) and Max $1,920/yr ($160/mo effective); monthly rates unchanged at $50 and $200. | [cmux.com/pricing](https://cmux.com/pricing) |
| 2026-11-12 | Plus | A new entry cloud tier appeared at $15/mo between Free and Pro: one saved VM total including paused machines, 2-8 vCPU, 4-16 GiB RAM, 16-128 GiB disk, no monthly hour cap; the pricing page now also serves from [cmux.dev/pricing](https://cmux.dev/pricing). | [cmux.dev/pricing](https://cmux.dev/pricing) |

## Compared to

- [dmux](../dmux/index.md): tmux-based and cross-platform; pick dmux off macOS, cmux for notifications.
- [Claude Squad](../claude-squad/index.md): free AGPL tmux manager; lighter, rougher, no cloud ambitions.
- [Vibe Kanban](../vibe-kanban/index.md): kanban abstraction over agents versus staying in the terminal metaphor.

## Bottom line

**Recommended for macOS engineers whose bottleneck is attention across many CLI agent sessions and who want that solved in a real terminal.**
Not for Linux or Windows users, copyleft-restricted shops, or anyone who needs a stable 1.0 interface.

## Changes

- 2026-08-24 - Created in the Orchestration category after an owner request, covering manaflow-ai/cmux and disambiguating two same-named products.
- 2026-09-02 - Pricing packaging changed, CodeRouter removed and unlimited active cloud VMs added.
- 2026-09-04 - Cloud VM disk cap cut from 200GB to 32GB.
- 2026-09-05 - Pricing restructured again to a shared pool (5 vCPU, 20 GB, 200 GB) with VMs starting at 8 GB/32 GB.
- 2026-09-06 - Pricing page dropped the shared-pool cloud spec for per-VM resources with a 256 GB disk ceiling.
- 2026-09-10 - Pricing page reverted to shared-pool phrasing (24 GB RAM, 6 vCPU shared).
- 2026-09-18 - Pricing page moved to monthly-only billing and added a $200/month Max tier with up to 64 GB RAM per Cloud VM.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-27 - Max tier packaging moved from per-machine resources to a shared 64 GB RAM and 16 vCPU pool across up to 50 Cloud VMs at the same $200/mo.
- 2026-10-04 - Cloud packaging moved again: 5 Cloud VMs per user with per-VM resource caps (Pro 4 vCPUs/8 GB, Max 16 vCPUs/32 GB, Team same as Pro) replaced the shared 50-VM pools at unchanged dollar tiers, and I corrected the front matter date, which a prior run had left at 2026-09-27 after refreshing numbers.
- 2026-10-06 - Cloud packaging moved a third time in three weeks: the per-VM caps were replaced by shared pools (Pro and Team 20 vCPUs/40 GB, Max 80 vCPUs/160 GB, still 5 Cloud VMs) at unchanged dollar tiers, recorded with a Price history row, and the status line now separates the lagging public changelog from the GitHub release line at v0.65.0.
- 2026-10-07 - Added the manaflow-ai/cmux star history chart to the Status section.
- 2026-10-11 - Recorded yearly billing returning: Pro $480/yr ($40/mo effective) and Max $1,920/yr ($160/mo effective), monthly rates unchanged.
- 2026-10-12 - Recorded the plan table's per-VM size ceilings inside the shared pools (Pro largest VM 16 GB/8 vCPU, Max up to 64 GB/32 vCPU) observed on the pricing page, dollar tiers unchanged.
- 2026-10-13 - Recorded v0.65.1 (2026-10-12, the window crash-loop and Cloud port regression repair) on the GitHub release line.
- 2026-10-29 - Re-verified in rotation: every cited URL re-fetched and live, the pricing page re-checked unchanged against the recorded tiers, and the release line confirmed at v0.65.2.2 (2026-10-27) with pushes through 2026-10-29.
- 2026-11-06 - Re-verified in rotation: every cited URL re-fetched and live, the pricing page unchanged at the recorded tiers (Pro $50, Max $200, Team $60/user, yearly options intact), release line still v0.65.2.2 with pushes through 2026-11-06.
- 2026-11-12 - Recorded the new Plus cloud tier ($15/mo, one saved VM, 2-8 vCPU, 4-16 GiB RAM) between Free and Pro, and the stable semver release line's stop at v0.65.2.2 (2026-10-27) beside the still-daily commit-hash build tags.
- 2026-11-17 - Rotation re-verification (every cited URL re-fetched live: repo, both pricing pages with cmux.dev/pricing now 301ing to cmux.com/pricing at the unchanged tiers, the zen post, the launch thread, the bounds.dev account, the SSH-freeze thread, the other cmux); recorded the new `cmux-rd` prerelease line (2026-11-16 onward) and the stable line still stopped at v0.65.2.2.
- 2026-11-29 - Stated the license terms from the LICENSE file (GPL-3.0-or-later project material, BUSL-1.1 server directories requiring a commercial license from Manaflow for production use including self-hosting), resolving the preflight unknown-license finding.

- 2026-12-12 - Rotation re-verified: every cited URL re-fetched live (the bounds.dev review 200, the repo API behind the shared unauthenticated limit re-read through gh api); releases/latest still answers v0.65.2.2 (2026-10-27) as the semver head with the ffi tag train continuing past it (pushed 2026-12-12), no factual drift.
- 2026-12-20 - Rotation re-verified: every cited URL re-fetched and live; the `cmux-app-ffi` commit-hash prerelease builds continue daily (newest 2026-12-20) with the v2.0.0 and v1.38.x bare tags still standing unpublished past the v0.65.2.2 semver head (GitHub API).
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the orchestration layer this note belongs to
- [Managing Many Concurrent LLM Agent Sessions](../../../managing-many-llm-agent-sessions/index.md) - the supervision problem the notification panel exists for
- [dmux](../dmux/index.md) - the terminal-native cross-platform alternative
- [Claude Squad](../claude-squad/index.md) - the free minimal neighbor

## References

- https://github.com/manaflow-ai/cmux - source, license statement, repository scale, as of 2026-10-04 <!-- preflight-license: unknown -->
- https://cmux.com/pricing - tiers, the Max tier, shared-pool cloud VM specs and their churn, the 2026-10-06 shared-pool move (20/40 and 80/160 vCPU/RAM across 5 VMs), CodeRouter removal, re-verified 2026-10-06
- https://cmux.dev/pricing - the pricing page's new home, the Plus $15/mo tier (one saved VM, 2-8 vCPU, 4-16 GiB RAM, 16-128 GiB disk), and the unchanged Pro, Max, and Team tiers, as of 2026-11-12 (now a 301 to cmux.com/pricing, where the same tiers sit, re-followed 2026-11-17)
- https://cmux.com/blog/zen-of-cmux - the project's own design philosophy
- https://news.ycombinator.com/item?id=47079718 - the February 2026 launch thread with author Q&A
- https://www.bounds.dev/posts/teaching-claude-code-to-drive-cmux/ - third-party account of agents driving cmux programmatically
- https://news.ycombinator.com/item?id=49285938 - the August 2026 SSH freeze report
- https://github.com/craigsc/cmux - the other cmux, for disambiguation
