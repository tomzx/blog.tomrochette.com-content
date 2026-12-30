---
title: Amp
created: 2026-08-22
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, remote-execution, developer-tools]
readability: 3
audience_notes: >
  Engineers delegating long-running tasks to agents that keep working after the laptop closes.
  Assumes you have run a terminal agent and understand metered usage billing.

---

Amp is the coding agent from Amp Frontier Corporation ([spun out of Sourcegraph on December 2, 2025](https://ampcode.com/news/amp-frontier-corporation)): a CLI plus web and phone surfaces, with threads that run on remote machines called orbs.

**Amp's orbs are the most direct answer in the field to "the agent should keep working when I close my laptop", and the product is priced exactly like something that believes its own value.**

## What it is

The `amp` CLI runs the agent loop locally; threads can be handed to **orbs, remote machines that keep executing after you disconnect**, and picked up from any device.
A per-thread model selector replaced the Dial's four modes on November 12, 2026: you pick the model and its effort per thread, can switch both mid-thread, and each row shows who bills you (your Claude or ChatGPT subscription, your key, or Amp credits), with Staff Pick (Claude Opus 5.5 as of the switch) starting new threads by default.
The oracle remains the second-opinion model, the librarian the cross-repository GitHub search, with subagents, schedules the agent sets itself, and spaces as a coordinating layer where one agent spawns and organizes the rest, plus a plugin system that can gate tool calls.
AGENTS.md is the guidance convention, and a linked ChatGPT subscription can supply GPT-5.6 usage.

## Status

**Active and independent.**
Amp was built inside Sourcegraph, was made free in October 2025, launched subscriptions, and spun out as a profitable separate company in December 2025 with a twenty-person founding team.
Shipping cadence in August and September 2026 is weekly (voice control via Puck and an iOS and macOS app in late August, a desktop orb client and Fable 5.1 powering ultra in early September, a customizable Dial and sooner steering on September 8-10, runners that serve many directories on September 17, runner-created worktrees and workspace-shared runners on September 22-24, and the Mac app acting as a runner on September 24, as of 2026-09-26).
On September 13, 2026 the [Free Agent announcement](https://ampcode.com/news/free-agent) made Amp free to use with your own compute, subscriptions, or keys, removed BYOK token fees for everyone outside Enterprise, and opened early access to nine more BYOK providers (OpenRouter, Bedrock, Google Cloud Agent Platform, Azure Foundry, Vercel AI Gateway, Cloudflare AI Gateway, Ollama Cloud, OpenCode Go, custom endpoints).
The cadence ran through September's end and into October: Opus 5.5 took over the medium setting on September 28, Plaid Speed claimed 6x faster inference for GPT-6 Astra on September 29, multiple separate Puck conversations arrived on October 6, and on October 10 the Use Your Claude Plan announcement (its page answers 404 as of 2026-12-01) made Claude Pro and Max plans usable in Amp for everyone at no extra cost, a mode that runs the Claude Agent SDK under the hood rather than Amp's own agent, a capability the [pricing page](https://ampcode.com/pricing/) still lists in its plan rows as "Use your ChatGPT, Claude & other subs" (fetched 2026-12-01) ([news index](https://ampcode.com/news)), the newest items as of 2026-10-10, with the pricing page re-verified unchanged on 2026-10-11.
October's train has kept running since: Amp now follows up on your GitHub pull requests and orders files intelligently for faster reviews (both October 12), Puck works in other agents via MCP (October 13), a runner's macOS desktop is visible and usable from your session (October 16), issues can be mentioned or assigned to Amp in Linear and it works them in a thread (October 19), and the featured October 22 [Self-Hosted Orbs announcement](https://ampcode.com/news/self-hosted-orbs) opened running orbs on your own infrastructure through an `amp orb provider` dispatch program (free for individuals and teams, with Enterprise billing at standard orb pricing starting October 29), and the train ran on through late October: an Android app carrying threads, orbs, and Puck (October 27), personal self-hosted orb providers that any individual can attach without a workspace admin (October 28), charts, timelines, and mockups rendered in the thread (Visualize This, October 29), and [macOS Satellites](https://ampcode.com/news/macos-satellites) that attach a cloud Mac to a Linux orb for Xcode builds and simulator runs (October 29, beta with a waitlist), and November opened with a [Spaces](https://ampcode.com/news/spaces) launch (November 6): a space is a conversation with one agent whose job is to spawn and coordinate other agents, with teammates commenting in the space and artifacts kept there, which Amp itself calls a higher-level way to work with many agents, after the train of thread Artifacts (November 2), team Service Accounts (November 3), a GitLab integration (November 5), and Close the Loop visual point-and-change for your website (November 6), and November's second week kept the pace: portals opened on your own runner via the macOS app or `amp --no-tui --remote-control-portals` (November 9), [Boxes](https://ampcode.com/news/boxes) arrived (November 10) as always-on small VMs for deploying what you build with Amp (each box runs its own runner so agents can operate the deployed apps, from `b1.tiny` at $18 per always-on 30 days to `b1.large` at $100), and the [Bye Bye, Dial announcement](https://ampcode.com/news/bye-bye-dial) retired the Dial and its four modes (November 12) for a per-thread model selector with mid-thread switching and visible billing per model, and [Amp for Windows](https://ampcode.com/news/amp-for-windows) brought the desktop app to Windows (November 17), and the train has run on since with [Puck in the Car](https://ampcode.com/news/puck-in-the-car) (November 21, a car mode the iPhone and Android apps enter on their own, with ampcode.com/car for in-car browsers), a [Threads HTTP API](https://ampcode.com/news/thread-creation-api) (December 2, creating orb threads, reading agent responses, and posting follow-ups over HTTP with a personal access token, for alert, CI, and bot workflows), and [Amp on Apple Watch](https://ampcode.com/news/amp-on-apple-watch) (December 2, asking Puck and replying to threads from the wrist), and the train's two December 3 announcements: [Hot-Swappable Orbs](https://ampcode.com/news/orb-cleanup) (orbs are now temporary and hot-swappable, a thread switching orb size or provider mid-flight and Amp deleting an orb's file system after seven days of inactivity; the announcement lives at the orb-cleanup slug) and [Web Use in Orbs](https://ampcode.com/news/web-use-in-orbs) (orbs browse and act on the web for you), the newest items as of 2026-12-30 (the December 10 Amp at Honeycomb note still the newest Chronicle entry), with the tier page re-read 2026-12-30.
On December 10, 2026 the news index, now serving Amp's Chronicle page (notes, news, and time capsules), carried [Amp at Honeycomb](https://ampcode.com/notes/amp-at-honeycomb), a guest write-up by the observability vendor Honeycomb describing its move from local Claude Code runs to cloud Amp, with model-vendor independence (Anthropic's summer pricing change) named as a deciding factor and all of R&D on Amp, the first customer note of its kind in the index (fetched 2026-12-15).

## Strengths

- **Remote execution is the product, not a bolt-on**: orbs, runners, phone control, and thread sharing compose into actual delegated work.
- The oracle and librarian are direct answers to "the model should check itself and read other repos".
- Willingness to delete features keeps the surface small; the manual reads like a tool its builders use.
- BYOK works on usage billing, including Anthropic keys (with the data-retention caveat their [manual](https://ampcode.com/manual/) documents for Fable-class models).

## Cautions

- Closed source; you are trusting a startup's harness with your repository and its metering.
- Expensive by [community report](https://news.ycombinator.com/item?id=46124649): **usage-billed teams describe spending over $1,000/month per person**, and pay-as-you-go users describe watching budgets evaporate before they can judge the tool.
- A free Hobby tier returned in September 2026, reversing the paid-only stretch that followed the October 2025 free period; it has no included orb time, only pay-as-you-go orbs or your own runners.
- Orbs are temporary now: Amp deletes an orb's file system after seven days of inactivity ([Hot-Swappable Orbs](https://ampcode.com/news/orb-cleanup)), so orb state you care about needs its own checkpoint plan.
- Tool calls do not ask approval by default; the permission model is opt-in via plugins, which is a real decision to make consciously.

## Pricing

Hobby: free tier with all product features, pay-as-you-go orb time or your own runners, and no Amp token fees on BYOK or linked subscriptions.
Megawatt plans: $20/month carries $20 of Amp credits and 45,000 orb minutes (750 hours), with $50 and $100 Megawatt tiers and a $200 Gigawatt tier (its $200 of credits included, billed per member) behind the same toggle, and students and teachers getting Megawatt at $10/month; linked ChatGPT and Claude subscriptions still power usage instead of Amp credits.
Teams cost nothing extra beyond members' tiers and pool credits with SAML/OIDC SSO; Enterprise is custom, pooled credits only.
Since the September 13, 2026 Free Agent change there is no monthly fee to use Amp at all on your own compute, runners, subscriptions, or keys (you can still buy inference through Amp with no markup), and the zero and minimal data retention policy is now contractually extended to every tier.
All tiers re-read 2026-12-26 (the tier structure above as the page prints it; no figure moved against the 2026-12-20 read).
The metered add-ons are macOS Satellites (October 29 beta): satellite time bills at mac.medium $2/hour or mac.large $4/hour, drawn from included orb time first and then Amp credits; and Boxes (November 10): always-on deployment VMs billed by the minute from b1.tiny $0.025/hour ($18 per always-on 30 days, $11.25 on a 6am-to-9pm schedule) through b1.large $0.139/hour ($100 per always-on 30 days).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-08-22 | Individual | Baseline at note creation: Hobby free, Individual $20/mo for 45,000 Megawatt orb minutes, Teams and Enterprise pooling. | [ampcode.com/pricing](https://ampcode.com/pricing/) |
| 2026-09-13 | All tiers | Free Agent change: no monthly fee to use Amp on your own compute, runners, subscriptions, or keys; Amp-sold inference stays at no markup, zero and minimal retention extended to every tier. | [ampcode.com/pricing](https://ampcode.com/pricing/) |
| 2026-10-22 | Self-hosted orbs | Introduced free for individuals and teams; Enterprise workspaces move to standard orb pricing starting October 29, 2026, free for every workspace until then. | [Self-Hosted Orbs announcement](https://ampcode.com/news/self-hosted-orbs) |
| 2026-10-29 | macOS Satellites | Introduced in beta at mac.medium $2/hour (6 CPU, 14 GB) and mac.large $4/hour (12 CPU, 28 GB), drawn from included orb time first, then Amp credits. | [macOS Satellites announcement](https://ampcode.com/news/macos-satellites) |
| 2026-11-10 | Boxes | Introduced at b1.tiny $0.025/hour ($18 per always-on 30 days), b1.small $0.042/hour ($30), b1.medium $0.069/hour ($50), and b1.large $0.139/hour ($100), billed by the minute with scheduled on-off windows at a discount. | [Boxes announcement](https://ampcode.com/news/boxes) |

## Compared to

- [Claude Code](../claude-code/index.md) and [Codex](../codex/index.md): subscription platforms whose cloud forms are bounded by session caps; **Amp's orbs are the more aggressive delegation model**.
- [OpenCode](../opencode/index.md): the local, open, cheap end of the same decision.

## Bottom line

**Recommended for engineers whose bottleneck is supervision of long-running parallel work and whose budget is real.**
If orbs fit your loop, I think the premium buys itself back in supervision time.
Not for open-source-only teams or anyone metering their own tokens.

## Changes

- 2026-08-22 - Created in the Harnesses category seed, recording the December 2025 Sourcegraph spinout and subscription tiers.
- 2026-08-22 - Removed type: post per a section-wide owner rules change.
- 2026-08-24 - Recorded the widened linked-subscription set (X Premium+/SuperGrok and SpaceX AI alongside ChatGPT).
- 2026-08-26 - Added a first-person line in Bottom line per writing rules.
- 2026-08-27 - Canonicalized the spinout link and reference to ampcode.com/news/amp-frontier-corporation.
- 2026-09-02 - Updated linked subscriptions after the pricing page dropped SpaceX AI.
- 2026-09-08 - Folded in September news (desktop orb client, Fable 5.1 powering ultra, iOS and macOS app).
- 2026-09-12 - Recorded the pricing restructure (new free Hobby tier, Individual $20 with 45,000 orb minutes, seat-free Teams).
- 2026-09-13 - Recorded the Free Agent announcement: free with your own compute or subscriptions, BYOK token fees dropped outside Enterprise, and nine more BYOK providers in early access.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-26 - Folded in late September shipping news: runner-created worktrees, workspace-shared runners, and the Mac app acting as a runner; pricing re-verified unchanged.
- 2026-10-02 - Recorded the September 28-29 news (Opus 5.5 powering medium, Plaid Speed 6x inference for GPT-6 Astra) and re-verified the pricing page unchanged.
- 2026-10-08 - Recorded the October 6 Many, Many Pucks news (multiple separate Puck conversations), re-verified the pricing page unchanged, and moved the newest-item as-of date.
- 2026-10-10 - Recorded the October 10 Use Your Claude Plan announcement, which made Claude Pro and Max plans usable in Amp for everyone at no extra cost through a mode running the Claude Agent SDK under the hood.
- 2026-10-17 - Recorded the October 12-16 news: GitHub pull-request follow-ups, Jev-powered intelligent file ordering, Puck in other agents via MCP, and runner desktop viewing, and moved the newest-item as-of date.
- 2026-10-25 - Rotation re-verification, every cited reference live; recorded the October 19 Linear issue assignment and the October 22 Self-Hosted Orbs announcement (free for individuals and teams, Enterprise orb pricing from October 29) with its Price history row, re-verified the tier page unchanged, and noted the custom portal domains now advertised on Individual and Teams.
- 2026-10-30 - Rotation re-verification, every cited reference live except the Use Your Claude Plan announcement, whose URL now serves the pricing page: recorded the October 27-29 news (Amp on Android, personal self-hosted orb providers, thread visualization, and macOS Satellites in beta) with the satellites' Price history row, and re-verified the tier page unchanged.
- 2026-11-07 - Rotation re-verification, re-fetching every cited reference (all live, the Claude Plan URL still serving the pricing page): recorded the November train through Spaces (November 6, one coordinating agent spawning and organizing the rest, with teammates and artifacts in the space) after Artifacts, Service Accounts, and the GitLab integration, and re-verified the tier page unchanged.
- 2026-11-15 - Rotation re-verification, re-fetching every cited reference (all live, the manual now serving the docs): recorded the November 9-12 train (portals on your own runner, Boxes as always-on deployment VMs from $18 per always-on 30 days, and the Dial retired for a per-thread model selector with mid-thread switching and per-model billing visibility), rewrote the What-it-is modes line, added the Boxes Price history row, and re-verified the tier page unchanged.
- 2026-11-21 - Rotation re-verification, re-fetching every cited reference (all live): recorded the November 17 Amp for Windows release carrying the desktop app to Windows, and re-verified the tier page unchanged (Hobby free, Individual $20 with 45,000 orb minutes, Teams at no extra charge).
- 2026-12-01 - The October 10 Use Your Claude Plan announcement page now answers 404, so its reference is dropped and the Claude-plan capability is re-grounded on the pricing page's plan rows ("Use your ChatGPT, Claude & other subs", fetched 2026-12-01).
- 2026-12-03 - Rotation re-verification, re-fetching every cited reference (all live): recorded the November 21 Puck in the Car release, the December 2 Threads HTTP API (orb threads created, read, and followed up over HTTP), and the December 2 Apple Watch app, and re-verified the tier page unchanged (Hobby free, Individual $20 with 45,000 orb minutes, Teams at no extra charge).
- 2026-12-09 - Rotation re-verification, re-fetching every cited reference (all live): every announcement date and rate re-read unchanged (the December 2 Threads API and Apple Watch posts, the November 12 Dial retirement, the b1 and mac rate tables, the December 2, 2025 spinout post), and the manual re-read found the oracle, librarian, and permissions sections gone from the overview page (their subpages 404) while the news page still carries the Librarian and Oracle posts.
- 2026-12-14 - Rotation re-verification, re-fetching every cited reference (all live): the pricing page re-read unchanged (Hobby free, Individual $20 with 45,000 orb minutes, Teams at no extra charge, Enterprise custom, the linked-subscription rows intact), and the manual still carrying none of the oracle, librarian, and permissions sections it dropped by the 2026-12-09 read.
- 2026-12-15 - Recorded the December 10 Amp at Honeycomb guest note (the observability vendor's Chronicle write-up on moving from local Claude Code runs to cloud Amp for model-vendor independence), fetched live, and noted the news index now serving the Chronicle page.
- 2026-12-20 - Rotation re-verification, re-fetching every cited reference (all live): the pricing page re-read unchanged (Hobby free, Individual $20, Megawatt tiers, Teams at no extra charge, Enterprise custom) and the news index's newest items still the December 10 Amp at Honeycomb note, against ampcode.com.
- 2026-12-26 - Rotation re-verification, re-fetching every cited reference (all live): recorded the December 3 train (Hot-Swappable Orbs at the orb-cleanup slug, with the seven-day-inactivity orb file-system deletion added to Cautions, and Web Use in Orbs), refreshed the Pricing prose to the page's Megawatt 20/50/100 and Gigawatt structure with the stale Dial-mode clause removed (no figure moved against the December 20 read), re-confirmed the manual's oracle and librarian sections still absent, and moved the newest-item as-of date, against ampcode.com.
- 2026-12-30 - Rotation re-verification, re-fetching every cited reference (all live): the news index's newest items still the December 10 Amp at Honeycomb note, the pricing page re-read unchanged (Hobby free, Individual $20 with 45,000 orb minutes, Megawatt 20/50/100, Gigawatt, Teams at no extra charge, the linked-subscription rows intact), and the manual still carrying none of the oracle and librarian sections it dropped by the 2026-12-09 read, against ampcode.com.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - Amp as the remote-execution bet in the harness layer
- [Managing Many Concurrent LLM Agent Sessions](../../../managing-many-llm-agent-sessions/index.md) - the supervision pattern orbs exist for
- [Scaling the LLM Agent Company](../../../scaling-the-llm-agent-company/index.md) - where delegated agents point at company scale
- [The Codebase Gardener](../../../the-codebase-gardener/index.md) - the human role left when agents run this far

## References

- https://ampcode.com/ - product overview, orbs, news cadence as of 2026-12-30
- https://ampcode.com/pricing/ - Hobby, Megawatt, Gigawatt, teams, enterprise, linked subscriptions, as of 2026-12-30 (Megawatt 20/50/100 and Gigawatt $200 tiers and the education discount, re-read)
- https://ampcode.com/news/amp-for-windows - the November 17, 2026 Windows desktop app announcement
- https://ampcode.com/news/puck-in-the-car - the November 21, 2026 announcement of a car mode for talking to Puck without a screen, with ampcode.com/car for in-car browsers
- https://ampcode.com/news/thread-creation-api - the December 2, 2026 Threads HTTP API announcement: create orb threads, read agent responses, and post follow-ups over the HTTP API
- https://ampcode.com/news/amp-on-apple-watch - the December 2, 2026 Apple Watch app announcement
- https://ampcode.com/news/orb-cleanup - the December 3, 2026 Hot-Swappable Orbs announcement: mid-flight orb switches and the seven-day-inactivity file-system deletion
- https://ampcode.com/news/web-use-in-orbs - the December 3, 2026 Web Use in Orbs announcement: orbs using the web on your behalf
- https://ampcode.com/notes/amp-at-honeycomb - the December 10, 2026 Honeycomb guest note on moving from local agents to cloud Amp
- https://ampcode.com/news/bye-bye-dial - the November 12, 2026 announcement retiring the Dial for a per-thread model selector with mid-thread switching and billing visibility
- https://ampcode.com/news/boxes - the November 10, 2026 Boxes announcement with the b1.tiny through b1.large rates
- https://ampcode.com/news/runner-portals - the November 9, 2026 announcement opening portals on local runners
- https://ampcode.com/news/macos-satellites - the October 29, 2026 announcement attaching cloud Macs to orbs, with the mac.medium and mac.large rates
- https://ampcode.com/news/spaces - the November 6, 2026 Spaces announcement: one coordinating agent spawning and organizing threads, with teammates and artifacts in the space
- https://ampcode.com/news/self-hosted-orbs - the October 22, 2026 announcement opening orb self-hosting
- https://ampcode.com/news/free-agent - the September 13, 2026 free-with-your-own-compute and expanded-BYOK announcement
- https://ampcode.com/news/amp-frontier-corporation - the December 2, 2025 spinout announcement
- https://ampcode.com/manual/ - modes and the model selector, subagents, tools, threads, projects, spaces, orbs, boxes, Puck, integrations with plugins and skills, and the CLI reference; the oracle, librarian, and permissions sections the page carried through the 2026-12-03 read are gone from it as of 2026-12-09 (still absent, 2026-12-30 re-read)
- https://news.ycombinator.com/item?id=46124649 - spinout discussion with praise and cost complaints
