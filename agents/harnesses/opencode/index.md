---
title: OpenCode
created: 2026-08-22
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, open-source, developer-tools]
readability: 3
audience_notes: >
  Engineers who pay for their own tokens or switch providers often, evaluating the main vendor-neutral harness.
  Assumes familiarity with AGENTS.md, MCP, and what a prompt-cache prefix is.

---

OpenCode is the open-source (MIT), provider-neutral coding agent from Anomaly: a TUI, desktop app, IDE extension, and web view built off one codebase, running against any provider's API keys.

**OpenCode is what a harness should cost in tokens, roughly a fifth of Claude Code's measured baseline, and its 2026 security and legal history is a working lesson in why agent clients need audits too.**

## What it is

The `opencode` TUI ships build and plan agents (Tab to switch), a general subagent, `/undo` and `/redo` of agent changes, and shareable conversation links.
**One codebase also produces a desktop app, a VS Code extension, a web view, an SDK, a server, and `opencode acp`, which hosts the agent inside ACP-speaking editors (Zed, JetBrains, Neovim) unchanged.**
One third party builds on the SDK: OpenAgents' `@openagentsinc/agent` package is, per its README, an embedded coding-agent engine over `@opencode/sdk/effect`, and its desktop app runs on that package.
Providers are configured by API key; OpenCode Zen is the team's curated, tested model gateway.

## Status

**Very active.**
The repository moved from `sst` to `anomalyco/opencode` and shows about 213.6k stars and 28.7k forks under MIT as of 2026-10-15.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=anomalyco/opencode&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=anomalyco/opencode&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=anomalyco/opencode&type=date&legend=top-left" />
</picture>

It originated in the 2025 opencode-ai/Charm split that also produced Crush.
OpenCode is the continuation that kept the name, the domain, and the community.

## Strengths

- **The leanest measured harness of the majors**: about 7k baseline tokens versus about 33k for Claude Code, byte-stable cache prefixes, and about 3.7x cheaper on a matched pass/fail benchmark ([July 2026 proxy study](https://systima.ai/blog/claude-code-vs-opencode-token-overhead)).
- Truly provider-neutral, reading both AGENTS.md and CLAUDE.md.
- ACP support makes your editor choice irrelevant while keeping one harness.
- Undo/redo and share are small features that match how people actually work.

## Cautions

- **[CVE-2026-22812](https://cy.md/opencode-rce/)**: before v1.0.216 any website could execute code on your machine via the auto-started server; before v1.1.10 the server started silently; since v1.1.10 the server is off by default but still unauthenticated when enabled, with some vectors unfixed at disclosure.
- **[GHSA-632h-h47v-g4x4](https://securitylabs.datadoghq.com/articles/opencode-upgrade-remote-code-execution/)**: Datadog's September 24, 2026 disclosure of a second upgrade-path RCE, a content-type confusion in the `/global/upgrade` endpoint of the web interface exploitable cross-origin, fixed in 1.18.22; Anomaly declined to request a CVE, saying GitHub Security Advisories already cover the ground.
- Pin your version and read the config.
- In March 2026 [Anthropic legal requests](https://github.com/anomalyco/opencode/pull/18186) removed the Claude Pro/Max OAuth login and Anthropic-branded defaults, so your Claude subscription will not drive OpenCode; use API keys or Zen.
- Fast-moving config surface; the docs carry 'versions older than 0.1.x' style of breaking-change warnings.
v2.6.7 (published December 22, 2026) is the newest release: the `Persistent` variant opened to Responses API models that support it, keeping the agent working through a task to a verified result, and sessions exportable as Markdown or JSON, with the side train's cli-rs-v0.1.0-preview.10 (published December 26) continuing the `opencode-native` Rust terminal client previews beside it, after v2.6.6 (published December 20, 2026: experimental GUI plugins working in OpenCode Web and with remote servers in Desktop, isolated per server while the host server's plugins stay loaded), after v2.6.5 (published December 19, 2026): the five prompt send and newline actions rebindable in Settings (including Mod+Enter to send and Enter for a newline) and project sidebar actions on project-group hover, after v2.6.4 (published December 18, 2026): the sessions sidebar back and consolidated, flipping the desktop between top tabs and a grouped sidebar listing, after v2.6.3 (published December 17, 2026): Home returning to the Desktop sidebar and titlebar with every project's sessions listed by day and grouped by server (`Alt+Home` / `Cmd+B` to open it) and Settings moving onto Home, after v2.6.1 (published December 17, 2026): the web UI upgrade fixed with the v2.5.1 web tabs and settings restored, the actual version and channel shown, and secondary Wasm chunks lazy-loaded, after v2.6.0 (published December 17, 2026): the desktop and web replacing Electron with a native Rust build on Rune (up to 100x faster, as low as 40 MB CPU or 90 MB GPU, and up to 40 percent smaller installers, with zero Chromium at launch), after v2.5.1 (published December 9, 2026): remote MCP servers sharing one pooled connection across all open directories instead of one per directory (`pool: false` opting out), Copilot Auto gaining Efficiency, Balance, and Intelligence tiers with models loading for `COPILOT_GITHUB_TOKEN` connections, Desktop Home search finding sessions by title across the whole server rather than only recent ones, and the `plugin.use` policy tightened to check what npm actually installs so a Git or URL plugin needs an allow rule for its exact source; it follows v2.4.6 (published December 8, 2026: audio and video files read directly by the `read` tool on Gemini native APIs with rolling media budgets, and sessions recovering automatically when a provider rejects too many attachments or an oversized request body), v2.4.5 (December 4, MCP servers keeping their tools available and reconnecting after a dropped connection), v2.4.4 (December 3, custom model responses in `session.http.request` HTTP hooks), v2.4.3 (November 29, Automations in Desktop), and v2.4.2 (November 26, a system prompt written for GPT-6.2).
- The docs site now defaults to V2, marked latest, with a V1 switcher and a Migrate from V1 page that says V1 plugins do not run in V2 and the V2 curl installer replaces the V1 binary (as of 2026-11-24); the v2-tagged-release gap closed on 2026-10-27 with v2.2.0: experimental desktop plugins (create, install, and share), a refreshed desktop app, experimental image and decision generation APIs in the plugins and SDK, keyed session-instruction entries that extend the prompt without busting the cache or starting an extra turn, and configurable prompt-cache TTLs per provider or model, with breaking changes moving the `@opencode/ai` package root to the Promise API (the Effect API now lives at `@opencode/ai/effect`), removing the OpenCode GitHub Action, and requiring OpenTUI 0.7 for TUI plugins; the v1.x train continues beside it, reaching v1.19.6 (2026-11-17: the desktop app offers the OpenCode 2.0 upgrade in place, keeping sessions, projects, and settings while v1 plugins need an update, history images past 25 MiB become placeholders, and an oversized-request provider error starts compaction and a retry instead of failing the turn), while the v2 train ran on through v2.4.0 and v2.4.1 (both November 23), v2.4.0 adding a built-in desktop browser with imported sign-ins and extensions, automations that run a prompt, a script, or a shell command on a timer, a cron schedule, or an MCP event through `/automation`, video generation through connected providers, a new default TUI look, and Windows taskbar status, with upgrade notes renaming the image tool to `generate_image`, auto-updating versioned plugins, moving Copilot to `COPILOT_GITHUB_TOKEN` instead of `GITHUB_TOKEN`, negotiating the newest MCP protocol first, and requiring OpenTUI 0.9.4 for TUI plugins, and v2.4.1 fixing assistant messages failing to save on macOS 12, compaction keeping more history than `keep.tokens`, and `/models` hiding config-only providers' models, after v2.3.2 (November 18, GPT-6.2 prompt caching fixed by sending the system prompt as a leading developer message on every Responses route so Copilot's gpt-6.2-sol uncached input per step fell from about 14,000 tokens to 3, and webfetch structured output no longer echoing its url and format), after v2.3.1 (also November 18, timed-out shell commands moving to the background instead of being killed, compaction summaries written in the background as a session nears the limit, GPT 6.2 Sol and Astra in the picker on ChatGPT sign-in, plugin updates from Settings, and selection comment tooling), after v2.3.0 (November 13, background subagents by default: subagents return immediately, continue in the background, and report back whenever they become idle so the parent session keeps working, quieter transcripts by default with each run of tool calls and thoughts summarized into one collapsible activity row until Verbosity is set to medium or high, and desktop jump-to-message through the command palette or Cmd+Alt+G), after v2.2.7 (November 10, GitHub Copilot Auto: pick Auto in the model picker when the Copilot account has an Auto pool and Copilot's router chooses each session's model at the Auto discount, falling back to the account's default chat model when routing fails, plus side-panel tab shortcuts), after v2.2.6 (November 6, shared MCP connection pooling, GUI plugin color themes, code-block action slots, and native settings and menu components) and v2.2.5 (October 30, desktop worktree and shell-mode shortcuts and comment-popup quote sends among the additions), after v1.19.4 (2026-10-22) bumped the bundled Bun to 1.4.4 for runtime security and v1.19.3 made configurable model reasoning options generate reasoning variants while preserving configured overrides.
- Windows works best under WSL.

## Pricing

The software is free and MIT.
**You pay providers directly for tokens**, or route through OpenCode Zen with its own billing.
There is no bundled subscription usage, which is the point.

## Compared to

- [Claude Code](../claude-code/index.md): the platform-in-a-subscription; costs more per token by design.
- [Crush](../crush/index.md): same ancestor, Go and FSL-licensed, prettier; pick OpenCode for MIT and the larger community.
- [aider](../aider/index.md): also BYOK, but pair-programming style rather than an autonomous loop.

## Bottom line

**Recommended as the default for token-paying, provider-switching engineers.**
Not for teams that need subscription billing simplicity or cannot audit a fast-moving open codebase.

## Changes

- 2026-08-22 - Created in the Harnesses category seed, recording CVE-2026-22812 and the Anthropic legal-request OAuth removal.
- 2026-08-23 - Style pass: bolded each section's key insight, hyperlinked in-body sources, and clarified referents.
- 2026-09-26 - Linked the new Model access notes for Zen and Go, where the gateway's billing and the token pack now have their own profiles.
- 2026-10-04 - Added the GHSA-632h-h47v-g4x4 upgrade-path RCE from Datadog's September 24 disclosure (fixed in 1.18.22, no CVE requested) and the v2-banner-versus-v1.18.x-releases versioning fact.
- 2026-10-07 - Added the anomalyco/opencode star history chart to the Status section.
- 2026-10-17 - Recorded the v1.x train reaching v1.19.3 (October 16), which made model reasoning options configurable into generated reasoning variants while preserving configured overrides, keeping the v2-tagged-release gap open.
- 2026-10-26 - Recorded the v1.x train reaching v1.19.4 (October 22), a runtime-security bump of the bundled Bun to 1.4.4, keeping the v2-tagged-release gap open; every cited URL re-fetched in the rotation pass.
- 2026-10-28 - Recorded the v2-tagged release gap closing: v2.2.0 (October 27) shipped experimental desktop plugins, a refreshed desktop app, image and decision generation APIs, cache-preserving session-instruction entries, and prompt-cache TTLs, with breaking SDK packaging changes and the OpenCode GitHub Action removed, and the v1.x train continued at v1.19.5 (October 28).
- 2026-11-01 - Recorded the v2 train reaching v2.2.5 (October 30, five stable releases in three days after v2.2.0): desktop worktree and shell-mode shortcuts, comment-popup quote sends, and further desktop-app polish, with the v1.x train parked at v1.19.5 and the default branch pushed 2026-11-01.
- 2026-11-07 - Recorded the v2 train reaching v2.2.6 (published November 6): shared MCP connections, pooling one connection across projects with the same setup so fewer processes run and starts are faster, plus GUI plugin color themes, code-block action slots, and native settings and menu components, with a process-daemon component train alongside (v0.4.0 October 29, v0.5.0 November 5) and the v1.x train still parked at v1.19.5.
- 2026-11-14 - Recorded the v2 train reaching v2.3.0 (published November 13): background subagents by default, returning immediately and reporting back when idle so the parent session keeps working, transcripts summarizing each run of tool calls and thoughts into one collapsible activity row until Verbosity is raised, and desktop jump-to-message, after the v2.2.7 Copilot Auto release (November 10) the Status prose already carried, and the default branch pushed 2026-11-14.
- 2026-11-17 - Recorded the v1.x train reaching v1.19.6 (published November 17): the desktop offering the OpenCode 2.0 upgrade in place with sessions and settings kept (v1 plugins need an update), history images past 25 MiB replaced with placeholders, and oversized-request provider errors starting compaction plus a retry, alongside the process-daemon component's v0.6.0 (November 16); the default branch pushed 2026-11-17.
- 2026-11-19 - Recorded the v2 train reaching v2.3.1 and v2.3.2 (both published November 18): background shell timeouts that keep running, background compaction summaries, GPT 6.2 models on ChatGPT sign-in, Settings plugin updates, then the GPT-6.2 prompt-caching fix sending the system prompt as a leading developer message on every Responses route (Copilot gpt-6.2-sol uncached input per step from about 14,000 tokens to 3).
- 2026-11-24 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v2 train reaching v2.4.0 and v2.4.1 (both published November 23): a built-in desktop browser, automations on a timer, cron schedule, or MCP event through `/automation`, video generation, the new default TUI look, and Windows taskbar status, with upgrade notes renaming the image tool to `generate_image`, auto-updating versioned plugins, moving Copilot to `COPILOT_GITHUB_TOKEN`, and requiring OpenTUI 0.9.4 for TUI plugins, then the macOS 12 message-save fix; the v1.x train stays at v1.19.6 and the default branch was pushed 2026-11-24, against the repository's releases feed (the releases/latest endpoint keys the v1 train, so the work list carried no release flag).
- 2026-11-24 - Replaced the stale docs fact (a v2 banner) with the docs site defaulting to V2, marked latest, with a V1 switcher and a Migrate from V1 page, and moved the matrix scheduled-runs cell from host apps to the built-in automations.
- 2026-11-29 - Recorded the v2 train reaching v2.4.2 (published November 26): a system prompt written for GPT-6.2 Sol and Astra and the `gpt-latest` aliases, Esc taking back your last message before the model has written anything, `generate_image` and `generate_video` moved inside Code Mode so their definitions stop adding about 700 tokens to every request, and upgrade notes narrowing "Always allow" for a web fetch to that site, automations continuing after a failed run, and sends to an archived session unarchiving it; then the default branch's November 27 to 29 batch (66 commits on November 27 alone): automations shipped in the desktop app with the cron fix, the Rust client's `/find` in session and provider-order port, tools calling other tools through `context.tool.call`, native Windows machine workers, pooled MCP connections shared across equivalent configs, multi-language V2 docs, and the workerd machine-link work; the v1.x train stays at v1.19.6, against the repository's releases feed and the default branch's merge titles.
- 2026-12-03 - Recorded the v2 train reaching v2.4.3 and v2.4.4 (published November 29 and December 3): Automations in Desktop listing scheduled and event-driven automations across servers with pause, resume, and delete, 11 new themes with WCAG 2.2 contrast calibration and the OpenMono default font, then custom model responses in HTTP hooks through `event.response`, pop-out Settings with a swatch theme picker, session jumps by ID and `opencode://session/<id>` deep links, and each model's recommended API from models.dev on by default, with the v1.x train still at v1.19.6, against the repository's releases feed.
- 2026-12-05 - Recorded v2.4.5 (published December 4): MCP servers survive dropped connections (their tools stay available and reconnect on the next call, and new sessions start from each server's saved tool list) and a new Question UI in Desktop, against the repository's releases feed. Rotation re-verification: every cited reference re-fetched and holding.
- 2026-12-05 - Re-sourced the build and plan agents sentence (switched with the Tab key) to the repository README, added the agents docs page as a Reference, and recorded OpenAgents' `packages/agent` as a coding-agent engine over `@opencode/sdk/effect`, per its README.
- 2026-12-05 - Removed the `/init` clause from What it is: the TUI docs page fetched 2026-12-05 lists its slash commands without it, and neither the README nor the docs index, rules, agents, and CLI pages render the command.
- 2026-12-08 - Recorded the v2.4.6 release (published December 8: audio and video reading in the `read` tool on Gemini native APIs with rolling media budgets, and automatic recovery when a provider rejects too many attachments or an oversized request body), and brought the Status release chain level with the train it had lagged since v2.4.1: v2.4.2 (November 26, a system prompt written for GPT-6.2), v2.4.3 (November 29, Automations in Desktop), v2.4.4 (December 3, custom model responses in `session.http.request` HTTP hooks), and v2.4.5 (December 4, MCP servers keeping their tools available across dropped connections), against the GitHub releases feed.
- 2026-12-08 - Rotation re-verification, re-fetching every cited reference: the releases reference's annotation now names v2.4.6 as the v2 head, after it still read v2.4.5 from 2026-12-05.
- 2026-12-09 - Recorded the v2.5.0 release (published December 9): remote MCP servers pooling one connection across all open directories (`pool: false` to opt out), Copilot Auto's Efficiency, Balance, and Intelligence tiers, Desktop Home search across the whole server, and a stricter `plugin.use` policy checking what npm actually installs (Git or URL plugins needing an exact-source allow rule), against the repository's releases feed.

- 2026-12-10 - Recorded the v2.5.1 release (published December 9): the desktop titlebar tab strip no longer doing work per tab for every other tab so many-tab windows stay responsive, and the composer's model and agent pickers following another client's session changes; noted the new cli-rs-v0.1.0-preview train (preview.1 through preview.5, published December 8 to 10) building `opencode-native`, a Rust terminal client that looks and works like the TUI against the same bundled server.
- 2026-12-13 - Noted the feed's newest entries beside the unchanged v2.5.1 stable: cli-rs-v0.1.0-preview.6 (published December 11) extending the `opencode-native` preview and a process-daemon-v0.6.1 component tag (not marked prerelease) the same day, against the GitHub releases API.
- 2026-12-18 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v2.6.0, v2.6.1, and v2.6.3 releases (all published December 17) and v2.6.4 (published December 18), bringing the Status chain level from its v2.5.1 head: v2.6.0 replacing Electron with a native Rust desktop and web on Rune (up to 100x faster, as low as 40 MB CPU or 90 MB GPU, and 40 percent smaller installers), v2.6.1 fixing the web UI upgrade with the v2.5.1 tabs and settings restored, v2.6.3 bringing Home back to the Desktop sidebar and titlebar with sessions listed by day and Settings moved onto Home, and v2.6.4 returning the sessions sidebar as a consolidated tabs-or-sidebar flip; the side trains stay at cli-rs-v0.1.0-preview.6 and process-daemon-v0.6.1, and the default branch pushed 2026-12-18, against the GitHub releases API.
- 2026-12-20 - Recorded the v2.6.5 (published December 19) and v2.6.6 (published December 20) releases: v2.6.5 making the five prompt send and newline actions rebindable in Settings with Mod+Enter to send and Enter for a newline and adding project sidebar actions, v2.6.6 bringing experimental GUI plugins to OpenCode Web and remote servers in Desktop isolated per server; the side trains stay at cli-rs-v0.1.0-preview.6 and process-daemon-v0.6.1, against the GitHub releases API.
- 2026-12-22 - Noted the feed's newest entry beside the unchanged v2.6.6 stable: cli-rs-v0.1.0-preview.7 (published December 21) opening the `opencode-native` Rust terminal client as a preview download on the same bundled server, exercised on Linux x64 with the other platform files built the same way; the default branch pushed 2026-12-22, against the GitHub releases API.
- 2026-12-23 - Recorded the v2.6.7 release (published December 22): the `Persistent` variant available on Responses API models that support it, keeping the agent working through a task to a verified result, and sessions exportable as Markdown or JSON, with the side train's cli-rs-v0.1.0-preview.8 (published December 22) continuing the `opencode-native` Rust terminal client previews; the default branch pushed 2026-12-23, against the GitHub releases API.

- 2026-12-25 - Noted the side train's cli-rs-v0.1.0-preview.9 (published December 23) continuing the `opencode-native` Rust terminal client previews past the recorded preview.8, with v2.6.7 (published December 22) still the newest stable and the default branch pushed 2026-12-25, against the GitHub releases API.
- 2026-12-28 - Noted the side train's cli-rs-v0.1.0-preview.10 (published December 26) continuing the `opencode-native` Rust terminal client previews past preview.9, with v2.6.7 still the newest stable and the pushed date refreshed to 2026-12-28 (GitHub API), against the GitHub releases API.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the vendor-neutral slot in the harness layer
- [OpenCode Go](../../model-access/opencode-go/index.md) - the team's $10/month token pack, the subscription this harness's pricing note says it does not bundle
- [OpenCode Zen](../../model-access/opencode-zen/index.md) - the billing and pricing detail behind the curated gateway this note names
- [The Shifting Bottleneck](../../../the-shifting-bottleneck/index.md) - why lean harnesses matter as generation gets cheaper
- [Managing Many Concurrent LLM Agent Sessions](../../../managing-many-llm-agent-sessions/index.md) - what running several OpenCode sessions looks like
- [Claude Code](../claude-code/index.md) - the measured token-overhead comparison

## References

- https://opencode.ai/docs/ - the V2 (latest) docs: install through opencode.ai/v2/install or the `@opencode/cli` npm package, commands, providers (the V1 docs sit behind the site's V1 switcher, as of 2026-11-24; the install commands re-read 2026-12-05)
- https://opencode.ai/docs/agents/ - the Built-ins table: Build as the default coding agent, Plan as a primary agent that explores and plans without editing normal project files, the General subagent, the hidden compaction, title, and summary agents, and modes (fetched 2026-12-05; the page names the built-ins without the Tab key)
- https://opencode.ai/docs/migrate-v1/ - the V1 to V2 migration page: V1 plugins do not run in V2, and the V2 curl installer replaces the V1 binary
- https://api.github.com/repos/anomalyco/opencode/releases - the v1 and v2 release trains, v2.6.7 newest (published December 22), the cli-rs-v0.1.0-preview train beside it building `opencode-native`, a Rust terminal client, and v1.19.6 the v1 head (fetched 2026-12-23)
- https://github.com/anomalyco/opencode - repository scale, MIT license, desktop builds, as of 2026-10-12; README: two built-in agents, build and plan, switched with the Tab key, plus the general subagent (fetched 2026-12-05)
- https://github.com/anomalyco/opencode/pull/18186 - the March 2026 Anthropic legal-request removals
- https://cy.md/opencode-rce/ - CVE-2026-22812 disclosure with versions and mitigations
- https://securitylabs.datadoghq.com/articles/opencode-upgrade-remote-code-execution/ - the GHSA-632h-h47v-g4x4 disclosure (2026-09-24): attack flow, the 1.18.22 fix, and Anomaly's no-CVE reasoning, fetched 2026-10-04
- https://systima.ai/blog/claude-code-vs-opencode-token-overhead - the measured baseline and cache comparison
- https://github.com/OpenAgentsInc/openagents - README: `packages/agent` as an embedded coding-agent engine over `@opencode/sdk/effect`, and the desktop app embedding that package (fetched 2026-12-05)
