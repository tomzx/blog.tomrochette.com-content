---
title: n8n
created: 2026-08-24
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, llm=glm-5.4, executions, webhooks, workflow-automation]
readability: 3
audience_notes: >
  Engineers evaluating a self-hostable platform for webhook- and schedule-driven AI agents outside the repository.
  Assumes comfort with Docker, API keys, and reading a license.
---

n8n is a fair-code workflow automation platform with native AI capabilities, where webhook triggers, cron schedules, and chat channels start workflows and agents built on a visual canvas with code nodes.

**n8n is the most credible webhook-triggered agent platform with real engineering uptake, as long as you accept that it is not open source and your use of it is bounded by its license.**

## What it is

Workflows are directed graphs of nodes (1,500+ integrations per the README) that trigger on webhooks, schedules, chat messages, or app events, mixing JavaScript and Python code with visual steps.
The agents feature (in preview) adds first-class agents with a model, instructions, tools, skills, memory, sub-agents, and channels (Slack, Telegram, Linear, and Microsoft Teams), runnable on schedules from hourly to custom cron, and sensitive tool calls can require human approval before they run.
Deployment is self-hosted (free Community Edition) or n8n Cloud; the Webhook node exposes test and production URLs with basic, header, JWT, or n8n User Auth (OAuth2) authentication, IP allowlists, and streaming responses for AI agents.

## Status

**Very active and heavily funded.**
About 207.3k stars as of 2026-10-13 and 62,079 forks as of 2027-01-01 on GitHub, with 30,000+ commits.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=n8n-io/n8n&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=n8n-io/n8n&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=n8n-io/n8n&type=date&legend=top-left" />
</picture>

A $180M Series C (October 2025, led by Accel, with NVIDIA's NVentures) brought total funding to $240M at a $2.5B valuation.
Caveat on maturity: the agents layer is still in preview (self-hosted support arrived with n8n 2.32.3 on all plans, with knowledge bases preview-gated behind a configured sandbox), and queue mode does not work with agents.

## Strengths

- **Webhook-to-agent is a one-node path**: an HTTP POST becomes an agent turn with authentication, allowlists, and response modes (immediate, final-node, or streaming) configured on the trigger itself.
- Model flexibility with no lock-in: any provider, bring your own keys, swap models without rebuilding.
- Publishing is snapshot-based: edits go to a draft while the published version keeps serving channels and schedules, and every publish is versioned and revertible.
- The community is large and real (a forum the vendor counts at over 170,000 members, and HN launch threads from 728 points in 2019 to 235 points for the Series C).

## Cautions

- **The Sustainable Use License is not an open source license**: use is restricted to internal business purposes, and hosting n8n for others for money or white-labeling it is prohibited without a commercial agreement; the repository's LICENSE.md scopes the grant further (`.ee.` source files need an Enterprise License, branches other than `master` are unlicensed, and third-party components keep their own licenses, read 2026-12-02).
- The contributor agreement gives n8n the right to relicense contributed code, so forks cannot count on today's terms.
- Webhook conditionals fail open: if the `Only Run If` expression errors, n8n logs a warning and lets the request through, so treat it as routing, not enforcement.
- Preview-status rough edges: agents ignore queue mode (breaking scale-out), channels need a public `WEBHOOK_URL`, and one turn equals one billed execution, so chatty agents are hard to cost-predict.

## Pricing

Cloud plans bill per full workflow execution with unlimited users and steps: Starter at 20 EUR/month annually for 2,500 executions and Pro at 50 EUR for 10,000, while the Business plan card reads self-hosted only (667 EUR/month annually for 40,000 executions) and Enterprise is by quote, hosted or self-hosted (as of 2026-12-11).
Self-hosting the Community Edition is free; Business-and-up self-hosted licenses ping n8n's license server daily and count your executions.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Cloud plans | Baseline: Starter 20 EUR/mo annually (2,500 executions), Pro 50 EUR (10,000), Business 667 EUR (40,000), Enterprise by quote; Community Edition self-hosting free. | [n8n.io/pricing](https://n8n.io/pricing/) |

## Compared to

- [GitHub Agentic Workflows](../github-agentic-workflows/index.md): repository-centric execution with safe-output gates; n8n is integration-centric with the whole SaaS world as its toolbox.
- Zapier and Make: closed SaaS automation with per-step or per-operation billing; n8n gives you the source, self-hosting, and per-execution pricing.
- [OpenChamber](../../surfaces/openchamber/index.md): schedules coding-agent prompts on your machine; n8n schedules general agents against APIs, not repos.

## Bottom line

**Recommended for engineers who need external events (webhooks, chat, schedules) to drive agents with tools across dozens of services, and who will self-host.**
Not for anyone building a product whose value derives substantially from n8n itself, or who needs the agents layer hardened today.
My disagreeable claim: for scheduled and webhook-triggered coding-adjacent work, n8n plus a coding agent beats writing your own queue-and-cron service for most teams, and calling it "open source" (as much of the community does) is factually wrong and matters.

## Changes

- 2026-08-24 - Created among the four executions notes of the research index seeding run.
- 2026-08-26 - Added the launch and Series C Hacker News threads as references grounding the community-strengths claim.
- 2026-09-09 - Moved the license reference to the sustainable-use-license path after the old URL began returning 404.
- 2026-09-18 - Refreshed the repository counters (about 204k to about 205k stars, 60.6k to 60.8k forks) and re-confirmed the pricing tiers unchanged.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-01 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-06 - Corrected the agents-availability caveat (self-hosted agents shipped with n8n 2.32.3 on all plans, knowledge bases still preview-gated), repointed the license reference to the Community license page after the sustainable-use-license path began 404ing, and refreshed the forum size and pricing as-of date.
- 2026-10-07 - Added the n8n-io/n8n star history chart to the Status section.
- 2026-10-11 - Refreshed the repository counters (about 206.9k to about 207.0k stars, 61.0k to 61.1k forks) and re-confirmed the pricing tiers unchanged.
- 2026-10-20 - Fully re-verified in rotation with every cited URL re-fetched: the agents preview claims (preview status, self-hosted from 2.32.3, knowledge bases preview-gated, the queue-mode gap), the webhook auth modes and fail-open conditional, the 1500+ integrations README figure, the fair-code Community license page, the Series C post, and both HN threads (728 and 235 points) all re-confirmed unchanged, and the pricing tiers re-verified unchanged (Starter 20 EUR, Pro 50, Business 667); the counters refreshed (61.2k forks as of 2026-10-20).
- 2026-10-26 - Fully re-verified in rotation with every cited URL re-fetched: the agents docs (preview status, self-hosted from 2.32.3, knowledge-base sandbox gating, the queue-mode gap, hourly-to-cron schedules, one turn one execution) re-confirmed and their new per-tool human approval for agent tool calls recorded, the webhook auth modes and fail-open conditional, the fair-code Community license page, the Series C post, and both HN threads (728 and 235 points) all re-confirmed unchanged, and the pricing tiers re-verified unchanged (Starter 20 EUR, Pro 50, Business 667); the counters refreshed (61.3k forks, 26,000+ commits, as of 2026-10-26).
- 2026-11-05 - Fully re-verified in rotation with every cited URL re-fetched: the agents docs (preview status, self-hosted from 2.32.3, knowledge-base sandbox gating, the queue-mode gap, hourly-to-cron schedules, one turn one execution, per-tool approval) re-confirmed with Microsoft Teams added to the documented channel list, the webhook auth modes and fail-open `Only Run If` conditional, the fair-code Community license page (still not open source by the vendor's own statement), the Series C post, and both HN threads (728 and 235 points) all re-confirmed unchanged, and the pricing tiers re-verified unchanged (Starter 20 EUR, Pro 50, Business 667); the counters refreshed (61.4k forks, as of 2026-11-05).
- 2026-11-11 - Fully re-verified in rotation with every cited URL re-fetched: the agents docs (preview status, self-hosted from 2.32.3, knowledge-base sandbox gating, the queue-mode gap, hourly-to-cron schedules, one turn one execution, per-tool approval, the four channels) re-confirmed unchanged, the fail-open `Only Run If` conditional re-confirmed, and n8n User Auth (OAuth2) recorded as a fourth documented webhook authentication mode; the fair-code Community license page (still not open source by the vendor's own statement), the Series C post, and both HN threads (728 and 235 points) all re-confirmed unchanged, and the pricing tiers re-verified unchanged (Starter 20 EUR, Pro 50, Business 667); the counters refreshed (61,450 forks, 27,000+ commits, as of 2026-11-11).
- 2026-11-13 - Refreshed the repository counters after the 2026-11-13 push (61,450 to 61,494 forks).
- 2026-11-15 - Refreshed the repository counters after the 2026-11-15 push (61,498 to 61,527 forks).
- 2026-11-20 - Refreshed the repository counters after the 2026-11-20 push (61,527 to 61,605 forks); the release train's new cuts (2.48.6 on November 19, 2.48.7 on November 20) are routine bug fixes touching no note claim.
- 2026-11-22 - Refreshed the repository counters after the 2026-11-22 push (61,605 to 61,614 forks); the stable release train re-confirmed unchanged (n8n@2.48.7 of 2026-11-20 still the newest stable cut, with an n8n@2.49.3 prerelease on the train).
- 2026-11-29 - Volatile re-verification after the 2026-11-29 push: the counters refreshed (61,653 to 61,691 forks) and the stable release train recorded at n8n@2.49.8 (2026-11-27, above n8n@2.49.7 of 2026-11-26) with an n8n@2.50.3 prerelease on the train; the new cuts touch no note claim.
- 2026-12-02 - Settled the preflight license finding against the repository's LICENSE.md: the Sustainable Use License 1.0 for the `master`-branch tree outside `.ee.` source files, the Enterprise License for those files, and no license on other branches, which GitHub reports as NOASSERTION; the Enterprise carve-out added to the license caution.
- 2026-12-04 - Corrected the pricing sentence after the repricing check: the pricing page's Business card reads self-hosted only, so the hosted Cloud plans are Starter and Pro, with Enterprise hosted or self-hosted by quote; the prices re-verified unchanged (20, 50, and 667 EUR monthly billed annually), so no price-history row; the counters refreshed (61,722 to 61,744 forks, pushed 2026-12-04).
- 2026-12-08 - Recorded the 3.x release line reaching cuts without the prerelease flag: n8n@3.4.1 (2026-11-26) through n8n@3.4.5 (2026-12-07) publish as regular releases above the prerelease run that began at n8n@3.0.0 (2026-10-27), while the 2.50 line went stable (n8n@2.50.5 of 2026-11-30 through n8n@2.50.8 of 2026-12-07) and n8n@3.5.4 (2026-12-07) rides the train as a prerelease; the counters refreshed (61,755 to 61,777 forks).
- 2026-12-09 - Volatile refresh after the 2026-12-09 push: n8n@3.5.4 (2026-12-07) now reads without the prerelease flag, where the 2026-12-08 pass recorded it as one, and n8n@3.5.5 (2026-12-09) publishes unflagged above it, with n8n@3.6.0 (2026-12-08) the newest prerelease and n8n@1.123.105 (2026-12-09) on the 1.x line; the counters refreshed (61,777 to 61,786 forks).
- 2026-12-10 - Volatile refresh after the 2026-12-10 release signals: n8n@3.5.6 (2026-12-10) publishes unflagged above n8n@3.5.5, with n8n@3.6.1 (2026-12-10) the newest prerelease above n8n@3.6.0, n8n@2.50.9 (2026-12-10) the newest 2.50 cut, and n8n@1.123.106 (2026-12-10) on the 1.x line; the counters refreshed (61,786 to 61,792 forks).
- 2026-12-11 - Fully re-verified in rotation with every cited URL re-fetched: the agents docs (preview status, self-hosted from 2.32.3, the four channels, sub-agents, per-tool approval, the queue-mode gap, hourly-to-custom-cron schedules), the webhook auth modes (basic, header, JWT, n8n User Auth (OAuth2)) and the fail-open `Only Run If` conditional, the fair-code Community license page, the repository LICENSE.md (Sustainable Use License outside `.ee.` files, no license off `master`), the Series C post, and both HN threads (728 and 235 points) all re-confirmed unchanged, and the pricing tiers re-verified unchanged (Starter 20 EUR, Pro 50, Business 667 self-hosted only), so no price-history row; the release trains re-confirmed unchanged (n8n@3.5.6, n8n@3.6.1 pre, n8n@2.50.9, n8n@1.123.106), with the releases feed's top entries now carrying the moving channel-pointer tags `v2`, `stable`, and `beta` (2026-12-10) that a releases/latest read would answer instead of a cut; the counters refreshed (61,792 to 61,812 forks).
- 2026-12-13 - Volatile refresh after the 2026-12-13 push: the release trains unchanged (n8n@3.5.6 the newest cut, n8n@3.6.1 the newest prerelease, n8n@2.50.9, n8n@1.123.106), with the pointer tags `v2`, `stable`, and `beta` still topping the feed; the counters refreshed (61,812 to 61,842 forks).
- 2026-12-14 - Volatile refresh after the 2026-12-14 release and push signals: every train moved that day, n8n@3.5.8 (above n8n@3.5.7, both unflagged) the newest 3.x cut above n8n@3.5.6 (2026-12-10), n8n@3.6.3 the newest prerelease above n8n@3.6.2, n8n@2.50.11 the newest 2.50 cut above n8n@2.50.10, and n8n@1.123.108 the newest 1.x cut, with the pointer tags `v2`, `stable`, and `beta` still topping the feed; the counters refreshed (61,842 to 61,850 forks).
- 2026-12-15 - Volatile refresh after the 2026-12-15 push and release signals: n8n@3.7.0 (2026-12-15, the first 3.7 cut) the newest prerelease, n8n@3.6.4 (2026-12-14) publishing unflagged above n8n@3.5.8 (2026-12-14, still the newest 3.5 cut), n8n@2.50.12 (2026-12-15) and n8n@1.123.109 (2026-12-15) the newest 2.50 and 1.x cuts, with the pointer tags `v2`, `stable`, and `beta` still topping the feed; the pricing page re-verified unchanged (Starter 20 EUR, Pro 50, Business 667, the Business card still reading self-hosted only), so no price-history row; the counters refreshed (61,850 to 61,870 forks, 28,000+ to 29,000+ commits).
- 2026-12-16 - Volatile refresh after the 2026-12-16 release and push signals: n8n@3.7.1 (2026-12-16) the newest prerelease above n8n@3.7.0, n8n@3.6.5 (2026-12-16) publishing unflagged above n8n@3.6.4, n8n@2.50.14 above n8n@2.50.13 (both 2026-12-16) and n8n@1.123.110 (2026-12-16) the newest 2.50 and 1.x cuts, with the pointer tags `v2`, `stable`, and `beta` still topping the feed; the counters refreshed (61,870 to 61,877 forks).
- 2026-12-17 - Volatile refresh after the 2026-12-17 release and push signals: n8n@3.6.6 (2026-12-17) publishing unflagged above n8n@3.6.5, n8n@3.7.2 (2026-12-17) the newest prerelease above n8n@3.7.1, n8n@2.50.15 (2026-12-17) the newest 2.50 cut above n8n@2.50.14, with n8n@1.123.110 (2026-12-16) still the newest 1.x cut and the pointer tags `v2`, `stable`, and `beta` re-tagged 2026-12-17 still topping the feed; the counters refreshed (61,877 to 61,883 forks).
- 2026-12-18 - Volatile refresh after the 2026-12-18 release and push signals: n8n@3.6.7 and n8n@3.6.8 (both 2026-12-18) publishing unflagged above n8n@3.6.6, n8n@3.7.3 and n8n@3.7.4 the newest prereleases above n8n@3.7.2, n8n@2.50.16 and n8n@1.123.111 (both 2026-12-18) the newest 2.50 and 1.x cuts, with the pointer tags `v2`, `stable`, and `beta` re-tagged 2026-12-18 still topping the feed; the counters refreshed (61,877 to 61,891 forks, the Status prose carrying the stale 61,877 figure of 2026-12-16 the 2026-12-17 bullet's refresh never moved).
- 2026-12-19 - Volatile refresh after the 2026-12-19 push: the release trains re-confirmed unchanged on a re-read of the releases feed (n8n@3.6.8 of 2026-12-18 still the newest 3.x cut, the pointer tags `v2`, `stable`, and `beta` still topping it); the counters refreshed (61,891 to 61,899 forks).
- 2026-12-20 - Volatile refresh after the 2026-12-20 push: every train re-confirmed unchanged (n8n@3.6.8 still the newest unflagged cut, n8n@3.7.4 the newest prerelease, n8n@2.50.16 and n8n@1.123.111 the newest 2.50 and 1.x cuts, the pointer tags `v2`, `stable`, and `beta` still topping the feed); the counters refreshed (61,899 to 61,896 forks).
- 2026-12-22 - Volatile refresh after the 2026-12-22 release and push signals: n8n@3.7.4 (2026-12-18) now reads without the prerelease flag, where the 2026-12-20 pass recorded it as one, making it the newest unflagged 3.x cut above n8n@3.6.8 (2026-12-18), with n8n@3.8.0 (2026-12-22) the newest prerelease, n8n@2.50.18 (2026-12-22) the newest 2.50 cut above n8n@2.50.17 (2026-12-21), and n8n@1.123.111 (2026-12-18) still the newest 1.x cut, the pointer tags `v2`, `stable`, and `beta` re-tagged 2026-12-22 still topping the feed; the counters refreshed (61,896 to 61,926 forks).
- 2026-12-23 - Volatile refresh after the 2026-12-23 release and push signals: n8n@3.7.5 (2026-12-23) publishing unflagged above n8n@3.7.4, making it the newest unflagged 3.x cut, with n8n@3.8.1 (2026-12-23) the newest prerelease above n8n@3.8.0, n8n@2.50.19 (2026-12-23) the newest 2.50 cut above n8n@2.50.18, and n8n@1.123.112 (2026-12-23) the newest 1.x cut above n8n@1.123.111, the pointer tags `v2`, `stable`, and `beta` re-tagged 2026-12-23 still topping the feed; the counters refreshed (61,926 to 61,946 forks, the commit figure moved to 30,000+).
- 2026-12-25 - Volatile refresh after the 2026-12-24 release and push signals: n8n@3.7.6 (2026-12-24) publishing unflagged above n8n@3.7.5, making it the newest unflagged 3.x cut, with n8n@3.8.2 (2026-12-24) the newest prerelease above n8n@3.8.1, n8n@2.50.20 (2026-12-24) the newest 2.50 cut above n8n@2.50.19, and n8n@1.123.112 (2026-12-23) still the newest 1.x cut, the pointer tags `v2`, `stable`, and `beta` re-tagged 2026-12-24 still topping the feed; the counters refreshed (61,946 to 61,994 forks).
- 2026-12-26 - Volatile refresh after the 2026-12-26 push: the release train re-confirmed unchanged (n8n@3.7.6 of 2026-12-24 still the newest unflagged 3.x cut, n8n@3.8.2 the newest prerelease, n8n@2.50.20 the newest 2.50 cut, n8n@1.123.112 the newest 1.x cut, the pointer tags `v2`, `stable`, and `beta` still topping the feed), and the counters refreshed (61,994 to 62,003 forks).
- 2026-12-27 - Volatile refresh after the 2026-12-27 push: the release train re-confirmed unchanged on a re-read of the releases feed (n8n@3.7.6 of 2026-12-24 still the newest unflagged 3.x cut, n8n@3.8.2 the newest prerelease, n8n@2.50.20 the newest 2.50 cut, n8n@1.123.112 the newest 1.x cut, the pointer tags `v2`, `stable`, and `beta` still topping the feed), and the counters refreshed (62,003 to 62,007 forks).
- 2026-12-28 - Volatile refresh after the 2026-12-28 push: the release train re-confirmed unchanged on a re-read of the releases feed (n8n@3.7.6 of 2026-12-24 still the newest unflagged 3.x cut, n8n@3.8.2 the newest prerelease, n8n@2.50.20 the newest 2.50 cut, n8n@1.123.112 the newest 1.x cut, the pointer tags `v2`, `stable`, and `beta` still topping the feed), and the counters refreshed (62,007 to 62,027 forks).
- 2026-12-29 - Volatile refresh after the 2026-12-29 push and release signals: n8n@2.50.21 (2026-12-29) the newest 2.50 cut above n8n@2.50.20, and n8n@1.123.113 (2026-12-29) the newest 1.x cut above n8n@1.123.112, while the 3.x line held (n8n@3.7.6 of 2026-12-24 still the newest unflagged cut, n8n@3.8.2 the newest prerelease), the pointer tags `v2` re-tagged 2026-12-29 with `stable` and `beta` still 2026-12-24 and still topping the feed; the counters refreshed (62,027 to 62,039 forks).
- 2026-12-30 - Volatile refresh after the 2026-12-30 release and push signals: n8n@3.7.7 (2026-12-30) publishing unflagged above n8n@3.7.6, making it the newest unflagged 3.x cut, with n8n@3.8.3 (2026-12-30) the newest prerelease above n8n@3.8.2, n8n@2.50.22 (2026-12-30) the newest 2.50 cut above n8n@2.50.21, and n8n@1.123.113 (2026-12-29) still the newest 1.x cut, the pointer tags `v2`, `stable`, and `beta` re-tagged 2026-12-30 still topping the feed; the counters refreshed (62,039 to 62,049 forks).
- 2026-12-31 - Volatile refresh after the 2026-12-31 release and push signals: n8n@3.7.9 (2026-12-31) publishing unflagged above n8n@3.7.8 (2026-12-30), making it the newest unflagged 3.x cut, with n8n@3.8.5 (2026-12-31) the newest prerelease above n8n@3.8.4 (2026-12-30, published after that day's pass had read the feed) and n8n@3.8.3, n8n@2.50.23 (2026-12-31) the newest 2.50 cut above n8n@2.50.22, and n8n@1.123.113 (2026-12-29) still the newest 1.x cut, the pointer tags `v2`, `stable`, and `beta` re-tagged 2026-12-31 still topping the feed; the counters refreshed (62,049 to 62,059 forks).

- 2027-01-01 - Volatile refresh after the 2027-01-01 push and release signals: n8n@2.50.24 (2027-01-01) the newest 2.50 cut above n8n@2.50.23, while the 3.x line held (n8n@3.7.9 of 2026-12-31 still the newest unflagged cut, n8n@3.8.5 the newest prerelease) and n8n@1.123.113 (2026-12-29) still the newest 1.x cut, the pointer tags still topping the feed; the counters refreshed (62,059 to 62,079 forks).

## See also

- [GitHub Agentic Workflows](../github-agentic-workflows/index.md) - the repo-centric execution platform
- [Copilot automations](../copilot-automations/index.md) - hosted scheduling inside GitHub
- [Claude Code](../../harnesses/claude-code/index.md) - an MCP client that can build and manage n8n agents
- [OpenChamber](../../surfaces/openchamber/index.md) - local, self-hosted scheduling for coding sessions

## References

- https://github.com/n8n-io/n8n - repository scale and fair-code licensing, as of 2026-10-13 (counters re-verified 2026-12-25)
- https://docs.n8n.io/build/build-and-manage-agents.md - agents feature: channels, schedules, sub-agents, preview limits, per-tool approval (re-fetched 2026-12-11; all claims unchanged)
- https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/ - webhook trigger semantics, auth, fail-open conditional (n8n User Auth (OAuth2) documented beside basic, header, and JWT; re-fetched 2026-12-11, all four modes and the conditional present)
- https://n8n.io/pricing/ - plan tiers and execution-based billing (prices re-verified unchanged 2026-12-15, with the Business plan card still reading self-hosted only)
- https://docs.n8n.io/n8n-community-license/community-license.md - license terms and the not-open-source statement (re-fetched 2026-12-11)
- https://raw.githubusercontent.com/n8n-io/n8n/master/LICENSE.md - the repository's license file: the Sustainable Use License 1.0 for the `master`-branch tree outside `.ee.` source files, the Enterprise License (LICENSE_EE.md) for those files, no license on other branches, and original licenses for third-party components, which GitHub reports as NOASSERTION (fetched 2026-12-02) <!-- preflight-license: unknown -->
- https://blog.n8n.io/series-c/ - $180M Series C, $2.5B valuation, October 2025 (re-fetched 2026-12-11)
- https://news.ycombinator.com/item?id=21191676 - the 2019 launch thread (728 points, re-fetched 2026-12-11)
- https://news.ycombinator.com/item?id=45525336 - the Series C announcement thread (235 points, re-fetched 2026-12-11)
- https://api.github.com/repos/n8n-io/n8n/releases?per_page=100 - the release train as of 2026-12-11: n8n@3.5.6 (2026-12-10) the newest 3.x cut without the prerelease flag, above n8n@3.5.5 (2026-12-09) and n8n@3.5.4 (2026-12-07), with n8n@3.6.1 (2026-12-10) the newest prerelease above n8n@3.6.0 (2026-12-08), n8n@2.50.9 (2026-12-10) the newest 2.50 cut, and n8n@1.123.106 (2026-12-10) on the 1.x line; the feed's top entries now carry the moving channel-pointer tags `v2`, `stable`, and `beta` (2026-12-10); re-fetched 2026-12-13, the trains unchanged; re-fetched 2026-12-14 with the trains moved (n8n@3.5.8 the newest cut, n8n@3.6.3 the newest prerelease, n8n@2.50.11, n8n@1.123.108) and the pointer tags still topping the feed; re-fetched 2026-12-15 with the trains moved again (n8n@3.7.0 the newest prerelease, n8n@3.6.4 unflagged above n8n@3.5.8, n8n@2.50.12, n8n@1.123.109); re-fetched 2026-12-17 with the trains moved again (n8n@3.6.6 the newest unflagged cut above n8n@3.6.5, n8n@3.7.2 the newest prerelease, n8n@2.50.15) and the pointer tags re-tagged 2026-12-17; re-fetched 2026-12-18 with the trains moved again (n8n@3.6.8 the newest unflagged cut above n8n@3.6.7, n8n@3.7.4 the newest prerelease, n8n@2.50.16, n8n@1.123.111) and the pointer tags re-tagged 2026-12-18; re-fetched 2026-12-23 with the trains moved again (n8n@3.7.5 the newest unflagged cut above n8n@3.7.4, n8n@3.8.1 the newest prerelease above n8n@3.8.0, n8n@2.50.19, n8n@1.123.112) and the pointer tags re-tagged 2026-12-23; re-fetched 2026-12-25 with the trains moved again (n8n@3.7.6 the newest unflagged cut above n8n@3.7.5, n8n@3.8.2 the newest prerelease, n8n@2.50.20, n8n@1.123.112 unchanged) and the pointer tags re-tagged 2026-12-24; re-fetched 2026-12-27, the trains unchanged (n8n@3.7.6 of 2026-12-24 still the newest unflagged 3.x cut, n8n@3.8.2 the newest prerelease, n8n@2.50.20, n8n@1.123.112) and the pointer tags still topping the feed; re-fetched 2026-12-29 with the 2.50 and 1.x trains moved (n8n@2.50.21 and n8n@1.123.113, both 2026-12-29) and the pointer tags re-tagged (`v2` to 2026-12-29); re-fetched 2026-12-30 with the trains moved again (n8n@3.7.7 the newest unflagged cut above n8n@3.7.6, n8n@3.8.3 the newest prerelease, n8n@2.50.22, n8n@1.123.113 unchanged) and the pointer tags re-tagged 2026-12-30; re-fetched 2026-12-31 with the trains moved again (n8n@3.7.9 the newest unflagged cut above n8n@3.7.8, n8n@3.8.5 the newest prerelease above n8n@3.8.4, n8n@2.50.23, n8n@1.123.113 unchanged) and the pointer tags re-tagged 2026-12-31; re-fetched 2027-01-01 with the 3.x line held (n8n@3.7.9 the newest unflagged cut, n8n@3.8.5 the newest prerelease), n8n@2.50.24 (2027-01-01) the newest 2.50 cut, and n8n@1.123.113 unchanged
