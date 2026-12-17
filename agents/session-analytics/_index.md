---
showArticleList: false
title: Session analytics
created: 2026-09-24
visible: true
status: in progress
tags: [agents, session-analytics]
readability: 3
---

Tools that turn what coding agents already record into searchable history, cost reports, and audits, plus the ones that watch the sessions as they happen.

- [abtop](abtop/index.md) - the btop-style terminal monitor of live Claude Code, Codex CLI, and OpenCode sessions, with tokens, context fill, rate limits, child processes, and open ports, read-only and with no history.
- [Agent Analytics](agent-analytics/index.md) - the agent-readable web analytics layer, tracker events in your own D1 or SQLite (or its cloud), queried through skill, MCP, CLI, or HTTP.
- [Agent Flow](agent-flow/index.md) - the live node-graph view of a Claude Code or Codex session in VS Code or the browser, with tool calls, branching, sub-agents, a timeline, and a file attention heatmap, carrying default-on telemetry in the npx build only.
- [Agent Sessions](agent-sessions/index.md) - the local-first macOS app that browses, searches, and resumes session history from 16 agent formats, with a Quota Meter in the notch and an API-rate price estimate per session.
- [Agent Standup](agent-standup/index.md) - the live animated team call over the session files Claude Code, Codex, Mistral Vibe, Cowork, and Antigravity already write, each agent one tile with a status (working, waiting on another agent, needs you), with a 12-hour Sessions view, a context gauge, and an off-by-default tmux reply field, 454 stars.
- [Agent-Causality](agent-causality/index.md) - the AGPL causal event-graph recorder for OpenCode and LangGraph runs, slicing failures to their declared capture-time causes and replaying registered decisions with changed inputs.
- [agentacct](agentacct/index.md) - the local-first dashboard and TUI that turns coding-agent session logs into task receipts, with recorded steps, checks, tokens, and estimated cost, and a Reported-versus-Verified split on every outcome.
- [AgentMeasure](agentmeasure/index.md) - the local evidence-discipline auditor that checks Codex and Claude Code session records for duplicates, retry chains, and response conflicts, marks what the logs cannot decide as UNPROVABLE, and re-counts AI support-billing exports against published vendor rules, 218 stars; renamed Verovo 2026-10-30 with buyer-side charge and delivery verification now the headline and the session checks demoted to developer diagnostics; now at 1.13.0 (2026-12-15, OVO-wide family task economics and billing-period carry-forward), reframed as agent economic measurement 2026-11-29.
- [agents-observe](agents-observe/index.md) - the live dashboard for Claude Code and Codex sessions, hooks feeding a local server, multi-agent trees and cost breakdowns in real time.
- [agentsview](agentsview/index.md) - the local-first indexer for 75 listed session sources, retrospective search and token-cost reporting in one SQLite store.
- [AgentTrace](agenttrace/index.md) - the local Rust TUI and CLI that audits session cost, tokens, latency, failures, and health across about 13 coding-agent formats, with CI gates and, since v0.11.0 (2026-12-13), per-event multi-model accounting with machine-readable pricing coverage.
- [Agenttrail](agenttrail/index.md) - the local observability map that shows which components, files, and tasks each Claude Code or Codex session touches, drawn from a PLAN.md file, git, and local logs, in the browser or beside agents in Herdr.
- [ax](ax/index.md) - the local agent-experience graph that ingests six harnesses' sessions, skills, git history, and GitHub PRs into an embedded DuckDB graph, with recall, per-branch cost, skill scoring, cost routing, and a retro improve loop, 121 stars.
- [cass](cass/index.md) - the Rust TUI and CLI that indexes and searches session history from more than 30 coding agents into one timeline, with lexical, semantic, and hybrid search and robot/JSON output for agents.
- [ccusage](ccusage/index.md) - the zero-install CLI that turns twenty coding agents' local usage files into daily-to-session cost reports, the incumbent every tool here benchmarks against.
- [Claude Code Agent Monitor](claude-code-agent-monitor/index.md) - the local live control room over Claude Code, Cursor, and Codex sessions, native hooks plus transcript discovery, with cost tracking, config inspection, and launch-and-resume control, 1,072 stars.
- [claude-devtools](claude-devtools/index.md) - the local desktop DevTools that reconstruct Claude Code sessions from ~/.claude logs, with per-turn token attribution across seven context categories, tool-call inspection, and subagent trees.
- [claude-replay](claude-replay/index.md) - the zero-dependency CLI compiling sessions from seven harnesses into one self-contained interactive HTML replay with speed control, diffs, and secret redaction, the category's first shareable-artifact output, 844 stars.
- [ClawTrace](clawtrace/index.md) - the hosted tracing and cost-attribution platform for OpenClaw runs, with full-payload traces and an AI analyst named Tracy, billed in credits.
- [CodeBurn](codeburn/index.md) - the local desktop app and CLI that cuts AI coding spend by task, branch, and project, with plan-quota tracking, config optimization, and session spend guards.
- [CodexMonitor](codexmonitor/index.md) - the dormant MIT Tauri command center for Codex, streaming threads and approvals over the app-server protocol with account usage metering and git and GitHub panels, 4,348 stars.
- [Coucou](coucou/index.md) - the notch companion with iPhone and Android apps watching eleven agents live, answering Claude Code and Codex permission requests from the notch, the Lock Screen, or a linked Android phone.
- [ctx](ctx/index.md) - local search over the sessions agents already recorded, with blame attribution from any line of code back to its transcript.
- [git-ai](git-ai/index.md) - the git-layer provenance recorder that links every line of AI code to the agent, model, and prompt that wrote it, stored in Git Notes so attribution survives every rebase, now part of OpenAI's Codex team, 2,829 stars.
- [Memex](memex/index.md) - the Rust CLI that indexes multi-harness session transcripts locally with BM25 or embeddings, redacts secrets at index time and on egress, and resumes the session you find.
- [NovaFabric](novafabric/index.md) - the Apache-2.0 run-capture CLI that wraps any command into a portable, secret-scanned Run Capsule for five-mode replay, structural diff, lineage, and signed evidence export.
- [OrcaReplay](orcareplay/index.md) - the proxy-based run recorder that captures a coding agent below the harness (model traffic, shell exit codes, file writes, MCP calls), replays the run byte-for-byte offline, and forks it from a checkpoint onto another model, 1,248 stars.
- [Token Monitor](token-monitor/index.md) - the live desktop usage widget across 56 named AI coding tools, with provider-limit tracking, retention archiving, and self-hosted multi-device sync.
- [TokenTracker](tokentracker/index.md) - the local token usage, cost, and limit dashboard over the 52 tools its README detection table lists (the headline still reads 48) with native desktop apps, widgets, and a desktop pet, plus an opt-in hosted sync and leaderboard, 2,305 stars.
- [Tokscale](tokscale/index.md) - the terminal CLI and TUI that reads 68 named agents' local usage stores into one token and cost report, with an opt-in public leaderboard.
- [Traceroot](traceroot/index.md) - the open-core, YC-backed production tracing platform for AI agent runs, with LLM-judge detectors, clustered signals, and a background coding agent whose proposed fixes dataset evals verify, 1,675 stars.

Its members are compared on shared rows in the [Session Analytics Feature Matrix](session-analytics-feature-matrix/index.md).

## Changes

- 2026-08-30 - Added agentsview.
- 2026-09-05 - Added ctx.
- 2026-09-16 - Added agents-observe.
- 2026-09-20 - Added Memex.
- 2026-09-27 - Added Agent Analytics.
- 2026-09-27 - Added AgentTrace.
- 2026-09-27 - Added ClawTrace.
- 2026-10-05 - Added ccusage.
- 2026-10-05 - Added CodeBurn.
- 2026-10-06 - Added claude-devtools.
- 2026-10-06 - Added Token Monitor.
- 2026-10-06 - Added Tokscale.
- 2026-10-07 - Added claude-replay.
- 2026-10-10 - Added Claude Code Agent Monitor.
- 2026-10-10 - Added Coucou.
- 2026-10-11 - Added git-ai.
- 2026-10-16 - Added AgentMeasure.
- 2026-10-23 - Added ax.
- 2026-10-23 - Added CodexMonitor.
- 2026-10-28 - Added Agent-Causality.
- 2026-10-28 - Added NovaFabric.
- 2026-11-29 - Added OrcaReplay.
- 2026-11-29 - Added TokenTracker.
- 2026-12-01 - Added Agent Standup.
- 2026-12-05 - Added abtop.
- 2026-12-05 - Added Agenttrail.
- 2026-12-05 - Added cass.
- 2026-12-05 - Added Agent Flow.
- 2026-12-05 - Added Agent Sessions.
- 2026-12-05 - Added agentacct.
- 2026-12-17 - Added Traceroot.
