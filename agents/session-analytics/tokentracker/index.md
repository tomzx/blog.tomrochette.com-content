---
title: TokenTracker
created: 2026-11-29
updated: 2026-12-22
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, session-analytics, cost-tracking, token-usage, desktop, open-source]
readability: 3
audience_notes: >
  Engineers who want one local dashboard and a menu bar or tray app for token usage, cost, and provider limits across many coding CLIs, and anyone comparing the token-ledger tools in this category.
  Assumes you know what a session file, a hook, and a token price are.
---

TokenTracker is a free, MIT-licensed CLI and native desktop app that reads the local logs of the 53 tools its README detection table lists (the headline reads 49), shows token usage, estimated cost, and provider limit windows in a dashboard and in menu bar or tray widgets, and never stores prompts.

**TokenTracker is the token-ledger tool with the widest claimed table and the most surfaces in this category (dashboard, desktop apps, widgets, a desktop pet, achievements), and its cost is a default-on telemetry stack and a paid cloud tier that the ccusage and Tokscale baselines do not carry.**

## What it is

One npm package, `tokentracker-cli` (Node 20 or newer), puts a `tokentracker` command on your path: the first run installs hooks into every supported tool it finds (a SessionEnd hook in Claude Code's `settings.json`, a notify hook in Codex's `config.toml`, passive log readers for the rest), syncs the usage already on disk, and opens a dashboard on localhost:7680.
Counts land in a local SQLite store in 30-minute UTC buckets, and costs come from LiteLLM's public pricing catalog (2,200-plus models, refreshed daily with a 24-hour cache and a bundled offline snapshot) plus curated overrides for tools the catalog misses.
Native apps ship for macOS (menu bar), Windows (system tray), and Linux (AppImage, deb, rpm), each bundling its own Node runtime and the dashboard in a native webview, with four desktop widgets, a desktop pet that reacts to coding activity, fifteen achievement tracks, and limit windows for eighteen providers.
Three things are opt-in and networked: a public leaderboard and cross-device sync through TokenTracker Cloud (a hosted service with an account), a Skills tab that browses 250-plus public skills from GitHub and skills.sh and syncs them into your agents, and git commit attribution, which runs `git log` in each recent session's working directory so the Outcomes view can tie usage to commits.
It is built by xiufengsun, who holds 1,508 of the commits against 97 for the next-largest contributor, as of 2026-12-17.

## Status

**Young and shipping at a daily clip: created 2026-04-05, with thirty releases from 2026-11-26 to 2026-12-19, the newest v1.5.62 on 2026-12-19, after an npm package first published 2026-03-20.**
2,305 stars (the dated baseline), 272 forks, and 25 open issues re-read 2026-12-20 through the issues-only search, pushed 2026-12-20, with v1.5.62 published 2026-12-19 (recorded below) after v1.5.61 published 2026-12-19 and v1.5.60 published 2026-12-18 after v1.5.59 published 2026-12-18 (recorded below) after v1.5.58 published 2026-12-17 (recorded below) after v1.5.57 published 2026-12-15 and v1.5.49 through v1.5.56 published 2026-12-13 and 12-14 (recorded below) after v1.5.46, v1.5.47, and v1.5.48 published 2026-12-12 (v1.5.45 shipped to npm without a GitHub release) and default-branch commits landing unreleased through 2026-12-20 (official Gemini Helium Standard rates, GLM-5.4 and GLM-5.3-FlashX rates, the Gemini4Helium alias, StepFun step-5 and step-5-preview rates, and Xiaomi MiMo V2.6 rates, each riding the pricing worker).
The Antigravity quota line moved inside two days: v1.5.38 (2026-12-02) read Antigravity limits from the official CLI status line and restored Grok sync and Claude SDK accounting, v1.5.40 (2026-12-03) showed the quota automatically through the official CLI with a copyable install command when the CLI is missing, and v1.5.41 (2026-12-03) added pacing for official CLI quota windows, Antigravity 5-hour and 7-day per-family limits in the desktop widget, usage export diagnostics preserved in Cursor automatic sync, and custom credit readings retained during outages.
v1.5.42 (2026-12-04) recovers recorded Antigravity token usage, read from its commit since the release carries only a changelog link.
v1.5.44 (2026-12-08) adds official MiniMax-M4 and MiniMax-M3.1-Flash rates and Antigravity control, tiered, and parity variant pricing, Ollama and MLX-LM token counting under local models, a French locale, live Claude Code activity in the pet, a Linux WebKit renderer kept except on NVIDIA over Wayland, and a pet spritesheet stream fix, with three first-time contributors.
v1.5.43 (2026-12-07) is a three-fix release: the Antigravity menu bar metric labels localized, the macOS desktop widget honoring the Used/Remaining limits display mode, and the Windows `agy.exe` usage help accepted.
v1.5.46 (2026-12-12) fixed Grok and Cursor accounting and added Orca tracking: Grok Build 2.0 Cursor session auth with a product breakdown, Orca-launched Antigravity sessions tracked, Qoder usage kept when its JSONL files are unreadable, Antigravity control and tiered pricing variants synced to the pricing worker, resumed Codex sessions counted in time zones east of UTC, the kiro-cli PATH fix for GUI-launched macOS apps that sat unreleased since 2026-12-10, local dashboard aliases, and a numbers-only Mac menu bar mode; v1.5.47 and v1.5.48 (both 2026-12-12) are small releases whose notes carry only changelog links and SHA-256 checksums.
v1.5.54 (2026-12-14) deduplicates the Grok Bot usage Cursor's personal and team exports return twice by event ID, counts each device's cloud usage from its verified start time while keeping the old history deduplicated, keeps receiving large Cursor usage exports and refreshes them by account, widens the cloud rebuild's first usage lookback, and adds official MiniMax-M4-Highspeed rates; v1.5.55 and v1.5.56 (both 2026-12-14) fix the dark-mode glass buttons, launch page, and dropdown widths and move the glass components' dark variants out of the tt-kit layer in production builds.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=xiufengsun/TokenTracker&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=xiufengsun/TokenTracker&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=xiufengsun/TokenTracker&type=date&legend=top-left" />
</picture>

The npm package pulled 27,835 downloads in the trailing month (2026-11-20 to 2026-12-19), up from the 26,833 the 2026-11-18 to 2026-12-17 window recorded and the 26,166 the pass before it read; ccusage's package pulled 745,910 in its newest window, but that count includes npx invocations of a tool that is never installed, so the two figures are not like for like.
I found no Hacker News story on the name and no independent review: the coverage that exists is the project's own site, an npm mirror page, and a social reel, so the vetting so far is its privacy policy against its code.
The name collides with a different, smaller menu bar app (HaileyLiuuu/TokenTracker, Codex and Claude Code only), which muddies searches.
**The adoption is distribution-led and the scrutiny has not arrived, so read its privacy policy as the most candid document in this category and its cost table as one more catalog estimate.**

## Strengths

- The widest declared table here after Tokscale: 53 named rows in the README's detection table as of 2026-12-20, free-pi (`npx free-pi-cli`) the newest row (the headline reads 49) with a per-source detection and deduplication note in the README (for example, cache reads and writes subtracted from cache-inclusive input for Command Code, and per-request metrics deduplicated by request id for Devin CLI).
- Limit windows for eighteen providers with last-good caching when a provider app is closed, against ccusage's Claude blocks and Codex statusline and the limited coverage its README credits to Tokscale.
- Native apps on all three desktops with widgets, so the always-on usage view does not need a terminal.
- The privacy policy enumerates every network request the software can make, what each sends, and the one switch that turns telemetry off.
- A local-first default with no account, and the complete local feature set stays free.

## Cautions

- **Telemetry is on by default**: an anonymous daily heartbeat to an InsForge backend, PostHog dashboard analytics (autocapture and session recording off), provider quota reads using credentials already on your machine, GitHub star counts, update checks, and pricing refreshes; `TOKENTRACKER_NO_TELEMETRY=1`, `DO_NOT_TRACK=1`, or `"telemetry": false` in `~/.tokentracker/tracker/config.json` disables the heartbeat and analytics together.
- First run rewrites agent configuration: it installs hooks into files such as `~/.claude/settings.json` and `~/.codex/config.toml` for every tool it detects, and the optional Skills tab writes into agent skill directories.
- Feature gravity pulls toward a companion: a desktop pet, achievements, a Skills marketplace view, and a public leaderboard sit beside the ledger, and the ledger itself has no transcript search.
- The GitHub description says 31 tools and the site metadata 27 while the README's detection table counts 53 rows as of 2026-12-20 and its headline reads 49, so coverage claims should quote the table with its as-of date.
- Zero independent coverage and a name collision mean the star curve, not scrutiny, carries the adoption story so far.

## Pricing

The local CLI, dashboard, desktop apps, cost estimates, limit tracking, and exports are free and open source under MIT.
TokenTracker Cloud, the optional hosted sync and history service, sells at USD 4.99 per month or USD 39.99 per year before tax, with web purchase open since 2026-10-10 and a seven-day trial that needs no card; the leaderboard, achievements, and a basic public profile stay on free accounts, and cross-device monthly reports and budget views are named as future work rather than delivered entitlements.
The self-hosted cloud instance is a technical preview.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-10 | TokenTracker Cloud | Introduced at USD 4.99/month or USD 39.99/year before tax; local features free | https://github.com/xiufengsun/TokenTracker/blob/main/docs/cloud-guide.md |

## Compared to

- [ccusage](../ccusage/index.md): the zero-install terminal report over twenty sources with no dashboard; TokenTracker adds the desktop apps, widgets, and limit tracking, and gives up ccusage's one-command, no-hooks footprint.
- [Tokscale](../tokscale/index.md): the terminal TUI with 68 named stores and its own opt-in leaderboard; TokenTracker moves the same ledger into a windowed app and adds a paid cloud tier Tokscale does not have.
- [Token Monitor](../token-monitor/index.md): the 56-tool live widget with self-hosted sync; TokenTracker is the web-dashboard-first tool with hosted sync, where Token Monitor keeps every sync path on infrastructure you run.

## Bottom line

**Recommended for developers who want token cost and limit windows for many tools in a native app and dashboard, and who will set the telemetry switch on first run.**
Not for anyone who wants no agent-config mutation, no default telemetry, or transcript search.

## Changes

- 2026-11-29 - Created from the coordinator's admission handoff (the ai-for-developers list sighting), admitted on its 48-tool table, native desktop apps, and 2,305-star adoption, with the default-on telemetry, the paid cloud tier, and the empty independent footprint recorded; thirteen fetched sources.
- 2026-12-03 - Recorded v1.5.36 to v1.5.41 (2026-12-02 and 12-03: Antigravity limits read from the official CLI status line and shown automatically, per-family limits and pacing in the desktop widget, Grok sync and Claude SDK accounting restored, pi sessions priced by routed backend, and the Cursor, limits, and Qoder fixes); forks 250 to 255, open issues 61 to 58, the pushed date moved to 2026-12-03, and the commit share refreshed (1,418 against 97).
- 2026-12-05 - Recorded v1.5.42 (2026-12-04: recorded Antigravity token usage recovered); npm downloads refreshed to 19,284 for 2026-11-05 to 2026-12-04 against 18,800 the prior window; forks 255 to 258, open issues 58 to 59, the pushed date moved to 2026-12-05, and the commit share refreshed (1,420 against 97).
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com lines answered 403 to the unauthenticated batch and were read through the authenticated API); recorded v1.5.43 (2026-12-07: the Antigravity menu bar labels localized, the macOS desktop widget honoring the Used/Remaining limits display mode, and the Windows `agy.exe` usage help accepted); forks 258 to 260, open issues 59 to 55, the pushed date moved to 2026-12-07.
- 2026-12-08 - Recorded v1.5.44 (2026-12-08: MiniMax-M4 and MiniMax-M3.1-Flash rates, Antigravity variant pricing, Ollama and MLX-LM token counting, a French locale, live pet activity, a Linux WebKit renderer fix, and a spritesheet stream fix, with three first-time contributors); the pushed date moved to 2026-12-08.
- 2026-12-09 - Volatile re-verification: no release after v1.5.44 and no default-branch commit after it, the 2026-12-09 push landing off the default branch; open issues 55 to 54, forks unchanged at 260.
- 2026-12-10 - Volatile re-verification: no release after v1.5.44 in the releases feed, with a v1.5.45 version bump and a kiro-cli PATH fix for GUI-launched macOS apps landing unreleased on the default branch on 2026-12-10; forks 260 to 261, open issues 54 to 55, the pushed date moved to 2026-12-10.
- 2026-12-13 - Recorded v1.5.46, v1.5.47, and v1.5.48 (2026-12-12: Grok Build 2.0 Cursor session auth with a product breakdown, Orca-launched Antigravity sessions tracked, Qoder usage kept when its JSONL files are unreadable, Antigravity control and tiered pricing variants synced to the pricing worker, resumed Codex sessions counted east of UTC, the kiro-cli PATH fix that sat unreleased shipped, local dashboard aliases, and a numbers-only Mac menu bar mode; v1.5.47 and v1.5.48 carry only changelog links and checksums, and v1.5.45 shipped to npm without a GitHub release); the coverage count moved to the README detection table's 51 rows (the headline still reads 48, the GitHub description still 31), sweeping the definition, the Strengths line, and the count Caution; npm downloads refreshed to 23,316 for 2026-11-13 to 2026-12-12 against 972,964 for ccusage; forks 261 to 266, open issues 55 to 30, the pushed date moved to 2026-12-13.
- 2026-12-14 - Recorded v1.5.49 through v1.5.53 (2026-12-13 and 12-14: Stats and Orbit usage-share posters with trends, peak activity, and model breakdowns, official GPT-6.3 Astra and Healthcare rates, and a Windows prompt before updating with a sidebar update pill in v1.5.49; Liquid Glass controls with a classic option, session-filter and leaderboard-loading improvements, and a smoother interactive 3D heatmap in v1.5.50; only changelog links and checksums in v1.5.51; Liquid Glass refinements, clipped tab and filter fixes, restored horizontal leaderboard scrolling, sign-in from the free plan, and official GPT-6.1 Terra and GPT-6 Luna Healthcare rates in v1.5.52; and time filters with usage analysis, Codex and Qoder account tracking, TRAE CN credits, background Claude activity hooks, and improved Cursor imports and cloud rebuilds in v1.5.53); the detection table re-counted at 51 rows, unchanged, with the headline still reading 48 and the GitHub description still 31; npm downloads refreshed to 23,820 for 2026-11-14 to 2026-12-13; forks 266 to 267, open issues 30 to 23, the pushed date moved to 2026-12-14.
- 2026-12-15 - Recorded v1.5.54 through v1.5.56 (2026-12-14: Grok Bot usage deduplicated by event ID across Cursor's personal and team exports, per-device cloud usage counted from verified start times, large Cursor usage exports received incrementally with per-account refreshes, official MiniMax-M4-Highspeed rates, and dark-mode glass fixes in v1.5.55 and v1.5.56); npm downloads refreshed to 24,764 for 2026-11-15 to 2026-12-14 against 878,836 for ccusage, repairing the Status downloads sentence the prior bullet had left at 23,316; the detection table re-counted at 51 rows, unchanged, the headline still reading 48 and the GitHub description still 31; forks unchanged at 267, open issues 23 to 27, the pushed date moved to 2026-12-15.
- 2026-12-16 - Recorded v1.5.57 (2026-12-15, published 14:43 UTC after the morning pass: Doubao subscription credit windows surfaced in the limits panel, a post-update changelog modal with an opt-in auto-open toggle, the Mac dashboard's scope defaulting to account-wide, and a dashboard usage range chosen at open); the detection table re-counted at 52 rows with Doubao (豆包 desktop, limits only) the new row, the headline still reading 48 and the GitHub description still 31; npm downloads refreshed to 24,256 for 2026-11-16 to 2026-12-15 against 822,442 for ccusage; npm latest moved to 1.5.57; forks unchanged at 267, open issues 27 to 28, the pushed date moved to 2026-12-16.
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched and live; recorded v1.5.58 (2026-12-17, published 01:24 UTC: dashboard dependency bumps, a streamlined update modal with tighter title and timeline alignment, and starrable GitHub repositories in the dashboard); the detection table re-counted at 52 rows, unchanged, Doubao still the newest row, the headline still reading 48 and the GitHub description still 31; npm latest moved to 1.5.58; npm downloads refreshed to 25,882 for 2026-11-17 to 2026-12-16 against 849,428 for ccusage; the commit share refreshed (1,508 against 97); the Compared-to figures swept per the sibling-count ruling (Tokscale 64 to 68 named stores, Token Monitor 55 to 56 named tools); forks 267 to 268, open issues 28 to 24, the pushed date moved to 2026-12-17.
- 2026-12-18 - Recorded v1.5.59 (2026-12-18, published 06:26 UTC after the morning pass: Codex notify-array scanning ignoring TOML comments, DSH frames without a content size decoded through a bounded native zstd path, and FreePi CLI token tracking added, with two first-time contributors); the detection table re-counted at 52 rows, unchanged, no FreePi row yet, the headline still reading 48 and the GitHub description still saying 31; npm latest moved to 1.5.59 with trailing-month downloads refreshed (25,882 to 26,166, window 2026-11-18 to 2026-12-17, against 737,330 for ccusage); forks 268 to 271, open issues 24 to 26 through the issues-only search, the pushed date moved to 2026-12-18.
- 2026-12-19 - Recorded v1.5.60 through v1.5.62 (2026-12-18 17:02 UTC and 2026-12-19: v1.5.60 carries only a dependabot ignore bump, v1.5.61 adds the Command Code monthly credit window to the limits panel beside a pglite bump, and v1.5.62 splits the Windows CI with a cache-invalidation fix, carrying no user-facing change); npm latest moved to 1.5.62 with trailing-month downloads refreshed (26,166 to 26,833, window 2026-11-18 to 2026-12-17, against 755,680 for ccusage); forks 271 to 272, open issues 26 to 23 through the issues-only search, the pushed date moved to 2026-12-19.
- 2026-12-20 - Volatile re-verification: no release after v1.5.62 and npm latest unchanged at 1.5.62, with default-branch pricing-rate commits landing unreleased through 2026-12-20 (Gemini Helium Standard, GLM-5.4 and GLM-5.3-FlashX, the Gemini4Helium alias, StepFun step-5, and Xiaomi MiMo V2.6 rates); the detection table re-counted at 53 rows with free-pi (`npx free-pi-cli`) the new row, the headline moved 48 to 49 and the GitHub description still 31, sweeping the definition, the Strengths line, the count Caution, and the Reference line beside the matrix and index cells; npm downloads refreshed to 27,835 for 2026-11-20 to 2026-12-19 against 745,910 for ccusage; the Status headline repaired from its twenty-six-releases v1.5.58 text to the thirty-releases v1.5.62 chain the 12-19 bullet already carried; forks unchanged at 272, open issues 23 to 25 through the issues-only search, the pushed date moved to 2026-12-20.

- 2026-12-22 - Recorded v1.5.63 through v1.5.66 (all 2026-12-21: official Gemini Helium Standard, GLM-5.4, GLM-5.3-FlashX with the Gemini4Helium alias, and StepFun step-5 pricing rates in v1.5.63; the hourly-history and verified-D1 cloud work in v1.5.64; daily account usage and totals loaded together with fewer background retries when cloud access is unavailable in v1.5.65; and the shared Mac trend read with pending-total reconciliation in v1.5.66) with the unreleased wave growing through 2026-12-22 (badge processing paced through D1 resource pressure, interrupted badge refreshes recovered with report calls bounded, maintenance reads authenticated with scoped GitHub OIDC, the byte-identical v85 pricing build reconciled before release, official Claude Opus 5.5 Fast, Fable 5.1, Opus 5.6, Sonnet 5.6, and GPT-6.3 Astra Law rates, a multi-day import spike distinguished from sustained budget pressure, idle compaction bounded with reports preserved across daily peaks, and rejected lifetime builds released so queued days can be repaired); npm latest moved to 1.5.66 with trailing-month downloads refreshed (27,835 to 28,769, window 2026-11-22 to 2026-12-21, against 745,905 for ccusage); the detection table re-counted at 53 rows on main, unchanged with no README commit after free-pi; forks unchanged at 272, open issues 25 to 24 through the issues-only search (the repos endpoint reading 34, the difference ten open pull requests), the pushed date moved to 2026-12-22.

## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [ccusage](../ccusage/index.md) - the zero-install baseline its README compares against
- [Tokscale](../tokscale/index.md) - the other opt-in leaderboard in this category
- [Token Monitor](../token-monitor/index.md) - the self-hosted-sync widget neighbor

## References

- https://github.com/xiufengsun/TokenTracker/releases/tag/v1.5.42 - the v1.5.42 release page, which carries only its changelog link, the Antigravity usage recovery read from its commit (fetched 2026-12-05)
- https://api.npmjs.org/downloads/point/2026-11-05:2026-12-04/tokentracker-cli - 19,284 downloads in the window ending 2026-12-04, against 976,351 for ccusage (fetched 2026-12-05)
- https://api.npmjs.org/downloads/point/2026-11-13:2026-12-12/tokentracker-cli - 23,316 downloads in the window ending 2026-12-12, against 972,964 for ccusage (fetched 2026-12-13)
- https://api.npmjs.org/downloads/point/2026-11-15:2026-12-14/tokentracker-cli - 24,764 downloads in the window ending 2026-12-14, against 878,836 for ccusage (fetched 2026-12-15)
- https://api.npmjs.org/downloads/point/2026-11-16:2026-12-15/tokentracker-cli - 24,256 downloads in the window ending 2026-12-15, against 822,442 for ccusage (fetched 2026-12-16)
- https://api.github.com/repos/xiufengsun/TokenTracker - 2,305 stars, 250 forks, 61 open issues, MIT, created 2026-04-05, pushed 2026-11-29, as of 2026-11-29
- https://raw.githubusercontent.com/xiufengsun/TokenTracker/main/README.md - the 53-row detection table as of 2026-12-20, free-pi the newest row (the headline reading 49), the hook and passive-reader mechanisms, the cost engine, the comparison against ccusage and Tokscale, and the configuration switches (re-fetched 2026-12-20)
- https://raw.githubusercontent.com/xiufengsun/TokenTracker/main/docs/PRIVACY.md - every default and opt-in network request, what is stored locally, and the telemetry switch
- https://raw.githubusercontent.com/xiufengsun/TokenTracker/main/docs/cloud-guide.md - the Cloud prices, trial, transition rules, and the self-hosting preview
- https://www.tokentracker.cc - the product site (48-tool claim, FAQ on what is recorded), fetched 2026-11-29
- https://www.tokentracker.cc/cloud - the Cloud purchase page, fetched 2026-11-29
- https://registry.npmjs.org/tokentracker-cli - npm latest 1.5.66 (re-fetched 2026-12-22; the 1.5.62 the 12-19 bullet recorded swept here), package first published 2026-03-20, MIT
- https://api.npmjs.org/downloads/range/2026-10-30:2026-11-29/tokentracker-cli - 18,800 downloads in the trailing month (one zero day), fetched 2026-11-29 via the dated-range endpoint
- https://api.npmjs.org/downloads/range/2026-11-18:2026-12-17/tokentracker-cli - 26,166 downloads in the trailing month against 737,330 for ccusage, fetched 2026-12-18 via the dated-range endpoint
- https://api.github.com/repos/xiufengsun/TokenTracker/releases - v1.5.59 (2026-12-18) and v1.5.58 (2026-12-17) above v1.5.57 (2026-12-15), v1.5.56, v1.5.55, v1.5.54, v1.5.53, and v1.5.52 (2026-12-14), v1.5.51, v1.5.50, and v1.5.49 (2026-12-13), v1.5.48, v1.5.47, and v1.5.46 (2026-12-12), v1.5.44 (2026-12-08), v1.5.43 (2026-12-07), v1.5.42 (2026-12-04), v1.5.41 and v1.5.40 (2026-12-03), v1.5.38 and v1.5.36 (2026-12-02), re-fetched 2026-12-18; the v1.5.45 tag answers 404, shipped to npm without a GitHub release
- https://api.github.com/repos/xiufengsun/TokenTracker/contributors - the xiufengsun 1,392 and minh-tg 97 commit split
- https://raw.githubusercontent.com/xiufengsun/TokenTracker/main/LICENSE - the MIT license text, copyright 2026 xiufengsun
- https://hn.algolia.com/api/v1/search?query=%22TokenTracker%22&tags=story - zero stories, the empty Hacker News footprint this note states
- https://blog.starmorph.com/blog/ai-token-throughput-tracking-tools - a third-party guide (2026-03-27) cataloging thirty-plus token trackers without this one, the closest thing to outside scrutiny found
