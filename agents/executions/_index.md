---
showArticleList: false
title: Executions
created: 2026-09-24
visible: true
status: in progress
tags: [agents, executions]
readability: 3
---

Event-driven agent execution: lifecycle hooks, scheduled and repository-triggered cloud agents, and the canvases and code-first platforms where triggers start agent work.

- [Aeon](aeon/index.md) - the MIT framework (renamed Diel Cloud with v0.2.0) that turns a GitHub repo plus Actions into an unattended cron agent driving eleven harnesses.
- [agents-cron](agents-cron/index.md) - the AGPL-3.0 local scheduler that turns your crontab into isolated prompt-task sessions across Pi, Claude Code, and Codex.
- [Airut](airut/index.md) - the self-hosted gateway that starts sandboxed Claude Code tasks from email and Slack and keeps sessions alive across replies.
- [Centaur](centaur/index.md) - the Paradigm and Tempo platform where a Slack mention or API call starts an isolated Kubernetes sandbox session with credentials injected by a per-sandbox proxy.
- [Claude Code Action](claude-code-action/index.md) - the official Action that runs Claude Code on issues and pull requests, triggered by mentions, labels, and schedules.
- [Claude Code hooks](claude-code-hooks/index.md) - lifecycle triggers that turn the harness into an event-driven system.
- [Claude Code routines](claude-code-routines/index.md) - hosted Claude Code sessions on schedules, API calls, and GitHub events.
- [Codex Action](codex-action/index.md) - the official Action that runs Codex in workflows behind a key-holding proxy with drop-sudo defaults.
- [GitHub Agentic Workflows](github-agentic-workflows/index.md) - markdown-defined automation compiled into hardened Actions runs.
- [GitHub Copilot automations](copilot-automations/index.md) - GitHub's cloud agent on schedules, repository events, and API calls.
- [n8n](n8n/index.md) - the fair-code automation canvas where triggers start workflows and agents.
- [Rivet Agents](rivet-agents/index.md) - the Apache-2.0 actor runtime keeping one durable coding agent per key, woken by cron, connectors, and calls.
- [Run Gemini CLI](run-gemini-cli/index.md) - the official Action and workflow suite that runs Gemini CLI on issues, pull requests, and schedules.
- [Switch](switch/index.md) - the SandboxAQ-backed rooms platform that brings any agent harness into Slack, Teams, Discord, Telegram, and Mattermost channels as shared team rooms.
- [Trigger.dev](trigger-dev/index.md) - the Apache-2.0 code-first platform running TypeScript agent tasks on durable cron, SDK, and batch triggers.

Its members are compared on shared rows in the [Executions Feature Matrix](executions-feature-matrix/index.md).

## Changes

- 2026-08-24 - Added Claude Code hooks.
- 2026-08-24 - Added Copilot automations.
- 2026-08-24 - Added GitHub Agentic Workflows.
- 2026-08-24 - Added n8n.
- 2026-10-06 - Added Claude Code routines.
- 2026-10-08 - Added Aeon.
- 2026-10-10 - Added Trigger.dev.
- 2026-10-11 - Added Airut.
- 2026-10-11 - Added Claude Code Action.
- 2026-10-11 - Added Codex Action.
- 2026-10-11 - Added Run Gemini CLI.
- 2026-10-13 - Added Rivet Agents.
- 2026-11-06 - Added Centaur.
- 2026-11-08 - Added agents-cron.
- 2026-11-19 - Added Switch.
