---
title: CodeBurn
created: 2026-10-05
updated: 2026-12-18
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, session-analytics, cost-tracking, open-source]
readability: 3
audience_notes: >
  Engineers whose AI coding spend outran their visibility and who want spend cut by task, branch, and project, with guardrails on top.
  Assumes you know what a session file and a token price are.
---

CodeBurn is a free, MIT-licensed local desktop app and CLI that reads the session files coding agents already wrote and breaks spend down by tool, model, project, git branch, and task, then goes one step further than counting: an optimize mode proposes config changes with estimated savings, and a guard can stop a session that spends too much.

**CodeBurn is the cost tool that tries to change the number instead of just reporting it, and the fight in its own launch thread shows the catch: the dollars it shows are API-equivalent estimates, not what a subscription user actually paid.**

## What it is

`npx codeburn` (or `npm install -g`, brew; Node 22.13+) opens a terminal dashboard, and a desktop app (0.9.28, signed and notarized on macOS, on the Microsoft Store for Windows, deb/rpm/AppImage on Linux) adds a menu bar or tray popover, a Capacity Dock of per-provider plan rings, a `codeburn web` view, and, since v0.9.26, a VS Code extension (status-bar spend plus the dashboard in an editor tab, working in Cursor, Windsurf, Antigravity, and VSCodium), all reading the same local files.
The spend cuts run four ways: by project, by git branch, by model, and by task, where task (coding, debugging, planning) is worked out from the session itself, and each session drills down to its turns.
`codeburn optimize` lists what costs tokens without earning it (re-read files, idle MCP servers, an oversized CLAUDE.md), applies fixes with backup and undo, and later reports what each fix actually saved.
Plan tracking (`codeburn plan set claude-max`, `codeburn quota`) reads live limit state from signed-in tools, and `codeburn guard install` adds Claude Code hooks that warn at $5 and stop a session at $15, both configurable.
A local MCP server (`codeburn mcp`) lets an agent answer spend questions inside the conversation, with project names pseudonymized until asked for.
Made by AgentSeal (the repository moved from the AgentSeal org to getagentseal, and the old URL redirects), which claims 42 supported integrations including Claude Code, Codex, Cursor, Gemini, Amp, and Command Code (the last two added in v0.9.26).

## Status

Young and fast: 11,377 stars (the dated baseline), 940 forks, 83 open issues and PRs, created 2026-04-13, pushed 2026-12-18 (GitHub API, read through the authenticated API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=getagentseal/codeburn&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=getagentseal/codeburn&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=getagentseal/codeburn&type=date&legend=top-left" />
</picture>

The npm package pulled 42,929 downloads from 2026-11-15 to 2026-12-14, against the 41,448 the 2026-11-07 to 2026-12-07 window recorded.
The current release line is desktop/CLI v0.9.28 (2026-11-08, tagged separately per platform): a macOS menu-bar forecast of when a quota window runs out (pace-based, five-hour windows covered, the alert threshold now a 70, 80, or 90 percent picker), guard loop-stops that warn after four identical tool calls and deny the eighth and after three failed runs of a shell command and deny the fifth (limits configurable, `codeburn guard status` prints them, `guard allow` lifts them for a session), three new optimize findings pricing premium spend (unused one-hour cache writes, fast mode on subagent calls, prompts crossing a long-context tier), a cache-hit-rate column across every session view with one shared formula, `costBasis` labels on every exported dollar (recorded, calculated, estimated, included, or unpriced), the Claude Code plugin recorded as unreleased on 2026-10-21 shipped (`/plugin install codeburn`, the get_usage and get_savings MCP server, a `/codeburn:cost` skill, and the official MCP Registry listing), and `codeburn web` gaining `--host` and `--allowed-host` flags for authenticating reverse proxies.
v0.9.26 (2026-10-10) added Amp and Command Code as providers, the VS Code extension, a pull-request view with per-review cost, `--why` explanations for Claude Code sessions, Cursor usage synced from cursor.com with an app login, a tilde prefix on every estimated dollar, a long list of money-accuracy fixes, and removed Roo Code as an archived project.
v0.9.27 added one-click updates across the CLI, menu bar, and desktop app.
The repository description still says 37 tools where the README says 42, a drift to read as the README being newer.
Post-release commits on 2026-11-08 pin the Flathub manifest to the published 0.9.28 deb hash, release VS Code extension 1.0.3 against CLI 0.9.28, and keep a bundled price list from repricing when upstream only reshuffles ids; two quota fixes then landed unreleased on 2026-11-09 (a Cursor safe-storage token unwrap for Grok Bot quota, and Retry or a new Claude login clearing a stored rate-limit block), followed by a Cursor Keychain reader that stops after a macOS Deny instead of retrying (2026-11-18) and Kimi Code sessions counted in managed workspaces (2026-11-20), then large exports written in pieces with the export format documented (2026-11-23) and Antigravity's local server found when its token is not on the command line beside Claude spend split per account with each call credited by its time (2026-11-27), then cached Antigravity calls repriced beside a Russian ruble display currency (2026-12-03) and newlines treated as command separators in bash command parsing and the Linux launcher icon shipped in standard sizes (2026-12-02), then a quadratic RPC cache lookup fixed in Antigravity statusLine parsing (2026-12-05), then twelve commits on 2026-12-08 landing unreleased (the wrapped Cursor session unlocked for the Grok Bot quota on a user action, `codeburn share --host` binding to a chosen interface, compacted Copilot CLI sessions no longer counted twice, Antigravity reading Orca session folders on macOS, skills run as slash commands counted as used, the Menubar falling back to `agy -p /usage` on a user-initiated refresh, failed Codex cache writes and expired temp files cleaned up, a bundled price-list refresh, a GNOME Shell 51 popup fix, and project-picker and Doctor wording fixes), with the unreleased wave growing on 2026-12-11 by the quota-accounts merge (#2033: on Windows, agy's process tree ended only while agy itself runs, and agy starts in the home folder and not at all without one), Antigravity projects read from step folders with failed prompts as turns, cancelled runs, and command result sizes (#2038), and Windows temp-folder cleanup tests, then desktop-v0.9.29 shipped on 2026-12-14 (tagged per platform, published after the morning pass), carrying that whole wave plus the 2026-12-14 fixes the previous pass recorded unreleased (the price-setting fix reaching speed and thinking ids in every spelling with the estimated mark following the billed tier, the OpenCode and Kilo Code session-total fixes, the menubar refreshes keeping their generation and Disconnect making Cursor and Grok Bot read, prompt, store, and send nothing, and the Codex direct effort value with one adoption retry), beside new v0.9.29 items: the Desktop yield computation worked out in its own process, the app icons on the brand's dark tile, the new logo, `serve` giving a lifetime request the scan's room before it starts, Codex effort on oversized turn contexts, doctor retention advice, and the Claude Desktop usage ledger counted once across Desktop folders; npm moved to 0.9.29.
Its token accounting has been externally probed: the September 2026 AgentMeasure audit of about 110 usage tools filed a Codex token_count dedup finding against it, the fix merged as PR 1264 on 2026-09-16, and the audit's own methodology note records that a 53-rollout corpus check vindicated CodeBurn's re-emission behavior against the auditor's first assertion.
Its Show HN launch reached 112 points and 15 top-level comments on 2026-04-13, and it also launched on Product Hunt.

## Strengths

- Task and branch attribution is the capability no other cost cell in this category offers: the cost of a feature, not just of a day.
- The optimize loop closes with evidence: apply, undo, and a later report comparing each fix's promised savings against what the sessions did.
- Guard and quota serve subscription-plan users, the majority this category's API-priced tools quietly miss.
- The desktop polish is unusual for the category: signed macOS builds, a Microsoft Store listing, a GNOME extension, and WSL-aware reads.

## Cautions

- **The headline dollars are API-equivalent estimates computed from session tokens, and the launch thread's sharpest exchange was exactly this**, a "$1,400/week" framing that a commenter called misleading for a user on the $200 plan; since v0.9.26 every estimated dollar carries a visible `~`.
- Task labels are CodeBurn's own classification of each session, with no published methodology to check them against.
- Cursor usage synced from cursor.com with an app login (or a CSV import) since v0.9.26, closing the IDE-only gap the launch thread criticized but making Cursor numbers ride a vendor sync instead of local files.
- `optimize --apply` asks you to trust a tool with your config; backups and undo exist, and the report step is how to verify it earned that trust.

## Pricing

Free and open source under MIT.
No paid tiers are published; the project accepts GitHub sponsorships.

## Compared to

- [ccusage](../ccusage/index.md): the zero-install, report-first incumbent; CodeBurn adds attribution, optimization, and guardrails, at the price of a bigger install.
- [agentsview](../agentsview/index.md): the retrospective archive with search and team push; choose agentsview for history questions, CodeBurn for spend questions.
- [AgentTrace](../agenttrace/index.md): the terminal health audit with CI gates; CodeBurn's optimize findings are the closest thing to AgentTrace's slow-run diagnosis, but money-first.

## Bottom line

**Recommended for engineers whose spend needs managing, not just measuring, especially subscription-plan users who want quota tracking and session guardrails.**
Not for anyone who wants plain unclassified numbers (ccusage is the simpler instrument), or for teams needing a searchable archive.

## Changes

- 2026-10-05 - Created from the 2026-10-05 entrant scan: a 112-point launch, 11.3k stars in six months, and a by-task cost angle the category lacked, with six fetched sources.
- 2026-10-07 - Added the getagentseal/codeburn star history chart to the Status section.
- 2026-10-11 - Recorded the v0.9.26 (2026-10-10) and v0.9.27 (2026-10-11) releases: Amp and Command Code providers, the VS Code extension, a pull-request view, `--why` session explanations, Cursor usage synced from cursor.com replacing local estimates, a tilde on estimated dollars, Roo Code removed, and one-click updates; the README's integration claim moved to 42 while the repository description still says 37, and repository counts and trailing-month downloads refreshed (36,881 to 38,579).
- 2026-10-16 - Recorded the external AgentMeasure audit evidence: the Codex token_count dedup fix merged as PR 1264 on 2026-09-16 and the audit's methodology note vindicating the re-emission behavior against the auditor's first assertion; trailing-month downloads refreshed (38,579 to 38,716) and the pushed date moved to 2026-10-15.
- 2026-10-21 - Recorded unreleased post-v0.9.27 work merged 2026-10-20: a Claude Code plugin and an MCP Registry listing, plus signing-environment gating and dependency bumps; the pushed date moved to 2026-10-20 and forks refreshed 879 to 901.
- 2026-10-26 - Rotation re-verification re-fetched every cited URL, all live; unreleased post-v0.9.27 fixes landed 2026-10-26 (a daily-cache merge fix stopping token-only slices from inflating day totals, and Zstandard-compressed Codex rollout reads); the pushed date moved to 2026-10-26, forks refreshed 901 to 892, and trailing-month downloads refreshed (38,716 to 26,823, window 2026-09-23 to 2026-10-22).
- 2026-10-28 - Volatile re-verification: no release after v0.9.27 and npm still at 0.9.27, with unreleased fixes continuing (Warp conversations priced from the billed total, exact Today session counts with the Overview estimate-marker crash fixed, provider totals kept through the background refresh, and every parallel tool call of a streamed message captured); the pushed date moved to 2026-10-27 and forks refreshed 892 to 893.
- 2026-11-01 - Volatile re-verification: no release after v0.9.27 and npm still at 0.9.27, with unreleased work continuing (Cursor 3.27 safe-storage sessions unwrapped, the PowerShell tool counted as a shell tool, a saved Capacity Dock provider kept across quota refreshes, and Antigravity userMessage attribution, plus dependency bumps); the pushed date moved to 2026-10-31 with a further 2026-11-01 push on side branches, and forks refreshed 893 to 901.
- 2026-11-08 - Recorded the v0.9.28 release family (2026-11-08, tagged per platform): the macOS menu-bar quota-window forecast with a 70, 80, or 90 percent alert picker, guard loop-stops for repeated identical tool calls and repeated failing shell commands with configurable limits and per-session `guard allow`, three new optimize findings pricing unused one-hour cache writes, fast-mode subagent calls, and long-context-tier prompts, a shared-formula cache-hit-rate column in every session view, `costBasis` labels on exported dollars, `codeburn web` reverse-proxy flags, and the shipping of the Claude Code plugin and official MCP Registry listing recorded as unreleased on 2026-10-21; npm latest moved to 0.9.28, trailing-month downloads refreshed (26,823 to 27,684, window 2026-10-09 to 2026-11-07), forks refreshed 901 to 908, and the pushed date moved to 2026-11-08; post-release commits leave nothing substantive unreleased.
- 2026-11-13 - Volatile re-verification: no release after v0.9.28 with two quota fixes landing unreleased 2026-11-09 (a Cursor safe-storage token unwrap for Grok Bot quota, and Retry or a new Claude login clearing a stored rate-limit block); the pushed date moved to 2026-11-09.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched and live (the repository and release pages, the README with its 42-integration claim intact, the npm registry and downloads endpoints, the AgentMeasure audit report, the merged dedup fix, and the launch thread); no release after v0.9.28 with three fixes landing unreleased 2026-11-18 through 11-20 (the Cursor Keychain reader stopping after a Deny, and Kimi Code sessions counted in managed workspaces); trailing-month downloads refreshed (27,684 to 36,573, window 2026-10-22 to 2026-11-21), forks refreshed 908 to 912, open issues and PRs refreshed 26 to 34, and the pushed date moved to 2026-11-20.
- 2026-12-01 - Handoff re-verification: four unreleased commits since v0.9.28 (large exports written in pieces and the export format documented on 2026-11-23; Antigravity's local server found without a command-line token and Claude spend split per account on 2026-11-27), npm still at 0.9.28 with 39,003 downloads from 2026-11-01 to 2026-11-29 against 36,573 the prior window, open issues and PRs 34 to 48, every cited URL re-fetched and live.
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched and live (the two chart URLs answered 403 in the batch and 200 image/svg+xml on a solo retry, the repository unmoved); no release after v0.9.28 with unreleased work continuing (cached Antigravity calls repriced on 2026-12-03, newlines treated as command separators in bash command parsing, the Linux launcher icon in standard sizes); npm still at 0.9.28 with 40,569 downloads from 2026-11-03 to 2026-12-02 against 39,003 the prior window; forks 916 to 917, open issues and PRs 48 to 45, the pushed date moved to 2026-12-03.
- 2026-12-05 - Volatile re-verification: no release after v0.9.28 with a Russian ruble display currency (2026-12-03) and an Antigravity statusLine parsing fix (2026-12-05) landing unreleased; npm still at 0.9.28 with 42,796 downloads from 2026-11-04 to 2026-12-03 against 40,569 the prior window; forks 917 to 922, open issues and PRs 45 to 42, the pushed date moved to 2026-12-05.
- 2026-12-08 - Volatile re-verification: no release after v0.9.28 and npm still at 0.9.28, with twelve commits landing unreleased on 2026-12-08 (the Cursor Grok Bot quota unlock, `share --host`, the Copilot compaction double count, Antigravity Orca session folders, slash-command skills counted, the Menubar `agy -p /usage` fallback, Codex cache cleanup, a bundled price-list refresh, and GNOME Shell 51 and picker fixes); npm 41,448 downloads from 2026-11-07 to 2026-12-07 against 42,796 the prior window; forks 922 to 929, open issues and PRs 42 to 57, the pushed date moved to 2026-12-08.
- 2026-12-10 - Volatile re-verification: no release after v0.9.28 and no default-branch commit after 2026-12-08, the 2026-12-10 push landing off the default branch; forks 929 to 934, open issues and PRs 57 to 61, the pushed date moved to 2026-12-10.
- 2026-12-11 - Volatile re-verification: no release after v0.9.28 with the unreleased wave growing through 2026-12-11 (the quota-accounts merge, agy's process tree ended only while it runs with its start moved to the home folder, Antigravity projects from step folders with failed prompts as turns, cancelled runs, and command result sizes, and Windows temp-folder cleanup tests); the default branch's newest commit moved to 2026-12-11; forks 934 to 938, open issues and PRs 61 to 68, the pushed date moved to 2026-12-11.
- 2026-12-14 - Volatile re-verification: no release after desktop-v0.9.28 with the unreleased wave growing through 2026-12-14 (a price-setting fix reaching speed and thinking ids in every spelling with the estimated mark following the billed tier, OpenCode and Kilo Code session totals kept when a recovered total sits beside existing calls and blocked only when the repeated turn's counted copy recorded usage, sessions keeping totals when turns hold parts without usage, menubar refreshes and Connect keeping the generation they started with, Cursor and Grok Bot reading, prompting, storing, and sending nothing after Disconnect, and Codex direct effort value with one adoption retry); forks unchanged at 938, open issues and PRs 68 to 59, the pushed date moved to 2026-12-14.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live; recorded desktop-v0.9.29 and its windows, mac, and bare tags (2026-12-14, published after the morning pass), shipping the wave the previous pass recorded unreleased whole (the price-setting fix reaching speed and thinking ids with the estimated mark following the billed tier, the OpenCode and Kilo Code session-total fixes, the menubar generation and Disconnect privacy fixes, and the Codex direct effort value with one adoption retry) beside new items (the Desktop yield computation in its own process, the new logo and brand-tile icons, `serve` giving a lifetime request the scan's room, Codex effort on oversized turn contexts, doctor retention advice, and the Claude Desktop usage ledger counted once across Desktop folders); npm moved to 0.9.29; trailing-month downloads refreshed (41,448 to 42,929, window 2026-11-15 to 2026-12-14); the repository description's 37-tool drift re-verified still standing against the README's 42; forks 938 to 940, open issues and PRs 59 to 65, the pushed date moved to 2026-12-15.
- 2026-12-17 - Volatile re-verification: the 2026-12-17 push landing outside the default branch, with no default-branch commit after 2026-12-15 and no release after the v0.9.29 set (read from the per_page=100 releases feed); npm latest unchanged at 0.9.29 with trailing-month downloads refreshed (42,929 to 44,491, window 2026-11-16 to 2026-12-15); forks 940 to 939, open issues and PRs 65 to 79 with the jump landing beside no default-branch commit and the issues-only endpoint reading 55, the difference open pull requests; the pushed date moved to 2026-12-17.
- 2026-12-18 - Volatile re-verification: no release after the v0.9.29 set (read from the per_page=100 releases feed) and no default-branch commit after 2026-12-14, the 2026-12-18 push landing outside the default branch; npm latest unchanged at 0.9.29 with trailing-month downloads refreshed (44,491 to 42,861, window 2026-11-18 to 2026-12-17); forks 939 to 940, open issues and pull requests 79 to 83 combined with the issues-only endpoint unchanged at 55, the pushed date moved to 2026-12-18.

## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [ccusage](../ccusage/index.md) - the report-first incumbent it overlaps
- [agentsview](../agentsview/index.md) - the archive alternative for history and search
- [AgentTrace](../agenttrace/index.md) - the run-health audit sibling

## References

- https://github.com/getagentseal/codeburn - repository, 11,377 stars and 879 forks as of 2026-10-11, MIT license, created 2026-04-13 (the AgentSeal/codeburn URL redirects here)
- https://raw.githubusercontent.com/getagentseal/codeburn/main/README.md - surfaces, the four spend cuts, optimize/quota/guard behavior, the MCP server, the 42-tool claim, and the desktop install matrix
- https://api.npmjs.org/downloads/range/2026-10-22:2026-11-21/codeburn - 36,573 trailing-month downloads, fetched 2026-11-21 via the dated-range endpoint per the npm-window ruling
- https://raw.githubusercontent.com/roy-tong/AgentMeasure/main/campaigns/audit-report-2026-09.md - the external audit that filed the Codex dedup finding and documents the 53-rollout correction of its own first assertion (re-fetched 2026-11-21)
- https://github.com/getagentseal/codeburn/pull/1264 - the merged token_count dedup fix (2026-09-16) behind the external-probe sentence (re-fetched 2026-11-21)
- https://registry.npmjs.org/codeburn - npm latest 0.9.29 (published 2026-12-14, re-verified 2026-12-15)
- https://api.github.com/repos/getagentseal/codeburn/releases - the v0.9.29, windows-v0.9.29, mac-v0.9.29, and desktop-v0.9.29 tags of 2026-12-14, above the v0.9.28, windows-v0.9.28, mac-v0.9.28, and desktop-v0.9.28 tags of 2026-11-08, the v0.9.27 family of 2026-10-11, and v0.9.26 of 2026-10-10 (re-fetched 2026-12-15)
- https://api.github.com/repos/getagentseal/codeburn/releases/tags/v0.9.28 - the v0.9.28 release notes: the quota forecast, guard loop-stops, new optimize findings, cache-hit column, costBasis exports, the Claude Code plugin, and the reverse-proxy flags (re-fetched 2026-11-21)
- https://hn.algolia.com/api/v1/items/47759035 - the 112-point launch thread: the API-equivalent-cost fight, the Cursor Agent CLI gap, and the author's answers (re-fetched 2026-11-21)
- https://api.npmjs.org/downloads/range/2026-11-01:2026-11-29/codeburn - 39,003 downloads, fetched 2026-12-01
- https://api.npmjs.org/downloads/range/2026-11-03:2026-12-02/codeburn - 40,569 downloads with one zero day inside the window, fetched 2026-12-03
- https://api.npmjs.org/downloads/point/2026-11-15:2026-12-14/codeburn - 42,929 downloads in the window ending 2026-12-14, fetched 2026-12-15
