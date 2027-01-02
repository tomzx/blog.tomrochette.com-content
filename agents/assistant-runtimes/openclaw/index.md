---
title: OpenClaw
created: 2026-08-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, assistant-runtimes, personal-assistants, open-source, self-hosting]
readability: 3
audience_notes: >
  Engineers evaluating a self-hosted personal AI assistant, or anyone who has met the -claw variant family and wants the root profiled.
  Assumes you know what a daemon and a messaging-channel integration are.
---

OpenClaw is the self-hosted personal AI assistant (Node.js, MIT, from the OpenClaw Foundation): one Gateway process on your own device connects model providers, tools, and a few dozen messaging channels, and it is the root the entire -claw variant family reacts to.

**OpenClaw won by being the first assistant you could actually own, and its 2026 saga, Google and Anthropic restricting subscriptions for running it, is the definitive evidence that owning the runtime does not mean owning the model access; the whole variant family exists to shrink what you must trust.**

## What it is

OpenClaw is the OpenClaw Foundation's MIT-licensed, self-hosted personal AI assistant and the root of the whole -claw variant family.
One Gateway process on your own device serves a single operator, connecting model providers, tools, and messaging channels such as WhatsApp, Telegram, Slack, Discord, Signal, and iMessage, with a control UI, a CLI, and companion apps on top.
Channel access is pairing-based by default, and tools run on the host unless you configure sandboxing.

## Status

**Active.**
Released v2026.12.26 on 2027-01-01, with 10,153 open issues and pull requests (6,355 of them issues) as of 2027-01-01.
Latest release v2026.12.26, published 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=openclaw/openclaw&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=openclaw/openclaw&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=openclaw/openclaw&type=date&legend=top-left" />
</picture>

## Strengths

- The Gateway architecture is the reference design every variant either copies or shrinks: one local control plane, many channels, pluggable providers.
- Channel breadth is unmatched, including Signal and iMessage paths the lighter tools still lack.
- An enormous ecosystem (skills, companion apps, clawsweeper triage robots, medical-skills libraries) that no variant approaches.
- Single-operator framing keeps the threat model explicit compared with multi-user platforms.

## Cautions

- Scale: the nanoclaw author's audit calls it nearly half a million lines, 53 config files, and 70+ dependencies, which is exactly the trust surface its variants reject.
- Tools run on the host by default; read the sandboxing guide before connecting anyone else.
- The provider saga shows subscription terms can be withdrawn from a popular open-source runtime at any time, budget for API keys, not just subscriptions.
- 9,500-odd open issues as of 2026-11-29 means the tracker is a weather report, not a queue.

## Pricing

Free and open source under MIT (OpenClaw Foundation).
No paid tier; you pay your model providers, and which providers will serve it is itself a moving question per the saga above.

## Compared to

- [NanoClaw](../nanoclaw/index.md): the auditable containerized rewrite; choose it when OpenClaw's size is the problem.
- [ZeroClaw](../zeroclaw/index.md): the Rust single binary; choose it when a Node process is the problem.
- [PicoClaw](../picoclaw/index.md): the Go firmware-grade build; choose it when the assistant should live on a $10 board.
- [Paperclip](../../control-planes/paperclip/index.md): not a variant but a manager; it hires OpenClaw instances as employees.

## Bottom line

**Recommended as the default if you want the ecosystem and accept the operational weight and the provider politics.**
Not for minimal-machine deployments or anyone unwilling to audit what they are giving full access to their life.
The disagreeable claim I will defend: the restrictions saga, not the code, is OpenClaw's real product lesson, and every engineer running agents on borrowed subscriptions learned it from OpenClaw's scars.

## Changes

- 2026-08-27 - Created as the root anchor of the four OpenClaw-variant notes, recording the Gateway architecture and the provider-restriction saga.
- 2026-09-02 - Recorded the 2.0 release (v2026.8.1, 933 contributors), the project's largest.
- 2026-09-06 - Added the v2026.9.2 Swarm default-on sentence and the releases reference.
- 2026-09-10 - Recorded the v2026.6.35 patch to the June line, released while no v2026.9.4 existed.
- 2026-09-18 - Recorded the v2026.7.33 patch to the July line, released 2026-09-18, extending the old-line patch pattern.
- 2026-09-20 - Recorded v2026.9.5 (released 2026-09-19), the fifth September-line release in the watch window, with refreshed adoption numbers.
- 2026-09-22 - Recorded the v2026.7.35 July-line patch (released 2026-09-21), the completed Trail of Bits audit announced 2026-09-21 (23 confirmed vulnerabilities, all repaired, shipped in v2026.8.1 and v2026.7.33), and refreshed adoption numbers.
- 2026-09-24 - Recorded v2026.9.6 (released 2026-09-23, macOS build rebuilt and notarized 2026-09-24), the sixth September-line release in the watch window, with refreshed adoption numbers.
- 2026-09-29 - Recorded v2026.8.33 (2026-09-29), the first gateway-only extended-stable release (the project's stated LTS equivalent: end-of-August state plus critical security, reliability, and new-model fixes), with refreshed adoption numbers.
- 2026-10-02 - Recorded v2026.9.7 (released 2026-09-30, 518 direct commits, 334 contributors), now the current latest, and the second extended-stable patch v2026.8.34 (released 2026-10-02), with refreshed adoption numbers.
- 2026-10-03 - Recorded v2026.9.8 (released 2026-10-03, 58 commits, 43 pull requests, 21 contributors), now the current latest, and the third extended-stable patch v2026.8.35 (released the same day), with refreshed adoption numbers.
- 2026-10-04 - Corrected the v2026.8.35 release date to 2026-10-02 per the releases API (it shipped the same day as v2026.8.34, not alongside v2026.9.8), and refreshed adoption numbers.
- 2026-10-06 - Recorded v2026.10.1-beta.1 (2026-10-05), the October line's first tag, a prerelease while stable stays v2026.9.8, with refreshed adoption numbers.
- 2026-10-07 - Added the openclaw/openclaw star history chart to the Status section.
- 2026-10-10 - Recorded v2026.9.9 (released 2026-10-08), now the current latest stable, and the October line's second prerelease v2026.10.1-beta.2 (2026-10-08), with refreshed adoption numbers.
- 2026-10-11 - Recorded v2026.10.1 (2026-10-10), the October line going stable and now the current latest, with refreshed adoption numbers.
- 2026-10-13 - Recorded v2026.10.2 (2026-10-12), now the current latest stable, with the next line opening as v2026.10.5 prereleases, and refreshed adoption numbers.
- 2026-10-14 - Recorded v2026.10.3 (2026-10-13, 90 commits, 79 pull requests, 99 contributors) taking the latest-stable spot, with the v2026.10.5 prerelease line at beta.3, and refreshed adoption numbers.
- 2026-10-16 - Recorded v2026.10.4 (2026-10-16) taking the latest-stable spot, with the v2026.10.5 prerelease line at beta.4, a v2026.9.33 September-line patch, and the v2026.10.10 line opening at beta.1 (the three on 2026-10-15), and refreshed adoption numbers.
- 2026-10-19 - Recorded v2026.10.5 (2026-10-18) going stable after its four betas, with the v2026.10.10 line open at prerelease, and refreshed adoption numbers.
- 2026-10-23 - Recorded v2026.10.6 (2026-10-22), the patched-Node-runtime release responding to the compromised-certificate October 2026 Node.js security releases, with the v2026.10.10 line at beta.3 and the mass issue close (541 on 2026-10-22) behind the open count falling to 8,856, with refreshed adoption numbers.
- 2026-10-25 - Recorded v2026.10.7 (2026-10-24, replay-safe session recovery and Gemini 4 Argon support) taking the latest-stable spot beside the v2026.9.34 extended-stable gateway patch, with the open count falling again to 7,814, and refreshed adoption numbers.
- 2026-10-28 - Recorded v2026.10.8 (2026-10-27, the update-integrity train: Doctor failures restart the Gateway, orphaned maintenance workers no longer block commands, updates survive ACL filesystems and pnpm layouts) taking the latest-stable spot beside the v2026.9.35 September-line patch, with the v2026.10.10 line at beta.4, and refreshed adoption numbers.
- 2026-10-30 - Recorded v2026.10.9 (2026-10-29, the security-dependency and recovery train) taking the latest-stable spot beside the v2026.9.36 September-line extended-stable patch, with the v2026.10.10 line at beta.5, and refreshed adoption numbers.
- 2026-11-03 - Recorded v2026.10.10 (2026-11-03, the durability-and-surface train: redacted backups over PostgreSQL exports and plugin credentials, the Node compatibility window restored, Gateway streaming stall fixes, subagent-continuation reliability, first-class cloud and desktop session moves, and a rebuilt Control UI) taking the latest-stable spot, with refreshed adoption numbers.
- 2026-11-07 - Recorded v2026.11.1 (2026-11-05, the recovery-and-reliability train: Mac config saves no longer overwrite secrets, Tailscale-exposure off keeps Gateway auth, Telegram, Discord, and webhook reply reliability, oversized turns retaining history, and updater-crash recovery) taking the latest-stable spot, with the line after next already open at v2026.11.5-beta.1 (2026-11-04), and refreshed adoption numbers.
- 2026-11-11 - Recorded v2026.11.2 (2026-11-08, 166 commits, 113 pull requests, 64 contributors) and v2026.11.3 (2026-11-10, private task results kept out of streamed replies, reliable child-task handoffs after cancellations, unanswered tool failures reported instead of silent turn success) taking the latest-stable spot beside the v2026.9.37 September-line extended-stable patch (2026-11-10), with the v2026.11.5 beta line still open, and refreshed adoption numbers.
- 2026-11-13 - Recorded the v2026.11.5 beta line advancing to beta.2 (2026-11-12), with refreshed adoption numbers.
- 2026-11-15 - Recorded the v2026.11.5 beta line advancing to beta.3 (2026-11-15), with refreshed adoption numbers.
- 2026-11-18 - Recorded v2026.11.4 (2026-11-16, 220 commits, 125 pull requests, 90 contributors) and v2026.11.5 (2026-11-17, restart-safe conversations, failed-update rollback, Telegram widgets) taking the latest-stable spot, with v2026.10.33 (2026-11-18), the first October-line extended-stable gateway patch, released beside them, and refreshed adoption numbers.
- 2026-11-20 - Recorded v2026.11.6 (2026-11-19, 386 pull requests from 157 contributors, a bug-fix and quality-of-life patch train) taking the latest-stable spot, with the line after next opening as v2026.11.10-beta.1 the same day (ClawHub-sourced agent templates, OpenClaw ID node tunneling, browser handoff), and refreshed adoption numbers.
- 2026-11-24 - Recorded v2026.11.7 (2026-11-23, 390 pull-request entries from 135 credited GitHub accounts: conversation recovery across Gateway restarts, owner-conversation repair for failed automations, updates finishing through schema changes, a responsive Gateway during slow filesystem work, short-code browser pairing, and current ChatGPT subscription catalogs, with three breaking plugin SDK changes) taking the latest-stable spot, with the v2026.11.10 line advancing to beta.2 the same day (interrupted-update recovery, preserved subagent results, first chat accepted while model catalogs load, plugin side questions, 1 MiB webhook bodies), and refreshed adoption numbers.
- 2026-11-24 - Repaired the Status release chain to carry v2026.11.5-beta.2 (2026-11-12), which the 2026-11-13 bullet records but the chain had skipped.
- 2026-11-26 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, the docs site and its release-note pages, the changelog files on main, both openclaw.ai blog posts, the three HN threads), recorded v2026.11.8 (2026-11-24, 314 commits, 210 pull requests, 86 contributors, its highlights opening with setup-and-deployment fixes), v2026.11.9 (2026-11-25, a prompt-cache and provider-session patch), v2026.11.10-beta.3 (2026-11-24), v2026.11.10 going stable (2026-11-25, 8,309 commits, 7,671 pull requests, 349 contributors) and v2026.10.34 (2026-11-26, the second October-line extended-stable gateway patch), with refreshed adoption numbers.
- 2026-11-29 - Recorded v2026.11.11 and v2026.11.12 (both 2026-11-29, the latest-stable spot now on v2026.11.12: live chats keeping their place when a second message arrives mid-work, reused Codex workers answering each turn, Matrix's first encrypted message after a Gateway restart, and update health checks behind Tailscale) and the December line opening at v2026.12.1-beta.1 (2026-11-28: prepared releases and a resident launcher for Git installs, compaction reusing the warm prompt cache, automatic compaction at 85 percent of the window), with refreshed issue counts.
- 2026-12-01 - Recorded v2026.11.13 (2026-12-01, the latest-stable spot per the releases/latest endpoint: a reliability patch across models, updates, messaging, and the Web UI that also resolves issues in automations, plugins, memory, native apps, and security, 511 pull requests and 54 contributors) and the December line's v2026.12.1-beta.2 and beta.3 (2026-11-29 and 2026-11-30: allowlisted sender mailboxes on email triggers, oversized tool-result recovery, compaction of long chats, webhook deliveries during crash-loop safe mode, and Claude forks' compaction isolation), with refreshed issue counts.
- 2026-12-04 - Recorded v2026.12.1-beta.4 (2026-12-02), v2026.12.1 (2026-12-02, 3,184 pull requests, 280 direct commits, and 180 contributors: faster multi-step tasks that combine several actions per step under the approvals and permissions in place), and v2026.12.2 (2026-12-03, 65 pull requests, 43 direct commits, and 38 contributors: a reliability patch across updates, long chats, memory, and model sign-ins, with wider Gemini, MiniMax, Z.AI, and Antigravity support), the latest-stable spot on v2026.12.2 per the releases/latest endpoint, with refreshed issue counts.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched live (the repo and releases APIs re-read through the authenticated API after an anonymous 403, the changelog files on main, the docs site, the two OpenClaw blog posts, and the three Hacker News threads, their point counts confirmed), recorded v2026.12.3 (2026-12-05, 258 pull requests: plugin install safety, messaging access rules, model fallback without duplicate commands, stop targeting the running turn, ACP history recovery, and Slack and Feishu thread continuity) and v2026.12.6-beta.1 (2026-12-05: session sharing by invite, a redesigned iPhone chat, inbox notifications through chat apps or Web Push, and Gemini 4 for Talk), v2026.12.3 confirmed the latest stable per the releases/latest endpoint, with the open issue count refreshed.
- 2026-12-08 - Recorded v2026.12.4 (2026-12-07, the latest-stable spot per the releases/latest endpoint: 204 commits, 167 pull requests, and 46 contributors, a patch for chats, updates, model connections, and scheduled work, led by interrupted work in a shared chat no longer resuming with the owner's permissions once someone else has joined and model permissions applied to Talk, transcription, and media generation) and v2026.12.6-beta.2 and beta.3 (2026-12-08: acknowledged follow-ups and child-agent results preserved across a restart, partial Ollama replies kept when interrupted, and installs verifying the requested commit), and the October line's v2026.10.35 extended-stable gateway patch (2026-12-06), with the open issue count refreshed.
- 2026-12-09 - Recorded v2026.12.5 (2026-12-08: the Gateway serving its last usable certificate through renewals, tool permissions following the session, WhatsApp conversation and sender limits) and v2026.12.6 (2026-12-09, the latest-stable spot per the releases/latest endpoint: 5,134 commits, 3,422 pull requests, 217 contributors, another stability round), with the open issue count refreshed.
- 2026-12-10 - Recorded v2026.12.7 (2026-12-09, the latest-stable spot per the releases/latest endpoint: 209 commits, 178 pull requests, 50 contributors, a reliability patch across updates, messaging, models, and automations with Google AI Ultra and Gemini subscription-experience fixes) and the v2026.12.9-beta.2 prerelease published above it the same day, with the open issue count refreshed.
- 2026-12-11 - Recorded v2026.12.8 (2026-12-10, the latest-stable spot per the releases/latest endpoint: 150 commits, 115 pull requests, 37 contributors) with the v2026.12.9 line's beta.3 above it (2026-12-10) and beta.1's publish date reading 2026-12-11, with the open issue count refreshed.
- 2026-12-12 - Recorded v2026.12.9 (2026-12-11) and v2026.12.10 (2026-12-12, the latest-stable spot per the releases/latest endpoint: the GPT-6.3 Astra round, with the bundled Codex runtime recognizing Astra on a ChatGPT subscription, persistent `/think` reasoning carrying one 24-hour deadline across tool calls, and a 272K context window switchable to 1M with XHigh and Max reasoning) with the v2026.12.12-beta.1 prerelease published about an hour before it the same day, and refreshed the open issue count.
- 2026-12-13 - Recorded the v2026.12.12-beta.2 prerelease (published 2026-12-12, above v2026.12.10 on the releases list) and refreshed the open issue count.
- 2026-12-14 - Recorded v2026.12.11 (2026-12-14, the latest-stable spot per the releases/latest endpoint: group tool and media permissions following the requester for the current turn including WhatsApp and Discord voice-note delivery, gateway restarts and interrupted deliveries preserving working chats and recovering acknowledged follow-ups and partially confirmed replies, and ACP editor chats showing questions and answers) beside the v2026.11.33 November-line extended-stable gateway patch (2026-12-14) and the v2026.12.12-beta.3 prerelease (2026-12-14), with the open issue count refreshed.
- 2026-12-15 - Moved the v2026.12.11, v2026.11.33, and v2026.12.12-beta.3 entries the 2026-12-14 pass left in Changes into the Status chain (the chain-drift pattern the work list's release flag caught), and refreshed the open issue count (v2026.12.11 confirmed still the latest-stable read per the releases/latest endpoint).
- 2026-12-16 - Recorded v2026.12.12 taking the latest-stable spot (2026-12-15, 2,017 commits and 1,278 pull requests from 200 contributors: multi-agent task splits waiting for every helper before the final answer, missing or duplicated results fixed, and automatic long-chat summaries for resumed agents), with the open issue count refreshed.
- 2026-12-17 - Recorded v2026.12.13 (2026-12-16, 162 commits and 121 pull requests from 49 contributors) and v2026.12.14 taking the latest-stable spot (2026-12-17 per the releases/latest endpoint: session deletion removing the exact selected key even among case-differing sessions, and an unavailable saved runtime named at model change instead of a silent switch), with the v2026.12.15 beta line at beta.3 riding above the stable and the open issue count refreshed.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched live (repo, README, and releases APIs, the docs site, the changelog files on main, both openclaw.ai blog posts, and the three HN threads with their point counts confirmed at 1,099, 1,349, and 514), recorded v2026.12.15 taking the latest-stable spot (2026-12-18 per the releases/latest endpoint: iPhone Side Chat, mid-turn ACP corrections, and local-model downloads from the Settings models page) with the v2026.12.18-beta.1 prerelease above it, and refreshed the open issue count.
- 2026-12-19 - Recorded v2026.12.16 taking the latest-stable spot (2026-12-19 per the releases/latest endpoint: Gemini Helium and NemoChonk Nano and Flash selectable across supported providers, scheduled agents skipping automatic retries when a failed or interrupted run may already have made changes, long chats keeping requests and matching late results to the right tool calls after compaction, and finished work recognized after a Gateway restart) with the v2026.12.18-beta.2 prerelease above it, and refreshed the open issue count and the last push date.
- 2026-12-20 - Refreshed the open issue count and the last push date (v2026.12.16 still the latest stable).
- 2026-12-23 - Recorded v2026.12.18 taking the latest-stable spot (2026-12-22 per the releases/latest endpoint: Claude Opus 5.6 and Sonnet 5.6 in the built-in shortcuts, rebuilt `/btw` and `/side` side questions that read files and the saved conversation while the main task continues, recurring-automation improvement suggestions, and a Knowledge switch preserving memories), with the open issue count refreshed.
- 2026-12-28 - Rotation repair: v2026.12.19 (2026-12-23), v2026.12.20 (2026-12-24), and v2026.12.21 (2026-12-25) had moved into the Status chain without Changes bullets and are recorded here, and v2026.12.22 took the latest-stable spot on 2026-12-28 per the releases/latest endpoint (long chats keeping their first message when summarized with forks preserving the rewritten history, Codex chats continuing after a thread goes missing, paired-device chats keeping their files across interrupted updates, and running subagents resuming and delivering after a Gateway restart), with the open issue count refreshed.
- 2026-12-29 - Recorded v2026.12.23 taking the latest-stable spot (published 2026-12-29 per the releases/latest endpoint, 209 commits, 183 pull requests, 69 contributors, with the v2026.12.24 line's beta.2 and beta.3 prereleases of 2026-12-28 sitting above it on the releases list), with the open issue count refreshed.
- 2026-12-30 - Recorded v2026.11.35, the November line's extended-stable gateway patch published 2026-12-28, beside the v2026.12.23 stable and the v2026.12.24 beta pair on the releases list, with the open issue count refreshed.
- 2027-01-01 - Recorded v2026.12.26 taking the latest-stable spot (106 commits, 98 pull requests, 73 contributors), with the open issue count refreshed.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install commands; the facts and the references that still ground claims are unchanged.

## See also

- [NanoClaw](../nanoclaw/index.md) - the audit-first variant
- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the family compared
- [Read the Commits, Not the Manual](../../../learnings-from-openclaw/index.md) - what maintaining at this scale takes
- [Paperclip](../../control-planes/paperclip/index.md) - the control plane that employs assistants like this

## References

- https://github.com/openclaw/openclaw - README: Gateway model, channels, security posture, install
- https://api.github.com/repos/openclaw/openclaw - issues, and dates as of 2026-10-10
- https://api.github.com/repos/openclaw/openclaw/releases - the release history through v2026.12.26 (published 2027-01-01), the latest stable
- https://docs.openclaw.ai - official documentation
- https://news.ycombinator.com/item?id=47633396 - Anthropic subscription restriction thread (1,099 points)
- https://news.ycombinator.com/item?id=47963204 - commits-mentioning-OpenClaw refusals (1,349 points)
- https://news.ycombinator.com/item?id=47628608 - the privilege-escalation report (514 points)
