---
title: ccusage
created: 2026-10-05
updated: 2026-12-07
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, session-analytics, cost-tracking, cli, open-source]
readability: 3
audience_notes: >
  Engineers running coding-agent CLIs who want to know what their token usage costs without installing anything.
  Assumes you know what a session file and a token price are.
---

ccusage is a free, MIT-licensed terminal tool that reads the usage data coding-agent CLIs already wrote on disk and reports token counts and estimated costs by day, week, month, and session.

**ccusage is the incumbent of this category, the tool every cost report here gets compared against, and its open question is the one its launch thread raised: every dollar it prints is an estimate computed from a pricing catalog, not a bill.**

## What it is

A TypeScript CLI (`npx ccusage@latest`, or bunx, or a global install) that parses the local usage files of twenty named sources into one unified report: Claude Code, Codex, OpenCode, Amp, Droid, Codebuff, Cline, Hermes Agent, pi, Goose, OpenClaw, Kilo, Kimi, Qwen, GitHub Copilot CLI, Gemini CLI, Antigravity, Grok Build CLI, ZCode, and DeepSeek Harness (DeepSeek Harness joined in v20.1.0, with a Junie session usage adapter shipping there too without joining the README list; Cline joined in v20.0.49 with its own extension and CLI usage adapter).
Reports cover daily, weekly, monthly, and session views, plus Claude's 5-hour billing windows (blocks), a beta Claude Code statusline integration and, since v20.1.0, a native Codex statusline provider, per-model breakdowns, project grouping, JSON output, timezone control, and custom pricing overrides in a ccusage.json file.
Costs are computed locally against a fetched model-pricing catalog, with an `--offline` mode for pre-cached prices.
Since v20.1.0 official releases also send an opt-out daily installation ping, which Cautions covers.
The repository is a monorepo created by ryoppippi (the project moved from his personal account to the ccusage organization), sponsored by Lineman.io, CodeRabbit, and Blacksmith rather than sold.

## Status

**The most-installed tool in this category by an order of magnitude, and until today the only one this section had never profiled.**
About 19k stars (19,001) as of 2026-11-01 and 961 forks, created 2025-05-29, pushed 2026-12-07 (GitHub API, stars keep their earlier fetch date).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ccusage/ccusage&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ccusage/ccusage&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ccusage/ccusage&type=date&legend=top-left" />
</picture>

The release line is v20.x with rapid patches: v20.1.2 (2026-11-25, the public aggregate telemetry dashboard at telemetry.ccusage.com server-rendered with Void and Svelte and showing platform and version shares over time, Grok 4.7 Fast usage kept in cost totals, and qwen3-coder-plus billed at Alibaba's price after its retirement) above v20.1.1 (2026-11-23, a performance skip for pi, Kimi, and Qwen logs last changed before --since) and v20.1.0 (2026-11-23, the opt-out daily installation ping, a native Codex statusline provider, DeepSeek Harness as the twentieth named source beside a Junie session usage adapter, weekly reports enabled for every agent, symlinked log discovery, and a root MIT license GitHub detects), after v20.0.51 (2026-11-14, the nix Linux dev shell restored after the Rust 1.100 bump), v20.0.50 (2026-11-11, actual Antigravity model names instead of placeholders for new model IDs) and v20.0.49 (2026-11-10, the Cline extension and CLI usage adapter joining the sources as the nineteenth, 1h cache writes reported in JSON model breakdowns, in-window Claude usage only counted in unified session reports, and the guard against truncated Codex type fields panicking the parser shipped after landing unreleased on 2026-11-07) are the latest tagged releases and the npm latest, after v20.0.48 (2026-11-02, no significant changes), v20.0.47 (2026-11-01, OpenCode Claude Agent turns counted once in unified reports, sessions keeping their last-active day under --until, and space-form config sections overriding generic ones), v20.0.46 (2026-10-30, unreadable Antigravity conversation databases skipped and Codex Ultrafast requests priced at Ultrafast rates), and v20.0.45 (2026-10-26, gpt-6.1-terra fast and flex multipliers plus Codex repeated first-response snapshots counted once), as of 2026-11-21, with the 2026-11-16 default-branch work then landing unreleased (the DeepSeek Harness adapter among it shipped in v20.1.0): a twentieth source adapter (DeepSeek Harness, DSH token usage and cost tracking, #2112), workflow-run logs attributed to their parent session, Copilot auto mode priced from the credits Copilot recorded, Qwen sessions archived to chats/archive counted, and Claude cache writes counted from every advisor-turn message iteration; a Junie adapter was added and reverted the same day; the 2026-11-20 and 11-21 pushes continued unreleased with Rust binary-size and memory cuts (release binaries tens of kilobytes smaller, Claude and Codex daily peak RSS down 12 to 15 percent, the pricing table built at compile time), --last window fixes (a configured date window replaceable by --last, periods after the current one excluded, oversized values erroring instead of panicking), retired deepseek-v4-flash ids billed at flash rates, Droid unrepresentable token counts skipped, and Claude usage counted with JSON whitespace; the DeepSeek Harness adapter these pushes carried then shipped in v20.1.0.
The npm package pulled 1,006,300 downloads in the trailing month (2026-11-04 to 2026-12-03, the prior 2026-10-30 to 2026-11-29 window having read 1,033,243), about 1.7 times the claude-mem plugin (596,768 in the new window against 508,095) and far ahead of every session-analytics peer here.
The project's own public usage dashboard counted 17,330 daily active environments for 2026-12-04, 36,944 distinct installation IDs over the trailing 7 days, and 47,281 over the trailing 30 days, as of 2026-12-05, against 17,355 and 37,643 on 2026-12-03, the first adoption count from the project itself that this note can quote beside the download figures.
Beyond v20.1.2 the default branch carries unreleased work through 2026-12-07: Codex JSON token usage broken down by recorded service tier (merged 2026-12-02), every agent's session report listing the most expensive session first (#2658), a layered-config refactor so a new pricing override field cannot be forgotten (#2655), and the config schema no longer advertising the wrong session sort order (#2652), beside daily pricing-snapshot updates and dependency bumps, the only commits after 2026-12-05, as of 2026-12-07.
Its Show HN launch thread reached 75 points in July 2025, and the README carries an Awesome Claude Code mention badge.

## Strengths

- Zero-install invocation makes it the first cost answer anyone runs, which is why other tools' docs benchmark against it.
- Twenty named sources in one unified report; Tokscale's 64 named clients and Token Monitor's 55 named rows lead the category, but ccusage stays the zero-install baseline.
- The blocks report maps usage onto Claude's 5-hour billing windows, and the statusline beta puts spend into the prompt view, both aimed at subscription-plan users rather than API payers.
- Offline mode and per-model pricing overrides make the cost numbers auditable instead of magical.

## Cautions

- **Every dollar is an estimate from a pricing catalog, not a provider bill**, so plan-flat-rate users see API-equivalent numbers that can overstate or understate what they actually paid.
- The launch thread's sharpest question was the npx pattern itself: getting people comfortable piping unvetted npm code with full read access to their home directory.
- It produces report tables, not an archive: there is no transcript search, no session store, and no history beyond what the source agents still have on disk.
- **Since v20.1.0 official releases send an opt-out daily installation ping** (version, OS, CPU architecture, first command name, and a random installation ID) after a first-run notice; nothing from agent logs is sent, and `--offline`, CI, `ccusage telemetry disable`, or `DO_NOT_TRACK=1` suppress it, but the default network behavior moved from the pricing catalog fetch to opt-out telemetry; since v20.1.2 the aggregates are published on a public dashboard at telemetry.ccusage.com, which the README now links beside the client and collector.
- Coverage per source is uneven by construction, since each harness writes its own formats, and sibling notes here document how some of those formats undercount cache and side-call tokens.

## Pricing

Free and open source under MIT (the license file lives at apps/ccusage/LICENSE in the monorepo).
No paid tier; the project carries sponsors (Lineman.io, CodeRabbit, Blacksmith) and accepts GitHub sponsorships.

## Compared to

- [agentsview](../agentsview/index.md): the pre-indexed archive with web, desktop, and search; ccusage is the report-first tool you run once without installing anything.
- [AgentTrace](../agenttrace/index.md): the Rust audit with CI gates and latency diagnosis; ccusage covers cost breadth, AgentTrace covers run health.
- [CodeBurn](../codeburn/index.md): the desktop-app sibling that cuts spend by task and branch and proposes config fixes; ccusage stays the quick terminal report.

## Bottom line

**Recommended as the default first cost report for anyone running two or more coding-agent CLIs, and as the baseline every pricier dashboard should be compared against.**
Not for transcript search or provenance, and not as an authority on what a subscription plan actually cost you.

## Changes

- 2026-10-05 - Created from the 2026-10-05 entrant scan: the category's most-installed tool, previously known here only as the comparator named in agentsview's note, profiled with seven fetched sources.
- 2026-10-07 - Added the ccusage/ccusage star history chart to the Status section.
- 2026-10-11 - Recorded v20.0.29 (2026-10-10): Antigravity ACP conversations discovered by default, GPT-6 fast-multiplier and OpenAI Flex usage fixes, and a Copilot OTel cache-write pricing fix; repository counts and trailing-month downloads refreshed (663,188 to 701,209).
- 2026-10-13 - Recorded v20.0.30 (2026-10-11, no significant changes) and v20.0.31 (2026-10-13): the Antigravity empty-report fix when no conversations directory exists plus CI and Nix housekeeping; repository counts and trailing-month downloads refreshed (18,957 to 19,001 stars, 701,209 to 877,566 downloads).
- 2026-10-16 - Recorded v20.0.32 through v20.0.34 (2026-10-14 and 2026-10-15): Zstandard-compressed Codex rollout reads, the Antigravity model-ID mapping to gemini-4-argon, and an OpenCode fallback-cost tolerance fix; the trailing-month download snapshot returned byte-identical to 2026-10-13 and stands.
- 2026-10-18 - Recorded v20.0.35 (2026-10-17): stored cost reported in JSON model breakdowns; npm latest moved to 20.0.35, ending the registry lag behind the GitHub tags, trailing-month downloads refreshed (877,566 to 869,690, window 2026-09-17 to 2026-10-16), and the pushed date moved to 2026-10-18.
- 2026-10-19 - Recorded v20.0.36 (2026-10-18): Antigravity model-ID mappings (1418/1419 to gemini-4-argon, 1050 to gemini-3.1-flash-lite) and Nix dependency pinning; npm latest moved to 20.0.36 with no registry lag, the trailing-month download snapshot returned byte-identical to 2026-10-18 and stands, and the pushed date moved to 2026-10-19.
- 2026-10-21 - Recorded v20.0.37 (2026-10-19): requestless resp_ content blocks in Claude transcripts counted once; npm latest moved to 20.0.37, the trailing-month downloads refreshed (869,690 to 870,995, window 2026-09-19 to 2026-10-18), and the pushed date moved to 2026-10-20.
- 2026-10-25 - Recorded v20.0.42 through v20.0.44 (2026-10-23 and 10-24): source-specific config now applied inside unified reports, plus a release-packaging fix that publishes the platform packages before the wrapper; npm latest moved to 20.0.44, trailing-month downloads refreshed (870,995 to 826,577, window 2026-09-23 to 2026-10-22), and the pushed date moved to 2026-10-25.
- 2026-10-28 - Recorded v20.0.45 (2026-10-26): gpt-6.1-terra fast and flex multipliers plus Codex repeated first-response snapshots counted once; npm latest moved to 20.0.45, trailing-month downloads refreshed (826,577 to 870,201, window 2026-09-28 to 2026-10-27), forks refreshed 889 to 892, and the pushed date moved to 2026-10-28.
- 2026-10-31 - Recorded v20.0.46 (2026-10-30): unreadable Antigravity conversation databases skipped and Codex Ultrafast requests priced at Ultrafast rates; npm latest moved to 20.0.46, trailing-month downloads refreshed (870,201 to 897,533, window 2026-09-30 to 2026-10-29 with seven zero days inside), forks refreshed 892 to 901, and the pushed date moved to 2026-10-31.
- 2026-11-01 - Volatile re-verification: no release after v20.0.46 and npm latest unchanged at 20.0.46, the 2026-11-01 default-branch pushes being the routine pricing-snapshot and dependency updates the Status already describes; trailing-month downloads refreshed (897,533 to 813,384, window 2026-10-03 to 2026-11-01 with ten zero days, claude-mem re-read at 72,879 in the same window so the multiplier moved to roughly eleven times), forks refreshed 901 to 904, and the pushed date moved to 2026-11-01.
- 2026-11-05 - Recorded v20.0.47 (2026-11-01, OpenCode Claude Agent turns counted once, sessions last-active fix, space-form config override fix) and v20.0.48 (2026-11-02, no significant changes), npm latest moved to 20.0.48; trailing-month downloads refreshed (813,384 to 868,734, window 2026-10-06 to 2026-11-05 with nine zero days, claude-mem re-read at 89,982 so the multiplier moved to roughly ten times), forks refreshed 904 to 910, and the pushed date moved to 2026-11-05.
- 2026-11-08 - Volatile re-verification: no release after v20.0.48 and npm latest unchanged at 20.0.48, the default branch's only substantive commit since 2026-11-05 being a guard against truncated Codex type fields panicking the parser (2026-11-07, unreleased) beside the routine pricing-snapshot and dependency updates; trailing-month downloads refreshed (868,734 to 915,798, window 2026-10-09 to 2026-11-08 with six zero days, claude-mem re-read at 109,431 so the multiplier moved to roughly eight times), forks refreshed 910 to 911, and the pushed date moved to 2026-11-08.
- 2026-11-12 - Recorded v20.0.49 (2026-11-10: the Cline extension and CLI usage adapter joining the sources as the nineteenth named source, 1h cache writes in JSON model breakdowns, in-window Claude usage only counted in unified session reports, and the truncated-Codex-type-fields guard shipped) and v20.0.50 (2026-11-11, real Antigravity model names for new model IDs), npm latest moved to 20.0.50; trailing-month downloads refreshed (915,798 to 765,556, window 2026-10-13 to 2026-11-12 with six zero days, claude-mem re-read at 119,703 so the multiplier moved to roughly six times), forks refreshed 911 to 918, and the pushed date moved to 2026-11-12.
- 2026-11-13 - Volatile re-verification: no release after v20.0.50 and npm latest unchanged at 20.0.50, the 2026-11-12 and 11-13 default-branch pushes being the routine pricing-snapshot (models.dev and LiteLLM) and dependency updates the Status already describes; trailing-month downloads refreshed (765,556 to 771,196, window 2026-10-14 to 2026-11-13 with six zero days, claude-mem re-read at 133,437 so the multiplier stands at roughly six times), forks refreshed 918 to 919, and the pushed date moved to 2026-11-13.
- 2026-11-14 - Volatile re-verification: no release after v20.0.50 and npm latest unchanged at 20.0.50, the 2026-11-13 and 11-14 default-branch pushes being the routine pricing-snapshot (models.dev and LiteLLM), dependency, and Rust-1.100 build updates the Status already describes; trailing-month downloads refreshed (771,196 to 858,786, window 2026-10-15 to 2026-11-14 with five zero days, claude-mem re-read at 159,572 so the multiplier moved to roughly five times), forks refreshed 919 to 922, and the pushed date moved to 2026-11-14.
- 2026-11-15 - Recorded v20.0.51 (2026-11-14, the nix Linux dev shell restored after the Rust 1.100 bump, a build housekeeping release), npm latest moved to 20.0.51; trailing-month downloads refreshed (858,786 to 996,944, window 2026-10-16 to 2026-11-15 with three zero days, claude-mem re-read at 197,535 so the multiplier stands at roughly five times), forks refreshed 922 to 926, and the pushed date moved to 2026-11-15.
- 2026-11-18 - Volatile re-verification: no release after v20.0.51, with the 2026-11-16 default-branch pushes landing unreleased beyond the routine pricing-snapshot updates: a twentieth source adapter (DeepSeek Harness token usage and cost, #2112), workflow-run logs attributed to their parent session, Copilot auto mode priced from recorded credits, Qwen archived-chat sessions counted, and Claude advisor-turn cache writes counted per iteration, with a Junie adapter added and reverted the same day; trailing-month downloads refreshed (996,944 to 1,021,378, window 2026-10-19 to 2026-11-18 with four zero days, claude-mem re-read at 231,904 so the multiplier moved to roughly four times), forks refreshed 926 to 930, the Strengths line's Tokscale count corrected from 63 to the 64 named clients its own note records since v4.23.0, and the pushed date moved to 2026-11-18.
- 2026-11-21 - Volatile re-verification: no release after v20.0.51 and npm latest unchanged at 20.0.51, with the 2026-11-18 through 11-21 default-branch pushes landing unreleased beside the routine pricing-snapshot updates: Rust binary-size and peak-memory cuts with the pricing table built at compile time, --last window fixes, retired deepseek-v4-flash ids billed at flash rates, Droid unrepresentable token counts skipped, and Claude usage counted with JSON whitespace, leaving the DeepSeek Harness twentieth source still pending release; trailing-month downloads refreshed (1,021,378 to 1,059,766, window 2026-10-22 to 2026-11-21 with two zero days, claude-mem re-read at 299,294 so the multiplier moved to roughly three and a half times), forks refreshed 930 to 935, the Strengths line's Token Monitor count moved to the 55 named rows its own note records since v0.95.0, and the pushed date moved to 2026-11-21.
- 2026-11-24 - Recorded v20.1.0 and v20.1.1 (2026-11-23): an opt-out daily installation ping in official releases (version, OS, architecture, first command name, random installation ID; suppressed by --offline, CI, `ccusage telemetry disable`, or DO_NOT_TRACK=1), a new Caution for it, DeepSeek Harness shipped as the twentieth named source with a Junie session usage adapter beside it, a native Codex statusline provider, weekly reports for every agent, and a root MIT license GitHub detects; npm latest moved to 20.1.1; rotation re-verification with every cited URL re-fetched live, trailing-month downloads refreshed (1,059,766 to 1,004,052, window 2026-10-25 to 2026-11-24 with two zero days, claude-mem re-read at 363,604 so the multiplier moved to roughly two and three quarters times), forks refreshed 935 to 936, and the pushed date moved to 2026-11-24.
- 2026-11-29 - Recorded v20.1.2 (2026-11-25): the aggregate telemetry dashboard server-rendered with Void and Svelte and published at telemetry.ccusage.com with platform and version shares over time (the Caution now names the public dashboard, and the Status quotes its 9,915 daily active environments and 29,516 monthly installation IDs as of 2026-11-29), Grok 4.7 Fast usage kept in cost totals, and qwen3-coder-plus billed at Alibaba's price after its retirement; npm latest moved to 20.1.2; rotation re-verification with every cited URL re-fetched live, trailing-month downloads refreshed (1,004,052 to 1,033,243, window 2026-10-30 to 2026-11-29 with one zero day, claude-mem re-read at 508,095 so the multiplier moved to roughly two times), forks refreshed 936 to 951, and the pushed date moved to 2026-11-29.
- 2026-12-03 - Volatile re-verification: no release after v20.1.2 with Codex JSON token usage broken down by recorded service tier landing unreleased 2026-12-02; the dashboard counted 17,355 daily active environments for 2026-12-01 and 37,643 installation IDs over 30 days against 9,915 and 29,516 on 2026-11-29; forks 951 to 959 and the pushed date moved to 2026-12-03.
- 2026-12-05 - Volatile re-verification: no release after v20.1.2 with unreleased work through 2026-12-05 (every agent's session report listing the most expensive session first, a layered-config refactor for pricing overrides, and a config schema sort-order fix); npm downloads refreshed to 1,006,300 for 2026-11-04 to 2026-12-03 against 1,033,243 the prior window, claude-mem at 596,768; forks 959 to 960 and the pushed date moved to 2026-12-05.
- 2026-12-05 - Dashboard re-read: telemetry.ccusage.com counted 17,330 daily active environments for 2026-12-04, 36,944 distinct installation IDs over 7 days, and 47,281 over 30 days, against 17,355 and 37,643 on 2026-12-03; the Status line and the dashboard Reference line carry the 2026-12-05 figures.
- 2026-12-07 - Volatile re-verification: no release after v20.1.2, the default branch's commits since 2026-12-05 limited to dependency bumps, CI, and pricing snapshots; forks 960 to 961 and the pushed date moved to 2026-12-07.

## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [agentsview](../agentsview/index.md) - the archive tool whose docs name ccusage as covering the same core job
- [AgentTrace](../agenttrace/index.md) - the terminal audit sibling
- [CodeBurn](../codeburn/index.md) - the desktop spend-analysis sibling
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - the per-token economics behind the pricing catalog

## References

- https://api.npmjs.org/downloads/point/2026-11-04:2026-12-03/claude-mem - 596,768 downloads in the window ending 2026-12-03, against 1,006,300 for ccusage, grounding the about-1.7-times comparison (fetched 2026-12-05)
- https://github.com/ccusage/ccusage - repository, 18.9k stars and 864 forks as of 2026-10-05, created 2025-05-29, the ryoppippi origin and ccusage-org move (the ryoppippi/ccusage URL redirects here)
- https://raw.githubusercontent.com/ccusage/ccusage/main/apps/ccusage/README.md - the twenty-source table, the Telemetry section, report types, blocks and statusline features, offline mode, and pricing overrides
- https://raw.githubusercontent.com/ccusage/ccusage/main/apps/ccusage/LICENSE - the MIT license text, copyright ryoppippi
- https://api.npmjs.org/downloads/range/2026-10-30:2026-11-29/ccusage - 1,033,243 trailing-month downloads (one zero day inside the window), fetched 2026-11-29 via the dated-range endpoint per the npm-window ruling
- https://api.npmjs.org/downloads/range/2026-10-30:2026-11-29/claude-mem - 508,095 downloads in the same window, grounding the roughly-two-times comparison (fetched 2026-11-29)
- https://registry.npmjs.org/ccusage - npm latest 20.1.2, matching the v20.1.2 GitHub tag (re-verified 2026-11-29)
- https://api.github.com/repos/ccusage/ccusage/releases - the v20.1.2 (2026-11-25), v20.1.1 and v20.1.0 (2026-11-23), v20.0.51 (2026-11-14), v20.0.50 (2026-11-11), v20.0.49 (2026-11-10), v20.0.48 (2026-11-02), v20.0.47 (2026-11-01), v20.0.46 (2026-10-30), and v20.0.45 (2026-10-26) release dates (re-fetched 2026-11-29)
- https://news.ycombinator.com/item?id=44610925 - the 75-point launch thread (2025-07-18), carrying the npx-security critique and the estimate-versus-bill debates
- https://ccusage.com - the docs site, a client-rendered VitePress shell this run, with the title and description verified in the served HTML
- https://github.com/ccusage/ccusage/pull/2524 - the opt-out daily installation ping: its fields, suppressions, and publication boundary (merged 2026-11-23, fetched 2026-11-24 through the API)
- https://github.com/ccusage/ccusage/pull/2550 - v20.1.2's server-rendered aggregate dashboard and its platform and version shares over time (merged 2026-11-25, fetched 2026-11-29 through the API)
- https://telemetry.ccusage.com/ - the public aggregate usage dashboard: 17,330 daily active environments for 2026-12-04 and 47,281 distinct installation IDs over 30 days (fetched 2026-12-05)
- https://ccusage.com/guide/telemetry - the telemetry guide the README links (HTTP 200, fetched 2026-11-29)
- https://raw.githubusercontent.com/ccusage/ccusage/main/LICENSE - the root MIT license file, which v20.1.0 made detectable (fetched 2026-11-29)
