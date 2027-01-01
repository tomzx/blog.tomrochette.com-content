---
title: OpenBitFun
created: 2026-12-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, agent-workspace, multi-agent, remote-development]
readability: 3
audience_notes: >
  Engineers running several coding agent CLIs who want one session surface across desktop, phone, and browser.
  Assumes you know what MCP, BYOK, and SSH/Docker/WSL remote development mean.
---

OpenBitFun is an open-source (MIT) desktop-and-CLI agent workspace for software development that hosts the engineer's own coding agent CLIs (Claude Code, Codex, OpenCode, Cursor, DeepSeek Harness, Pi, and Zcode) side by side and follows the same sessions across desktop, phone, browser, and chat bots.

## What it is

A desktop app and CLI sharing one Rust runtime (the native NSH framework), with the interface repeated on iOS, Android, and HarmonyOS apps, in any browser at super.openbitfun.com, and through WeChat, Feishu, and Telegram bots.
Machines sign in to each other over OpenBitFun Link, an end-to-end-encrypted connection that is direct P2P on one network and hole-punched or relayed elsewhere, with the relay self-hostable.
The workspace covers local folders, SSH hosts, Docker containers, and WSL, with remote workspaces, detached dispatch of long jobs to an always-on machine, and OS-authenticated remote desktop.
Agent work runs in four modes (Minimal, Standard, Ultimate, Creative) plus specialist modes for Deep Review, Deep Research, Computer Use, and Personal Assistants, with `/goal` for sustained runs and session forking; tools extend through MCP servers, Skills, Hooks, and scheduled Routines, and a Creative-mode agent can build Mini Apps with their own UI for a public marketplace.
It is built by a small team under the openBitFun organization, first shipped as BitFun in early 2026.

## Status

**Active and mid-pivot into a 2.0 preview: 5,147 stars and 346 forks as of 2026-12-27, created 2026-02-02, 172 open issues as of 2027-01-01, pushed 2026-12-31, MIT, Rust with a TypeScript surface.**
The 1.x line shipped as BitFun, with its legacy mobile clients preserved at the OpenBitFun-Mobile repository.
The 2.0 rebuild on the native NSH framework ships as a preview train: v2.0.0-preview (December 17, 2026), v2.0.0-preview.2 (December 26, 2026, a unified SessionPane and a new Android release certificate), and v2.0.0-preview.3 (December 31, 2026, a downloads-table body) are the newest releases.
The community footprint is invisible to Hacker News: an Algolia search for the OpenBitFun name returned zero stories as of 2026-12-27, and the 1.x BitFun Show HN of 2026-03-05 read 1 point with 1 comment.
The README's trendshift badge and Chinese-first docs with WeChat and Feishu integration point at a user base Hacker News does not see.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=openBitFun/OpenBitFun&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=openBitFun/OpenBitFun&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=openBitFun/OpenBitFun&type=date&legend=top-left" />
</picture>

## Strengths

- One session surface everywhere: the same session continues on desktop, phone, browser, and chat bots, an approval request waits for your reply, and control traffic is end-to-end encrypted.
- It hosts the CLIs you already pay for side by side (Claude Code, Codex, OpenCode, Cursor, DeepSeek Harness, Pi, Zcode), with discovered Skills working out of the box and one-click MCP, Hook, and session import.
- The machines model scales past one computer: sign in on a laptop, workstation, and servers, click any machine to reach its files, terminals, and live sessions without screen streaming, and dispatch long jobs to an always-on machine.

## Cautions

- 2.0 is a preview, remote control requires 2.0 on both ends, and the Android preview changed release certificates between betas, forcing an uninstall that clears local app data.
- The community has no independent Western footprint to check claims against: no OpenBitFun-named Hacker News story exists and the only thread is a 1-point self-submission.
- General-workspace features remain beside the development core: Personal Assistant and Deep Research specialist modes and the Mini App marketplace reach beyond software development.
- The benchmark figures in the README (DeepSWE v1.1 pass rates for GLM-5.3-Flash and DeepSeek-V4-Flash) are vendor-reported.

## Pricing

Free and open source under MIT.
The desktop app, CLI, and mobile apps download free from the release page and the download page, the hosted relay at super.openbitfun.com is free with a self-hosting guide for the Link server, and no paid tier appears on the site or the download page as of 2026-12-27.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-27 | All | Free at creation, MIT, no paid tier found | https://openbitfun.com/ |

## Compared to

OpenChamber: the browser-first session cockpit around OpenCode with machines, voice, and mobile push; choose it for OpenCode-centric access from any browser, OpenBitFun for a native desktop app that hosts many CLIs at once.
Cate: the MIT visual workspace with shared workspace runtimes, canvas panels, and an iPhone companion; choose it for canvas-driven panel work, OpenBitFun for CLI-centric sessions that follow you across chat bots too.
puppyone: the agent editor whose Agents panel drives the same Claude Code, Codex, and Gemini CLIs from inside an editor; choose it when the agents should live where you edit, OpenBitFun when you want a standalone workspace with remote machines and mobile control.

## Bottom line

Recommended for engineers who run several agent CLIs and want one encrypted session surface across desktop, phone, and chat bots, with the patience for a preview-grade 2.0.
Not for anyone who needs a stable release today or an independently verifiable community record, and not for engineers who want their agent workspace strictly confined to code.

## Changes

- 2026-12-27 - Created.

- 2027-01-01 - Rotation re-verification with every cited URL re-fetched live, and volatile re-verification on the pushed and released signals: recorded v2.0.0-preview.3 (December 31, a downloads-table body) as the newest release, the README's seven hosted CLIs standing, the site re-read through a headless render now pitching an open-source distributed AI workspace that teams your favorite agents up with no paid tier on the site or the download page, the HN search still returning zero stories, and the repository pushed December 31, 2026 (MIT, not archived).

## See also

- [OpenChamber](../openchamber/index.md) - the closest member: a cockpit that also reaches your other machines and follows sessions on a phone.
- [Cate](../cate/index.md) - the other standalone MIT workspace pairing shared runtimes with a mobile companion.
- [puppyone](../puppyone/index.md) - the member precedent for hosting several user-owned agent CLIs in one surface.
- [Horizon](../horizon/index.md) - the terminal-board member of the same multi-agent-host kind.

## References

- https://api.github.com/repos/openBitFun/OpenBitFun - stars, forks, creation date, push date, license, language, and open-issue count as of 2026-12-27; re-fetched 2027-01-01 (pushed 2026-12-31, not archived, 172 open issues)
- https://raw.githubusercontent.com/openBitFun/OpenBitFun/main/README.md - the software-development pitch, the seven hosted agent CLIs, the four modes, Mini Apps, OpenBitFun Link, remote workspaces, and the vendor-reported DeepSWE figures
- https://api.github.com/repos/openBitFun/OpenBitFun/releases - the preview release train (v2.0.0-preview of December 17, v2.0.0-preview.2 of December 26) and the per-platform downloads including HarmonyOS PC and Android; re-fetched 2027-01-01 with v2.0.0-preview.3 (December 31) on top
- https://openbitfun.com/ - the site pitch (desktop app and CLI on macOS, Windows, Linux, sessions followed from phone or browser, E2E-encrypted control messages, BYOK in OpenAI, Anthropic, and Gemini formats, MIT)
- https://openbitfun.com/download - the download surfaces for desktop and CLI with no paid tier
- https://playbook.openbitfun.com - the docs: NSH engine, OpenBitFun Link, SSH/Docker/WSL remote development, parallel Git worktrees, remote desktop, and agent management with parallel sub-agents
- https://hn.algolia.com/api/v1/items/47258804 - the 1-point, 1-comment Show HN of 2026-03-05 under the 1.x BitFun name
- https://hn.algolia.com/api/v1/search?query=OpenBitFun - the zero-hit search establishing the missing Hacker News footprint as of 2026-12-27; re-fetched 2027-01-01, still zero hits
