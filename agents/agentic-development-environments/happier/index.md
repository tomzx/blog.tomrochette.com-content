---
title: Happier
created: 2026-11-01
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, agentic-development-environments, llm=glm-5.4, multi-agent, mobile, end-to-end-encryption]
readability: 3
audience_notes: >
  Engineers running coding agents on several machines who want to steer sessions from a phone or a second device without a vendor relay.
  Assumes you know what Claude Code, Codex, and OpenCode are.
---

Happier is an open-source, self-hostable control room that runs teams of 100-plus coding agents across your own machines and steers them from a phone, desktop, or browser.

**The bet is that supervision should follow you across devices with end-to-end encryption, so the control room is wherever you are instead of a desk-bound dashboard.**

## What it is

A control room from the happier-dev org for teams of coding agents: desktop apps for macOS, Windows, and Linux, iOS and Android apps, and a web client, all attached to a CLI and daemon you run on your own machines.
Sessions sync end to end encrypted through the hosted Happier Cloud relay or one you self-host, and you approve, steer, review diffs, and commit from whichever device is in hand, with subagents spawning across agents (Claude asking Codex for a review, for example).
Seventeen agent CLIs ship built in, and anything that speaks ACP adds from settings, riding your existing agent subscriptions.
Free and open source under MIT.

## Status

**Active.**
Pushed 2026-12-31 (GitHub API, as of 2027-01-01).
345 open issues and pull requests as of 2026-12-05 (GitHub API).
Latest stable release ui-web-v0.2.31, published 2026-12-29, with ui-desktop-v0.2.31 and stack-v0.2.30 the same day.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=happier-dev/happier&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=happier-dev/happier&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=happier-dev/happier&type=date&legend=top-left" />
</picture>

## Strengths

- **Cross-agent subagent spawning is the differentiator: sessions that hand work between CLIs answer the multi-model workflow most multiplexers leave to you.**
- Sessions stay end-to-end encrypted whether they sync through your own relay or the hosted Happier Cloud one, which the README says stores and forwards content it cannot read.
- Device continuity is thorough: switch agents mid-session, pick up the same session from phone, desktop, or browser.

## Cautions

- No independent coverage at all as of 2026-12-05; adoption evidence is the star count and CLI downloads, both young.
- The CLI sits at 0.2.x on a daily dev train, so expect churn and occasional breaking moves.
- The preview channel stopped receiving updates with the stack-v0.2.27-preview.1 and server-v0.2.28-preview.1 notes of 2026-12-03, which tell `hprev` users to switch to Stable or Dev, while the README and the release-channels docs still present preview as one of three live channels.
- The "teams of 100+ agents" scale claim has no published third-party benchmark behind it.

## Pricing

The self-hosted relay is free under the MIT license, with history, file, and people limits you set yourself, and your agents keep using your own subscriptions (happier.dev plans page, as of 2026-12-09).
A hosted Happier Cloud relay sells plans that buy longer session history.
Free costs $0 with every feature, sessions kept 60 days after their last activity, up to 50 pins, and subagent transcripts for 7 days.
Lite costs $2.99 a month for sessions kept 90 days, 100 pins, transcripts for 14 days, and the Supporter Pack.
Plus costs $6.99 a month for sessions kept a year, 500 pins, transcripts for 30 days, and the Supporter Pack.
The Supporter Pack costs from $3 monthly or once and adds a supporter number, a pass and badge in the app, and an optional listing on the supporters wall, and Lite on Happier Cloud includes it.
The page adds that nothing changes until everyone on Happier Cloud has had 30 days' notice in the app.
The page now also announces Teams, arriving with Happier 0.3: the first three people free, then $10 a person a month, with members of a seat-paying team getting Plus history and every team feature at every size; cloud file storage limits are planned for the same release.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-11-01 | self-hosted | no paid tier found at creation; the app free and open source under MIT | https://happier.dev/ |
| 2026-12-05 | Happier Cloud Free, Lite, Plus | hosted plans listed at Free $0, Lite $2.99 a month, and Plus $6.99 a month, with a Supporter Pack from $3, first seen on the rotation re-fetch | https://happier.dev/plans |
| 2026-12-09 | Teams | announced, not yet live: arriving with Happier 0.3, the first three people free, then $10 a person a month, seats carrying Plus history | https://happier.dev/plans |

## Compared to

- [OpenHarness](../openharness/index.md): the native command center across linked machines with phone, web, and desk-device clients; Happier is the MIT, browser-and-mobile-first counterpart.
- [T3 Code](../t3code/index.md): the control surface driving six CLIs from native clients on your subscriptions; Happier adds cross-agent subagents and self-hosted encryption.
- [Happy Coder](../../orchestration/happy-coder/index.md): the encrypted mobile client wrapping Claude Code and Codex; Happier widens to seventeen-plus agents and desktop control.

## Bottom line

**Recommended for engineers running many agents across several machines who want encrypted phone steering without a vendor relay.**
Not for anyone who needs a battle-tested 1.0 or a kanban board, which the README does not describe.

## Changes

- 2026-11-01 - Created.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04 and the npm CLI latest to 0.2.20.
- 2026-11-12 - Rotation re-verification (every cited URL re-fetched live: repo API, README, releases, npm package and downloads, site, releases docs, HN search); the push date refreshed to 2026-11-12, the npm CLI still 0.2.20, and the zero-coverage HN record standing.
- 2026-11-19 - Rotation re-verification (every cited URL re-fetched live: repo API, README, releases, npm package and downloads, site, releases docs, HN search); recorded the v0.2.22 UI line (2026-11-17) across the ui-web, ui-mobile, and ui-desktop tracks with stack at v0.2.21, the npm CLI at 0.2.21, the push date refreshed to 2026-11-19, the zero-coverage HN record standing.
- 2026-11-25 - Volatile refresh: the push date refreshed to 2026-11-25, the v0.2.22 line still the latest GitHub releases while a 2026-11-25.1 release was materialized on main; main's unreleased batch recorded (a Claude prompt-echo correlation fix before terminal injection, and desktop relay and file-save test fixes).
- 2026-11-27 - Volatile refresh: recorded the v0.2.23 line shipping (ui-web-v0.2.23 on 2026-11-25, ui-mobile-v0.2.23 on 2026-11-26, the stable pointers moving the same day).
- 2026-11-29 - Volatile refresh: recorded the v0.2.24 line shipping across web, mobile, and desktop (2026-11-28) with server-v0.2.24 (2026-11-29).
- 2026-12-01 - Volatile refresh: recorded the v0.2.25 line (ui-web, ui-mobile, ui-desktop, and server, all 2026-11-30) and the v0.2.26 line (ui-web 2026-11-30, ui-desktop and server 2026-12-01) with cli-v0.2.25 (2026-12-01).
- 2026-12-03 - Volatile refresh: recorded the v0.2.27 line opening with ui-mobile-v0.2.27 (2026-12-02, the Markdown crash fix folded in) and ui-web-v0.2.27, stack-v0.2.27-preview.1 (2026-12-03) retiring the preview channel, and a v0.2.27 dev nightly, releases the pushed-only signal carried.
- 2026-12-05 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations through `gh api`); recorded the server-v0.2.28 preview and dev prereleases (2026-12-03) whose notes retire the preview channel (Caution added), npm latest 0.2.26 across 61 versions since 2026-02-13 with October 2026 downloads re-read at 4,234, the README's start-a-session-in-its-own-worktree capability replacing the no-worktree reading, and the Plans page's paid tiers (Happier Cloud Free, Lite $2.99 and Plus $6.99 a month, Supporter Pack from $3) recorded in Pricing, a new Price history table, and the matrix cells.
- 2026-12-09 - Volatile refresh: recorded the release line advancing to ui-mobile-v0.2.28 and ui-web-v0.2.28 (both 2026-12-07).
- 2026-12-09 - Plans re-read per the coordinator handoff after the v0.2.28 stable move: the Free, Lite, Plus, and Supporter Pack terms stand unchanged since 2026-12-05, and the page now announces Teams (arriving with Happier 0.3, the first three people free, then $10 a person a month, seats carrying Plus history), recorded in Pricing, a Price history row, and the matrix price cell; the stale no-paid-tier line under the table removed.
- 2026-12-14 - Rotation re-verified: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the plans page tiers re-read and unchanged (Free $0, Lite $2.99, Plus $6.99, the Supporter Pack from $3), the ui-web-v0.2.28 line (2026-12-07) still the release head, and the default branch pushed 2026-12-14.
- 2026-12-17 - Recorded the v0.2.29 line (ui-web and server, both 2026-12-17) past the ui-web-v0.2.28 line, with stack-v0.2.28 (2026-12-17) and the stable pointers re-cut.
- 2026-12-22 - Volatile refresh: recorded the v0.2.29 dev builds advancing to ui-web-v0.2.29-dev.9, ui-desktop-v0.2.29-dev.7, server-v0.2.29-dev.9, and stack-v0.2.28-dev.8 (all 2026-12-21).
- 2026-12-25 - Volatile refresh: recorded ui-web-v0.2.30 and ui-desktop-v0.2.30 (both 2026-12-24) as the stable heads past ui-web-v0.2.29 with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the agent-CLI enumeration, the repository-creation date, the docs pointer, and the fetch trail; the facts and the references that still ground claims are unchanged.
- 2027-01-02 - Moved to the agentic development environments category on the owner's instruction; See-also links repointed and the category tag swapped.

## See also

- [OpenHarness](../openharness/index.md) - the multi-machine command center precedent this admission rides
- [T3 Code](../t3code/index.md) - the subscription-riding multi-client control surface
- [Happy Coder](../../orchestration/happy-coder/index.md) - the encrypted mobile client this widens on
- [hcom](../../orchestration/hcom/index.md) - the messaging-fabric alternative that keeps your own terminal setup

## References

- https://api.github.com/repos/happier-dev/happier - license, activity, and creation date as of 2026-11-01
- https://raw.githubusercontent.com/happier-dev/happier/HEAD/README.md - the control-room model, supported agents, encryption, and install paths
- https://api.github.com/repos/happier-dev/happier/releases?per_page=100 - the 100-release dev train
- https://registry.npmjs.org/@happier-dev/cli - the CLI package grounding the 0.2.x line (latest 0.2.26 as of 2026-12-05)
- https://api.npmjs.org/downloads/point/2026-10-01:2026-10-31/@happier-dev/cli - October 2026 downloads grounding the CLI-downloads adoption evidence in Cautions
- https://happier.dev/ - the product site
- https://docs.happier.dev/releases - the release channels documentation
- https://hn.algolia.com/api/v1/search?query=happier&tags=story&hitsPerPage=20 - the zero-story Hacker News footprint as of 2026-11-01
- https://happier.dev/plans - the Happier Cloud Free, Lite, and Plus plans, the Supporter Pack, and the Teams announcement (arriving with 0.3), as of 2026-12-09.
