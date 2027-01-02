---
title: Agent Autoloop
created: 2026-12-05
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, control-planes, scheduling, approvals, event-sourcing, cli-agents, open-source, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who already run a coding-agent CLI such as Claude Code or Codex on their own machine and want it to pick up scheduled or event-triggered work without a babysitter.
  Assumes you know what a cron expression, a webhook, and an append-only log are; the documentation beyond the two READMEs is in Chinese.
---

Agent Autoloop (KKKKhazix/agent-autoloop) is an MIT-licensed TypeScript kernel with zero runtime dependencies that runs on one Windows, macOS, or Linux machine, turns cron schedules and webhook events into work for the coding-agent CLIs already installed there, and exits after every round while a person answers an approval card on Feishu, DingTalk, WeCom, Slack, Discord, or the desktop.

**Its guarantees split in two: the dispatch boundary is kernel-enforced (untrusted events cannot choose the agent, the directory, or the access level, and an agent-returned chain stops at 8 hops), while the approval gate depends on the agent choosing to ask, since nothing intercepts a tool call.**

## What it is

A single Node 24+ install (an `install.sh` script or a PowerShell one-liner) with no cloud server and no inbound port, configured by one `~/.agent-autoloop/rules.json` file where each rule says what wakes it (a cron expression or a source and event types), which agent handles it, in which directory, and with which prompt or skill.
The event sources, agents, notification channels, and the delivery pipeline are plugins: GitHub and GitLab webhooks, an HTTP interface, and an issue-polling script on the source side; Claude Code, Codex, ACP, DeepSeek Harness, ZCode, and a generic command plugin on the agent side; desktop notifications by default and Feishu plus webhook templates for DingTalk, WeCom, Slack, and Discord on the channel side.
The agent contract needs no SDK: the last reply carries the result, and an `agent-autoloop` code block in it can ask a question, post a notice, resolve a card, schedule a later re-check, or emit a new event.
The kernel reads no clock, uses no randomness, and makes no outbound requests; its four mechanisms are zero-cost suspension (the process exits while it waits on you, with the state in the database), event sourcing (all state is computed from an append-only log written with its index in one transaction before the ack), instruction-data separation (external text goes into files marked as material, never into the prompt), and a hop circuit breaker.
It is made by KKKKhazix (the copyright line reads 数字生命卡兹克), documented in Chinese first with an English README.

## Status

**Active.**
Main's newest commit is 2027-01-01 (the strict-resume wave, #692 through #697).
Issues read 1 open with 1 open pull request as of 2027-01-01 by the search API.
Latest release v1.15.1, published 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=KKKKhazix/agent-autoloop&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=KKKKhazix/agent-autoloop&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=KKKKhazix/agent-autoloop&type=date&legend=top-left" />
</picture>

## Strengths

- The dispatch boundary holds without trusting the agent: only `rules.json` chooses the agent, the directory, the skill, and the access level, event-carried `cwd`, `agent`, and `access` fields are rejected, and text from an issue title or body is filed as material instead of spliced into the prompt.
- The hop circuit breaker is kernel-enforced: an agent-returned event can dispatch more agents, the hop count keeps growing across human questions and scheduled follow-ups, the agent cannot reset it, and past 8 hops the kernel records the event, stops dispatching, and sends a notice card.
- Limit-aware dispatch (since v1.12.1): a usage-limited agent's pending work waits out the provider's stated recovery time or routes to a named fallback agent with its own permissions, model, and program (v1.12.2).
- Waiting on a person costs nothing: the process exits and the agent holds no session open, so a three-day silence runs no agent process and spends no tokens, and the answer resumes the same conversation.
- The audit trail answers why: `agent-autoloop why <round>` traces any run's events, rule version, and receipt from the log, and the repository ships the checks behind the claim (a 200,000-step simulation seeded from one number and 1,000 SIGKILL runs).
- Any CLI that takes a prompt and prints a final reply connects in one line, and the built-in plugins already cover Claude Code, Codex, and anything that speaks ACP.
- The delivery plugin respects the pull request it reviews: PR code is never checked out or run at review, and a review status counts only when written on that commit by an account the trusted configuration names.

## Cautions

- The approval gate is cooperative: the agent appends the ask block, a rule-level `askFirst` list (seven categories by default, from deleting data to changing permissions) names what it should ask about first, and no tool call is intercepted; the security notes say plainly that the instruction-data split does not stop all prompt injection because the agent still reads what other people wrote.
- It isolates nothing: the agent runs under your system account in the rule's directory, the `read` level does not hide keys on the machine, generic `command` plugins do not restrict permissions, and the security notes point to a separate account or container for secret isolation.
- A card link is a bearer token: whoever holds it can answer that one card, valid for seven days from its creation.
- The delivery review gate recedes on its own: since v1.11.0 (2026-11-30), two consecutive review rounds with blocking findings no longer wait for the owner, and new commits continue once each blocking finding carries a note.
- The recipes are unproven on live systems: the README says their scripts and receipts were verified only against local HTTP and a fake Feishu CLI, the four webhook channel templates only against a local mock, and the GitLab webhook never against a live GitLab.
- Whole-machine power loss was not tested separately, and the security page scopes its own checks to process crashes and limited scenarios, not a recovery proof or a full audit.
- It is one operator's plane: channel recipients belong to the whole installation and rules cannot pick their own, its MCP entry point records every caller as you, and the security notes ask that private-feedback setups stay off shared channels.
- The performance figures (88.78 ms cold start, 59.94 MB idle, 2,394 persisted writes per second, 1.82 ms dispatch p99) are maker-measured on an Apple M5 Pro, and the README itself notes that state summaries slow as history grows and a format change rebuilds the log (48.2 seconds at 1.1 million entries).
- Model spend runs on the CLI accounts you signed into; the README recommends API keys over personal subscription quotas for high-frequency automation and links the Anthropic and OpenAI pages for that reading.

## Pricing

Free under MIT and self-hosted, with no paid tier and no hosted offering.
Model spend is yours, billed through the CLI accounts you already use, and the project states it is independent of those providers.

## Compared to

- [Mission Control](../mission-control/index.md): Mission Control is a team operations plane with RBAC roles, workspaces, a web UI, and an Aegis reviewer that must approve completion; choose it when several people dispatch and audit, and Agent Autoloop when one operator wants a headless scheduler with approvals on chat.
- [Agent Barn](../agent-barn/index.md): Agent Barn runs chat-coworker agents as pods on your Kubernetes cluster with per-agent keys and cost attribution; choose it for a multi-tenant fleet, and Agent Autoloop for the agents already installed on one laptop or server.
- [Continuous Claude](../../orchestration/continuous-claude/index.md): Continuous Claude is a loop script that runs Claude Code or Codex through commit, pull request, and merge iterations; choose it for one repository's loop, and Agent Autoloop when many rules across event sources need scheduling and a person in the loop.

## Bottom line

**Recommended for a single operator who wants locally installed coding agents to pick up scheduled or event-triggered work on their own machine and stop for a decision on chat without spending tokens while they wait.**
Not for teams that need roles and isolation, anyone who needs tool-call-level enforcement or a sandbox, or a fleet on Kubernetes.

## Changes

- 2026-12-05 - Created from the coordinator handoff (the agent-clients walk routed it here as the alternative to a harnesses seat), profiling the MIT kernel with its dispatch boundary, zero-cost suspension, and hop circuit breaker, with the cooperative approval gate, the missing isolation, and the maker-audience footprint as the critical angles.
- 2026-12-07 - Release train moved through v1.11.6 (2026-12-06: conditional GitHub polling in the delivery plugin, draft pull requests marked ready before review by default, an optional low_risk review policy) to v1.12.0 (2026-12-07: delivery review produces a high, medium, low risk list and no longer approves or rejects, the lead developer answering every high and medium finding with a handling line, ordinary changes settling in one round with no third round); the Status counters refreshed to 44 releases and 0 open issues with 5 open pull requests.
- 2026-12-09 - Volatile refresh: v1.12.1 (2026-12-08) teaches the kernel a usage-limited agent's recovery-time wait and v1.12.2 (2026-12-09) adds fallback-agent dispatch on limits, both governance-material dispatch features; the Status counters refreshed (46 releases, 1 open issue with 1 open pull request).
- 2026-12-11 - Volatile refresh: v1.12.4 (2026-12-11) gives the delivery plugin a handback grace, a returned change waiting half an hour for its delivering agent to re-take it before one owner notification carrying the title and the return reason, with closed-and-unmerged deliveries no longer notified, after the fix-only v1.12.3 (2026-12-10, official-clone recognition in install and update scripts); the Status counters refreshed (48 releases, 0 open issues with 1 open pull request).
- 2026-12-15 - Release train moved to v1.13.1 (2026-12-15), which resolves relative agent paths in `init --command` to full paths in the written rules so an agent still starts once the rule runs in its own working folder (#523), beside why-timeline and status-count tests, with protocol and rule formats unchanged; the first rotation re-verification re-fetched every cited URL, all live or answering their documented walls, and the counters refreshed by type (1 open issue, 3 open pull requests as of 2026-12-15).
- 2026-12-22 - Full rotation re-verification: every cited URL re-fetched and live or answering their documented walls (the READMEs, SECURITY.md, protocol.md, and LICENSE re-read with the 8-hop circuit breaker, the default `edit` access, the cooperative askFirst list's seven categories, and the API-key guidance all unchanged), the release train moved through v1.14.0 (2026-12-21) to v1.14.1 (2026-12-22), both fix-and-validation trains without a governance-surface change, main's newest commit 2026-12-22, and the counters refreshed by type (2 open issues, 7 open pull requests as of 2026-12-22); no drift.
- 2026-12-23 - Volatile refresh: v1.14.2 (2026-12-23) ships another fix-and-validation train without a governance-surface change (the fully-limited rule's manual round waiting out the earliest-recovering fallback, stricter channel-reported card delivery and failure validation, claim ids measured in characters); main's newest commit moved to the v1.14.2 release content and the counters refreshed by type (0 open issues, 16 open pull requests as of 2026-12-23).
- 2026-12-27 - Volatile refresh: v1.14.7 (2026-12-26) ships a governance-surface change, a rule-level doneRequiresReceipt flag making a timed task demand a completion receipt whose absence walks the task's failure-retry and alert flow, beside the delivery plugin choosing a commit's review mode from its trusted-account-declared development source; main's newest commit moved to that release content and the counters refreshed by type (1 open issue, 1 open pull request as of 2026-12-27).
- 2027-01-01 - Volatile refresh: v1.15.1 (2027-01-01) ships a governance-surface change, the opt-in codex-strict resume that stops a job with an explanation instead of starting over in a new session when the original session is busy or its result cannot be confirmed, beside v1.15.0's (2026-12-30) blank-card-key disambiguation and timed-channel re-send rules; main's newest commits are the 2027-01-01 strict-resume wave (#692 through #697); the counters holding by type (1 open issue, 1 open pull request as of 2027-01-01).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star, fork, and contributor figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [Mission Control](../mission-control/index.md) - the team operations plane with the same dispatch-and-approval outline
- [Agent Barn](../agent-barn/index.md) - the fleet plane on Kubernetes, the multi-tenant counterpart
- [Continuous Claude](../../orchestration/continuous-claude/index.md) - the loop runner without a scheduler or approval cards
- [Claude Code](../../harnesses/claude-code/index.md) - the harness it drives first among its built-in agent plugins

## References

- https://github.com/KKKKhazix/agent-autoloop - README: install, rules, the four kernel mechanisms, plugin table, recipes, performance figures, and the compliance note
- https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md - the English README: the headline, the hop circuit breaker, and the API-key guidance as the project translates them
- https://github.com/KKKKhazix/agent-autoloop/blob/main/SECURITY.md - the security boundary: default `edit` access, no tool-call interception, card links, delivery trust rules, and the stated scope limits
- https://github.com/KKKKhazix/agent-autoloop/blob/main/docs/protocol.md - the six principles, the `askFirst` default list, and the three access levels
- https://github.com/KKKKhazix/agent-autoloop/blob/main/LICENSE - the MIT terms and the copyright line
- https://api.github.com/repos/KKKKhazix/agent-autoloop - repository API: creation and push dates, read through 2027-01-01
- https://api.github.com/search/issues?q=repo%3AKKKKhazix%2Fagent-autoloop%20type%3Aissue%20state%3Aopen - the open issue and pull request counts, most recently 1 open issue with 1 open pull request as of 2027-01-01
- https://github.com/KKKKhazix/agent-autoloop/releases - the release list, most recently v1.15.1 (2027-01-01)
