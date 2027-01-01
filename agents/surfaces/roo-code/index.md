---
title: Roo Code
created: 2026-08-26
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, surfaces, ai-editors, open-source, byok]
readability: 3
audience_notes: >
  Engineers who used Roo Code or are choosing among Cline-lineage VS Code extensions, and anyone tracking consolidation among open-source coding agents.
  Assumes you know what a fork is and what BYOK means.
---

Roo Code was an Apache-2.0 VS Code extension coding agent forked from Cline, with a mode system and its own Cloud and Router products; its team sunset the whole suite on May 15, 2026 to build Roomote, a cloud coding agent.

**The sunset notice's own words, "we don't believe IDEs are the future of coding", are the category's bluntest epitaph: the fork-and-extend extension generation died not by losing to Copilot but by its own makers deciding the IDE was the dead end.**

## What it is

A VS Code extension (marketplace id RooVeterinaryInc.roo-cline, 2,107,585 installs as of 2026-10-27; the listing itself now returns 404, removed from the marketplace as of 2026-11-06) forked from Cline in early 2025, initially as "Roo Cline".
**Its differentiator was modes**: built-in code, architect, ask, and debug personas plus fully custom modes, each with its own rules, and an orchestrator mode that delegated subtasks to child modes.
Rules came from `.roorules` files and directories, and the [custom instructions docs](https://roocodeinc.github.io/Roo-Code/features/custom-instructions) show it also read AGENTS.md from the workspace root when present and enabled.
MCP servers were supported throughout, with [dedicated docs](https://roocodeinc.github.io/Roo-Code/features/mcp/overview), and BYOK to any provider including [Ollama](https://roocodeinc.github.io/Roo-Code/providers/ollama) for local models.

## Status

Dead, sunset on a published schedule.
The [announcement](http://web.archive.org/web/20260508092828/https://roocode.com/blog/sunsetting-roo-code-extension-cloud-and-router) (2026-04-20, the live URL now serves the pivot product) committed to supporting everything through May 15, shutting down Roo Code Cloud and Router with refunds, and archiving the extension repo.
The evidence matches: the last release (v3.54.0) and the last push both landed 2026-05-15, the repository now carries GitHub's archived flag, and the repo shows 24,275 stars as of 2026-10-16 with 545 open issues and 479 open pull requests as of 2026-12-14 (the combined count the earlier readings tracked as 1,031).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=RooCodeInc/Roo-Code&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=RooCodeInc/Roo-Code&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=RooCodeInc/Roo-Code&type=date&legend=top-left" />
</picture>

The announcement claimed "past 3m extension downloads" and pointed users to Cline, which "incorporated much of what we built".
**The team's new product is [roomote.dev](https://roomote.dev/), a cloud coding agent now pitched as the one you actually own: it runs your dev environment, verifies its work, reviews its code with a different model, and hands back PRs with live previews on infrastructure you control, and roocode.com now sells that instead.**

## Strengths

- The mode system was the most expressive role model in the extension generation, and Cline absorbing it is direct confirmation it worked.
- Read AGENTS.md natively on top of its own .roorules, so rule files ported.
- A 4.7 marketplace rating across about two million installs, among the best in this category's history.
- The sunset was unusually clean: a schedule, refunds, and a named successor.

## Cautions

- Unmaintained by decision, with 545 open issues and 479 open pull requests accumulating since May.
- The recommended successor is Cline, its own upstream; forks of Roo (Kilo Code, the community's ZooCode, and others) carry the code on but split the community further.
- Roomote is a different product category, so this is an exit, not a migration path.
- The [28-point HN thread](https://news.ycombinator.com/item?id=47851734) on the shutdown read it as fork economics: forking an actively maintained repo for commercial purposes means competing with your upstream where moats are weak.

## Pricing

The extension was free and open source with BYOK.
Roo Code Cloud and Router were paid until the shutdown, with unused balances refunded.

## Compared to

- [Cline](../../harnesses/cline/index.md): the upstream that outlived the fork and absorbed its best ideas; the recommended and correct landing spot.
- [Continue](../continue/index.md): the same generation's other death, by acquisition instead of pivot.
- [Void](../void/index.md): the fellow open-source surface that stalled rather than sunset, a quieter version of the same story.

## Bottom line

**Recommended only as a case study in fork economics and category exit.**
I would not install it today; the sunset post itself tells you where to go.
The disagreeable claim I will defend: Roo's death was not failure, its team correctly priced where value was moving (cloud execution) and left before the extension market forced the same exit on everyone else.

## Changes

- 2026-08-26 - Created as a Surfaces death record covering the scheduled sunset, the May 2026 support end, and the pivot to roomote.dev.
- 2026-09-12 - Added ZooCode alongside Cline as community forks carrying the code forward.
- 2026-09-24 - Refreshed the marketplace install counter to 2,032,553, still ticking on the dead extension; repository state unchanged (archived, last push and final release May 15, 2026).
- 2026-10-07 - Added the RooCodeInc/Roo-Code star history chart to the Status section.
- 2026-10-19 - Rotation re-verification, all eleven cited URLs re-fetched live: the archived repository, the final v3.54.0 release, the sunset post, and the fork-economics thread stand; aligned the open-issue count to 1,030 in Cautions, where it read 1,033 against Status and the API, and refreshed the marketplace counter to 2,087,879 installs.
- 2026-10-27 - Rotation re-verification, all cited URLs re-fetched live: the archived repository, the final v3.54.0 release, the sunset post, the fork-economics thread, the pivot coverage, and roomote.dev stand; the marketplace counter refreshed to 2,107,585 installs and the open-issue count to 1,031.
- 2026-11-06 - Rotation re-verification, all cited URLs re-fetched live: the archived repository (pushed May 15, 2026, not unarchived), the final v3.54.0 release, the sunset post, the fork-economics thread (28 points), the pivot coverage, and roomote.dev stand; the marketplace listing now returns 404, the extension removed from the marketplace, so the install counter has nowhere left to tick, and the open-work split reads 551 issues and 480 pull requests.
- 2026-11-15 - Rotation re-verification, all cited URLs re-fetched live: the archived repository (pushed May 15, 2026, not unarchived), the final v3.54.0 release, the sunset post, the fork-economics thread (28 points), and roomote.dev stand; the open-work split ticked down to 548 issues and 480 pull requests, roomote.dev's pitch now leads with self-hosted, source-available, and model-agnostic, and the thenewstack.io pivot article serves a 403 bot wall to curl while webfetch reads it in full, so the citation stands with the wall recorded.
- 2026-11-21 - Rotation re-verification, all cited URLs re-fetched live: the archived repository (still pushed May 15, 2026, not unarchived), the final v3.54.0 release, the archived sunset post, the fork-economics thread (28 points), and roomote.dev (its pitch still self-hosted, source-available, single-tenant, and model-agnostic) stand; the marketplace listing still returns 404 and the thenewstack.io article still serves its 403 wall to curl while webfetch reads it in full.
- 2026-12-02 - Rotation re-verification, all eight cited URLs re-fetched live: the archived repository (still pushed May 15, 2026, not unarchived), the final v3.54.0 release, the archived sunset post, the fork-economics thread, roomote.dev, and The New Stack write-up (curl 403, read in full through the web fetch path) stand; the marketplace listing is still 404, kept as the evidence of absence.
- 2026-12-09 - Rotation re-verification, all cited URLs re-fetched live: the archived repository (still pushed May 15, 2026, not unarchived), the final v3.54.0 release, the archived sunset post, the fork-economics thread, roomote.dev, and The New Stack write-up (curl 403, the wall standing) all stand; the marketplace listing still returns 404, kept as the evidence of absence.
- 2026-12-14 - Rotation re-verification, all cited URLs re-fetched live: the archived repository (still pushed May 15, 2026, not unarchived), the final v3.54.0 release, the archived sunset post, the fork-economics thread, and The New Stack write-up (curl 403, the wall standing) all stand; the marketplace listing still returns 404, kept as the evidence of absence, the open-work split ticked down to 545 issues and 479 pull requests, and roomote.dev's pitch now leads with the cloud coding agent you actually own, work verified and reviewed by a second model, and infrastructure you control.
- 2026-12-20 - Rotation re-verification, all cited URLs re-fetched live: the archived repository (still pushed May 15, 2026, not unarchived), the final v3.54.0 release, the archived sunset post, the fork-economics thread, and The New Stack write-up (curl 403, the wall standing) all stand, the open-work split re-read unchanged at 545 issues and 479 pull requests, the marketplace listing still 404 as the evidence of absence, and roomote.dev's pitch unchanged.
- 2026-12-27 - Rotation re-verification, every cited URL re-fetched live: the archived repository (still pushed May 15, 2026, not unarchived), the final v3.54.0 release, the archived sunset post, the fork-economics thread (28 points), and roomote.dev's pitch all stand, the open-work split re-read unchanged at 545 issues and 479 pull requests, The New Stack article still serving its 403 wall to curl while reading in full, and the marketplace listing re-checked with a browser user agent answering a plain 404, confirming removal rather than a wall after this run's batched check returned a non-200 status to the script user agent.

- 2027-01-01 - Rotation re-verification, every cited URL re-fetched live: the archived repository (still pushed May 15, 2026, not unarchived), the final v3.54.0 release, the archived sunset post, the fork-economics thread (28 points), and roomote.dev's pitch all stand, the open-work split re-read unchanged at 545 issues and 479 pull requests, The New Stack article still serving its 403 wall to curl while reading in full, and the marketplace listing still answering its 404 as the evidence of absence.

## See also

- [Cline](../../harnesses/cline/index.md) - the upstream and successor
- [Continue](../continue/index.md) - the acquisition death completing the pattern
- [Void](../void/index.md) - the stall death next door
- [VS Code + Copilot](../vscode-copilot/index.md) - the host surface all three lived in

## References

- http://web.archive.org/web/20260508092828/https://roocode.com/blog/sunsetting-roo-code-extension-cloud-and-router - the sunset announcement, archived (live URL repurposed), re-fetched 2026-11-15, re-fetched again 2026-11-21 unchanged
- https://github.com/RooCodeInc/Roo-Code - repository state, license, re-verified 2026-11-15, re-verified again 2026-11-21
- https://api.github.com/repos/RooCodeInc/Roo-Code - last push 2026-05-15, archived flag, stars, forks, issues as of 2026-10-16; re-fetched 2026-11-15 (still archived, still pushed May 15), re-fetched again 2026-11-21 unchanged, re-fetched 2026-12-14 (still archived, still pushed May 15, 1,024 open)
- https://github.com/RooCodeInc/Roo-Code/releases - v3.54.0, 2026-05-15, the final release, re-verified 2026-11-15 through the releases API, re-verified again 2026-11-21 unchanged
- https://news.ycombinator.com/item?id=47851734 - the shutdown thread with the fork-economics critique, re-verified 2026-11-15 (28 points), re-verified again 2026-11-21 unchanged
- https://thenewstack.io/roo-code-cloud-ides-ai-coding/ - press coverage of the pivot, re-fetched 2026-11-15 (the article serves a 403 bot wall to curl while webfetch reads it in full), wall and article confirmed standing on the 2026-11-21 re-fetch
- https://roomote.dev/ - where the team went, re-fetched 2026-11-15 (the pitch now leads with self-hosted, source-available, single-tenant, model-agnostic), confirmed standing on the 2026-11-21 re-fetch; re-fetched 2026-12-14, the pitch now leading with the cloud coding agent you actually own, work verified and reviewed by a second model, and live-preview PRs on infrastructure you control
- https://marketplace.visualstudio.com/items?itemName=RooVeterinaryInc.roo-cline - install count and rating, as of 2026-10-27 (2,107,585 installs; 4.7 average rating; the listing still carried the shutdown notice pointing to ZooCode and Cline); the listing now returns 404 as of 2026-11-06, the extension removed from the marketplace; still 404 on 2026-12-02 and 2026-12-14, kept as the evidence of absence; re-checked 2026-12-27 with a browser user agent after this run's batched check answered a non-200 status to the script user agent, reading a plain 404 again, the removal reading confirmed <!-- preflight-allow: https://marketplace.visualstudio.com/items?itemName=RooVeterinaryInc.roo-cline -->
