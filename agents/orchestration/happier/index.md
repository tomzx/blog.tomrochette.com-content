---
title: Happier
created: 2026-11-01
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, multi-agent, mobile, end-to-end-encryption]
readability: 3
audience_notes: >
  Engineers running coding agents on several machines who want to steer sessions from a phone or a second device without a vendor relay.
  Assumes you know what Claude Code, Codex, and OpenCode are.
---

Happier is an open-source, self-hostable control room that runs teams of 100-plus coding agents across your own machines and steers them from a phone, desktop, or browser.

**The bet is that supervision should follow you across devices with end-to-end encryption, so the control room is wherever you are instead of a desk-bound dashboard.**

## What it is

A desktop app (macOS, Windows, Linux), iOS and Android apps, and a web client, all attached to a CLI and daemon you install on your own machines.
Sessions sync through the hosted Happier Cloud relay or one you self-host, encrypted end to end either way, and the relay stores and forwards content it cannot read (README, as of 2026-12-05).
Sessions are E2E encrypted and can spawn subagents across agents: Claude asks Codex for a review, Codex delegates to Claude subagents, and you can switch agents mid-session.
Seventeen agents ship built in (Claude Code, Codex, OpenCode, Gemini CLI, Auggie, Qwen Code, Kimi, Kilo, Kiro, Devin, Pi, GitHub Copilot, Cursor, Grok, FX, Droid, Antigravity), thirty-plus more are claimed, and anything that speaks ACP adds from settings.
You approve, steer, review diffs, and commit from whichever device is in your hand, riding your existing agent subscriptions.
By the happier-dev org, repository created 2025-12-16, MIT licensed, docs at docs.happier.dev.

## Status

Active: 2,102 stars, 209 forks, and 212 open issues and pull requests as of 2026-11-01 (GitHub API), pushed 2026-11-25, with the v0.2.22 line shipping across the ui-web, ui-mobile, and ui-desktop tracks on 2026-11-17 (stack at v0.2.21 the same day), 100-plus releases on parallel dev tracks and the train pushing daily. Main, pushed 2026-11-25, carries a release materialized as 2026-11-25.1 with no new GitHub tag, beside an unreleased Claude fix that correlates prompt echoes before terminal injection (GitHub API, as of 2026-11-25).
As of 2026-12-01 the v0.2.26 line has shipped across web and desktop: ui-web-v0.2.26 (2026-11-30), ui-desktop-v0.2.26, and server-v0.2.26 (both 2026-12-01, ACP replies staying with the messages that prompted them and fresh reasoning no longer merging into an earlier answer), with the stable pointers moving 2026-12-01, after the v0.2.25 line across ui-web, ui-mobile, ui-desktop, and server (all 2026-11-30, sharing Pi's native terminal, continuing the last Pi session, and resuming sessions in the background from the CLI) and the v0.2.24 line (ui-web, ui-mobile, and ui-desktop on 2026-11-28, server on 2026-11-29), with cli-v0.2.25 released 2026-12-01 (GitHub releases feed).
As of 2026-12-03 the v0.2.27 line has opened with ui-mobile-v0.2.27 (2026-12-02, the native Markdown crash fix from the urgent December 1 update folded in) and ui-web-v0.2.27, while stack-v0.2.27-preview.1 (2026-12-03) announces the preview channel no longer receives updates (switch to Stable or Dev) and ui-web-v0.2.27-dev.437 (2026-12-03) is a nightly dev build, per the GitHub releases feed.
As of 2026-12-05 the feed's newest entries are server-v0.2.28-preview.1 and server-v0.2.28-dev.1 (both 2026-12-03, prereleases whose notes announce that the preview channel no longer receives updates) above the v0.2.27 line's ui-mobile-v0.2.27 and ui-web-v0.2.27 (both 2026-12-02), with the default branch pushed 2026-12-05 and 345 open issues and pull requests on that date (GitHub API), the default branch pushed 2026-12-14 as of the 2026-12-14 re-verification.
As of 2026-12-17 the v0.2.29 line has shipped ui-web-v0.2.29 and server-v0.2.29 (both 2026-12-17) past the ui-web-v0.2.28 line (2026-12-07), with stack-v0.2.28 (2026-12-17) on the stack line and the ui-web-stable and stack-stable pointers re-cut 2026-12-17, per the GitHub releases feed.
As of 2026-12-05 the `@happier-dev/cli` npm package reads 61 versions since its first (0.1.0-preview.72.1, 2026-02-13), npm latest at 0.2.26 (published 2026-12-02, up from 0.2.21 on 2026-11-19) with the next tag at 0.2.27-preview.1, and October 2026 downloads answering 4,234 on re-read (3,624 on 2026-11-19; npm registry and downloads API).

As of 2026-12-09 Happier's release line stands at ui-mobile-v0.2.28 and ui-web-v0.2.28 (both 2026-12-07), per the GitHub releases feed.
As of 2026-12-19 the v0.2.29 line's dev builds have run to ui-web-v0.2.29-dev.6, ui-desktop-v0.2.29-dev.5, server-v0.2.29-dev.7, and stack-v0.2.28-dev.5 (all 2026-12-18 or 2026-12-19), with no new stable tag past the v0.2.28 line, per the GitHub releases feed.
As of 2026-12-20 main pushed 2026-12-20 with the v0.2.29 line's dev builds still the newest cuts and ui-web-v0.2.29 (2026-12-17) the newest stable-tagged head (GitHub API).
As of 2026-12-22 the v0.2.29 line's dev builds have run to ui-web-v0.2.29-dev.9, ui-desktop-v0.2.29-dev.7, server-v0.2.29-dev.9, and stack-v0.2.28-dev.8 (all 2026-12-21), with no new stable tag past ui-web-v0.2.29 (2026-12-17), per the GitHub releases feed.

As of 2027-01-01 the dev trains ride past those stable heads (ui-web-v0.2.31-dev.3, ui-desktop-v0.2.31-dev.2, stack-v0.2.30-dev.3, and server-v0.2.30-dev.3, 2026-12-31 to 2027-01-01) with the default branch pushed 2026-12-31 (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=happier-dev/happier&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=happier-dev/happier&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=happier-dev/happier&type=date&legend=top-left" />
</picture>

Zero independent coverage found: a Hacker News story search returns no thread about the project as of 2026-12-05, so the footprint is the repository, the CLI downloads, and the docs site itself.

As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) with the stable line moved to ui-web-v0.2.30 and ui-desktop-v0.2.30 (both 2026-12-24), past ui-web-v0.2.29 (2026-12-17), with the v0.2.29 line's dev builds continuing (GitHub API).
As of 2026-12-30 the stable heads read ui-web-v0.2.31 and ui-desktop-v0.2.31 (both 2026-12-29) with stack-v0.2.30 (2026-12-29) on the stack line, past the v0.2.30 stable heads recorded here (GitHub releases feed).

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
- [Happy Coder](../happy-coder/index.md): the encrypted mobile client wrapping Claude Code and Codex; Happier widens to seventeen-plus agents and desktop control.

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

## See also

- [OpenHarness](../openharness/index.md) - the multi-machine command center precedent this admission rides
- [T3 Code](../t3code/index.md) - the subscription-riding multi-client control surface
- [Happy Coder](../happy-coder/index.md) - the encrypted mobile client this widens on
- [hcom](../hcom/index.md) - the messaging-fabric alternative that keeps your own terminal setup

## References

- https://api.github.com/repos/happier-dev/happier - stars, license, activity, and creation date as of 2026-11-01
- https://raw.githubusercontent.com/happier-dev/happier/HEAD/README.md - the control-room model, supported agents, encryption, and install paths
- https://api.github.com/repos/happier-dev/happier/releases?per_page=100 - the 100-release dev train
- https://registry.npmjs.org/@happier-dev/cli - the CLI package, 61 versions with latest 0.2.26 and next 0.2.27-preview.1 (as of 2026-12-05; 50 versions and latest 0.2.21 on 2026-11-19)
- https://api.npmjs.org/downloads/point/2026-10-01:2026-10-31/@happier-dev/cli - October 2026 downloads (3,624 on 2026-11-19, 4,234 on re-read 2026-12-05)
- https://happier.dev/ - the product site
- https://docs.happier.dev/releases - the release channels documentation
- https://hn.algolia.com/api/v1/search?query=happier&tags=story&hitsPerPage=20 - the zero-story Hacker News footprint as of 2026-11-01
- https://happier.dev/plans - the Happier Cloud Free, Lite, and Plus plans, the Supporter Pack, and the Teams announcement (arriving with 0.3), as of 2026-12-09.
