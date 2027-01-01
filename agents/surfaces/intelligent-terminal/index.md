---
title: Intelligent Terminal
created: 2026-12-05
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, surfaces, ai-editors, terminal, windows, acp, agent-hosts]
readability: 3
audience_notes: >
  Windows developers who live in Windows Terminal or PowerShell and want a coding agent beside the shell.
  Assumes you already have a coding-agent CLI or a GitHub Copilot plan, and know what the Agent Client Protocol is.
---

Intelligent Terminal is Microsoft's MIT-licensed experimental fork of Windows Terminal with a native agent pane that hosts any ACP-compatible agent CLI, GitHub Copilot by default.

## What it is

The announcement of June 2, 2026 calls it an open-source experimental fork of Windows Terminal with native agent integration, and the tabs, profiles, themes, settings, and shortcuts of Windows Terminal carry over.
It works with any Agent Client Protocol (ACP) agent CLI: on first launch it auto-detects Copilot, Claude, Codex, Gemini, OpenCode, and Antigravity agents on the machine, and when none is found it installs GitHub Copilot CLI through WinGet.
The agent pane is a docked, context-aware panel with the shell output of every shell (PowerShell, Bash, WSL) as context; a suggested command is run, copied, or dismissed rather than executed, and complex tasks spin up background tabs.
A sidebar manages tabs and recent agent sessions, a status bar can show remaining context and session cost, error detection lights up on fixable shell errors, and `/agent`, `/clear`, and `/config` work inside the pane.
`/config` adds an OpenAI-compatible Chat Completions endpoint for GitHub Copilot or OpenCode, with the key stored in Windows Credential Manager, and a local Ollama model works with no key.
It needs Windows 10 2004 (19041) or later and installs from the Microsoft Store, through WinGet, or from GitHub releases.

## Status

**Intelligent Terminal is active, Microsoft-backed, and still experimental: 2,313 stars and 189 forks as of 2026-12-05, nine releases in seven months, and a modest 29-point launch thread.**
Created 2026-05-18, pushed January 1, 2027, and 130 open issues and pull requests by the repository endpoint as of 2027-01-01, with at least 100 contributors (the API's page cap) as of 2026-12-05.
Ten releases run from v0.1.0 (May 29, 2026) through v0.2.2572 (September 14) to v0.3.3491 (December 17), a patch bringing five usability improvements (copy that keeps scrolling while the drag holds at the Agent pane's top or bottom edge, the whole command readable in chat before choosing Run or Insert when a suggestion card overflows, a delegated task's full prompt previewed in chat before its tab opens, right-click menus on tabs in the collapsed sidebar, and first-run setup defaulting to restoring the window layout and content), one performance fix (the sidebar history refreshing once per tab switch instead of 41 times with 40 tabs open), four bug fixes (the crash when reordering vertical tabs, duplicate tabs from opening the same session twice in quick succession, Claude plugin notifications claiming Waiting for input when Claude needs no response, and the wta.exe dialog blocking a Windows restart), and missing Settings translations filled for 66 languages, above v0.3.3301 (December 1), a patch that makes agent warnings, errors, and status indicators more reliable and fixes tool calls, copying, and window restoration.
On Hacker News the launch thread of 2026-06-02 read 29 points and 17 descendants, and submissions of a Phoronix report and a BleepingComputer hands-on read 2 and 1 point, all as of 2026-12-05.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=microsoft/intelligent-terminal&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=microsoft/intelligent-terminal&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=microsoft/intelligent-terminal&type=date&legend=top-left" />
</picture>

## Strengths

- **The terminal stays the surface: the agent reads the shell output you already produced across PowerShell and WSL, so nothing is copy-pasted into a chat window.**
- Protocol-neutral by design, since any ACP agent can be picked per tab with `/agent`.
- The README is explicit that it is a local transport layer: prompts and shell context go to the agent CLI over stdio and ACP, it calls no cloud API itself, and it does not persist conversation history.
- Suggested commands never run without approval.

## Cautions

- **Experimental by its own announcement, with 166 open issues as of 2026-12-15, so I would run it beside a stable terminal before making it the default.**
- Windows only (Windows 10 2004 or later), with no macOS, Linux, or mobile surface.
- Telemetry may be sent to Microsoft, and the README points to PRIVACY.md for instructions on disabling it.
- Where your data goes is the agent vendor's business: Copilot routes to the GitHub backend, and third-party agents follow their own terms.
- No MCP, instruction-file, or scheduling story of its own (none is mentioned in the README); each agent CLI carries its own.

## Pricing

Free and MIT licensed, with no paid tier of its own.
You pay the agent's provider: GitHub Copilot CLI, the default, needs a GitHub plan, and every other agent follows its own account, subscription, or API-key requirements.

## Compared to

- [VS Code + Copilot](../vscode-copilot/index.md) - the editor-side member from the same vendor, with Copilot, Claude Code, and Codex as swappable harnesses; choose it for code edits and diffs, and Intelligent Terminal when the shell is where you work.
- [Waku](../waku/index.md) - the desktop member driving nine agent CLIs from one timeline; choose it for a cross-platform GUI, and Intelligent Terminal to stay in a Windows terminal.
- [agent-shell](../agent-shell/index.md) - the Emacs member hosting 25 agent CLIs over the same protocol; choose it to stay in buffers, and Intelligent Terminal to stay in a terminal.

## Bottom line

Recommended for Windows developers who want a coding agent reading their shell output inside a terminal they already know.
Not for anyone outside Windows, or anyone who needs a non-experimental release line.

## Changes

- 2026-12-05 - Created.
- 2026-12-05 - Added Horizon to See also, the Linux and macOS terminal board that spreads shells and agent CLIs across an infinite canvas.
- 2026-12-09 - Volatile re-verification on the pushed signal: the repository pushed December 9, 2026 (MIT, not archived), the release train unchanged at v0.3.3301 (December 1).
- 2026-12-11 - Volatile re-verification on the pushed signal: the repository pushed December 11, 2026 (MIT, not archived), the release train unchanged at v0.3.3301 (December 1).
- 2026-12-15 - Rotation re-verification with every cited URL re-fetched live (9 answering 200, the api.github.com URL answering 403 to the batched fetch while the authenticated gh api reads it, so no dead source): the release list re-read at nine releases still headed by v0.3.3301 (December 1) and open issues re-read at 166; the repository pushed December 15, 2026 (MIT, not archived).
- 2026-12-17 - Volatile re-verification on the pushed signal: the repository pushed December 17, 2026 (MIT, not archived), the release train unchanged at v0.3.3301 (December 1).
- 2026-12-18 - Volatile re-verification on the released signal, recorded v0.3.3491 (December 17, the edge-drag copy scrolling in the Agent pane, whole-command review before Run or Insert, the delegated-task prompt preview, collapsed-sidebar right-click tab menus, the restore-layout default in first-run setup, the sidebar history refresh cut from 41 to 1 per tab switch at 40 tabs, the vertical-tab reorder crash, duplicate-tab, and Claude-plugin notification fixes, the wta.exe restart-block fix, and Settings translations for 66 languages) as the new latest release above v0.3.3301, published after that day's pass had fetched; the repository pushed December 18, 2026 (MIT, not archived).

- 2026-12-22 - Volatile re-verification on the pushed signal: the repository pushed December 22, 2026 (MIT, not archived), the release train unchanged at v0.3.3491 (December 17).

- 2026-12-23 - Volatile re-verification on the pushed signal: the repository pushed December 23, 2026 (MIT, not archived), the release train unchanged at v0.3.3491 (December 17).

- 2026-12-30 - Rotation re-verification with every cited URL re-fetched live (all 200): the README re-read with the ACP agent hosting, the Copilot CLI default, BYOM, and the Windows 10 2004 (19041) or later requirement standing, the release train unchanged at v0.3.3491 (December 17), and the repository pushed December 30, 2026 (MIT, not archived).

- 2027-01-01 - Volatile re-verification on the pushed signal: the repository pushed January 1, 2027 (MIT, not archived), the release train unchanged at v0.3.3491 (December 17), and the open-issue count re-read at 130 by the repository endpoint.

## See also

- [VS Code + Copilot](../vscode-copilot/index.md) - the editor-side member from the same vendor, with Copilot agent mode and ACP harnesses.
- [agent-shell](../agent-shell/index.md) - the Emacs member that hosts agents over the same protocol.
- [Waku](../waku/index.md) - the desktop member driving nine agent CLIs.
- [ACP](../../protocols/acp/index.md) - the protocol that lets the terminal stay replaceable.
- [Horizon](../horizon/index.md) - the GPU-rendered terminal board that spreads shells and agent CLIs across an infinite canvas on Linux and macOS, the counterpart to this Windows fork.

## References

- https://raw.githubusercontent.com/microsoft/intelligent-terminal/HEAD/README.md - the README: the Windows requirement, the ACP agent detection and Copilot default, the agent pane and sidebar features, the `/config` endpoint, and the Data and Privacy section, read 2026-12-05
- https://github.com/microsoft/intelligent-terminal/blob/main/LICENSE - the MIT license text (Copyright (c) Microsoft Corporation), read through the repository's license endpoint on 2026-12-05
- https://api.github.com/repos/microsoft/intelligent-terminal - stars, forks, creation and push dates, the MIT license field, 154 open issues, and the nine releases, read 2026-12-05, with open issues re-read at 166 on 2026-12-15
- https://github.com/microsoft/intelligent-terminal/releases/tag/v0.3.3301 - the December 1, 2026 release notes (reliable agent warnings, the Antigravity tool-call fix, window restoration)
- https://github.com/microsoft/intelligent-terminal/releases/tag/v0.3.3491 - the December 17, 2026 release notes: the edge-drag copy scrolling, whole-command review, delegated-task prompt preview, collapsed-sidebar tab menus, restore-layout default, the 41-to-1 sidebar refresh cut, the four bug fixes, and the Settings translations for 66 languages, read 2026-12-18
- https://devblogs.microsoft.com/commandline/announcing-intelligent-terminal-version-0-1/ - the June 2, 2026 announcement by Hamza Usmani: an open-source experimental fork of Windows Terminal with native agent integration
- https://hn.algolia.com/api/v1/search?query=%22intelligent%20terminal%22&hitsPerPage=8 - the quoted search, 29 hits led by the launch thread, with the Phoronix and BleepingComputer submissions, fetched 2026-12-05
- https://hacker-news.firebaseio.com/v0/item/48373231.json - the launch thread: 29 points and 17 descendants, submitted 2026-06-02
- https://apps.microsoft.com/detail/9NMQC2SSJX24 - the Microsoft Store listing the README recommends as the install path
- https://github.com/microsoft/terminal - the upstream Windows Terminal repository the fork builds on
- https://agentclientprotocol.com - the protocol's site
