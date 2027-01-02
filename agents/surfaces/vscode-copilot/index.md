---
title: VS Code + Copilot
created: 2026-08-23
updated: 2027-01-02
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

Microsoft's MIT-licensed open-source editor with GitHub Copilot built in and several agent harnesses hosted inside it.
Copilot, Claude Code, and Codex run as swappable harnesses, sessions hand off across surfaces, and assigning a GitHub issue to Copilot produces a pull request from a cloud agent.

## Status

**Active.**
Pushed daily, confirmed at the 2027-01-01 volatile pass.
Latest stable 1.151.1, published December 19, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=microsoft/vscode&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=microsoft/vscode&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=microsoft/vscode&type=date&legend=top-left" />
</picture>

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
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner's Status ruling, removing the star figure and the release-train narrative, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the star count, the docs commentary, and the feature enumeration; the facts and the references that still ground claims are unchanged.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the surface layer this note belongs to
- [my-ai-workflow](../../../my-ai-workflow/index.md) - rotating tools instead of marrying one
- [Managing Many Concurrent LLM Agent Sessions](../../../managing-many-llm-agent-sessions/index.md) - the workload the Agents window exists for
- [OpenCode](../../harnesses/opencode/index.md) - the harness that also treats editors as replaceable hosts
- [Intelligent Terminal](../intelligent-terminal/index.md) - the same vendor's Windows Terminal fork with an ACP agent pane, the terminal-side counterpart to this editor.

## References

- https://code.visualstudio.com/docs/agents/overview - the agent-centric docs, harness and session model (formerly /docs/copilot/overview, moved in the 2026 docs reorg)
- https://docs.github.com/en/copilot/get-started/plans - plan prices and AI credit allotments, re-verified 2026-12-18 with the ladder, totals, and Copilot access option unchanged (credit totals 1,500/7,000/20,000, itemized as base plus flex allowances)
- https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github - the cloud agent and issue assignment (formerly /concepts/about-copilot-coding-agent, then /concepts/agents/cloud-agent/about-cloud-agent, moved)
- https://github.blog/changelog/2026-09-03-reopening-copilot-business-and-enterprise-signups - the September 3, 2026 reopening announcement for self-serve Business and Enterprise sign-ups, and the prepaid-seat billing it introduced effective October 1, 2026
- https://github.com/microsoft/vscode - MIT license and repository scale (about 194k stars as of 2026-10-16), not archived
- https://code.visualstudio.com/updates/v1_143 - the 1.143 release notes: the Copilot harness as the default for new sessions (the Local harness stays available, disabled only under enterprise policy requiring the Copilot harness), multi-model comparison, and worktree storage cleanup, fetched 2026-10-27 and re-fetched 2026-11-25
- https://code.visualstudio.com/updates/v1_146 - the 1.146 release notes: the Local harness deprecation with February 2027 removal, Inbox mode, chat windows, Agents-window extension management, model comparison improvements with Fusion and agent-run evaluations, canvas improvements, virtual repository support, the Copilot CLI /code handoff, Skills over MCP (SEP-2640), granular permission prompts, and environment-variable masking, re-fetched 2026-11-13
- https://api.github.com/repos/microsoft/vscode/releases - the release tags: 1.151.1 (December 19, 2026) as the current stable above 1.151.0 (December 15), re-fetched 2026-12-19 with 1.151.1 current
- https://news.ycombinator.com/item?id=44031432 - coding-agent launch discussion with early skepticism
