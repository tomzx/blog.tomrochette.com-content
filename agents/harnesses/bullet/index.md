---
title: Bullet
created: 2026-08-30
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, coding-agents, harnesses, model-routing, benchmarks]
readability: 3
audience_notes: >
  Engineers comparing closed-source coding agents who know what SWE-bench Verified,
  model routing, and BYOK mean, and who care about latency more than feature depth.
---

Bullet began as a closed-source coding agent (desktop app plus npm CLI) from a YC S26 startup whose entire pitch was latency: route simple tasks to fast models, search instead of embedding the repo, run tool calls in parallel, and kill stuck loops; its vendor site now advertises industry research through personal AI agents instead, and the coding agent has been frozen at v1.4.23 since September 23, 2026 (site re-read December 14, 2026).

**Bullet is the first harness to compete on speed rather than capability, and its benchmark write-up is the most transparent vendor self-report in the category, which makes the closed source the only thing standing between it and a serious look.**

## What it is

Built by a YC S26 team (the site says "Backed by Y Combinator") whose founders' note describes the origin as frustration waiting on Claude Code at their previous company.
The loop has three moves: route straightforward work to fast models and escalate only hard tasks, acquire context through targeted file reads (08% of the repo, by its own example) instead of embedding it, and execute independent tool calls in parallel while intercepting duplicates and stuck loops.
It runs GPT-5.6 Sol underneath, per its benchmark write-up, with an optional Jev Mode since September 22, 2026 that hands loop decisions (inspect, edit, test, done) to the Jev decision model.
Distribution is a desktop app (macOS, Linux, Windows) plus a Node 18+ CLI (`@trybullet/cli`, `npm install -g`, then `bullet`).
It is closed source: the npm package is marked UNLICENSED, its declared repository URL is dead, and only a releases-only GitHub repository is public.

## Status

**Pivoted.** The vendor site now advertises a different product, industry research through personal AI agents, with no coding-agent surface left on it (re-read December 30, 2026), and the coding agent itself is frozen: v1.4.23 as of 2026-12-14, still the newest build on both the CLI registry and the desktop releases repository, published September 23, 2026.
The CLI shipped on npm on August 7, 2026 and did 330 downloads in the month to December 13 and 132 in the week from December 7 as of 2026-12-14, a rebound in both windows after the flat stretch.
Its Launch HN on August 13, 2026 reached 121 points (item 49283063), nine days after a quiet 9-point Show HN.
Traction is early and drifting: thousands of installs, not millions, with YC backing as the deliberately stated signal behind it.
Since September 22, 2026 the app also carries a Jev Mode, free: the Jev decision model runs the agent loop (what to inspect, what to edit, what to test, and whether the task is done) so the coding model can focus on writing code.
Both vendor blog posts carrying the benchmark write-up and the Jev Mode announcement left the live site (each URL answers 404 as of 2026-12-10, and the site's sitemap lists only the home page), so this note reads both from the Internet Archive's copies of September 11 and November 18, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=trybullet/bullet-releases&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=trybullet/bullet-releases&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=trybullet/bullet-releases&type=date&legend=top-left" />
</picture>

## Strengths

- **The benchmark disclosure sets the category standard**: 479 of 500 SWE-bench Verified (95.8%) in a single attempt, graded by the official Docker harness, at $0.73 mean cost and 119 seconds mean time, with all 500 patches and logs published.
- Latency as the design target is measured, not vibes: two thirds of the 500 tasks finished inside two minutes.
- Zero-friction trial: free, no API key required to start.

## Cautions

- **Closed source with a dead repo link in its npm metadata**, so you cannot audit the loop that reports its own numbers.
- The benchmark is self-reported; the production-harness-versus-mini-swe-agent comparison against Vals model rows is not independently reproduced.
- The transparency artifact did not last: the vendor removed both blog posts from its site (404 as of 2026-12-10), and the published patches and logs now live only in the Internet Archive's copies.
- Monetization is unstated ("Free to use. No subscriptions."), which means the pricing story does not exist yet.
- Launch-thread top reactions were skepticism that YC funded another agent, plus onboarding bypass tricks users found in the app.

## Pricing

The coding agent's last verified pricing state was free access with no subscriptions (2026-12-03); the vendor site now advertises the industry-research product and no longer offers the coding agent, so there is nothing to buy (re-read December 14, 2026).

## Compared to

- [Claude Code](../claude-code/index.md): the incumbent it was built against; maturity and ecosystem versus raw latency.
- [Codex](../codex/index.md): an open Apache-2.0 client with subscription economics behind it, the opposite of Bullet's closed-and-free stance.
- [Amp](../amp/index.md): also closed and usage-billed but with documented plugins and orbs; Bullet is free while it works out how to charge.

## Bottom line

**Recommended for impatient engineers on strong machines who want a free second-opinion agent and will actually read the published patches.**
Not for teams that require auditable clients, and not for anyone betting on a pricing model that does not exist yet.
I think speed is the wrong axis for buying a coding agent, and a 119-second mean on a benchmark says nothing about the 40-minute debugging session you actually need it for.

## Changes

- 2026-08-30 - Created in the Harnesses category seed.
- 2026-09-16 - Moved the current build to v1.4.20, published September 14, 2026 on both npm and the desktop release repository.
- 2026-09-20 - Moved the current build to v1.4.21 (published September 19, 2026) and refreshed npm download counts.
- 2026-09-21 - Moved the current build to v1.4.22 (published September 21, 2026) and refreshed npm download counts.
- 2026-09-24 - Moved the current build to v1.4.23 (published September 23, 2026); npm download counts are unchanged on the same API windows.
- 2026-10-07 - Added the trybullet/bullet-releases star history chart to the Status section.
- 2026-10-11 - Refreshed the npm download windows and recorded the weekly count dropping from 106 to 14, ending the flat stretch the note had recorded.
- 2026-10-20 - Rotation re-verification: refreshed the npm download windows (monthly 1,521 to 936, weekly rebounding 13 to 45), recorded the September 22 Jev Mode integration, and re-verified every cited URL.
- 2026-10-27 - Rotation re-verification, re-fetching every cited reference (all live) and re-confirming the free, no-key site claim; v1.4.23 remains the newest build on npm and the desktop release repository, and the download windows fell again (936 to 759 monthly, 45 to 8 weekly).
- 2026-10-31 - Rotation re-verification, every cited reference live and the benchmark page re-read unchanged (479/500, 119 s, $0.73): v1.4.23 still the newest build on both channels, and the download windows refreshed (monthly 759 to 221, weekly 8 to 28 on shifted windows).
- 2026-11-08 - Rotation re-verification, every cited reference live and the benchmark page re-read unchanged (479/500, 119 s, $0.73): v1.4.23 still the newest build on both channels, the free, no-subscriptions site claim re-confirmed, and the download windows refreshed (monthly 221 to 154, weekly 28 to 19 on shifted windows).
- 2026-11-15 - Rotation re-verification, re-fetching every cited reference (all live, the benchmark page re-read unchanged): v1.4.23 remains the newest build on both channels, the free, no-subscriptions site claim re-confirmed, and the download windows refreshed (monthly 154 to 144, weekly 19 to 28 on shifted windows).
- 2026-11-21 - Rotation re-verification, re-fetching every cited reference (all live, the benchmark page re-read unchanged at 479/500, 119 s, $0.73): v1.4.23 remains the newest build on both channels, the free, no-subscriptions site claim re-confirmed, and the download windows refreshed (monthly 144 to 142, weekly 28 to 33 on shifted windows).
- 2026-12-03 - Rotation re-verification, re-fetching every cited reference (all live, the benchmark page re-read unchanged at 479/500, 119 s, $0.73): v1.4.23 remains the newest build on both channels, the free, no-subscriptions site claim re-confirmed, and the download windows refreshed (monthly 142 to 144, weekly 33 to 45 on shifted windows).
- 2026-12-09 - Rotation re-verification, re-fetching every cited reference (all live): every Reference annotation's figures and claims re-read unchanged (479/500 with the 119-second mean and $0.73 per instance on the benchmark page, the September 22 Jev announcement, YC S26 on the 121-point Launch HN, v1.4.23 still the newest desktop release per the work list's batched API pass); the two npm range windows re-read 147 and 48 against the dated 144 and 45, the known range-recalc drift on fixed windows.

- 2026-12-10 - Preflight repair: the vendor's benchmark write-up and Jev Mode announcement pages now answer 404 (the site's sitemap lists only the home page), so both References repoint to the Internet Archive's copies (September 11 and November 18, 2026 snapshots, with the key figures re-read unchanged from them), the removal recorded in Status with a new Cautions bullet.
- 2026-12-14 - Rotation re-verification found the pivot: the vendor site now advertises industry research through personal AI agents with no coding-agent surface left on it, so the note records the subject as pivoted with the coding agent frozen at v1.4.23 (still the newest build on npm and the releases repository, published September 23, 2026), the npm download windows refreshed (monthly 144 to 330, weekly 45 to 132 on shifted windows), the Pricing section corrected, and a category move proposed for the coordinator.
- 2026-12-17 - Rotation re-verification, re-fetching every cited reference (all live, the two Internet Archive snapshots and the codewithbullet.com home page among them): v1.4.23 still the newest build on npm and the releases repository with the train frozen since September 23, and the npm download windows left standing per the range-recalc ruling, against the GitHub API and the archive.
- 2026-12-22 - Rotation re-verification, re-fetching every cited reference (all live in the category's 58-URL liveness sweep): the releases feed still ending at v1.4.23 (published September 23) with the coding agent frozen and the vendor site on its industry-research pivot, against the GitHub API.
- 2026-12-27 - Rotation re-verification, re-fetching every cited reference (all live): the npm package re-read at 1.4.23 latest, UNLICENSED, with the dead repository URL unchanged, the two fixed npm download windows re-read at 330 and 132 unchanged against their dated annotations, the vendor home page re-read still carrying the industry-research pivot, and the desktop release feed still ending at v1.4.23 (published September 23) with the coding agent frozen, against the npm registry, the npm downloads API, the vendor site, and the GitHub API.
- 2026-12-30 - Rotation re-verification, re-fetching every cited reference (all live): the vendor site re-read still advertising industry research through personal AI agents with no coding-agent surface on it, and the release feed still ending at v1.4.23 (published September 23) with the repository pushed 2026-09-23, against the vendor site and the GitHub API.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where a latency-first entrant sits in the field
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - the routing logic Bullet automates away
- [Claude Code](../claude-code/index.md) - the harness its founders were waiting on
- [Codex](../codex/index.md) - the open-client alternative with subscription usage

## References

- https://www.codewithbullet.com - product surface, YC badge, CLI install, free access as of 2026-12-03
- http://web.archive.org/web/20260911091305/https://www.codewithbullet.com/blog/benchmark-results.html - the SWE-bench Verified run: 479/500, 119 s mean, $0.73 per instance (the page left the live site, 404 on 2026-12-10; read from the archived copy, September 11, 2026 snapshot)
- http://web.archive.org/web/20261118235335/https://www.codewithbullet.com/blog/jev-in-bullet.html - the September 22, 2026 Jev Mode announcement: the decision model runs the agent loop, free (the page left the live site, 404 on 2026-12-10; read from the archived copy, November 18, 2026 snapshot)
- https://registry.npmjs.org/@trybullet%2Fcli - CLI version, UNLICENSED marker, and dead repository URL (re-verified 2026-12-03)
- https://api.npmjs.org/downloads/point/2026-11-14:2026-12-13/@trybullet/cli - 330 downloads, window November 14 to December 13, as of 2026-12-14
- https://api.npmjs.org/downloads/point/2026-12-07:2026-12-13/@trybullet/cli - 132 downloads in the week from December 7, as of 2026-12-14
- https://github.com/trybullet/bullet-releases - desktop release channel, v1.4.23 still the newest, published September 23, 2026 (verified via the GitHub API, most recently 2026-12-03); no LICENSE file in the repository, re-checked 2026-12-01, the npm package stays UNLICENSED <!-- preflight-license: unknown -->
- https://news.ycombinator.com/item?id=49283063 - 121-point Launch HN with YC S26 in the title and community skepticism
- https://news.ycombinator.com/item?id=49173799 - the earlier 9-point Show HN nine days prior
