---
title: VS Code + Copilot
created: 2026-08-23
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.4, llm=glm-5.3-flash, surfaces, ai-editors, microsoft, github]
readability: 3
audience_notes: >
  Engineers deciding between the default editor stack and a dedicated AI editor.
  Assumes you know what a harness is and what a usage credit buys.
---

VS Code plus GitHub Copilot is Microsoft's agent surface: an MIT-licensed editor that now hosts several agent harnesses, with Copilot sold as a plan family from free to $100/month.

**VS Code won the surface war by refusing to pick a winner: it runs Copilot, Claude Code, and Codex as swappable harnesses inside one editor, and that neutrality is worth more than any single agent feature.**

## What it is

The editor is open source (MIT, about 194k GitHub stars, 193,692, as of 2026-10-16) with AI built in.
The 2026 docs reorganize everything around agents: an Agents window for managing multiple sessions, a Chat view, browser tools, subagents, memory, hooks, skills, and MCP.
**Sessions hand off across surfaces, and VS Code discovers sessions created by Copilot CLI, Claude Code, and Codex.**
Cloud agents run on GitHub, where assigning an issue to Copilot produces a pull request from an ephemeral Actions environment.

## Status

**Active and default.**
The repository shows commits landing daily and about 194k stars as of 2026-10-16.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=microsoft/vscode&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=microsoft/vscode&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=microsoft/vscode&type=date&legend=top-left" />
</picture>

Every Copilot plan now includes Copilot CLI and the Copilot desktop app, and the agent docs are the editor documentation's front door as of August 2026.
One contraction is ending: new self-serve Copilot Business and Copilot Enterprise purchases were paused on April 22, 2026, and on September 3, 2026 GitHub announced it is gradually reopening self-serve sign-ups for card and PayPal payers over the following weeks.
The same changelog moved card and PayPal Business and Enterprise customers to prepaid seats from October 1, 2026: every seat must be paid before its user gains access, and existing customers' seats incur an upfront charge at the start of the billing cycle.
The neutrality has a nudge now: release 1.143 (October 2026) makes the Copilot harness, built on the Copilot SDK and the Agent Host, the default for new sessions, and adds multi-model comparison runs in the Agents window where the same task runs in parallel across Copilot, Claude, and Codex harnesses with a judge model scoring the attempts.
Release 1.144 (October 28) builds the platform out around that default: Copilot Fusion went generally available as model routing and orchestration that picks the models, reasoning effort, and execution pattern per request (30% off through November 30, 2026), cloud sessions and cloud automations (preview, enabled by default) run Copilot tasks on GitHub infrastructure on a schedule or repository events with your machine off, computer use (experimental) lets agents drive desktop apps on your macOS or Windows machine, assisted permissions went generally available with an LLM risk check auto-approving low-risk tool calls, Copilot Memory joined harness sessions with repository facts and user preferences on by default, and image generation and GitHub-managed Copilot connectors arrived in preview.
Release 1.145 (November 4) reaches the remote machines and finishes the Local harness wind-down: an agent session on a remote agent host can preview its dev server in the Agents window's browser and use canvases hosted on that host (both preview), nested sessions can mix agent harnesses inside one session with each chat keeping its own model, agent, and permissions (preview), local automations gain five-field cron schedules and workspace custom agents, chat attachments can come from anywhere on your computer with sandboxed sessions gaining read-only access to them, MCP servers' app-provided tools become callable, and the Local harness loses its remaining workspace-creation tools, with a Local-to-Copilot transition guide published for organizations.
Release 1.145.2 (November 6) and 1.145.3 (November 10) are the servicing patches above it, and Release 1.146 (November 11): the Local harness is deprecated with removal set for February 2027 (functionally frozen until then, the enterprise keep-local setting retiring with it), Inbox mode (experimental) gives the Agents window one triage view of sessions needing attention across projects with dismiss, hold, and snooze, chat windows (preview) give chats their own rearrangeable windows, extensions install and uninstall inside the Agents window with marketplace search and pre-install warnings about unsupported contributions, model comparison adds Copilot Fusion as a compare, judge, or synthesizer option and experimental agent-run evaluations, canvases gain permission prompts and restore-without-prompt continuity, the Copilot harness now works in virtual repositories, Copilot CLI sessions hand off into VS Code through `/code` (experimental), Skills over MCP (SEP-2640) arrives in preview, permission prompts default to domain-, command-, and directory-specific allowances, and sandboxed sessions can mask environment variables with placeholder substitution toward approved hosts.
Release 1.147 (November 18): Send Later (experimental) schedules local chat requests for a later time from the send menu or by asking the agent, with drafts keeping multiple unsent requests with their workspace, agent, and configuration; browser use (preview) lets agents drive your default browser through the Copilot browser extension; decision-model-based model routers arrive (a gpt-6-luna-decisions decision model matching requests to routes defined in `~/.agents/model-routers/`); HTML previews and experimental native visuals render inline in agent responses; assisted permissions accept your own safe-and-ask instructions; automations gain agent-guided creation and end dates; remote environments are shareable as GitHub Environments; and enterprise `vscode.allowedHarnesses` permits Claude and Codex alongside managed settings, with macOS Ventura and Sonoma and 32-bit ARM Linux deprecated.
Release 1.148 (November 25) keeps agent work moving when you step away: chat responses start faster, active agents can keep their hosts awake, and a task can get its own Dev Container.
Release 1.149 (December 2) keeps the editor core moving: opt-in GPU-accelerated rendering for smoother scrolling and faster, lighter syntax highlighting through WebAssembly, a PDF preview with text search, outline navigation, zoom, and side-by-side diffs in Source Control, model routers created and managed without writing YAML, Dev Containers that reuse Git credentials and continue editor chats, a different base branch for comparing agent work, and secrets detection catching unstructured credentials in agentic security reviews.
Release 1.151.1 (December 19) is the current stable, riding the 1.151 feature train of December 15: GitHub Environments are generally available, sharing your development machine so you can pick up an agent session from another device or Copilot experience; Automations (preview) manage recurring tasks remotely and keep scheduled tasks running after all clients disconnect; Apple containers (experimental) run Dev Containers in the Agents window without Docker on Apple silicon Macs; custom agent handoffs (experimental) move a session from planning to implementation by handing off to another custom agent in an Agent Host session; and the Markdown editor inserts tables, code blocks, and Mermaid diagrams from the gutter and edits Mermaid flowcharts directly (experimental).
Release 1.150 (December 9): experimental multi-root workspaces let one Agents window session span multiple local folders and Git repositories, remote sessions carry your own model routers and model API keys across remote agent hosts, continue on web or mobile checks progress or answers an agent's questions in the browser with a QR code picking the session up in GitHub Mobile, debug session context attaches a debug session or paused debugger items to chat so the agent can help diagnose a bug without copied runtime details, sandbox profiles reuse sandbox settings across remote agent hosts, and Source Control plus agent workflows handle SHA-256 commit-hash repositories.
Release 1.149.1 (December 8) is the servicing point release below it, whose body links the shared v1_149 update notes.

## Strengths

- **Harness-agnostic by design**: provider harnesses (Copilot, Claude, Codex) sit behind one session model, the Copilot harness being the default since 1.143 and the Local harness deprecated in 1.146 ahead of removal in February 2027, plus bring-your-own and local models.
- The free tier is real, with 2,000 completions a month and limited agents, and students pay nothing.
- Enterprise policy control over models, tools, and agent behavior is the deepest in the category.
- Review-and-revert of agent edits is a first-class surface inside the editor.

## Cautions

- **Copilot metering moved to GitHub AI Credits, and plan differences are now credit allotments** (1,500 monthly on Pro up to 20,000 on Max), so comparing value means reading a rate card, not a feature list.
- Copilot Free is auto-model-selection only, so the $0 agent experience is deliberately narrow.
- The April-to-September self-serve pause on Business and Enterprise showed the organization tier's plumbing can wobble, and the reopening is only gradual.
- The May 2025 coding-agent launch thread was full of quality skepticism about delegating real issues, so treat cloud delegation as incremental, not overnight.

## Pricing

Copilot Free ($0), Student (free), Pro $10/month, Pro+ $39/month, Max $100/month, Business $19/seat, Enterprise $39/seat, as of 2026-09-27, re-verified 2026-12-05.
Paid individual plans carry 1,500 (Pro), 7,000 (Pro+), or 20,000 (Max) monthly AI credits, shown as a base plus a Flex allotment on the 2026-12-05 reading (1,000 plus 500, 3,900 plus 3,100, and 10,000 plus 10,000) with the totals unchanged.
Copilot access, read the same day, provides the same feature and model eligibility as Copilot Enterprise at $0 a seat for users with a GitHub Enterprise Cloud license or $10 a user a month for Copilot Standalone, with no included credit allowance, while Copilot Business and Enterprise remain supported and the transition is voluntary.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Copilot plans | Baseline: Free $0, Student free, Pro $10/mo, Pro+ $39/mo, Max $100/mo, Business $19/seat, Enterprise $39/seat; paid individual plans carry 1,500/7,000/20,000 monthly AI credits. | [GitHub Copilot plans](https://docs.github.com/en/copilot/get-started/plans) |
| 2026-12-05 | Copilot access | Copilot access added: the feature and model eligibility of Enterprise at $0 a seat with a GitHub Enterprise Cloud license or $10 per user a month for Copilot Standalone, no included allowance, Business and Enterprise remaining supported with the transition voluntary; the paid individual credits shown as base plus Flex allotment (Pro 1,000 + 500, Pro+ 3,900 + 3,100, Max 10,000 + 10,000) with the totals unchanged at 1,500/7,000/20,000. | [GitHub Copilot plans](https://docs.github.com/en/copilot/get-started/plans) |

## Compared to

- [Cursor](../cursor/index.md): the integrated rival; pick Cursor for one vendor's opinionated stack, VS Code for choice.
- [Zed](../zed/index.md): the performance rival; pick Zed for raw speed and simpler pricing.
- [JetBrains IDEs](../jetbrains/index.md): the heavy-IDE rival; pick JetBrains for deep language analysis, VS Code for breadth.

## Bottom line

**Recommended as the default surface for anyone who wants multiple harnesses and models one toggle away at the lowest entry price.**
Not for teams that want the editor itself to come with strong opinions.

## Changes

- 2026-08-23 - Created in the Surfaces category seed.
- 2026-08-29 - Documented the April self-serve pause as covering Business and Enterprise, with sign-ups reopening soon.
- 2026-09-04 - Recorded the self-serve pause reopening per GitHub's September 3 changelog.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-27 - Re-confirmed the plan prices and the self-serve reopening; counts refreshed.
- 2026-10-05 - Recorded the prepaid-seat billing in force from October 1, 2026 for card and PayPal Business and Enterprise customers, per the September 3 changelog; plan prices and credit allotments re-verified unchanged.
- 2026-10-07 - Added the microsoft/vscode star history chart to the Status section.
- 2026-10-20 - Rotation re-verification, all cited URLs re-fetched live: the plan prices and the 1,500/7,000/20,000 credit totals stand (the plans page now itemizes each total as base plus flex allowances), the prepaid-seat billing and the agents docs stand, and the repository shows commits landing the same day.
- 2026-10-27 - Recorded the 1.143 release (October 2026): the Copilot harness is now the default for new sessions and the Local harness retires, with multi-model comparison runs added to the Agents window; flagged as the neutrality nudge in Status.
- 2026-10-31 - Recorded the 1.144 release (October 28): Copilot Fusion generally available, cloud sessions and cloud automations in preview, computer use experimental, assisted permissions generally available, Copilot Memory in harness sessions, and image generation and connectors in preview; corrected the Strengths harness list for the 1.143 Local-harness retirement.
- 2026-11-04 - Recorded the 1.145 release (November 4): remote-agent browser preview and remote canvases, mixed-harness nested sessions, cron schedules and custom agents for local automations, attachments from anywhere with sandboxed read access, MCP app tools, and the Local harness's remaining workspace tools removed.
- 2026-11-06 - Volatile re-verification on the released signal, recorded the 1.145.1 servicing release (November 6) above 1.145.0.
- 2026-11-07 - Volatile re-verification on the released signal, recorded 1.145.2 (November 6, the release entry pointing at the same 1.145 update notes) as the current servicing patch above 1.145.1.
- 2026-11-13 - Volatile re-verification on the released signal, recorded the 1.146 release (November 11): the Local harness deprecated with removal in February 2027, experimental Inbox mode in the Agents window, preview chat windows, extension management inside the Agents window, Fusion in model comparisons with agent-run evaluations, canvas permission prompts and continuity, virtual-repository support, the Copilot CLI /code handoff, Skills over MCP (SEP-2640) in preview, granular permission prompts, and sandbox environment-variable masking.
- 2026-11-14 - Volatile re-verification on the pushed signal, recorded 1.145.3 (November 10) as the servicing patch the November 13 pass's chain skipped, sitting between 1.145.2 and 1.146.0; 1.146.0 stands as the current stable.
- 2026-11-19 - Volatile re-verification on the released signal, recorded the 1.147 release (November 18): Send Later scheduling of local chat requests, saved drafts, browser use against your default browser, decision-model-based model routers, HTML previews and native visuals in agent responses, customizable assisted-permission instructions, automation end dates, remotes shared as GitHub Environments, and the enterprise allowedHarnesses list permitting Claude and Codex alongside managed settings.
- 2026-11-25 - Rotation re-verification with every cited URL re-fetched live, and corrected the Local harness record against the 1.143 and 1.146 release notes: 1.143 made the Copilot harness the default for new sessions while the Local harness stayed available, and 1.146 deprecated it with removal in February 2027, where the Status prose and a Strengths bullet read that 1.143 retired it; the Copilot plans page re-verified the price ladder and credit totals unchanged.
- 2026-11-29 - Volatile re-verification on the pushed signal, recorded the 1.148 release (November 25, published after the rotation pass fetched that day): faster chat response starts, active agents keeping their hosts awake, and a task getting its own Dev Container; 1.148.0 stands as the current stable above 1.147.0.
- 2026-12-01 - Volatile re-verification on the pushed signal: microsoft/vscode pushed December 1, 2026 (MIT, not archived), the stable train unchanged at 1.148.0 (November 25).
- 2026-12-02 - Volatile re-verification on the pushed signal: microsoft/vscode pushed December 2, 2026 (MIT, not archived), the stable train unchanged at 1.148.0 (November 25).
- 2026-12-04 - Volatile re-verification on the released signal, recorded 1.149.0 (December 2, opt-in GPU-accelerated rendering and faster syntax highlighting, an in-editor PDF preview, model routers without YAML, Dev Container and review-base improvements, and agentic secrets detection) as the current stable above 1.148.0; microsoft/vscode pushed December 4 (MIT, not archived).
- 2026-12-05 - Volatile re-verification on the pushed signal: the repository pushed December 5, 2026 (MIT, not archived), the stable train unchanged at 1.149.0 (December 2); the plans page re-read with plan prices unchanged, a Copilot access option recorded (the feature and model eligibility of Enterprise at $0 a seat with a GitHub Enterprise Cloud license or $10 a user a month for Copilot Standalone, no included allowance, the Business and Enterprise transition voluntary), and the paid individual credits shown as base plus Flex allotment with the totals unchanged, the Price history row appended.
- 2026-12-05 - Added Intelligent Terminal to See also, the same vendor's Windows Terminal fork with an ACP agent pane.
- 2026-12-09 - Volatile re-verification on the released signal, recorded 1.149.1 (December 8, a servicing point release whose body links the shared v1_149 update notes) as the current stable above 1.149.0; microsoft/vscode pushed December 9 (MIT, not archived).
- 2026-12-10 - Volatile re-verification on the pushed and released signals, recorded 1.150.0 (December 9, experimental multi-root workspaces in one Agents window session, remote sessions with your own model routers and API keys, continue on web or mobile with a QR handoff into GitHub Mobile, debug session context attached to chat, sandbox profiles across remote agent hosts, and SHA-256 repository support) as the current stable above 1.149.1; microsoft/vscode pushed December 10 (MIT, not archived).
- 2026-12-11 - Volatile re-verification on the pushed signal: microsoft/vscode pushed December 11, 2026 (MIT, not archived), the stable train unchanged at 1.150.0 (December 9).
- 2026-12-13 - Volatile re-verification on the pushed signal: microsoft/vscode pushed December 13, 2026 (MIT, not archived), the stable train unchanged at 1.150.0 (December 9).
- 2026-12-15 - Volatile re-verification on the pushed signal: microsoft/vscode pushed December 15, 2026 (MIT, not archived), the stable train unchanged at 1.150.0 (December 9).
- 2026-12-16 - Volatile re-verification on the released signal, recorded 1.151.0 (December 15, GitHub Environments generally available for sharing a development machine and picking agent sessions up from another device or Copilot experience, Automations in preview managing recurring tasks remotely and surviving client disconnects, experimental Apple containers running Dev Containers in the Agents window without Docker on Apple silicon, experimental custom-agent handoffs inside Agent Host sessions, and a Markdown editor inserting tables, code blocks, and Mermaid diagrams with direct Mermaid flowchart editing) as the current stable above 1.150.0; microsoft/vscode pushed December 16 (MIT, not archived).
- 2026-12-17 - Volatile re-verification on the pushed signal: microsoft/vscode pushed December 17, 2026 (MIT, not archived), the stable train unchanged at 1.151.0 (December 15); the Changes entries returned to date order after the December 16 bullet was found sitting between the December 11 and December 13 entries.
- 2026-12-18 - Rotation re-verification with every cited URL re-fetched live: the plans page re-read with the plan ladder, the base-plus-Flex credit presentation, the 1,500/7,000/20,000 totals, and the Copilot access option unchanged, and the release list re-read with 1.151.0 (December 15) still the current stable above 1.150.0; microsoft/vscode pushed December 18, 2026 (MIT, not archived).
- 2026-12-19 - Volatile re-verification on the pushed and released signals: recorded 1.151.1 (December 19) as the current stable above 1.151.0; microsoft/vscode pushed December 19, 2026 (MIT, not archived).

- 2026-12-22 - Volatile re-verification on the pushed signal: microsoft/vscode pushed December 22, 2026 (MIT, not archived), the stable train unchanged at 1.151.1 (December 19).

- 2026-12-23 - Volatile re-verification on the pushed signal: microsoft/vscode pushed December 23, 2026 (MIT, not archived), the stable train unchanged at 1.151.1 (December 19).

- 2026-12-31 - Rotation re-verification, every cited URL re-fetched live: the stable train unchanged at 1.151.1 (December 19) with the update pages standing and the repository pushed daily.

- 2027-01-01 - Volatile re-verification on the pushed signal: the stable train unchanged at 1.151.1 (December 19), the repository pushed daily.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the surface layer this note belongs to
- [my-ai-workflow](../../../my-ai-workflow/index.md) - rotating tools instead of marrying one
- [Managing Many Concurrent LLM Agent Sessions](../../../managing-many-llm-agent-sessions/index.md) - the workload the Agents window exists for
- [OpenCode](../../harnesses/opencode/index.md) - the harness that also treats editors as replaceable hosts
- [Intelligent Terminal](../intelligent-terminal/index.md) - the same vendor's Windows Terminal fork with an ACP agent pane, the terminal-side counterpart to this editor.

## References

- https://code.visualstudio.com/docs/agents/overview - the agent-centric docs, harness and session model (formerly /docs/copilot/overview, moved in the 2026 docs reorg)
- https://docs.github.com/en/copilot/get-started/plans - plan prices and AI credit allotments, re-verified 2026-10-20 (credit totals 1,500/7,000/20,000 unchanged, now itemized as base plus flex allowances), re-verified 2026-12-18 with the ladder, totals, and Copilot access option unchanged
- https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github - the cloud agent and issue assignment (formerly /concepts/about-copilot-coding-agent, then /concepts/agents/cloud-agent/about-cloud-agent, moved)
- https://github.blog/changelog/2026-09-03-reopening-copilot-business-and-enterprise-signups - the September 3, 2026 reopening announcement for self-serve Business and Enterprise sign-ups, and the prepaid-seat billing it introduced effective October 1, 2026
- https://github.com/microsoft/vscode - MIT license and repository scale, as of 2026-10-16; re-fetched 2026-12-01 (pushed 2026-12-01, not archived)
- https://code.visualstudio.com/updates/v1_143 - the 1.143 release notes: the Copilot harness as the default for new sessions (the Local harness stays available, disabled only under enterprise policy requiring the Copilot harness), multi-model comparison, and worktree storage cleanup, fetched 2026-10-27 and re-fetched 2026-11-25
- https://code.visualstudio.com/updates/v1_144 - the 1.144 release notes: Copilot Fusion GA with the 30% discount through November 30, cloud sessions and cloud automations, the Agent Host Protocol v1.0, computer use, assisted permissions GA, Copilot Memory, image generation, and connectors, fetched 2026-10-31
- https://code.visualstudio.com/updates/v1_145 - the 1.145 release notes: remote-agent browser preview and remote canvases, mixed-harness nested sessions, cron schedules and custom agents for local automations, agent verbosity modes, attachments from anywhere with sandboxed read access, MCP app tools, managed MCP allowlist precedence, and the Local harness tool removals, fetched 2026-11-04
- https://code.visualstudio.com/updates/v1_146 - the 1.146 release notes: the Local harness deprecation with February 2027 removal, Inbox mode, chat windows, Agents-window extension management, model comparison improvements with Fusion and agent-run evaluations, canvas improvements, virtual repository support, the Copilot CLI /code handoff, Skills over MCP (SEP-2640), granular permission prompts, and environment-variable masking, fetched 2026-11-13
- https://code.visualstudio.com/updates/v1_147 - the 1.147 release notes: Send Later scheduling of local chat requests with saved drafts, browser use against your default browser, decision-model-based model routers, HTML previews and native visuals in agent responses, assisted-permission instructions, automation end dates, remote environments shared as GitHub Environments, and the enterprise allowedHarnesses list permitting Claude and Codex alongside managed settings, fetched 2026-11-19
- https://api.github.com/repos/microsoft/vscode/releases - the release tags: 1.151.1 (December 19, 2026) as the current stable above 1.151.0 (December 15), 1.150.0 (December 9), 1.149.1 (December 8), 1.149.0 (December 2), and 1.148.0 (November 25), re-fetched 2026-12-16, re-fetched 2026-12-18 with 1.151.0 still current, re-fetched 2026-12-19 with 1.151.1 current
- https://code.visualstudio.com/updates/v1_148 - the 1.148 release notes: keeping agent work moving when you step away, with faster chat response starts, active agents keeping their hosts awake, and per-task Dev Containers, fetched 2026-11-29
- https://code.visualstudio.com/updates/v1_149 - the December 2, 2026 release notes: opt-in GPU-accelerated rendering and WebAssembly syntax highlighting, the PDF preview, model routers without YAML, the Dev Container and review-base changes, and agentic secrets detection, fetched 2026-12-04
- https://code.visualstudio.com/updates/v1_150 - the December 9, 2026 release notes: experimental multi-root workspaces, remote sessions with own model routers and API keys, continue on web or mobile with the QR handoff into GitHub Mobile, debug session context, sandbox profiles, and SHA-256 repository support, fetched 2026-12-10
- https://code.visualstudio.com/updates/v1_151 - the December 15, 2026 release notes: GitHub Environments generally available, Automations in preview, experimental Apple containers in the Agents window, experimental custom-agent handoffs, and the Markdown editor with Mermaid flowchart editing, fetched 2026-12-16
- https://news.ycombinator.com/item?id=44031432 - coding-agent launch discussion with early skepticism
