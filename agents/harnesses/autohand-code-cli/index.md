---
title: Autohand Code CLI
created: 2026-10-27
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, typescript, bun, byok, local-models]
readability: 3
audience_notes: >
  Engineers who want Claude Code's terminal-agent form factor as an open client they can run on
  their own keys or local models, and who can tolerate a prerelease from a small vendor.
  Assumes you know what BYOK, MCP, ACP, and a git worktree are.
---

Autohand Code CLI is an Apache-2.0 terminal coding agent from Autohand AI LLC, written in TypeScript on Bun, that imports your Claude Code setup and adds cost-capped autonomous loops and process-based agent teams.

**Autohand Code CLI is the discipline bet: its auto mode runs a task in its own git worktree under iteration, runtime, and dollar caps with a circuit breaker, and its agent teams are separate processes with task dependencies, not prompt theater.**

## What it is

A terminal-native agent (`autohand`, also installed as `autohand-code`, `agent`, and `ah`) with an interactive Ink REPL, one-shot `autohand -p` command mode, JSON streaming for scripts, and an ACP mode for editors.
It reads AGENTS.md natively (`/init` writes one), plans read-only before editing, carries 40-plus tools including `semantic_search`, `save_memory`, and `recall_memory`, and speaks MCP (client side, with a curated registry) and ACP.
Skills come in Claude and Codex formats from local directories or the vendor's community registry, and `/import` pulls settings from Claude, Codex, Gemini, Cursor, OpenCode, Kimi, and Grok.
Around the CLI sit a VS Code extension, Zed and JetBrains hosting over ACP, a Chrome extension, an iOS pairing app, a local Squad app for agent teams, and SDKs in nine-plus languages.
Providers split three ways: the vendor's hosted models (its own small Fantail and Moa plus GPT-6 Sol, Grok 4.7, GPT-5.6 Luna, DeepSeek V4 Flash, Qwen 3.8 Max, and Gemini 4 Argon on paid plans), BYOK (OpenRouter, LLMGateway, OpenAI, Bedrock, DeepSeek, Azure Foundry, Z.ai), or local Ollama, llama.cpp, and MLX.
Auto mode works a task on its own branch in a separate worktree, commits checkpoints, and stops on iteration limits (default 50), a runtime cap (default 120 minutes), a cost cap (default $10), or a circuit breaker when it stops making progress.

## Status

**Active, prerelease, and almost without an independent footprint.**
The repository was created December 12, 2025 and shows 211 stars and 37 forks as of 2026-10-27 (GitHub API), with 3,250 commits as of 2026-10-27 and a push on 2026-12-29 (GitHub API, as of 2026-12-30); GitHub releases reached v0.9.12 (published November 20, 2026), which settled the full-screen terminal (transcript rows holding their place mid-turn instead of jumping, drag-select with highlighted copy, click-to-expand tool results, chat history inset two columns from the window edge with the composer and status line staying full width, and resumes replaying each turn once instead of reprinting tool narration), renamed turn outcomes (an Esc-stopped turn reads interrupted rather than failed in the footer, tool rows, stop hooks via `HOOK_TURN_OUTCOME=interrupted`, and RPC and ACP as cancelled, and a delivered answer with an unresolved Moa checkpoint review reads needs review instead of failed), rebuilt `/agents` as a session command center grouping sessions by project with filter tabs and a details pane, added experimental background lanes (ask for a new lane, listed under the composer, behind `autohand experiments enable cli_lanes`), a `/memories` settings screen with a `agent.useMemories` switch over stored memories, mouse-selectable `/usage` charts naming the skills used, full-screen output for `/permissions`, `/memory`, and `/discovery`, closest-tool hints when a script calls a tool that does not exist, and a status line following `/model` changes, after v0.9.11 (published November 12, 2026), which made delegated agents' request limits configurable through `agent.subagentMaxIterations` (30 requests by default, an exhausted agent returning its partial findings with an explicit completion status), let ACP clients answer follow-up questions through form elicitation, kept per-agent model, reasoning, and research-only scope through Code Mode while forwarding image evidence to the model, continued a required completion review with disclosed session evidence when a large workspace diff exceeds its capture budget, and added Keenable as a `/search` provider, after v0.9.10 (published November 4, 2026), which paints the composer before background MCP connections and repository snapshots finish so startup reads instant, reconnects MCP servers in the background when a saved session resumes, adds Ctrl+S steering of queued input for terminals that cannot distinguish Ctrl+Enter, a browsable `/` slash-command menu, opt-in adaptive skills that load complete pinned instructions when a task needs them with visible loading receipts, translation of supported Claude Code permission rules on import with a dry-run preview, and unattended turns exiting with status 77 at the first missing tool approval, after the first stable v0.9.9 tag (published October 27, 2026, adding Ctrl+Enter steering of queued messages into the running conversation, identity-retaining streamed tool-call continuations, and replies that stay visible while reviews, todos, steering, and peer updates continue), and the npm package `autohand-cli` sits at latest 0.9.16 (published December 22, 2026).
v0.9.13 (published December 2, 2026) settled the three v0.9.13-alpha prereleases (November 23 and 26) into a stable release whose notes and merge titles read: local peer messaging turned on by default, `/sessions` and `/session` output in full-screen mode, a paired phone shown under the header with `/devices` to view or unpair it, stateful workflows modeled as explicit state machines with guarded transitions, and the model taught to reach other sessions. The stable cut also adds a mouse wheel that scrolls the full-screen conversation, results that open where they are, a turn that shows it has started, paired phones, and more languages, and v0.9.14 (published December 5, 2026) honors Desktop sign-in for hosted chat and sends a paired phone this computer's projects, with v0.9.15 (published December 15, 2026) binding trace uploads to the selected account and preserving the calling surface, and v0.9.16 (published December 22, 2026) adding multi-agent coordination from one terminal with each agent's changes reviewed in its own workspace, a conversation selection turned into a new task, and idle reflection (Dream) on by default after ten minutes of inactivity, sending project context including recent diffs to the configured model and saving suggestions in project memory with possible model-credit use (disable with `autohand --no-dream` or `/dream off`).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=autohandai/code-cli&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=autohandai/code-cli&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=autohandai/code-cli&type=date&legend=top-left" />
</picture>

The v0.9.9 changelog shipped persistent goals (`/goal`, `/goals`, `--goal`) default-on and redefined `-c` to mean `--continue` as a breaking change, with `--auto-commit` taking over the old behavior.
Every Hacker News trace is the vendor's own: an "Intent Weaving" post at 22 points in October 2025, a Fantail small-model Show HN and the repo itself at 1 to 2 points, and no third-party coverage found as of 2026-10-27, which I read as the missing-signal signal for a ten-month-old tool.

## Strengths

- **Autonomy with a governor**: iteration, runtime, and dollar caps with checkpoint commits and a circuit breaker make the unattended loop a bounded spend decision, which most harnesses leave to your own discipline.
- Agent teams are processes, not personas: a lead agent delegates to up to five teammates with task dependencies, and a crashed teammate fails its task visibly instead of silently.
- The open-client surface is complete for a 0.9: AGENTS.md, MCP, ACP, hooks, skills in two formats, worktree isolation, and a plan mode that requires explicit acceptance even under `--yes`.
- Pipe mode with `--json local` and `--output-schema` treats the agent as a composable Unix component.
- The wrapper surface is unusually broad for the star count: nine-plus SDK languages, iOS pairing with squash-merge safeguards, and a Chrome extension.

## Cautions

- **The installers replace any existing `agent` command on your PATH, across every writable PATH directory, with no prompt**, the README's own disclosure; if another tool owns `agent`, Autohand takes it.
- Closed-source companions ride inside the open installers: `ahtraces`, a trace monitor built from private source with consent-gated cloud upload to the vendor's console, plus a bundled Zit binary and a Computer Use wrapper over the MIT Cua engine.
- **The Apache-2.0 grant carries a string**: organizations with annual recurring revenue over $5 million need a paid commercial license, which fails procurement policies that require a pure OSI license.
- Prerelease churn continues: 0.9.x with a queued breaking `-c` redefinition and default flags flipping between versions.
- The site's testimonials from engineers at Grab, Mercari, Razorpay, Notion, and Rocket Lab, and its SOC 2 claim, are unverifiable from anywhere independent, and the HN record shows no adoption discussion at all.
- Cloud sandboxes (Cloudflare-hosted, paid tiers) are temporary environments you must export from before they expire.

## Pricing

The CLI is free and open source, and BYOK or local usage never consumes credits on any plan.
Hosted plans as of 2026-10-27 (re-verified unchanged on 2026-11-06 except the Free monthly cap, which dropped from the baseline's 100 to 50): Free $0 (Fantail only, 15 credits per rolling 5-hour window, now 50 per month), Lite $6/month, Pro $20/month, Pro+ $59/month, Max $200/month, Team $59/seat/month, and Enterprise $119/seat/month; every hosted model costs one credit per successful response regardless of tier, paid annual runs 10 percent off, and cloud sandboxes start at Pro (4 concurrent) and cap at Max (10).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-27 | All plans | Baseline: CLI free (Apache-2.0 with the ARR-over-$5M commercial clause); hosted Free $0, Lite $6/mo, Pro $20/mo, Pro+ $59/mo, Max $200/mo, Team $59/seat/mo, Enterprise $119/seat/mo; one credit per hosted response; BYOK never metered. | [autohand.ai/code/pricing](https://autohand.ai/code/pricing/) |
| 2026-11-06 | Free | Monthly credit cap reads 50 per month, down from the 100 recorded at the 2026-10-27 baseline; all plan prices, the 5-hour windows, and the BYOK exemption unchanged. | [autohand.ai/code/pricing](https://autohand.ai/code/pricing/) |

## Compared to

- [Claude Code](../claude-code/index.md): the setup Autohand imports and the subscription ladder it undercuts; pick Claude Code for the mature platform and ecosystem, Autohand for the same form factor as an open client with BYOK, local models, and a cheaper hosted entry.
- [OpenCode](../opencode/index.md): the other open, provider-neutral terminal harness; OpenCode brings years of community and plugins, Autohand the cost-capped auto mode, process-based teams, and hosted small models.
- [Codex](../codex/index.md): the big-lab subscription CLI with a similarly free entry; Codex is Apache-2.0 with no revenue clause and a lab behind it, Autohand a startup prerelease with one.

## Bottom line

Recommended for terminal-first engineers who want Claude Code's workflow on their own keys or local models and will treat the dollar-capped auto mode as the product, eyes open about the installer defaults and the ARR clause.
Not for organizations needing an unmodified Apache-2.0 story, and not for anyone who requires independent evaluation before trusting a prerelease with their repository.

## Changes

- 2026-10-27 - Created from the context-engines scanner's handoff (Meirtz list), resolving the entrant with the repository, GitHub API, npm registry, product site, pricing page, commercial license, changelog, and the Hacker News footprint record all fetched in this run.
- 2026-10-29 - Recorded the first stable v0.9.9 release and npm 0.9.9 (both published October 27, 2026) after the 0.9.9-alpha train: Ctrl+Enter steering of queued messages, identity-retaining streamed tool-call continuations, and replies staying visible while reviews, todos, steering, and peer updates continue; refreshed the push date to 2026-10-29.
- 2026-10-29 - Corrected the star-history chart markup: the light source and fallback image dropped the dark-theme parameter to match the canonical chart block.
- 2026-11-06 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v0.9.10 release and npm 0.9.10 (both published November 4), refreshed the push date to 2026-11-05, and recorded the Free plan's monthly credit cap dropping from the baseline's 100 to 50 with the matching Price history row (all other plan prices unchanged).
- 2026-11-13 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v0.9.11 release and npm 0.9.11 (both published November 12), refreshed the push date to 2026-11-12, and re-read the pricing ladder unchanged.
- 2026-11-17 - Rotation re-verification, re-fetching every cited reference (all live): v0.9.11 still the newest release and npm latest with the push date unchanged (2026-11-12), and the pricing page re-fetched live.
- 2026-11-20 - Recorded the v0.9.12 release (published November 20, npm latest the same day): the settled full-screen transcript with drag selection and click-to-expand results, interrupted and needs-review turn outcomes across footer, hooks, RPC, and ACP, the `/agents` session command center, experimental background lanes behind `cli_lanes`, `/memories` settings with a `useMemories` switch, and closest-tool hints for unknown tool calls, and refreshed the push date to 2026-11-20, against the GitHub releases API and npm registry.
- 2026-11-27 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v0.9.13-alpha prerelease train
- 2026-11-27 - Recorded the v0.9.13-alpha prerelease train (published November 23 and 26) behind the unchanged v0.9.12 stable: peer messaging on by default, full-screen `/sessions` and `/session`, a paired phone under the header with `/devices`, stateful workflows as explicit state machines, and the model reaching other sessions, against the alpha notes and the default branch's merge titles; refreshed the push date to 2026-11-26.
- 2026-12-03 - Refreshed the push date to 2026-12-03 (the default branch's HEAD commit), with v0.9.13 (published 2026-12-02) still the newest release on the feed, against the GitHub API.
- 2026-12-05 - Recorded v0.9.14 (published December 5): Desktop sign-in honored for hosted chat and a paired phone sent this computer's projects; brought the Status release chain to v0.9.13 stable (published December 2), which the prose still described as prereleases only; refreshed the push date to 2026-12-05; repaired two 2026-11-27 bullets found fused on one line in Changes.

- 2026-12-10 - Rotation re-verification, re-fetching every cited reference (all live; the two api.github.com reads answered 403 to the plain fetcher and were re-read through the authenticated API): the repository pushed 2026-12-09, the release head v0.9.14 (published December 5) and npm latest 0.9.14 matching Status, and the three stale Reference annotations (pushed date, release head, npm latest) refreshed.
- 2026-12-14 - Rotation re-verification, re-fetching every cited reference (all live): npm latest 0.9.14 and the release head v0.9.14 re-read unchanged, the pricing ladder's Free, Lite $6, and Pro $20 headline re-read unchanged, the commercial license's ARR clause re-read on COMMERCIAL.md, and the push date holding at 2026-12-09, against the npm registry, the pricing page, and the authenticated API.
- 2026-12-15 - Recorded the v0.9.15 release (published December 15): trace uploads bound to the selected account with the calling surface preserved; the default branch pushed 2026-12-15, against the GitHub releases API.
- 2026-12-18 - Refreshed the push date to 2026-12-17 (GitHub API), with v0.9.15 (published December 15) still the newest release, against the GitHub API.
- 2026-12-22 - Recorded the v0.9.16 release (published December 22): multi-agent coordination from one terminal with each agent's changes reviewed in its own workspace, a conversation selection turned into a new task, and idle reflection (Dream) on by default after ten minutes of inactivity, sending project context including recent diffs to the configured model and saving suggestions in project memory with possible model-credit use (`autohand --no-dream` or `/dream off` to disable); the npm latest dist-tag re-read this run at 0.9.16 with the default branch pushed 2026-12-22 (GitHub API), against the GitHub releases API and npm's dist-tags endpoint.
- 2026-12-26 - Rotation re-verification, re-fetching every cited reference (all live; the two api.github.com reads answered 403 to the plain fetcher and were re-read through the authenticated API): the repository pushed 2026-12-22 and the release head v0.9.16 with npm latest 0.9.16 matching Status, the pricing ladder's Free, Lite $6, and Pro $20 headline re-read unchanged, and the commercial license's ARR clause re-read on COMMERCIAL.md; the three stale Reference annotations (pushed date, release head, npm latest) and the Status push line swept to the 2026-12-26 reads, against the npm registry, the pricing page, and the authenticated API.
- 2026-12-30 - Rotation re-verification, re-fetching every cited reference (all live; the two api.github.com reads answered 403 to the plain fetcher and were re-read through the authenticated API): the repository pushed 2026-12-29 and v0.9.16 (published December 22) still the release head, with the Status push line and the repository annotation swept to the 2026-12-30 reads, against the authenticated API.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the capability column this note adds
- [Claude Code](../claude-code/index.md) - the incumbent whose setup this client imports
- [OpenCode](../opencode/index.md) - the open provider-neutral harness it most resembles
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where this lands in the harness layer

## References

- https://github.com/autohandai/code-cli - repository and README: feature surface, installer behaviors including the PATH `agent` takeover, provider table, skills and tools (fetched 2026-10-27)
- https://api.github.com/repos/autohandai/code-cli - created 2025-12-12, 211 stars, 37 forks, Apache-2.0, pushed 2026-12-29 (GitHub API, re-checked 2026-12-30 through the authenticated API after the plain fetcher answered the rate-limit 403)
- https://api.github.com/repos/autohandai/code-cli/releases?per_page=3 - v0.9.16 published 2026-12-22 after v0.9.15 on 2026-12-15, v0.9.14 on 2026-12-05, and the first stable v0.9.9 on 2026-10-27 (GitHub API, re-checked 2026-12-26)
- https://registry.npmjs.org/autohand-cli - npm distribution: latest 0.9.16, package created 2025-12-17 (registry API, as of 2026-12-26)
- https://www.autohand.ai/code/ - product surface, hosted model roster, surfaces, testimonials, and the SOC 2 claim (fetched 2026-10-27)
- https://autohand.ai/code/pricing/ - the plan ladder, credit mechanics, BYOK exemption, and cloud-sandbox tiers, re-verified 2026-11-06
- https://raw.githubusercontent.com/autohandai/code-cli/main/COMMERCIAL.md - the commercial-license requirement for organizations over $5M ARR
- https://raw.githubusercontent.com/autohandai/code-cli/main/CHANGELOG.md - the 0.9.9 queued defaults: goals on, `-c` redefined as `--continue`
- https://hn.algolia.com/api/v1/search?query=autohand&tags=story - the vendor-submitted, near-zero-traction Hacker News record, searched 2026-10-27
