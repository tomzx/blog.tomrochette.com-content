---
title: OpenBitFun
created: 2026-12-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, agentic-development-environments, agent-workspace, multi-agent, remote-development]
readability: 3
audience_notes: >
  Engineers running several coding agent CLIs who want one session surface across desktop, phone, and browser.
  Assumes you know what MCP, BYOK, and SSH/Docker/WSL remote development mean.
---

OpenBitFun is an open-source (MIT) desktop-and-CLI agent workspace for software development that hosts the engineer's own coding agent CLIs (Claude Code, Codex, OpenCode, Cursor, DeepSeek Harness, Pi, and Zcode) side by side and follows the same sessions across desktop, phone, browser, and chat bots.

## What it is

A desktop app and CLI that host your own coding agent CLIs side by side, with the same sessions on iOS, Android, and HarmonyOS apps, in any browser, and through chat bots.
Machines connect over end-to-end-encrypted links with a self-hostable relay, covering local folders and remote workspaces on SSH hosts, Docker containers, and WSL.
It is free and open source under MIT.
It is built by a small team under the openBitFun organization.

## Status

**Active.**
Pushed 2026-12-31, with 172 open issues as of 2027-01-01.
Latest release v2.0.0-preview.3, published 2026-12-31.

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
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the mode and extension enumerations, the Link connection walkthrough, and the BitFun shipping history; the facts and the references that still ground claims are unchanged.
- 2027-01-02 - Moved to the agentic development environments category on the owner's instruction; See-also links repointed and the category tag swapped.

## See also

- [OpenChamber](../openchamber/index.md) - the closest member: a cockpit that also reaches your other machines and follows sessions on a phone.
- [Cate](../cate/index.md) - the other standalone MIT workspace pairing shared runtimes with a mobile companion.
- [puppyone](../../surfaces/puppyone/index.md) - the member precedent for hosting several user-owned agent CLIs in one surface.
- [Horizon](../../surfaces/horizon/index.md) - the terminal-board member of the same multi-agent-host kind.

## References

- https://api.github.com/repos/openBitFun/OpenBitFun - creation date, push date, license, language, and open-issue count, re-read 2027-01-01 (pushed 2026-12-31, not archived, 172 open issues)
- https://raw.githubusercontent.com/openBitFun/OpenBitFun/main/README.md - the software-development pitch, the seven hosted agent CLIs, the four modes, Mini Apps, OpenBitFun Link, remote workspaces, and the vendor-reported DeepSWE figures
- https://api.github.com/repos/openBitFun/OpenBitFun/releases - the release list, v2.0.0-preview.3 (December 31, 2026) the newest
- https://openbitfun.com/ - the site pitch (desktop app and CLI on macOS, Windows, Linux, sessions followed from phone or browser, E2E-encrypted control messages, BYOK in OpenAI, Anthropic, and Gemini formats, MIT)
- https://openbitfun.com/download - the download surfaces for desktop and CLI with no paid tier
- https://playbook.openbitfun.com - the docs: NSH engine, OpenBitFun Link, SSH/Docker/WSL remote development, parallel Git worktrees, remote desktop, and agent management with parallel sub-agents
- https://hn.algolia.com/api/v1/items/47258804 - the 1-point, 1-comment Show HN of 2026-03-05 under the 1.x BitFun name
- https://hn.algolia.com/api/v1/search?query=OpenBitFun - the zero-hit search establishing the missing Hacker News footprint as of 2026-12-27; re-fetched 2027-01-01, still zero hits
