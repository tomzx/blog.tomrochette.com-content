---
title: Hermes Agent
created: 2026-08-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, personal-assistants, nous-research, open-source]
readability: 3
audience_notes: >
  Engineers choosing a self-hosted personal agent runtime and weighing Nous Research's learning-loop pitch against the -claw family.
  Assumes you know what a cron scheduler and a model provider are.
---

Hermes Agent is Nous Research's MIT-licensed self-improving personal agent: a Python gateway process that lives in your chat channels, builds skills from its own experience, and runs on everything from a $5 VPS to serverless sandboxes, at about 253k stars the biggest runtime launch since OpenClaw.

**Hermes' bet is that the runtime winner is decided by the learning loop, not the channel list: an agent that curates its own memory, writes its own skills, and models you across sessions compounds while the others merely answer.**

## What it is

Install with a curl script (the installer bundles uv, Python 3.14, Node.js, ripgrep, and ffmpeg, and stages a verified Git for Windows archive when Git is absent; the official site also ships desktop installers for macOS 12+ and Windows 10/11), and one gateway process serves Telegram, Discord, Slack, WhatsApp, Signal, Email, and a CLI, with voice-memo transcription and conversation continuity across platforms.
**The learning loop is the differentiator: it creates skills autonomously after complex tasks, improves them during use, nudges itself to persist knowledge, searches its own past sessions (FTS5 with LLM summarization), and builds a user model through Honcho, compatible with the agentskills.io open standard.**
Any model goes in (Nous Portal, OpenRouter, OpenAI, custom endpoints) and switching is a `hermes model` command with no code changes.
Execution spans six built-in terminal backends (local, Docker, SSH, Modal, Daytona, Vercel Sandbox) plus plugin backends such as Singularity and Apptainer, with serverless persistence that hibernates when idle, and a built-in cron scheduler delivers reports to any platform.

## Status

Massive and fast-moving.
253,488 stars and 54,982 forks as of 2026-10-14 since creation on 2025-07-22, MIT per the repository's LICENSE file (the file appends a fork notice requiring forks to run their own Google Cloud OAuth client and barring reuse of Nous Research's registered credentials, which is why GitHub's license API asserts no license), and as of 2027-01-01 pushed that day with 56,065 open issues and pull requests (21,940 of them issues), a support surface bigger than most projects' users.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=NousResearch/hermes-agent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=NousResearch/hermes-agent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=NousResearch/hermes-agent&type=date&legend=top-left" />
</picture>

Releases shipped as date-stamped tags through v2026.9.24 (2026-09-24), with September alone seeing five tags, and on 2026-10-08 the project cut v0.21.6, the first semver tag and the first release of a new stable release pipeline (one attempt ref, a tested Docker image, and a receipt tag at publish), rolling up about 2,100 pull requests since v0.21.5 with the curated notes deferred to v0.22.0, and v0.21.7 followed on 2026-10-12 as the line's second tag, with v0.22.0, "The Threshold Release", landing 2026-10-14 (about 6,080 merged pull requests since v0.21.0, a guided first-run setup chat on a free trial model) and v0.22.1 and v0.22.2 following the same day and on 2026-10-15, with v0.22.3 and v0.22.4 following on 2026-10-21 and v0.22.5 landing 2026-10-23 (about 81 pull requests since v0.22.4, curated notes again deferred to v0.23.0), and v0.22.6 rolling up about 776 pull requests since v0.22.5 on 2026-11-02, curated notes again deferred to v0.23.0, and v0.22.7 rolling up about 174 pull requests since v0.22.6 on 2026-11-03, curated notes again deferred to v0.23.0, and v0.23.0, "The Hearth Release", landing 2026-11-05 (about 1,950 merged pull requests since v0.22.0 from 666 contributors: the headline a gateway-served Webapp that opens the whole Desktop workspace in a browser tab, with a single gateway owning each session so the CLI, TUI, Desktop, editors, bots, and cron sit on one agent, plugins that keep themselves updated, price tags and spend limits on paid MCP tools, pluggable delegation, and the plugin catalog grown from about 600 to over 1,050 entries), the release that finally delivered the deferred curated notes by rolling up and fully documenting the v0.22.1 through v0.22.7 patches, and v0.23.1 following on 2026-11-10 (about 618 pull requests since v0.23.0: the plugin catalog's published JSON had outgrown the 2 MiB cap clients accept since the November 9 catalog site deploy, so every install silently fell back to the catalog it shipped with, now fixed), with curated notes again deferred, this time to v0.24.0, and v0.23.2 following on 2026-11-16 (about 1,989 pull requests since v0.23.1, curated notes again deferred to v0.24.0, the window disclosing only in the release notes durable subagents that survive a gateway restart or crash and continue on their own conversation, one-time browser_vault codes entered from Telegram and Discord, the Gemini Interactions API as the default for Gemini 3 and later, fast mode for Claude Mythos 5.2, and a slimmer macOS bundle that installs Chromium on first use) and v0.23.3 following on 2026-11-20 (about 370 pull requests since v0.23.2, curated notes again deferred to v0.24.0, the window disclosing only in the release notes a prompt-cache lifecycle controller that warms caches through long tool runs and compacts idle chats before the one-hour cache expires, and the proactive tool-result prune now on by default). v0.23.4 followed, published 2026-11-24 with its notes dated 2026-11-23 (about 229 pull requests since v0.23.3 across 1,122 non-merge commits and 281 closed issues, a patch release for the GitHub release, the Microsoft Store app, Docker, and Hermes Cloud with curated notes again deferred to v0.24.0; the window disclosing Gemini 4 Hydrogen, Neon, and Carbon on Nous Portal, OpenRouter, and Vertex, `hermes gateway migrate --backends`, `hermes plugins config`, and approval cards in Desktop for a sandbox's folder and site requests).
v0.23.5 followed on 2026-11-28, a patch release rolling up about 338 pull requests and 1,262 non-merge commits since v0.23.4, with the curated notes deferred to v0.24.0.
v0.23.6 followed on 2026-12-01 (published 2026-12-02), a patch release rolling up about 586 pull requests and 2,533 non-merge commits since v0.23.5, moving Feishu, QQ Bot, DingTalk, and Weixin from core into plugins (existing homes get the plugin installed automatically) and removing the ByteRover and RetainDB memory providers, with the curated notes again deferred to v0.24.0.
v1.0.0, "The Olympus Release", landed 2026-12-08 (about 5,345 merged pull requests and 22,110 commits since v0.23.0 across about 2,300 contributors, with about 3,340 issues closed: a fully redesigned Desktop and Webapp on by default with Hermes Cloud machines appearing on sign-in, login autostart and channel additions without a restart, subagents resuming after a crash, one screen steering every MCP server, group chats spanning computers, a one-question setup with a free start, and the plugin catalog nearly tripled to over 2,900 entries), the release that rolled up and fully documented the v0.23.1 through v0.23.6 patches and delivered the curated notes deferred since v0.23.1, published with two waived test-harness reds whose product paths were verified per the release notes.
v1.0.1 followed on 2026-12-11 (its notes dated 2026-12-10: a patch release rolling up about 311 pull requests since v1.0.0 into a stable release for the GitHub release, the Microsoft Store app, Docker, and Hermes Cloud).
v1.0.2 published the same day (its notes also dated 2026-12-10: the desktop builds v1.0.1 left out, the macOS app as .dmg and .zip, the Windows installers x64, arm64, and universal, and the Linux AppImages x64 and arm64).
v1.0.3 followed on 2026-12-12, published that evening (a patch release rolling up about 372 pull requests and 1,660 non-merge commits since v1.0.2 into a stable release for every channel: the desktop apps, the Microsoft Store app, the CLI, Docker, and Hermes Cloud, with the curated notes for the window deferred to v1.1.0 and the Windows in-app updater on v1.0.0 through v1.0.2 needing the background gateway ended by hand before it would apply, this release draining it itself).
v1.0.4 followed on 2026-12-14 (its notes dated 2026-12-13: a patch release rolling up about 146 pull requests and 480 non-merge commits since v1.0.3 into a stable release for every channel: the desktop apps, the Microsoft Store app, the CLI, Docker, and Hermes Cloud, with the curated notes for the window again deferred to v1.1.0).
v1.0.5 followed on 2026-12-16, published that afternoon (its notes dated 2026-12-16: a patch release rolling up 358 pull requests merged since v1.0.4 for the CLI, the desktop apps, the Microsoft Store app, Docker, and Hermes Cloud).
v1.0.6 published the same evening, 2026-12-16 23:03 UTC (a Hermes Cloud fix where pairing could succeed while a Team Gateway left mobile push notifications disconnected and restarting the gateway did not help). v1.0.7 followed on 2026-12-18, published 07:05 UTC (the patch rollup of 148 pull requests since v1.0.6 shipped stable to every channel: the desktop apps, the Microsoft Store app, the CLI, Docker, and Hermes Cloud, with the full curated notes for this window deferred to v1.1.0). v1.0.8 followed on 2026-12-20, published 08:07 UTC with its notes dated 2026-12-19 (the patch rollup of 416 pull requests since v1.0.7 for the CLI, the desktop apps, the Microsoft Store app, Docker, and Hermes Cloud, with the full curated notes for the window again deferred to v1.1.0). v1.1.0, "The Marquee Release", landed 2026-12-23 (about 2,250 merged pull requests and 9,880 commits since v1.0.0 across 850-plus contributors, about 810 issues closed, the headline directable video) and v1.1.1 followed on 2026-12-24 (a patch release fixing mobile-app sign-in against a v1.1.0 gateway, rolling up 45 pull requests, with the curated notes for the window deferred to v1.2.0). v1.1.2 followed on 2026-12-28 (its notes dated 2026-12-27: the patch rollup of 343 pull requests since v1.1.1 into a stable release for every channel, the desktop apps, the Microsoft Store app, the CLI, Docker, and Hermes Cloud, with the full curated notes for this window shipping with v1.2.0).
The [52-point launch thread](https://news.ycombinator.com/item?id=48419000) landed June 2026, and a real tool ecosystem followed (a 28-point Grafana observability integration, a Fleet console for managing Dockerized Hermes agents, XMPP interop with OpenClaw, and a community gadget SDK building ESP32 voice and text devices, 302 stars as of 2026-10-07).
**The governance record is the caution: a May 2026 thread documents Nous editing a GitHub issue to remove plagiarism claims about Hermes Agent ([issue 10232](https://github.com/NousResearch/hermes-agent/issues/10232)), so origin claims around this project deserve independent reading.**

## Strengths

- The learning loop (skills that write and improve themselves) is the most complete self-improvement story in the category.
- Six built-in execution backends plus plugin backends, with serverless idle pricing, solve the always-on cost problem that keeps personal agents expensive.
- Model-agnostic to the point of indifference, with a one-command switch.
- Nous Research's model portfolio gives it a first-party provider path the -claw tools lack.

## Cautions

- More than 54,000 open issues is triage weather, not a queue; expect to read code when things break.
- The plagiarism-claim edit is a stewardship red flag worth weighing before making it your memory keeper.
- A self-curating memory compounds errors as efficiently as insights; the loop needs supervision, not just trust.
- Windows installs bundle a lot of machinery (uv, Node, Git Bash), which is surface area to audit.

## Pricing

The runtime is free and open source under MIT.
Paid plans now exist through Nous Portal, and as of 2026-09-22 the prices are public on the official site: Free at $0, Plus at $20/month, Super at $100/month, and Ultra at $200/month, where each paid tier bundles monthly credits with a 10 percent bonus ($22, $110, and $220 respectively), 200+ models, and hosted tool use.
Or bring your own provider keys, with serverless backends billed by the platform when idle-cheap.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Nous Portal | Paid plans introduced: Free $0, Plus $20/mo, Super $100/mo, Ultra $200/mo, each paid tier bundling monthly credits with a 10 percent bonus; the runtime stays MIT free. | [hermes-agent.nousresearch.com](https://hermes-agent.nousresearch.com) |

## Compared to

- [OpenClaw](../openclaw/index.md): the other giant, ecosystem-first; choose OpenClaw for channels and companions, Hermes for the learning loop and model freedom.
- [NanoClaw](../nanoclaw/index.md): the auditable minimalists' pick; Hermes is the opposite trade, a lot of machinery you must trust.
- [Paperclip](../../control-planes/paperclip/index.md): if Hermes is an employee, Paperclip is the company that would manage several of them.
- [oh-my-hermes](https://github.com/rlaope/oh-my-hermes): an unaffiliated MIT operating layer on Hermes Agent (created 2026-06-03, 6,356 stars and 524 forks as of 2026-12-04, v5.0.3 released 2026-12-04) that runs a coworker with its own skill and model on each lane of a `/dag-ulw` graph run over Hermes' gateway, with its own `omh` TUI and the omher desktop app, and states that it never patches or replaces Hermes; zero Hacker News stories as of 2026-12-04 keeps it a fold here rather than a note, reopening as its own note on independent coverage.
- [Reformed Agent](https://github.com/yungSNAT/reformed-agent): an unaffiliated Rust port of Hermes Agent (created 2026-11-09, 530 stars and 14 forks as of 2026-12-10, v0.22.0 released 2026-11-24) that installs as Rust binaries with no Python or Node.js runtime and states functional parity with Hermes as its goal; its LICENSE is the MIT text with a fork-contributions-only qualifier, which is why GitHub's license API asserts no license; an Algolia story search for the name returns only unrelated threads as of 2026-12-10, so it stays a fold here rather than a note, reopening as its own note on independent coverage.

## Bottom line

**Recommended for engineers who want their assistant to get measurably better at their job and will supervise the loop.**
Not for minimal-footprint deployments or anyone uncomfortable with an agent that edits its own memory.
The disagreeable claim I will defend: the channel-list era of this category is over and the memory-loop era decides the winner, and Hermes is a year ahead of the -claw family on exactly that axis.

## Changes

- 2026-08-27 - Created as an Assistant runtimes note after the control-planes alternatives scan.
- 2026-09-09 - Added paid tiers (Free, Plus, Super, Ultra via Nous Portal), retiring the no-paid-tier claim.
- 2026-09-12 - Paid tier prices went public on the official site, retiring the bot-wall claim.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-22 - Recorded the near-daily release-tag cadence (v2026.9.7 through v2026.9.21 in September), with refreshed adoption numbers and portal tiers re-checked unchanged.
- 2026-09-24 - Recorded v2026.9.24, the fifth September tag, with refreshed adoption numbers and the Portal tiers (Free, Plus $20, Super $100, Ultra $200) re-checked unchanged on the official site.
- 2026-10-07 - Added the NousResearch/hermes-agent star history chart to the Status section.
- 2026-10-07 - Added the community hermes-gadget-sdk (ESP32 voice and text devices for the agent, 302 stars) to the ecosystem record, with refreshed adoption numbers.
- 2026-10-10 - Recorded the release-scheme change: v0.21.6 (2026-10-08) is the first semver tag and the first cut of a new stable release pipeline, ending the date-stamped scheme and the early-October tag gap, with refreshed adoption numbers and the Portal tiers re-checked unchanged.
- 2026-10-11 - Recorded the official desktop installers (macOS 12+, Windows 10/11) joining the curl install path and Email joining the official channel list, with refreshed adoption numbers and the Portal tiers (Free $0, Plus $20, Super $100, Ultra $200) re-checked unchanged on the official site.
- 2026-10-13 - Recorded v0.21.7 (2026-10-12), the second tag on the new stable release line, with refreshed adoption numbers and the Portal tiers re-checked unchanged on the official site.
- 2026-10-16 - Recorded the v0.22 line: v0.22.0, "The Threshold Release" (2026-10-14, about 6,080 merged pull requests since v0.21.0), v0.22.1 (2026-10-14), and v0.22.2 (2026-10-15), with refreshed adoption numbers.
- 2026-10-21 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the v0.21.6 release notes, the official site, both HN threads, the plagiarism-edit issue, the gadget SDK repo), v0.22.2 (2026-10-15) confirmed still the latest release, the seven-backend list and the Portal tiers (Free $0, Plus $20, Super $100, Ultra $200) unchanged, and the issue-10232 edit record intact.
- 2026-10-23 - Recorded the v0.22 line continuing: v0.22.3 and v0.22.4 (both 2026-10-21) and v0.22.5 (2026-10-23, about 81 pull requests since v0.22.4, curated notes again deferred to v0.23.0), with refreshed adoption numbers.
- 2026-10-25 - Corrected the backend list to the README's current framing: six built-in terminal backends (local, Docker, SSH, Modal, Daytona, Vercel Sandbox), with Singularity and Apptainer now plugin backends; the README and the official site re-fetched live and the Portal tiers (Free $0, Plus $20, Super $100, Ultra $200) unchanged, with refreshed adoption numbers.
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the v0.21.6 release notes, the official site, both HN threads, the plagiarism-edit issue, the gadget SDK repo), v0.22.5 (2026-10-23) confirmed still the latest release, the Portal tiers (Free $0, Plus $20, Super $100, Ultra $200) unchanged, and the installer stack corrected to the README's current framing (Python 3.14 delegated to its package manager, a verified Git for Windows archive staged when Git is absent).
- 2026-11-03 - Recorded v0.22.6 (2026-11-02, about 776 pull requests since v0.22.5, curated notes again deferred to v0.23.0; the window's gateway-served Webapp, per-skill locks against autonomous writes, and opt-in OS-keychain vault storage disclosed only in the release notes), with refreshed adoption numbers.
- 2026-11-04 - Recorded v0.22.7 (2026-11-03, about 174 pull requests since v0.22.6, curated notes again deferred to v0.23.0; the window's opt-in Group Chats lead routing, cron jobs posting into group chats, pinned Kanban boards, TeX and mermaid rendering, Telegram team-gateway account linking, an opt-in Slack thread_followup_silence, and a Daybreak switch for catalog-listed ChatGPT subscription models disclosed only in the release notes), with refreshed adoption numbers.
- 2026-11-07 - Recorded v0.23.0, "The Hearth Release" (2026-11-05, about 1,950 merged pull requests since v0.22.0 from 666 contributors: the gateway-served browser-tab Webapp, a single gateway owning each session across every surface, self-updating plugins, price tags and spend limits on paid MCP tools, pluggable delegation, and the plugin catalog grown to over 1,050 entries), which delivered the curated notes the v0.22.x patches had been deferring, with refreshed adoption numbers.
- 2026-11-11 - Recorded v0.23.1 (2026-11-10, about 618 pull requests since v0.23.0: the fix for the plugin catalog's published JSON outgrowing the 2 MiB cap clients accept since the November 9 catalog site deploy, which had left every install silently falling back to its shipped catalog), with curated notes again deferred to v0.24.0 and refreshed adoption numbers.
- 2026-11-18 - Rotation re-verification: every cited URL re-fetched live (repo and releases APIs, the v0.21.6 release notes, the official site, both HN threads, the plagiarism-edit issue, the gadget SDK repo), recorded v0.23.2 (2026-11-16, about 1,989 pull requests since v0.23.1, curated notes again deferred to v0.24.0; the window disclosing durable subagents that survive restarts, one-time browser_vault codes from Telegram and Discord, the Gemini Interactions API defaulting on for Gemini 3 and later, fast mode for Claude Mythos 5.2, and a slimmer macOS bundle), and the Portal tiers (Free $0, Plus $20, Super $100, Ultra $200) re-checked unchanged on the official site, with refreshed adoption numbers.
- 2026-11-20 - Recorded v0.23.3 (2026-11-20, about 370 pull requests since v0.23.2, curated notes again deferred to v0.24.0; the window disclosing a prompt-cache lifecycle controller with idle-chat compaction and the proactive tool-result prune defaulting on), with refreshed adoption numbers.
- 2026-11-26 - Recorded v0.23.4 (published 2026-11-24 with its notes dated 2026-11-23, about 229 pull requests since v0.23.3, curated notes again deferred to v0.24.0; the window disclosing Gemini 4 Hydrogen, Neon, and Carbon on Nous Portal, OpenRouter, and Vertex, the gateway backend migration command, terminal plugin configuration, and Desktop approval cards for sandbox folder and site requests), with every cited URL re-fetched and refreshed adoption numbers.
- 2026-11-29 - Recorded v0.23.5 (2026-11-28: a patch release rolling up about 338 pull requests since v0.23.4, curated notes deferred to v0.24.0), with refreshed issue counts.
- 2026-12-01 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, the v0.21.6 tag, the official site, both Hacker News threads via Algolia, the edited plagiarism-claims issue, the gadget SDK), v0.23.5 (2026-11-28) confirmed still the latest stable with daily canary prereleases built on it through 2026-12-01, the channel list (Telegram, Discord, Slack, WhatsApp, Signal, Email) and the learning-loop framing intact, with refreshed issue counts.
- 2026-12-03 - Recorded v0.23.6 (release date 2026-12-01, published 2026-12-02: a patch release rolling up about 586 pull requests since v0.23.5, Feishu, QQ Bot, DingTalk, and Weixin moved from core into plugins, the ByteRover and RetainDB memory providers removed, curated notes deferred to v0.24.0), with refreshed issue counts.
- 2026-12-04 - Folded oh-my-hermes (rlaope/oh-my-hermes, an unaffiliated MIT operating layer on Hermes with parallel per-lane coworkers, its own TUI, and a desktop app) into Compared to under the derivatives-and-clients ruling, with zero Hacker News stories as of 2026-12-04.
- 2026-12-08 - Refreshed the open issue count and the last push date (v0.23.6 still the latest release).
- 2026-12-09 - Recorded v1.0.0, "The Olympus Release" (2026-12-08: the redesigned Desktop and Webapp, login autostart, crash-resuming subagents, cross-computer group chats, the plugin catalog near-tripled to over 2,900 entries, and the curated notes deferred since v0.23.1 finally delivered), settled the license reading against the repository's LICENSE file (MIT plus the fork notice behind GitHub's no-license assertion), and refreshed the issue counts.
- 2026-12-10 - Folded Reformed Agent (yungSNAT/reformed-agent, an unaffiliated Rust port of Hermes with no Python or Node.js runtime, MIT with a fork-contributions-only qualifier behind GitHub's no-license assertion) into Compared to under the derivatives-and-clients ruling, with only unrelated Hacker News matches as of 2026-12-10, and refreshed the issue counts.

- 2026-12-11 - Recorded v1.0.1 and v1.0.2 (both published 2026-12-11 with notes dated 2026-12-10: the about-311-pull-request stable rollup for the GitHub release, Microsoft Store, Docker, and Hermes Cloud, then the desktop builds v1.0.1 left out), with the open issue count and the last push date refreshed.
- 2026-12-12 - Refreshed the open issue count and the last push date (v1.0.2 still the latest release).
- 2026-12-13 - Recorded v1.0.3 (published 2026-12-12, the patch rollup of about 372 pull requests and 1,660 non-merge commits since v1.0.2 into a stable release for every distribution channel, curated notes deferred to v1.1.0, and the Windows in-app updater draining the gateway itself from this release), a chain entry the 2026-12-12 pass missed, with the open issue count and the last push date refreshed.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, the official site, both HN threads, the plagiarism-edit issue, the gadget SDK, both fold READMEs and the Reformed Agent LICENSE), recorded v1.0.4 (published 2026-12-14 with notes dated 2026-12-13, the patch rollup of about 146 pull requests and 480 non-merge commits since v1.0.3 into a stable release for every distribution channel, curated notes again deferred to v1.1.0), the channel list, six-backend execution list, and learning-loop framing intact in the README, with the open issue count and the last push date refreshed.
- 2026-12-17 - Recorded v1.0.5 and v1.0.6 (both published 2026-12-16: v1.0.5 the patch rollup of 358 pull requests since v1.0.4 for the CLI, the desktop apps, the Microsoft Store app, Docker, and Hermes Cloud, v1.0.6 the Hermes Cloud fix keeping mobile push notifications connected after a Team Gateway restart leaves them disconnected), with the open issue count and the last push date refreshed.
- 2026-12-18 - Recorded v1.0.7 (2026-12-18, the patch rollup of 148 pull requests since v1.0.6 shipped stable to every channel, with the full curated notes for this window deferred to v1.1.0), with the open issue count and the last push date refreshed.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched live (repo, releases, and tags APIs, the official site with the Portal tiers Free $0, Plus $20, Super $100, Ultra $200 confirmed unchanged, both HN threads via Algolia, the plagiarism-edit issue, the gadget SDK, both fold READMEs and the Reformed Agent LICENSE), recorded v1.0.8 (published 2026-12-20 08:07 UTC with notes dated 2026-12-19, the patch rollup of 416 pull requests since v1.0.7 for the CLI, the desktop apps, the Microsoft Store app, Docker, and Hermes Cloud, curated notes again deferred to v1.1.0), with the open issue count and the last push date refreshed.

- 2026-12-23 - Refreshed the open issue count and the last push date (v1.0.8 still the latest release).
- 2026-12-28 - Rotation repair: v1.1.0, "The Marquee Release" (2026-12-23, the rollup delivering the curated notes deferred since v0.23.1, the headline directable video), v1.1.1 (2026-12-24, the patch fixing mobile-app sign-in against a v1.1.0 gateway), and v1.1.2 (published 2026-12-28 02:40 UTC with its notes dated 2026-12-27, the patch rollup of 343 pull requests since v1.1.1 into a stable release for every channel, with the full curated notes for this window shipping with v1.2.0) had moved into the Status chain without Changes bullets, the 2026-12-23 bullet still naming v1.0.8 the latest release, and are recorded here, with the open issue count and the last push date refreshed.
- 2026-12-29 - Refreshed the open issue count and the last push date (v1.1.2 still the latest release).
- 2026-12-30 - Refreshed the open issue count and the last push date (v1.1.2 still the latest release).

- 2027-01-01 - Refreshed the open issue count and the last push date (v1.1.2 still the latest release), with the security-record count re-matched in the matrix.

## See also

- [OpenClaw](../openclaw/index.md) - the ecosystem giant it chases
- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category compared
- [File-based agent memory](../../memory/file-based-agent-memory/index.md) - the memory conventions its loop automates
- [Agent Skills open standard](../../skills/agent-skills-open-standard/index.md) - the standard its self-written skills follow

## References

- https://github.com/NousResearch/hermes-agent - README: learning loop, backends, channels, install <!-- preflight-license: unknown -->
- https://api.github.com/repos/NousResearch/hermes-agent - stars, forks, issues as of 2026-10-10
- https://api.github.com/repos/NousResearch/hermes-agent/releases - the date-stamped tags through v2026.9.24 (2026-09-24), then the semver line: v0.21.6 (2026-10-08, the first tag under the new stable release pipeline) through v0.23.4 (published 2026-11-24, notes dated 2026-11-23) to v0.23.5 (published 2026-11-28, notes dated 2026-11-27), then v1.0.0 (2026-12-08) with v1.0.1 beside v1.0.2 (both published 2026-12-11) through v1.0.4 (published 2026-12-14), v1.0.5 beside v1.0.6 (both published 2026-12-16), v1.0.7 (published 2026-12-18), and v1.0.8 (published 2026-12-20), including v0.22.0, "The Threshold Release", and v0.23.0, "The Hearth Release"
- https://api.github.com/repos/NousResearch/hermes-agent/releases/tags/v0.21.6 - the v0.21.6 release notes describing the new stable release pipeline (fetched 2026-10-10)
- https://api.github.com/repos/NousResearch/hermes-agent/releases/tags/v1.0.0 - the v1.0.0 release notes (The Olympus Release, 2026-12-08: the Desktop and Webapp redesign, the plugin catalog near-tripled, the deferred curated notes delivered)
- https://api.github.com/repos/NousResearch/hermes-agent/releases/tags/v0.23.6 - the v0.23.6 release notes (the plugin moves, the removed memory providers, the window's pull request count)
- https://hermes-agent.nousresearch.com - official site and docs, including the Hermes Free/Plus/Super/Ultra plan tiers
- https://news.ycombinator.com/item?id=48419000 - the 52-point launch thread
- https://github.com/NousResearch/hermes-agent/issues/10232 - the edited plagiarism-claims issue
- https://news.ycombinator.com/item?id=49318128 - the 28-point Grafana observability integration
- https://github.com/Adolanium/hermes-gadget-sdk - the community ESP32 voice-and-text gadget SDK (302 stars as of 2026-10-07)
- https://raw.githubusercontent.com/rlaope/oh-my-hermes/HEAD/README.md - the oh-my-hermes README: the operating-layer framing, the per-lane coworkers on `/dag-ulw` graph runs, the `omh` TUI on Hermes' gateway, and the omher desktop app
- https://raw.githubusercontent.com/yungSNAT/reformed-agent/HEAD/README.md - the Reformed Agent README: the Rust-port framing, the no-Python-or-Node install, and the functional-parity goal
- https://raw.githubusercontent.com/yungSNAT/reformed-agent/HEAD/LICENSE - the Reformed Agent LICENSE: the MIT text with the fork-contributions-only qualifier behind GitHub's no-license assertion
