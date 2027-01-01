---
title: Void
created: 2026-08-24
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, surfaces, ai-editors, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers tracking the Void repository, whether for the legacy open-source editor or the new agent workspace it became.
  Assumes you know what a VS Code fork is and what a git worktree is.
---

Void is Glass Devtools' MIT-licensed desktop app for chats with coding agents, each working in its own copy-on-write git worktree, about 28.8k GitHub stars (28,752) as of 2026-10-16, which pivoted in December 2026 from the dormant Apache-2.0 VS Code fork editor into a spec-driven agent workspace.

**Void proved the demand for an open AI editor (948 points on its breakout thread), stalled for nineteen months, and then returned in December 2026 as a different product: the editor survives as the legacy line while the repository pivoted to a spec-driven agent workspace.**

## What it is

A desktop app where coding agents work in parallel, each in its own git worktree cloned copy-on-write from your checkout: you write a spec, an item a line, and an agent works through it, with a swarm manager elevating UI, proposals, and questions from its agents.
**The worktree hook is the pitch: new worktrees carry your node_modules, .env, and build caches by copy-on-write cloning, at 4.4 seconds and 95 MB against 12.2 seconds and 1.9 GB for git worktree add on a 100k-file repo, per the README's benchmark.**
The desktop app is Electron, and the legacy editor, the Apache-2.0 VS Code fork this note originally covered, lives on at voideditor/void-legacy and legacy.voideditor.com, with the repository's legacy tag preserving the last editor commit.

## Status

**Pivoted: the repository came back from dormancy in December 2026 carrying a new product, with the editor preserved as legacy.**
As of 2027-01-01 the GitHub API reads the repository not archived, pushed January 1, with v0.2.86 the newest release above v0.2.85 and v0.2.84 (all three January 1, download-link-only bodies) above v0.2.83 (December 30, download-link-only body) above v0.2.82 (December 30, download-link-only body) above v0.2.81 (December 28, download-link-only body) above fourteen download-link-only releases v0.2.67 through v0.2.80 published December 23 through 26 (eight of them on the 23rd after that day's pass recorded v0.2.66, the rest over December 24 to 26) above v0.2.53 through v0.2.66 published December 22 and 23 with download-link bodies above v0.2.50 through v0.2.52 published December 20 through 22 with download-link bodies above v0.2.46 through v0.2.49 published December 20 above v0.2.41 through v0.2.43 published December 19 (the revival day's own tail, landing after that day's pass recorded v0.2.40 as newest) and v0.2.36 through v0.2.40 the revival day's first five, all bodies download links only, the first releases since v1.3.4 (2025-04-15) and numbered on a fresh line below it.
The December 3, 2026 commit that introduced the MIT LICENSE file describes the app as renamed, with the Void logo, and the README directs legacy-editor readers to voideditor/void-legacy and the repository's legacy tag, so the old product is preserved rather than continued.
The site pitches swarms and shared memory, and the issues and description fields sit empty, consistent with a restarted repository.
A December 2025 Show HN appeared titled "after Void slowed down", which is the community recording the editor stall independently.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=voideditor/void&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=voideditor/void&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=voideditor/void&type=date&legend=top-left" />
</picture>

## Strengths

- MIT licensed, the permissive license, not FSL like Crush.
- Copy-on-write worktrees make parallel agents cheap, carrying caches and env files a plain git worktree add writes out.
- The pivot inherits the editor-era audience, about 28.8k stars as of 2026-10-16, and the legacy editor stays available for anyone who wants it.

## Cautions

- **The product the stars were earned by is gone**: the editor is the legacy line now, and the new app is days old, with five releases in the hours of December 19 and no record to judge stability on.
- The v0.2.x line sits below the frozen v1.3.4 it replaced, so a version read alone cannot tell the two trains apart.
- The site carries new Enterprise and pricing pages two weeks into the relaunch, so tiering may still be settling.
- Community energy moved to Zed (open, fast) and OpenChamber (open, sessions-first).

## Pricing

Individual Free; Team at $20 per seat per month with the first seat free and a 7-day trial, no card required; Enterprise contact-sales for 100+ member teams with SSO, custom support, and SLAs, as of 2026-12-19.
The legacy editor was free and open source with no paid tier, as of 2026-09-22.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-08-24 | All | Free and open source, no paid tier (legacy editor era) | https://voideditor.com/ |
| 2026-12-19 | Team | Introduced at $20 per seat per month with the first seat free and a 7-day trial, alongside the pivot's Individual Free and contact-sales Enterprise tiers | https://voideditor.com/pricing |

## Compared to

- [Zed](../zed/index.md): the open editor with velocity; pick it for editing, not for driving agents.
- [CodeNomad](../codenomad/index.md): the closest agent-workspace competitor, missions and worktrees across desktop and web; Void's bet is copy-on-write worktree speed.
- [OpenChamber](../openchamber/index.md): open and sessions-first in the browser; Void wants you on a desktop app.

## Bottom line

**Recommended for engineers who want a spec-driven agent workspace with cheap parallel worktrees and accept a product two weeks past its relaunch.**
Not for anyone expecting the Apache-2.0 editor to resume; that line is legacy, and the established open editors are still the safer editor bet.

## Changes

- 2026-08-24 - Created in the owner-requested Surfaces expansion, recording proven demand against the stall, with status set to dormant-leaning.
- 2026-09-27 - Re-confirmed the archive, the June 2, 2026 last push, and the v1.3.4 freeze; counts refreshed.
- 2026-10-07 - Added the voideditor/void star history chart to the Status section.
- 2026-10-20 - Rotation re-verification, all cited URLs re-fetched live: the archived flag (last push June 2, 2026), the v1.3.4 release freeze of April 2025, the live product page still offering the beta download, and both threads (the 948-point May 2025 breakout, the 2-point "after Void slowed down" follow-up) stand.
- 2026-10-31 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 April 2025 release freeze, the product page still offering the beta download, and both threads stand unchanged.
- 2026-11-08 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 April 2025 release freeze, the product page still offering the beta download, and both threads stand unchanged.
- 2026-11-16 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 (April 15, 2025) release freeze, the product page still offering the beta download, and both threads (948 points, 2 points) stand unchanged.
- 2026-11-22 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 (2025-04-15) release freeze, the product page still offering the download, and both threads (948 points, 2 points) stand unchanged.
- 2026-12-07 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 (2025-04-15) release freeze, the product page still offering the download, and both threads (948 points, 2 points) stand unchanged.
- 2026-12-11 - Rotation re-verification, all cited URLs re-fetched live: the archived flag, the June 2, 2026 last push, the v1.3.4 (2025-04-15) release freeze (the tag still marked prerelease, which is why the API exposes no latest release), the product page still offering the download, and both threads (948 points, 2 points) stand unchanged; the dark-theme chart URL's batched 403 cleared to 200 on a solo retry.
- 2026-12-16 - Rotation re-verification caught the status change: the GitHub API reads the repository not archived on 2026-12-16 (the flag stood through the December 11 check), following the December 11 "update readme!" commit, the first push since June 2, 2026, with v1.3.4 (April 2025) still the newest tagged release and both threads unchanged (948 points, 2 points); Status, the definition line, and the archive caution rewritten from dead-as-maintained to dormant with the archive lifted, the index one-liner corrected, and the References lines appended.
- 2026-12-19 - The pivot caught: the repository returned from dormancy as a different product, the December 3 commit renaming Dispatch to the Void logo with an MIT LICENSE file replacing the legacy editor's Apache-2.0, a fresh v0.2.x release train (v0.2.36 through v0.2.40 on December 19) below the frozen v1.3.4, and the README directing editor users to voideditor/void-legacy and the legacy tag; definition, thesis, What it is, Status, Strengths, Cautions, Pricing with a seeded Price history, Compared to, and Bottom line rewritten, and the index one-liner and matrix cells corrected.
- 2026-12-20 - Volatile re-verification on the released signal: the train grew to v0.2.49, with v0.2.46 through v0.2.49 published December 20 above v0.2.41 through v0.2.43 published December 19, all bodies download links only, catching the same-day trap where the December 19 rewrite recorded the train at v0.2.40; the repository pushed December 20, 2026 (MIT, not archived).

- 2026-12-22 - Volatile re-verification on the released and pushed signals: the train grew to v0.2.52, with v0.2.50 through v0.2.52 published December 20 through 22 above v0.2.49, all bodies download links with no notes; the repository pushed December 22, 2026 (MIT, not archived).

- 2026-12-23 - Volatile re-verification on the released and pushed signals: the train grew to v0.2.66, with v0.2.53 through v0.2.66 published December 22 and 23 with download-link bodies above v0.2.52; the repository pushed December 23, 2026 (MIT, not archived).

- 2026-12-26 - Volatile re-verification on the pushed and released signals: recorded the fourteen download-link-only releases v0.2.67 through v0.2.80 (December 23 through 26, eight of them landing after the last-verified day's pass) above v0.2.66, the train head moving to v0.2.80 with the repository pushed December 26.
- 2026-12-28 - Volatile re-verification on the pushed and released signals: recorded v0.2.81 (December 28, download-link body) above v0.2.80 as the train head, the repository pushed December 28.

- 2026-12-30 - Volatile re-verification on the pushed and released signals: recorded v0.2.82 (December 30, download-link body) above v0.2.81 as the train head, the repository pushed December 30.

- 2026-12-31 - Volatile re-verification on the pushed and released signals: recorded v0.2.83 (December 30, download-link-only body) above v0.2.82 as the newest release; the repository pushed December 31.

- 2027-01-01 - Volatile re-verification on the pushed and released signals, recorded v0.2.84 through v0.2.86 (all January 1, download-link-only bodies) above v0.2.83 as the newest releases; the repository pushed January 1, 2027.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the surface layer this note belongs to
- [Zed](../zed/index.md) - the active open alternative
- [ai-tools-i-have-used](../../../ai-tools-i-have-used/index.md) - the pattern of tools stalling as attention moves

## References

- https://voideditor.com/ - product page and download, re-fetched 2026-12-19 now pitching swarms and shared memory
- https://voideditor.com/pricing - the pivot's tiers (Individual Free, Team $20 per seat per month with the first seat free and a 7-day trial, Enterprise contact-sales), fetched 2026-12-19
- https://api.github.com/repos/voideditor/void - the repository state: about 28.8k stars (as of 2026-10-16), MIT license field, pushed December 19, 2026, not archived, description and issues empty, read through the API 2026-12-19 (the HTML repo page URL this line once cited moved to the API read with the pivot)
- https://raw.githubusercontent.com/voideditor/void/main/README.md - the pivot pitch: desktop app for agent chats in copy-on-write worktrees, the cow-worktree package table, and the legacy pointers, fetched 2026-12-19
- https://api.github.com/repos/voideditor/void/releases - the release list: v0.2.52 (December 22, 2026) the newest with v0.2.50 through v0.2.52 published December 20 through 22 above v0.2.46 through v0.2.49 published December 20 above v0.2.41 through v0.2.43 published December 19 and v0.2.36 through v0.2.40 the revival day's first five, all bodies download links only, the first releases since v1.3.4 (2025-04-15), read through the authenticated API 2026-12-19 (at v0.2.40 newest) and again 2026-12-20 (the releases HTML page URL this line once cited moved to the API read) and again 2026-12-22 with v0.2.50 through v0.2.52 above v0.2.49
- https://raw.githubusercontent.com/voideditor/void/main/LICENSE - the MIT license text, Copyright (c) 2026 Glass Devtools, Inc., introduced by the December 3, 2026 commit describing the app renamed with the Void logo, fetched 2026-12-19 (resolves the preflight's license finding: Apache-2.0 belonged to the legacy editor)
- https://news.ycombinator.com/item?id=43927926 - the 948-point breakout thread, May 2025 (editor era)
- https://news.ycombinator.com/item?id=46274927 - the "after Void slowed down" thread, December 2025 (editor era)
