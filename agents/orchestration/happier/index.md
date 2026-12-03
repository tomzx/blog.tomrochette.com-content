---
title: Happier
created: 2026-11-01
updated: 2026-12-03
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
Sessions are E2E encrypted and can spawn subagents across agents: Claude asks Codex for a review, Codex delegates to Claude subagents, and you can switch agents mid-session.
Seventeen agents ship built in (Claude Code, Codex, OpenCode, Gemini CLI, Auggie, Qwen Code, Kimi, Kilo, Kiro, Devin, Pi, GitHub Copilot, Cursor, Grok, FX, Droid, Antigravity), thirty-plus more are claimed, and anything that speaks ACP adds from settings.
You approve, steer, review diffs, and commit from whichever device is in your hand, riding your existing agent subscriptions.
By the happier-dev org, repository created 2025-12-16, MIT licensed, docs at docs.happier.dev.

## Status

Active: 2,102 stars, 209 forks, and 212 open issues and pull requests as of 2026-11-01 (GitHub API), pushed 2026-11-25, with the v0.2.22 line shipping across the ui-web, ui-mobile, and ui-desktop tracks on 2026-11-17 (stack at v0.2.21 the same day), 100-plus releases on parallel dev tracks and the train pushing daily. Main, pushed 2026-11-25, carries a release materialized as 2026-11-25.1 with no new GitHub tag, beside an unreleased Claude fix that correlates prompt echoes before terminal injection (GitHub API, as of 2026-11-25).
As of 2026-12-01 the v0.2.26 line has shipped across web and desktop: ui-web-v0.2.26 (2026-11-30), ui-desktop-v0.2.26, and server-v0.2.26 (both 2026-12-01, ACP replies staying with the messages that prompted them and fresh reasoning no longer merging into an earlier answer), with the stable pointers moving 2026-12-01, after the v0.2.25 line across ui-web, ui-mobile, ui-desktop, and server (all 2026-11-30, sharing Pi's native terminal, continuing the last Pi session, and resuming sessions in the background from the CLI) and the v0.2.24 line (ui-web, ui-mobile, and ui-desktop on 2026-11-28, server on 2026-11-29), with cli-v0.2.25 released 2026-12-01 (GitHub releases feed).
As of 2026-12-03 the v0.2.27 line has opened with ui-mobile-v0.2.27 (2026-12-02, the native Markdown crash fix from the urgent December 1 update folded in) and ui-web-v0.2.27, while stack-v0.2.27-preview.1 (2026-12-03) announces the preview channel no longer receives updates (switch to Stable or Dev) and ui-web-v0.2.27-dev.437 (2026-12-03) is a nightly dev build, per the GitHub releases feed.
The `@happier-dev/cli` npm package (first version 2026-02-21) is at latest 0.2.21 (npm, as of 2026-11-19, up from 0.2.20 on 2026-11-12), with 3,624 downloads in October 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=happier-dev/happier&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=happier-dev/happier&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=happier-dev/happier&type=date&legend=top-left" />
</picture>

Zero independent coverage found: a Hacker News story search returns no thread about the project as of 2026-11-19, so the footprint is the repository, the CLI downloads, and the docs site itself.

## Strengths

- **Cross-agent subagent spawning is the differentiator: sessions that hand work between CLIs answer the multi-model workflow most multiplexers leave to you.**
- The E2E-encrypted, self-hosted design keeps session content off a vendor relay, unlike the hosted-relay mobile clients.
- Device continuity is thorough: switch agents mid-session, pick up the same session from phone, desktop, or browser.

## Cautions

- No independent coverage at all as of 2026-11-19; adoption evidence is the star count and CLI downloads, both young.
- The CLI sits at 0.2.x on a daily dev train, so expect churn and occasional breaking moves.
- The "teams of 100+ agents" scale claim has no published third-party benchmark behind it.

## Pricing

Free and open source under MIT, self-hosted.
No paid tier found as of 2026-11-01; you bring your existing agent subscriptions.

## Compared to

- [OpenHarness](../openharness/index.md): the native command center across linked machines with phone, web, and desk-device clients; Happier is the MIT, browser-and-mobile-first counterpart.
- [T3 Code](../t3code/index.md): the control surface driving six CLIs from native clients on your subscriptions; Happier adds cross-agent subagents and self-hosted encryption.
- [Happy Coder](../happy-coder/index.md): the encrypted mobile client wrapping Claude Code and Codex; Happier widens to seventeen-plus agents and desktop control.

## Bottom line

**Recommended for engineers running many agents across several machines who want encrypted phone steering without a vendor relay.**
Not for board-and-worktree workflows, which it does not model, and not for anyone who needs a battle-tested 1.0.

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

## See also

- [OpenHarness](../openharness/index.md) - the multi-machine command center precedent this admission rides
- [T3 Code](../t3code/index.md) - the subscription-riding multi-client control surface
- [Happy Coder](../happy-coder/index.md) - the encrypted mobile client this widens on
- [hcom](../hcom/index.md) - the messaging-fabric alternative that keeps your own terminal setup

## References

- https://api.github.com/repos/happier-dev/happier - stars, license, activity, and creation date as of 2026-11-01
- https://raw.githubusercontent.com/happier-dev/happier/HEAD/README.md - the control-room model, supported agents, encryption, and install paths
- https://api.github.com/repos/happier-dev/happier/releases?per_page=100 - the 100-release dev train
- https://registry.npmjs.org/@happier-dev/cli - the CLI package, 50 versions, latest 0.2.21 (as of 2026-11-19)
- https://api.npmjs.org/downloads/point/2026-10-01:2026-10-31/@happier-dev/cli - October 2026 downloads (3,624)
- https://happier.dev/ - the product site
- https://docs.happier.dev/releases - the release channels documentation
- https://hn.algolia.com/api/v1/search?query=happier&tags=story&hitsPerPage=20 - the zero-story Hacker News footprint as of 2026-11-01
