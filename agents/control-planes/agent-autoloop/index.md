---
title: Agent Autoloop
created: 2026-12-05
updated: 2026-12-22
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, control-planes, scheduling, approvals, event-sourcing, cli-agents, open-source]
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

Active and four weeks old: 7,142 stars and 1,310 forks as of 2026-12-05, 48 contributors over 320 commits with the maker at 179, created 2026-11-03, main's newest commit 2026-12-22 (the v1.14.1 release content), after the 2026-12-21 v1.14.0 release content, after the 2026-12-20 v1.13.6 release content (#591 through #594), after the 2026-12-18 v1.13.5 release content (#578 through #585), after the 2026-12-17 v1.13.4 release content (#536 through #577), after the 2026-12-16 wave (super-layer events locatable and manually resumable with no ready-made resume command, the re-send left to the original source, #531 and #532, a cached native Windows Job Object supervisor, #526, stopped retries with unreported usage counted, #530, and protocol started-fields counted in Unicode code points, #529), and v1.13.5 (2026-12-18, a fix-and-flow train: `GET /v1/runs` now pages finished runs across all rules newest first without a rule parameter so reading history no longer rebuilds the whole state per page, multi-repository delivery polling that rotates across repositories so one backlog cannot block the rest, `answer` and `resolve` card ids and option numbers accepted only as displayed decimal integers so `1e0` or `0x10` no longer count as a decision, a webhook answering 400 for a signed body that is not JSON, and an MCP request id not re-executed while unanswered) of 58 releases since v1.0.0 (2026-11-03), with v1.14.1 (2026-12-22, a validation-tightening train: the state todo review no longer listing an item already past its review time, nonexistent calendar dates in a pause's end and a catch-up's start rejected with 400, an out-of-range before= id rejected, and channel-reported card delivery versions required positive integers) and v1.14.0 (2026-12-21, a card's resolution reason measured in characters and capped at 1,000, matching receipts and the protocol, beside the doctor naming undelivered cards and test fixes) and v1.13.6 (2026-12-20, a fix-only train: a receipt rewritten when a corrected one follows it in the same reply re-requested in the original session with the superseded draft left unexecuted (#592), failed delivery on a usage-limited round carrying the recovery time so the hub waits out the limit and hands written-fallback work over immediately (#593), a restore that fails partway rolling back the files it had already installed (#591), and the Feishu question-card input title stating that picking an option drops the typed text (#594)), with v1.13.4 (2026-12-17, a fix-only train: multi-year schedules such as a leap day on a given weekday no longer recording their next run as 1970 after firing (#536), card links accepting only canonical option numbers so an empty or exotic value stops selecting the first option (#576), matters whose names carry colons no longer sharing one card with the second question silently dropped (#568), a stale per-repository merge lock reclaimed by one waiter at a time with a holder removing only its own lock so two deliveries cannot merge at once (#566), and install, CLI, and ACP fixes, with protocol and rule formats unchanged) after v1.13.3 (2026-12-16, two result-loss fixes: a proxy answering 200 with a body that is not the hub's response, a maintenance page or an empty body, no longer counts as delivered so the local record survives for re-submission with only an explicit hub refusal dropping it (#558, #538), and a receipt over the hub's 1 MiB intake now has the receiver ask the Agent in the original session to send fewer events or a shorter `detail` instead of being rejected and dropped (#563), beside receipt rewrites keeping the original conclusions with a card reminder when one is missed (#550), worker self-exits counted by their real exit code (#553), and no catch-up run when a scheduled rule is deleted or switched to events-only and added back (#562)), after v1.13.2 (2026-12-16, shipping the 2026-12-15 wave: chain-depth-blocked events surfaced in status and why with the hub status API gaining a `blocked` field old clients can ignore (#531, #532), a cached native Windows Job Object supervisor running each round and stopping the agent and its children with it (#526, #527), stopped retries with unreported usage counted in the cost lines (#530), and started-field session ids capped in Unicode code points (#529), with protocol and rule formats unchanged), after v1.13.1 (2026-12-15, `init --command` agents named by a relative path written into the rules as full paths so they still start once the rule runs in its own working folder, beside why-timeline and status-count tests), after v1.13.0 (2026-12-14, a fix-only train: exactly one hub left running when several `up` rounds start at once with a crashed round's takeover claim cleared after a minute, a manual pass through a usage limit sending the queued work with the earliest-reset fallback while it keeps its own session, Codex usage-reset parsing fixes, GitHub review events carrying the reviewer's own text and link, and delivery-plugin rerun and notification fixes, with protocol and rule formats unchanged), after v1.12.5 (2026-12-13, update-completion notices for manually started hubs and stopped-round summaries in status and runs) and v1.12.4 (2026-12-11, the delivery plugin's handback grace: a returned change waits half an hour for its delivering agent to re-take it before one owner notification carrying the change's title and the return reason, with closed-and-unmerged deliveries no longer notified and merged-but-publish-failed returns still notified), v1.12.3 (2026-12-10, install and update scripts recognizing SSH and no-.git clone URLs as official so release-following keeps working, beside a delivery-plugin fix that stops re-requesting reruns for checks that failed only while waiting), with v1.12.1 (2026-12-08, the kernel reading a Codex usage-limit error's recovery time and holding that agent's dispatch until it passes, one notification card instead of hourly failed rounds) and v1.12.2 (2026-12-09, an agent in rules.json able to name fallback agents that take its work while it is limited, each fallback running with its own permissions, model, and program) shipping limit-aware dispatch after v1.12.0 (2026-12-07).
Issues read 2 open with 7 open pull requests as of 2026-12-22 by the search API (0 open with no open pull requests on 2026-12-18, 1 open with 3 open pull requests on 2026-12-17, 1 open with 3 open pull requests on 2026-12-15, 1 open with 2 on 2026-12-14, 0 open with 1 open pull request on 2026-12-11; the 2026-12-07 read carried 0 issues with 5 open pull requests).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=KKKKhazix/agent-autoloop&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=KKKKhazix/agent-autoloop&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=KKKKhazix/agent-autoloop&type=date&legend=top-left" />
</picture>

**The independent footprint is thin and Chinese-language: a Hacker News search returns no story on the name (the hits are unrelated projects that share the word autoloop), and what exists is the maker's own launch post, reposts of it, and one descriptive third-party write-up.**
The maker announced it in a long post on X and in a WeChat public-account article, which an AI news aggregator reposted on 2026-11-04.
A Tencent Cloud Developer Community article by code4it (2026-11-19) summarizes the launch post, credits it with 396,000 views and 5,902 saves, and records 208 stars on the first day.
A Zhihu weekly roundup counted 3,344 stars in three days (read through a search extract; the page answers 403 to scripted fetches).
I read 7,142 stars in four weeks beside zero Hacker News stories as a maker-audience launch rather than community discussion, and I found no skeptical evaluation.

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
- https://api.github.com/repos/KKKKhazix/agent-autoloop - stars, forks, license, creation and push dates as of 2026-12-05
- https://api.github.com/search/issues?q=repo%3AKKKKhazix%2Fagent-autoloop%20type%3Aissue%20state%3Aopen - the 1 open issue of 2026-12-05, read through the issues-only search
- https://github.com/KKKKhazix/agent-autoloop/releases - v1.0.0 (2026-11-03) through v1.12.0 (2026-12-07), with the v1.11.0 and v1.12.0 delivery-review changes
- https://api.github.com/repos/KKKKhazix/agent-autoloop/contributors - 48 contributors and the maker's 179 of 320 commits as of 2026-12-05
- https://hn.algolia.com/api/v1/search?query=agent-autoloop&tags=story - the zero-story community-footprint check as of 2026-12-05
- https://x.com/Khazix0918/status/2117776745688646139 - the maker's launch post on X
- https://upgrade.xiaoheiwan.com/aihot/y0cgwl79wbih8c50svgmit93j - the 2026-11-04 aggregator repost of the maker's WeChat article
- https://developer.cloud.tencent.com/article/2787980 - the independent Tencent Cloud Developer Community write-up by code4it (2026-11-19) with the first-day stars and the launch post's view count
- https://zhuanlan.zhihu.com/p/2102032403229364805 - a third-party weekly roundup recording 3,344 stars in three days (403 to this run's fetch, read through a search extract) <!-- preflight-allow: https://zhuanlan.zhihu.com/p/2102032403229364805 -->
