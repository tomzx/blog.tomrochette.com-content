---
title: Visual Studio 2026
created: 2026-10-06
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, surfaces, ai-editors, microsoft, windows]
readability: 3
audience_notes: >
  Engineers on Windows .NET or C++ teams choosing where their agents should live.
  Assumes you know what agent mode, MCP, and BYOK mean, and that Visual Studio and VS Code are different products.
---

Visual Studio 2026 is Microsoft's Windows IDE (version 18.x, GA November 11, 2025), rebuilt AI-native with GitHub Copilot agent mode, MCP, cloud agents, and a BYOK preview inside the deepest debugger and profiler in its ecosystem.

**Visual Studio 2026 is the incumbent-IDE answer to the agent era, and the biggest surprise is how complete its agent stack already is: for .NET and C++ shops it now bundles more agent surface than most AI-native editors ship, wrapped in a per-seat subscription most enterprise Windows shops already pay.**

## What it is

The full Windows IDE for .NET, C++, and the domains Visual Studio has carried for decades, proprietary, with a free Community edition under license limits.
**The AI stack is GitHub Copilot end to end: chat with agent mode and MCP servers, a Plan agent that saves Markdown plans in `.copilot/plans/`, built-in Debugger and Profiler agents, a Git agent that reviews changes and explores pull requests, repository and user-level custom agents, and built-in .NET and Azure skills from 18.8 on.**
Cloud agents arrived in 18.1: Copilot Chat connects to remote coding sessions that open issues and pull requests in the connected GitHub repository.
The September 2026 update (18.10) added the BYOK preview, enabled by default across Community, Professional, and Enterprise, connecting Microsoft Foundry, OpenAI, Anthropic, and Ollama deployments (custom endpoints for OpenAI and Ollama), with a new Agent (Preview) built on the same GitHub Copilot SDK that powers the Copilot CLI.
The October 2026 update (18.11) extends that SDK bet to the whole chat: an opt-in new Copilot chat experience moves Ask mode, Agent mode, and the chat infrastructure onto the same foundation as the Copilot CLI and the GitHub Copilot app.
The November 2026 update (18.12) makes that new Copilot Chat experience the default for eligible accounts and brings the conventions this section tracks with it: the solution-root AGENTS.md file plus organization custom instructions feed every session through AI Customization, skills get per-skill enablement controls, MCP servers get a management page, and AI Customization's model management accepts Anthropic Messages, OpenAI Responses, and Completions API formats with multiple connections per provider.

## Status

**Active and incumbent-paced: monthly feature updates plus weekly patches.**
GA landed November 11, 2025 after the largest preview in the product's history, with the vendor's own framing of the release as the first "Intelligent Developer Environment".
The 2026 train: 18.8 (July 14, built-in .NET and Azure skills, usage tracking, Review Selection), 18.9 (August 11, thinking-effort controls, organization-level custom agents, Git worktrees in the IDE), 18.10 (September 8, the BYOK preview with breaking changes against the earlier BYOK experience, Git agent PR exploration), 18.11 (October 13, the opt-in new Copilot chat experience on the Copilot SDK, Hot Exit for unsaved work, numbered document tabs, and bulk merge-conflict resolution), and 18.12.0 (November 10, the new Copilot Chat experience now default for eligible accounts with Interactive and Autopilot session modes, multiple chat session tabs, and Copilot trusted paths, AGENTS.md and organization guidance in AI Customization, per-skill controls, MCP server management, AI Git conflict resolution via Auto Resolve, Copilot Change Groups organizing pull-request review, dump debugging with Copilot, and Debugger MCP conditional breakpoints and locals inspection), with 18.11.3 (October 29, security advisories for a libcurl HTTP/2 use-after-free, a Brotli out-of-bounds write, and Visual Studio certificate validation) above 18.11.2 (October 25, IntelliSense error-string updates, three security advisories, and a known issue where F5 fails to launch the Blazor WebAssembly debug adapter) above 18.11.1 (October 20, a compose-debugging fix, the 10.0.26100.9457 Windows SDK in the installer, and C++23 feature-complete in IntelliSense minus modules) as the servicing chain below 18.12, and 18.13.0 (December 8, the December update: Find Solution Items opening files in File Explorer from Solution Explorer, the File System view browsing multiple configured workspace roots in one searchable hierarchy, grouped settings tables with row-level edit and reset, a keyboard-shortcut customization preview, and an Azure service-account picker) the current feature update above 18.13.2 (December 16, top bug fixes including the NuGet JFrog Artifactory credential re-prompting and a Python workload crash on renaming files in an open project) and 18.13.1 (December 14, security advisories led by the Critical IIS Express fix CVE-2026-105519) above 18.12.2 (security advisories spanning ten CVEs: .NET and ASP.NET Core denial-of-service vulnerabilities, a .NET remote code execution vulnerability, and an ASP.NET Core information disclosure vulnerability) above 18.12.1 (November 17) and 18.12.0 (November 10), as of 2027-01-01.
Microsoft reports over 5,000 reported bugs fixed and 300 feature requests shipped in the year before GA, and the IDE is decoupled from its .NET and C++ build tools so it can update monthly without moving toolchains.

## Strengths

- **The agent surface spans the whole development loop where .NET teams feel it most: debugging, profiling, testing, code review, and pull requests, with runtime insight no editor-only agent can match.**
- BYOK in preview loosens the model lock to Copilot's catalog, including Ollama for local models.
- Community edition is free for individuals and small organizations, and 2022 solutions and extensions carry over without migration.
- The monthly cadence is not nominal: three feature updates in three months, each moving the agent stack.

## Cautions

- **Windows-only, full stop**: the cross-platform story lives in VS Code, so this surface decides nothing for macOS and Linux teams.
- Pricing is per-user subscriptions quoted per user per month, where the standard plans are paid as one annual payment and renew at a lower rate (Professional standard $99.99 falling to $66.59, Enterprise standard $499.92 falling to $214.09), the monthly plans cost $45 and $250, and Community's free license is restricted in enterprise organizations.
- BYOK is an early preview with recorded breaking changes between Insiders builds, and not every model supports every agent-mode capability.
- The RAM story followed the release: a 26-point thread carried a Microsoft engineer's Reddit comment conceding the runtime historically applied one-size GC settings regardless of hardware, a small but telling window into the IDE's memory appetite.
- The free on-ramp is narrow: Copilot Free is deliberately limited, and Copilot Pro trials were paused on April 20, 2026.

## Pricing

Community: $0 for individuals, open source, and academic use; in enterprise organizations (over 250 PCs or over $1 million annual revenue) use beyond those scenarios is not permitted, with up to five users otherwise.
Professional: $45/user/month monthly, or standard at $99.99/user/month billed annually and renewing at $66.59, re-verified 2026-12-26.
Enterprise: $250/user/month monthly, or standard at $499.92/user/month billed annually and renewing at $214.09, re-verified 2026-12-26.
GitHub Copilot plans bill separately on top of the IDE.
IDE standalone: $499 once for a perpetual license of the IDE without the subscriptions' benefits, as of 2026-12-26.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-06 | Community, Professional, Enterprise | Baseline observed: Community $0 with license limits, Professional $45/user/mo monthly or $99.99 standard annual (renews $66.59), Enterprise $250/user/mo monthly or $499.92 standard annual (renews $214.09). | [visualstudio.microsoft.com/vs/pricing](https://visualstudio.microsoft.com/vs/pricing/) |
| 2026-12-02 | IDE standalone | First observed: $499 perpetual IDE license without the subscription benefits; the subscription ladder unchanged ($45 and $250 monthly, $99.99 and $499.92 standard annual renewing at $66.59 and $214.09). | [visualstudio.microsoft.com/vs/pricing](https://visualstudio.microsoft.com/vs/pricing/) |

## Compared to

- [VS Code + Copilot](../vscode-copilot/index.md): the cross-platform sibling on the same Copilot plans; pick Visual Studio for .NET and C++ debugging depth, VS Code for everything else.
- [JetBrains IDEs](../jetbrains/index.md): the other analysis-heavy incumbent; JetBrains sells a removable AI layer, Microsoft bundles Copilot into the IDE itself.
- [Cursor](../cursor/index.md): the AI-native platform bet; Visual Studio's bet is the opposite, agents inside the tool the team already runs.

## Bottom line

**Recommended for .NET and C++ teams on Windows whose agents should meet the strongest debugger, profiler, and enterprise tooling in their ecosystem.**
Not for cross-platform teams, and not for anyone who wants an open client or predictable per-seat costs.

## Changes

- 2026-10-06 - Created from the entrant scan: the category's seed list never named Microsoft's full IDE, and Visual Studio 2026's agent stack (agent mode with MCP, cloud agents since 18.1, the 18.10 BYOK preview) cleared the citation bar easily; six sources fetched including the RAM-controversy thread as the critical source.
- 2026-10-16 - Rotation re-verification: recorded the October update 18.11.0 (October 13, the opt-in new Copilot chat experience moving Ask mode, Agent mode, and chat onto the GitHub Copilot SDK, beside Hot Exit, numbered document tabs, and bulk merge-conflict resolution) and the 18.10.4 security patch, where the note still called 18.10.3 current; the subscription ladder re-verified unchanged.
- 2026-10-25 - Rotation re-verification, all six cited URLs re-fetched live: recorded the 18.11.1 servicing release (October 20, the compose-debugging fix, the Windows SDK update in the installer, and C++23 feature-complete in IntelliSense minus modules) as the current patch; the Copilot feature docs, the subscription ladder, and the RAM thread all stand, prices unchanged.
- 2026-11-06 - Rotation re-verification, all six cited URLs re-fetched live: recorded 18.11.2 (October 25, IntelliSense error strings, three security advisories, the Blazor WebAssembly F5 known issue) and 18.11.3 (October 29, security advisories including certificate validation) as the servicing releases above 18.11.1; the subscription ladder re-verified unchanged, the Copilot feature docs, the GA post, and the RAM thread (26 points) all stand.
- 2026-11-14 - Rotation re-verification, all six cited URLs re-fetched live: recorded the November update 18.12.0 (November 10) as the current feature update, with the new Copilot Chat experience now default for eligible accounts (session modes, multiple chat tabs, trusted paths), AGENTS.md at the solution root and organization custom instructions reaching sessions through AI Customization, per-skill controls, MCP server management, AI Git conflict resolution, and Copilot Change Groups for pull-request review; the subscription ladder re-verified unchanged, and the Copilot docs, the GA post, and the RAM thread stand.
- 2026-11-19 - Rotation re-verification, all cited URLs re-fetched live: recorded the 18.12.1 servicing release (November 17, top bug fixes including the Hot Reload failure on executable launch profiles) above 18.12.0; the subscription ladder re-verified unchanged, and the Copilot docs, the GA post, and the RAM thread stand.
- 2026-12-02 - Rotation re-verification, all six cited URLs re-fetched live: the release notes read this run still close the 2026 train at 18.12.1 (November 17) above 18.12.0 (November 10), no servicing release since.
- 2026-12-02 - Pricing page read: the subscription ladder re-verified unchanged ($45 and $250 monthly, $99.99 and $499.92 standard annual renewing at $66.59 and $214.09), the IDE standalone perpetual license at $499 recorded from the same page (Price history row), and the Cautions sentence corrected where it read renewal as a price jump (the page's renewal rates sit below the standard rates).
- 2026-12-10 - Rotation re-verification, every cited URL re-fetched live: recorded 18.13.0 (December 8, the December update with the File Explorer and multi-root File System view work and the updated Options experience) as the current feature update above 18.12.1 (November 17) and 18.12.0 (November 10), and the pricing ladder re-verified unchanged ($45 and $250 monthly, $99.99 and $499.92 standard annual renewing at $66.59 and $214.09, the bundled Azure credits itemized at $50 Professional and $150 Enterprise, IDE standalone $499 perpetual).
- 2026-12-14 - Rotation re-verification, every cited URL re-fetched live: the release-notes page still tops out at 18.13.0 (December 8) with no servicing patch above it, and the chain head stands.
- 2026-12-20 - Rotation re-verification, every cited URL re-fetched live: recorded 18.13.2 (December 16, the NuGet JFrog Artifactory credential re-prompt and the Python workload crash fixes) and 18.13.1 (December 14, security advisories led by the Critical IIS Express fix CVE-2026-105519) above 18.13.0 as the servicing chain, and the pricing page's dollar figures were not re-readable in this fetch (the condensed text, the price extract, and the raw HTML all dropping them), so the subscription ladder stands dated 2026-12-10; the Copilot docs, the GA post, and the RAM thread stand.

- 2026-12-26 - Rotation re-verification, every cited URL re-fetched live: the release-notes head stands at 18.13.2 (December 16) with no servicing release above it, and the pricing page's dollar figures are back on the fetched page after the 2026-12-20 fetch dropped them, the ladder re-verified unchanged ($45 and $250 monthly, $99.99 and $499.92 standard annual renewing at $66.59 and $214.09, IDE standalone $499).

- 2027-01-01 - Rotation re-verification, every cited URL re-fetched live: recorded 18.12.2 (security advisories spanning ten CVEs: .NET and ASP.NET Core denial-of-service, a .NET remote code execution, and an ASP.NET Core information disclosure) as the servicing release under the 18.13 chain, with 18.13.2 (December 16) still the head, and the pricing ladder re-verified unchanged ($45 and $250 monthly, $99.99 and $499.92 standard annual renewing at $66.59 and $214.09, IDE standalone $499); the Copilot docs, the GA post, and the RAM thread (26 points) stand.

## See also

- [VS Code + Copilot](../vscode-copilot/index.md) - the sibling Microsoft surface, free and cross-platform where this one is paid and Windows-bound
- [Copilot CLI](../../harnesses/copilot-cli/index.md) - the harness whose SDK powers the new Agent (Preview) inside this IDE
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where the incumbent-IDE route sits across the surface and harness layers
- [my-ai-workflow](../../../my-ai-workflow/index.md) - keeping a heavy IDE and a lean agent in the same rotation

## References

- https://learn.microsoft.com/en-us/visualstudio/releases/2026/release-notes - 18.13.0 (December 8, 2026, the December update) above 18.12.1 (November 17, 2026, top bug fixes including the Hot Reload failure on executable launch profiles) above 18.12.0 (November 10, 2026, the new Copilot Chat experience default for eligible accounts with session modes and multiple chat tabs, AGENTS.md and organization guidance in AI Customization, per-skill controls, MCP server management, AI Git conflict resolution, Change Groups, dump debugging with Copilot, and Debugger MCP conditional breakpoints and locals inspection) above 18.11.3 (October 29, security advisories for libcurl HTTP/2, Brotli, and certificate validation) above 18.11.2 (October 25, IntelliSense error strings, three security advisories, the Blazor WebAssembly F5 known issue) above 18.11.1 (October 20, the compose-debugging fix, the Windows SDK servicing, and C++23 IntelliSense completeness) above 18.11.0 (October 13, 2026, the new Copilot chat experience on the Copilot SDK, Hot Exit, numbered tabs, bulk conflict resolution) and the 18.10.4 security roll-up, the 18.8 to 18.10 AI feature train, and the BYOK preview with its providers and breaking changes, re-verified 2026-11-19; re-fetched 2026-12-10 with 18.13.0 (December 8) the current feature update, re-fetched 2026-12-20 with 18.13.2 (December 16) and 18.13.1 (December 14) the servicing releases above it, re-fetched again 2026-12-26 with the head unchanged, re-fetched 2027-01-01 with 18.13.2 (December 16) still the head and 18.12.2 (security advisories for ten .NET and ASP.NET Core CVEs led by denial-of-service and a .NET remote code execution) the servicing release under the 18.13 chain
- https://learn.microsoft.com/en-us/visualstudio/ide/visual-studio-github-copilot-get-started - agent mode, MCP, the Plan agent, cloud agents since 18.1, custom instructions and agents, and built-in skills, re-verified 2026-10-16, re-fetched 2026-11-14 (unchanged, ms.date 2026-09-16; the page still names .github/copilot-instructions.md for custom instructions while 18.12's release notes carry the AGENTS.md support)
- https://learn.microsoft.com/en-us/visualstudio/ide/ai-assisted-development-visual-studio - the Copilot and IntelliCode overview and the April 20, 2026 Copilot Pro trial pause, re-verified 2026-10-16, re-fetched 2026-11-14 (unchanged)
- https://visualstudio.microsoft.com/vs/pricing/ - Community license terms, subscription prices, and the IDE standalone perpetual license, read 2026-12-10 (ladder unchanged from 2026-12-02; the bundled Azure credits itemized at $50 Professional and $150 Enterprise); re-fetched 2026-12-26 with the dollar figures back on the page and the ladder unchanged; re-fetched 2027-01-01 with the ladder re-verified unchanged ($45 and $250 monthly, $99.99 and $499.92 standard annual renewing at $66.59 and $214.09, IDE standalone $499)
- https://devblogs.microsoft.com/visualstudio/visual-studio-2026-is-here-faster-smarter-and-a-hit-with-early-adopters/ - the November 11, 2025 GA announcement, the Intelligent Developer Environment framing, and the decoupled monthly update model, re-verified 2026-10-16, re-fetched 2026-11-14 (unchanged)
- https://news.ycombinator.com/item?id=45229239 - the RAM-requirements thread carrying David Kean's GC-settings comment, this run's critical source, re-verified 2026-10-16, re-fetched 2026-11-14 (26 points)
