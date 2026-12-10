---
title: "The Agentic Development Environment Landscape"
created: 2026-07-04
updated: 2026-12-10
status: finished
tags: [agent-curated, fully-ai-generated, llm=glm-5.2, llm=glm-5.3-flash, ade, landscape, orchestration, opencode, claude-code, jetbrains, llm=glm-5.4]
readability: 3
audience_notes: >
  Assumes the reader has run at least one terminal coding agent (Claude Code, Codex, OpenCode) and understands why steering several at once is hard.
agent_sessions:
  - ses_0d449baf5ffeVU2igHn5OuXedr
---

The terminal coding agent answered the question of whether an AI can edit a real repository.
The next problem is harder: how do you run several of them, watch what they are doing, and keep them from colliding on the same files.
In the space of roughly a year, **a new product category has condensed around exactly that problem**, picked up a name (the Agentic Development Environment, or ADE), earned its own [GitHub topic](https://github.com/topics/ade), and produced a leaderboard anyone evaluating tools should know about; live product claims below are as of 2026-12-09.

## What an ADE is, and what it is not

An Agentic Development Environment is a layer that sits above swappable coding agents and below your editor.
**The job is not to be a better model; the job is to be a control room.**
A typical ADE runs several CLI agents (Claude Code, Codex, OpenCode, Gemini CLI, and others) in parallel, isolates each one in its own git worktree or container, gives you a single surface to watch and steer them, and then helps you review and merge the results.
It is defined by what it leaves out: it does not replace your editor, and it does not lock you to one model.

The category is easiest to see by contrast.
The agents themselves (Claude Code, Codex, OpenCode, Gemini CLI, Junie) are the things doing the work, and they live in your terminal.
AI code editors like Cursor and Windsurf bundle their own agent into a fork of VS Code, so the model and the shell are one product.
Terminal UIs like Crystal and Crush give the OpenCode lineage a polished TUI but stay single-agent.
An ADE is the fourth thing: a vendor-neutral shell that treats the agents as plug-replaceable and the parallelism as the core feature.

## Why the category exists now

Three things had to be true at once for the ADE to make sense, and they all became true in the same window.
First, there are now several frontier coding agents worth running, and each is better at different things, so a serious session often wants more than one.
Second, git worktrees made it cheap to give each agent its own isolated checkout, which removed the excuse that parallel agents would step on each other.
Third, and most painfully, the supervision bottleneck moved onto the human: once you can spawn a dozen agents, your working memory and decision budget become the limit, not the model.

That last point is the one that turns a convenience into a category.
Running many agents in parallel is only useful if a person can stay effective while doing it, and that requires externalized state, dashboards, escalation thresholds, and isolation, none of which a bare terminal gives you.
**The ADE is the productized answer to the supervision problem: it is the dashboard, the isolation manager, and the review surface rolled into one.**

A second catalyst arrived in late 2025, when JetBrains and Zed published the [Agent Client Protocol (ACP)](https://blog.jetbrains.com/ai/2025/10/jetbrains-zed-open-interoperability-for-ai-coding-agents-in-your-ide/) and opened it as an interoperability standard for coding agents inside IDEs.
A shared protocol makes the "plug-replaceable agents" premise credibly vendor-neutral instead of a marketing claim, and it gave new entrants a contract to target.

## The leaderboard

The category is unusually concentrated for its age.
As of mid-2026 the top of the field was five products, and the gap between the leader and the sixth was large; this piece records that snapshot, while the [Orchestration category](../orchestration/_index.md) tracks the membership as it stands now.

[Paradev](https://github.com/ParadevAI/Paradev) is the renamed Superset (re-read 2026-12-03), and its pitch has outgrown the simplest-in-the-group label I gave it on 2026-11-05.
It now calls itself the open-source workspace for Claude Code, Codex, and any coding agent, gives every task its own worktree, branch, and terminal, and lists macOS and Linux desktop downloads beside a CLI renamed to `paradev`, with `superset` kept as an alias for the old name; it is still an Electron app (its package.json still patches Electron extension packages).
It has also grown past the desktop app, with iOS and Android apps included with Paradev Pro, scheduled and event-triggered automations that need the Pro plan, cloud workspaces that keep running with the laptop closed (Team and Ultra plans), Pages, plugins, and a CLI, MCP server, and skills that let agents drive the whole app.
The one caveat the snapshot missed resolved the other way: the license moved from Elastic License 2.0 to MIT (the repository's LICENSE.md now carries the MIT text), so Paradev is OSI open source now.

[JetBrains Air](https://www.jetbrains.com/air/) is the incumbent's answer, and the one most likely to reshape the field by distribution alone.
JetBrains killed Fleet in late 2025 and replaced it with Air, an agentic development environment [launched as a public preview](https://blog.jetbrains.com/air/2026/03/air-launches-as-public-preview-a-new-wave-of-dev-tooling-built-on-26-years-of-experience/) in March 2026 on macOS, with Windows following in June and Linux still pending.
Air launched as a standalone desktop application and now ships as a plugin inside JetBrains IDEs plus web, CLI, and mobile surfaces, and Junie, JetBrains' own agent, has been folded into it outright.
Its page names Claude Agent and anything connectable via ACP, with Air Gateway bringing terminal agents like Claude Code and Codex in from the terminal.
Its distinguishing bet is code intelligence: because it inherits 26 years of IDE work, you can scope a task by referencing a specific class, method, or commit, and review changes against the whole codebase rather than a bare diff.
It is also closed-source and tied to a JetBrains AI subscription or bring-your-own-key, which is the cleanest point of contrast with the open-source entrants.
**The seam I flagged in the first draft has stayed closed: agent-agnostic coverage through ACP is table stakes on Air's own page, so it is no longer a differentiator anyone can own.**

[Orca](https://github.com/stablyai/orca) is the open-source ADE with the most feature surface and the clearest mobile story.
It runs any CLI agent on macOS, Windows, and Linux, ships an iOS and Android companion app for monitoring agents from your phone, and adds the kind of polish that comes from daily shipping: Ghostty-class terminals, a Design Mode that ships a clicked DOM element straight into an agent prompt, native GitHub and Linear boards, and SSH worktrees for running agents on a remote box.
It is MIT-licensed and YC-backed, it carries the category's largest open-source community (about 91.6k GitHub stars as of 2026-10-13), and it is the reference implementation most people picture when they hear "ADE."

[Paseo](https://github.com/getpaseo/paseo) takes the privacy-first position to its logical end.
It is Apache-2.0 as of this re-read (relicensed from the AGPL-3.0 the snapshot recorded), ships desktop, mobile, web, and CLI clients against a self-hosted daemon, supports Claude Code, Codex, Copilot, OpenCode, Pi, Antigravity, and Muse Code through one interface, and collects no telemetry.
It also ships skills that teach an agent to drive Paseo to orchestrate other agents: a handoff skill for passing work from one agent to another, an advisor skill for a second opinion without delegating the work, and a committee skill that pairs two contrasting agents for root cause analysis and a plan (no loop skill remains in the repository's skills directory as of 2026-12-05).
For a buyer whose first question is "what is this sending home," Paseo is the answer.

[Emdash](https://github.com/generalaction/emdash) is the open-source ADE with the clearest enterprise intent.
It is a YC W26 company, runs multiple agents in parallel with any provider, and leans into integrations that solo-hacker tools tend to skip: Jira, Linear, and containerization as first-class concerns.
As of 2026-11-26 the repository calls itself Emdash Classic, and its page says the open-source desktop app stays available and keeps getting fixes while new development has moved to Emdash 2.0, a cloud product for whole teams in early access, so the open-source half of this line is a maintenance bet now.
It rounds out a top five that now spans open source (Orca, Paseo, Emdash, and Paradev, which relicensed from Elastic License 2.0 to MIT in November) and commercial (Air), which is a healthier mix for such a young category than the snapshot recorded.

## The mid-tier and the long tail

**Below the leaders there is a busy middle, and it is where the next leader is most likely to come from.**
Agent orchestrators built as CLIs and TUIs make up a large share, because the cheapest way to ship an ADE is to not build a GUI at all.
[Agent Orchestrator](../orchestration/agent-orchestrator/index.md) is a Go-daemon desktop kanban that supervises a broad roster of coding CLIs (its README's supported-agents table named 15, from Claude Code and Codex to Cline and Goose, with the full matrix deferred to its setup guides, at the 2026-12-09 read; its About line said 26-plus when the snapshot was written), one worktree and one session per worker with CI and review feedback routed back into the same agent, and it has the reach of a leader without the surface area of one, though it has lived under four organizations in eight months.
[Kandev](https://github.com/kdlbs/kandev) frames the same idea as an AI Kanban plus development environment, multi-provider and self-hostable with no telemetry, a framing that maps cleanly onto a team workflow.
[Pane](https://github.com/greenfield-inc/Pane), [lanes](https://github.com/lanes-sh/app), [Frame](https://github.com/kaanozhan/Frame), [genie](https://github.com/automagik-si/genie), and workstreams each take a slightly different cut of the same problem: terminal-first, mobile-first, spec-driven, or PR-out-the-door.
The middle kept growing: seven notes admitted on 2026-12-05, six to the orchestration category and one to control planes, each take one more cut at the same problem, [TAKT](../orchestration/takt/index.md) as a YAML state machine with review and fix loops in an isolated worktree per task, [Optio](../orchestration/optio/index.md) as a self-hosted platform starting agents from fifteen trigger types in Kubernetes pods or on your own machines, [Clowder AI](../orchestration/clowder-ai/index.md) as a desktop team of named agents under a review gate that forbids self-review, [Antumi](../orchestration/antumi/index.md) as an Apache-2.0 desktop workbench with a team chat, [CCB](../orchestration/claude-codex-bridge/index.md) as an AGPL-3.0 terminal workspace running sixteen CLI agent families with a queue between them, [Continuous Claude](../orchestration/continuous-claude/index.md) as a Bash script looping Claude Code or Codex from commit through pull request to merge, and [Agent Autoloop](../control-planes/agent-autoloop/index.md) as a TypeScript kernel turning cron schedules and webhook events into work for the agent CLIs on one machine.

The long tail is mostly Tauri and Rust experiments (Termote, AKA, codemux, BLXCode), which trade on being lightweight and locally owned, and a handful of IntelliJ-style control surfaces like Athena.
None of these is a leader today, but the category is young enough that any one of them could break out if it found the right wedge, and the two curated lists, [awesome-agent-orchestrators](https://github.com/andyrewlee/awesome-agent-orchestrators) and awesome-multi-agent-orchestrators, are the best place to watch for movement.

## What actually differentiates an ADE

Once you strip the marketing, the differences collapse onto a small number of axes, and a buyer can score any tool against them in an afternoon.

The first axis is agent-agnostic versus agent-native.
Most leaders are agnostic and treat OpenCode, Claude Code, and Codex as interchangeable inputs, which is the right default if you do not want to bet on a model vendor.
OpenChamber takes the opposite bet: it is the OpenCode-native control room, trading breadth for the deepest possible integration with one agent's server, SDK, and skills catalog.
Both positions are defensible; the mistake is pretending to be both.

The second axis is surface coverage.
Desktop support is the minimum expectation; the real arguments are about mobile, web, and remote.
Orca, Paseo, and OpenChamber all treat "start at your desk, check in from your phone" as a first-class story.
Air closed much of that gap between my mid-2026 snapshot and the 2026-10-07 re-check: its site advertises (re-read 2026-10-28) IDE, web, CLI, and mobile surfaces, and repeats that cloud runs are already available to some customers in JetBrains IDEs and the browser with rollout to everyone else over the coming months.
For anyone who wants to steer agents from outside the office, the mobile and tunnel story is not a nice-to-have; it is the feature, and it is no longer open-source-only territory.

The third axis is license and pricing, and it splits the field cleanly.
The open-source tools (Orca, OpenChamber, and Paradev under MIT, Emdash and Paseo under Apache-2.0) cost nothing for your own use and run against your own provider keys.
Air is closed-source and either bundles into a JetBrains AI subscription or takes your own API keys, which is fine for an enterprise buyer and a poor fit for a self-hosting one.
**The license is also a proxy for longevity: in a category this young, an MIT or AGPL codebase is the one that survives a company shutting down.**

The fourth axis is the isolation primitive, and it matters more than people credit.
Worktrees are fast and cheap but assume a local repo; containers sandbox the agent but add setup; cloud execution removes the local machine entirely but adds latency and trust questions.
Every ADE picks one or two of these as primary, and the choice constrains everything else about how the tool feels.

The fifth axis is protocol.
ACP is the only credible interop standard, and a tool built on it can claim vendor-neutrality with a straight face; a tool that talks to each agent through its own SDK can be equally capable but has to maintain N integrations and inherits N sets of breakage.
The question this piece originally asked, whether OpenCode would gain an ACP adapter, resolved: OpenCode ships one ([`opencode acp`](https://opencode.ai/docs/cli/acp/)), so an ACP-speaking control room hosts it next to Claude Code and Codex unchanged.

The sixth axis is code intelligence depth, and it is where Air's IDE lineage shows.
Symbol-aware task scoping (reference a class, not a file path) and whole-codebase review are real productivity gains, and most of the open-source ADEs offer only diff review today.
This is the dimension most likely to be copied next.

## Where OpenChamber sits

**OpenChamber is best understood as the OpenCode-native member of this set, not as an also-ran agnostic ADE.**
It is MIT-licensed, runs across desktop, web, PWA, VS Code, and a mobile story built on tunnels and SSH, and its deepest feature work is exactly where you would expect an OpenCode-native tool to be deepest: branchable chat timelines, worktree sessions, GitHub-native flows, an embedded OpenCode server, and a skills catalog.
Its real weakness is the mirror image of its strength: it does not have an IDE-grade code intelligence layer, so it reviews diffs rather than symbol graphs, and it is one-agent-deep rather than agent-agnostic.

That is a reasonable trade, and probably the right one for a project that wants to be the best control room for one agent rather than an adequate control room for all of them.
The risk is that ACP makes agent-neutrality cheap enough that "agnostic" stops being a differentiator, in which case the agent-native tools have to win on integration depth alone.

## What to watch

Three things will move this category over the next year.
The first is ACP adoption: with OpenCode shipping an adapter and Air accepting ACP agents, the line between agent-native and agent-agnostic blurs fast, and the surviving differentiator is integration depth rather than breadth.
The second is Air's platform and cloud rollout: mobile and web are on the page now, so the remaining questions are Linux desktop and how far cloud runs reach beyond "some customers".
The third is whether the mid-tier consolidates or whether one of Kandev, Pane, agent-os, or agent-orchestrator breaks into the top flight, because the category is small enough that a single breakout reshapes the leaderboard.

The safer prediction is the structural one.
The ADE is not a passing fashion; it is the productized answer to a real bottleneck, and once a developer has run five agents in parallel and felt the supervision cost, the control-room tool stops being optional.
**The open question is only which combination of license, surface, and protocol wins, and the answer to that is not yet decided.**

## Changes

- 2026-07-04 - Drafted as a corpus post in the owner's working tree, never committed.
- 2026-09-27 - Moved into the agents section at the owner's instruction and published: draft and type markers dropped, link depths fixed for the section root, the leaderboard framed as the mid-2026 snapshot it is, and cross-links added to the Orchestration category that tracks the live membership.
- 2026-09-27 - Fixed two malformed See also bullets (stray leading dashes) and re-verified every external link.
- 2026-09-29 - Link check: repointed JetBrains Air to jetbrains.com/air after air.dev began redirecting, followed the agent-orchestrator and Pane repository transfers (Untrivial-ai and greenfield-inc), and cleared the stale 429 notes on the two GitHub topic references (both fetched 200).
- 2026-10-04 - Added the as-of clause to the intro and corrected three stale claims against the re-fetched JetBrains Air and OpenCode pages: Air now lists OpenCode and ACP connectivity among its supported agents (the old seam is closed), Air advertises IDE, web, CLI, and mobile surfaces with cloud runs in rollout (no longer desktop-only), and OpenCode has shipped its ACP adapter, resolving the protocol-axis question.
- 2026-10-06 - Rewrote the Agent Orchestrator line against its new section note: the tool is a Go-daemon desktop kanban supervising 26-plus CLIs, not the tmux-driven runner this snapshot recorded, its repository moved to the OrchestratorInc org (fourth move in eight months), and the line now links the note; the ade-topic reference annotated with this run's 429 and the search-API re-check of Orca's lead.
- 2026-10-07 - Corrected the leaderboard's largest-community claim: the snapshot credited Superset, but Orca has led the open-source field on GitHub stars throughout (about 86.7k against Superset's about 15.0k today), so the superlative moved to Orca's line with a dated count and was dropped from Superset's; every external link re-fetched 200, the Air supported-agents and surface claims re-verified against its live page, and the snapshot framing itself unchanged.
- 2026-10-10 - Re-fetched all 17 URLs: fifteen fetched 200 and the two GitHub topic pages returned 429 on both attempts (recorded here honestly), Air's supported-agent and surface claims re-verified against its live page, Orca's dated count moved to about 88.9k with the largest-community superlative holding (GitHub API, against Superset's about 15.0k), and the Superset reference line's stale largest-community annotation corrected, a leftover from the 2026-10-07 body fix the reference section had missed.
- 2026-10-11 - Re-fetched all 17 URLs, every one 200 this run (the two GitHub topic pages cleared their 2026-10-10 429s), Air's supported-agent and surface claims re-verified against its live page, Orca's dated count moved to about 89.8k with the largest-community superlative holding (GitHub API, against Superset's about 15.1k), and the topic-page and Superset reference annotations re-dated to this run's fetches.
- 2026-10-13 - Re-fetched all 17 URLs, every one 200 this run, Air's supported-agent and surface claims re-verified against its live page, and Orca's dated count moved to about 91.6k with the largest-community superlative holding (GitHub API, against Superset's about 15.1k); the reference annotations re-dated to this run's fetches.
- 2026-10-19 - Rotation re-verification: re-fetched all 17 URLs, fifteen fetched 200 and the two GitHub topic pages returned 429 on both attempts (as on 2026-10-10), and Air's supported-agent, surface, and cloud-run claims re-verified against its live page.
- 2026-10-25 - Rotation re-verification: re-fetched all 17 URLs, every one 200 this run (the two GitHub topic pages cleared their 429 streak), and rewrote Air's leaderboard paragraph against its live page, which now leads with the IDE plugin plus web, CLI, and mobile surfaces instead of a standalone desktop app, names Claude Agent and ACP-connectable agents rather than a fixed roster (Claude Code and Codex arrive through Air Gateway, and Junie has been folded into Air), and repeats the some-customers cloud-run rollout; Orca's dated star count left untouched per the stars exemption.
- 2026-10-28 - Rotation re-verification: re-fetched all 17 URLs, every one 200 this run, and Air's supported-agent, surface, and cloud-run claims re-verified against its live page (Claude Agent and ACP-connectable agents, IDE, web, CLI, and mobile surfaces, Air Gateway for terminal agents, Junie folded in, the some-customers cloud-run rollout unchanged); Orca's dated star count left untouched per the stars exemption.
- 2026-11-01 - Rotation re-verification with two out-of-rotation corrections the fetches surfaced: Superset renamed itself Paradev (ParadevAI org, "formerly Superset" in its own README, agentic IDE to orchestrate 100+ coding agents in parallel, the `superset` CLI unchanged, and licensed Elastic License 2.0, source-available rather than OSI open source), and Paseo relicensed from AGPL-3.0 to Apache-2.0 while adding Antigravity and Muse Code to its provider roster; the leaderboard paragraph, the top-five mix line, the license axis, and the two references updated; every one of the 17 URLs fetched 200 this run, Air's supported-agent, surface, and cloud-run claims re-verified unchanged against its live page, and Orca's dated star count left untouched per the stars exemption.
- 2026-11-03 - Rotation re-verification: every one of the 17 URLs fetched 200 this run, Air's supported-agent, surface, and cloud-run claims re-verified unchanged against its live page, Paradev's README claims (formerly Superset, 100+ agents, the `superset` CLI, Elastic License 2.0) and Paseo's Apache-2.0 roster re-confirmed, two stale spots the fetches surfaced corrected (the Paseo reference line still carried the AGPL the body had already dropped, and Agent Orchestrator's About line now reads 35-plus supported agents against the snapshot's 26-plus), and Orca's dated star count left untouched per the stars exemption.
- 2026-11-04 - Rotation re-verification: every one of the 17 URLs fetched 200 this run (both GitHub topic pages included, no 429s), Air's supported-agent, surface, and cloud-run claims re-verified unchanged against its live page, Paradev's formerly-Superset README and Paseo's Apache-2.0 license re-confirmed through the repository API, Agent Orchestrator's supported-agent table re-counted at 36 entries so the 35-plus claim holds, and Orca's dated star count left untouched per the stars exemption; no fact moved, so the intro's verification date holds at 2026-11-03.
- 2026-11-05 - Rotation re-verification with an out-of-rotation correction the fetches surfaced: Paradev relicensed from Elastic License 2.0 to MIT (the repository's LICENSE.md now carries the MIT text) and reworded its README pitch from the 100+-agent agentic-IDE line to a desktop-app-for-parallel-agents description with an iPhone and iPad app and scheduled automations on a Pro plan, so the leaderboard paragraph, the top-five mix line, and the license axis moved Paradev into the open-source group; Paseo's Apache-2.0 claim re-verified (its custom LICENSE wrapper names Apache-2.0 for the project's own code, which is why GitHub's API reports NOASSERTION), Agent Orchestrator's supported-agent table re-counted at 36 so the 35-plus claim holds, Air's supported-agent, surface, and cloud-run claims re-verified unchanged against its live page, every one of the 17 URLs fetched 200 this run, and Orca's dated star count left untouched per the stars exemption.
- 2026-11-07 - Rotation re-verification: every one of the 17 URLs fetched 200 this run (both GitHub topic pages included, no 429s), Air's supported-agent, surface, and cloud-run claims re-verified unchanged against its live page (Claude Agent and ACP-connectable agents, the IDE, web, CLI, and mobile surfaces, the some-customers cloud-run rollout, and Junie folded in all still on the page), Paradev's MIT license re-confirmed through the repository API, Paseo's license wrapper re-confirmed (GitHub's API still reporting NOASSERTION over the custom Apache-2.0 text), and Agent Orchestrator's supported-agent table re-counted at 36 entries so the 35-plus claim holds; no fact moved, so the intro's verification date holds at 2026-11-05.
- 2026-11-08 - Rotation re-verification: sixteen of the 17 cited URLs fetched 200 this run (the parallel-agents topic page returned gateway 504s on two attempts, recorded here for the next pass), Air's supported-agent, surface, and cloud-run claims re-verified unchanged against its live page (Air Gateway, Junie folded in, the IDE, web, CLI, and mobile surfaces, and the some-customers cloud-run rollout all still stated), the eleven referenced repositories re-verified through the GitHub API (Orca and Paradev still MIT, Paseo still the NOASSERTION Apache-2.0 wrapper, Emdash Apache-2.0, the rest live and unarchived), and Orca's dated star count left untouched per the stars exemption; no fact moved, so the intro's verification date holds at 2026-11-05.
- 2026-11-14 - Rotation re-verification: every one of the 17 cited URLs fetched 200 this run (the parallel-agents topic page cleared its 2026-11-08 504s), Air's supported-agent, surface, and cloud-run claims re-verified against its live page (Claude Agent, Codex, Junie, Copilot, and OpenCode now all named beside the ACP phrase, the IDE, web, CLI, and mobile surfaces, Air Gateway, and the some-customers cloud-run rollout unchanged, so the body's claims as written hold), Paradev's MIT license and Paseo's NOASSERTION Apache-2.0 wrapper re-confirmed through the repository API, Agent Orchestrator's own repository description now reading 35+ coding agents so the 35-plus claim holds, the eleven referenced repositories live and unarchived, and Orca's dated star count left untouched per the stars exemption.
- 2026-11-17 - Rotation re-verification with one repository transfer: every one of the 17 cited URLs fetched 200 this run, and genie's repository moved from the automagik-dev org to automagik-si (the body link and the reference repointed to the new home); Air's supported-agent, surface, gateway, Junie, and some-customers cloud-run claims re-verified unchanged against its live page, Paradev's MIT license, Orca's MIT, Paseo's NOASSERTION Apache-2.0 wrapper, and Emdash's Apache-2.0 re-confirmed through the repository API, Agent Orchestrator's description still reading 35-plus supported agents (now with desktop and iPhone-and-Android app lines beside it), the eleven referenced repositories live and unarchived, and Orca's dated star count left untouched per the stars exemption; the intro's re-verification date re-dated to this run's fetch.
- 2026-11-19 - Rotation re-verification: fifteen of the 17 cited URLs fetched 200 this run, with both GitHub topic pages 429 to the scripted fetch on repeated attempts (recorded for the next pass) and the OpenCode ACP citation repointed to docs/cli/acp/ after its old path began redirecting; Air's page re-fetched 200 with its supported-agent, surface, gateway, and cloud-run claims as written, the eleven referenced repositories re-confirmed live and unarchived through the repository API with Paradev's MIT, Orca's MIT, Paseo's NOASSERTION Apache-2.0 wrapper, and Emdash's Apache-2.0 standing, Agent Orchestrator's description still reading 35-plus supported agents beside the desktop and mobile app lines, and Orca's dated star count left untouched per the stars exemption; the intro's re-verification date re-dated to this run's fetch.
- 2026-11-21 - Rotation re-verification with no fact moves: every one of the 17 cited URLs fetched 200 this run (both GitHub topic pages included, the 11-19 429s cleared), Air's supported-agent, surface, gateway, and cloud-run claims re-verified unchanged against its live page (Claude Agent, Codex, Junie, Copilot, and OpenCode named beside the ACP phrase; JetBrains IDEs, Web, CLI, and Mobile; Air Gateway; the some-customers cloud-run rollout), the eleven referenced repositories re-confirmed live and unarchived through the repository API with Paradev's MIT, Orca's MIT, Paseo's NOASSERTION Apache-2.0 wrapper, and Emdash's Apache-2.0 standing, Agent Orchestrator's description still reading 35-plus supported agents, and Orca's dated star count left untouched per the stars exemption; the intro's verification date holds at 2026-11-19.
- 2026-11-26 - Full re-verification with one status move: every one of the 17 cited URLs fetched 200 this run (both GitHub topic pages included), and Emdash now labels its open-source desktop app Emdash Classic (the repository's title and description, and its page at emdash.com/classic, fetched 200) while new development has moved to Emdash 2.0, a cloud product for whole teams in early access, so the Emdash paragraph and its references now say the open-source line is a maintenance bet; Air's supported-agent, surface, gateway, and cloud-run claims re-verified unchanged against its live page (Claude Agent, Codex, Junie, Copilot, and OpenCode named beside the ACP phrase; JetBrains IDEs, Web, CLI, and Mobile; Air Gateway; the some-customers cloud-run rollout), the eleven referenced repositories re-confirmed live and unarchived through the repository API with Paradev's MIT, Orca's MIT, Paseo's NOASSERTION Apache-2.0 wrapper, and Emdash's Apache-2.0 standing, Agent Orchestrator's description still reading 35+ coding agents beside the desktop and mobile app lines, and Orca's dated star count left untouched per the stars exemption; the intro's re-verification date re-dated to this run's fetch.
- 2026-12-03 - Re-verification with one leaderboard correction: Paradev's README has outgrown its 2026-11-05 pitch (it now calls itself the open-source workspace for Claude Code, Codex, and any coding agent, lists macOS and Linux desktop downloads beside iOS and Android apps included with Paradev Pro, and documents event-triggered automations on the Pro plan, cloud workspaces on the Team and Ultra plans, Pages, plugins, and a CLI, MCP server, and skills that let agents drive the app), so the Paradev line and its reference were rewritten while its MIT license, the `superset` command name, and its Electron patches were re-confirmed; nineteen of the twenty distinct URLs the article now cites fetched 200 this run (the 2025 ACP post answered the JetBrains blog's 202 challenge on both attempts), the two new Air in IDEs references included, Air's supported-agent, surface, gateway, and cloud-run claims re-verified unchanged against its live page, the eleven referenced repositories live and unarchived through the repository API with Orca's MIT, Paseo's NOASSERTION Apache-2.0 wrapper, Emdash's Apache-2.0, and Agent Orchestrator's description still reading 35+ coding agents, and Orca's dated star count left untouched per the stars exemption; Air's desktop platform clause is left as written because no first-party page states the standalone Linux build's status (the launch post still says Windows and Linux versions are coming soon and carries no date for either, the product page and the thirteen weekly changelog entries name no platform, and the Air in IDEs quickstart describes a plugin installed from JetBrains Marketplace on 2026.2 IDEs and bundled from 2026.3, with the admin page listing Windows, macOS, and Linux config locations), so the intro's verification date holds at 2026-11-26.
- 2026-12-05 - Full re-verification with one correction: every one of the 20 cited URLs fetched 200 this run (both GitHub topic pages included) and the eleven referenced repositories re-confirmed live and unarchived through the repository API, with Orca's and Paradev's MIT, Emdash's Apache-2.0, and Paseo's Apache-2.0 (its LICENSE file opens with a third-party components preamble, which is why GitHub's API labels it NOASSERTION), and with Air's supported-agent, surface, gateway, and cloud-run claims, the quickstart's 2026.2 Marketplace-install and 2026.3 bundled tabs, Paradev's pitch and plans, and the Emdash Classic page unchanged; Paseo's README now lists handoff, advisor, and committee skills and its skills directory holds no loop skill, so the Paseo line drops the loop claim it had carried and the intro's verification date moves to this run.
- 2026-12-05 - Cross-linked the day's orchestration and control-plane admissions from the mid-tier section, each described from its note: TAKT, Optio, Clowder AI, Antumi, CCB, Continuous Claude, and Agent Autoloop, with no fact move and the intro's verification date unchanged.
- 2026-12-09 - Rotation re-verification with two corrections: every one of the 20 cited URLs fetched 200 this run, and Paradev's README renamed its CLI from `superset` to `paradev` (the old name kept as an alias), so the Paradev line and its reference moved, while the Agent Orchestrator README restructured its supported-agents table to 15 named CLIs with the full matrix deferred to its setup guides, so the 35-plus count this piece carried came out of the Agent Orchestrator line and its reference; Air's supported-agent, surface, gateway, Junie, and cloud-run claims re-verified unchanged against its live page, the referenced repositories re-confirmed live and unarchived through the repository API with Orca's and Paradev's MIT, Paseo's NOASSERTION Apache-2.0 wrapper, and Emdash's Apache-2.0 standing, Paseo's provider roster and its skills directory re-confirmed (handoff, advisor, committee, help, and plugin skills, no loop skill), Paradev's workspace pitch, Pro-plan gating, cloud-workspace tiers, and Pages and plugins docs re-confirmed, and Orca's dated star count left untouched per the stars exemption; the intro's re-verification date moves to this run.
- 2026-12-10 - Rewrote the intro's re-verification clause into a short as-of clause per the section's style rule (same date, no fact move).

## See also

- [Managing Many Concurrent LLM Agent Sessions](../../managing-many-llm-agent-sessions/index.md) - the human-supervision bottleneck that makes ADEs necessary
- [Rethinking Code Review in the Age of LLMs](../../rethinking-code-review-in-the-age-of-llms/index.md) - the review surface ADEs have to rebuild
- [The Codebase Gardener](../../the-codebase-gardener/index.md) - the human role when agents do most of the writing
- [Orchestration category](../orchestration/_index.md) - the live membership this snapshot feeds into
- [Agentic Coding Tools Landscape](../agentic-coding-tools-landscape/index.md) - the maintained tool map over the same ground
- [OpenChamber](../surfaces/openchamber/index.md) - the OpenCode-native control room, tracked as a surface

## References

- [stablyai/orca](https://github.com/stablyai/orca) - open-source ADE; any CLI agent, desktop and mobile, the feature reference
- [getpaseo/paseo](https://github.com/getpaseo/paseo) - Apache-2.0 self-hosted ADE (relicensed from the AGPL-3.0 the snapshot recorded); multi-provider, zero telemetry
- [ParadevAI/Paradev](https://github.com/ParadevAI/Paradev) - the renamed Superset (about 15.1k stars as of 2026-10-13), Electron desktop app for macOS and Linux with a CLI companion, plus iOS and Android apps, cloud workspaces, Pages, and plugins (README re-read 2026-12-09, the CLI renamed to `paradev` with `superset` as an alias), MIT-licensed as of November 2026 (formerly Elastic License 2.0)
- [JetBrains Air](https://www.jetbrains.com/air/) - the incumbent's commercial ADE
- [JetBrains, "Air Launches as Public Preview"](https://blog.jetbrains.com/air/2026/03/air-launches-as-public-preview-a-new-wave-of-dev-tooling-built-on-26-years-of-experience/) - Air's positioning, supported agents, and roadmap
- [Air in IDEs quickstart](https://www.jetbrains.com/help/air/air-in-ides-quickstart.html) - where Air's desktop form ships now (a plugin installed from JetBrains Marketplace on 2026.2 IDEs and bundled from 2026.3; read 2026-12-03)
- [Air in IDEs administration](https://www.jetbrains.com/help/air/air-in-ides-manage-user-machines.html) - the plugin's machine-wide settings file, with Windows, macOS, and Linux locations (read 2026-12-03)
- [JetBrains + Zed, Agent Client Protocol](https://blog.jetbrains.com/ai/2025/10/jetbrains-zed-open-interoperability-for-ai-coding-agents-in-your-ide/) - the interop standard that makes vendor-neutral ADEs credible
- [generalaction/emdash](https://github.com/generalaction/emdash) - open-source ADE, YC W26, enterprise-integration focus; now titled Emdash Classic, with new development moved to Emdash 2.0 (repository read 2026-11-26)
- [Emdash Classic](https://emdash.com/classic) - the open-source desktop app's page: it stays available and keeps getting fixes while new development has moved to Emdash 2.0, coding agents for a whole team in the cloud, in early access (fetched 200, 2026-11-26)
- [OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) - desktop kanban orchestrator (its README's supported-agents table named 15 CLIs at the 2026-12-09 read, with the full matrix deferred to its setup guides), now profiled in the section (four org moves: ComposioHQ, AgentWrapper, Untrivial-ai, OrchestratorInc)
- [kdlbs/kandev](https://github.com/kdlbs/kandev) - AI Kanban plus development environment, self-hostable, no telemetry
- [greenfield-inc/Pane](https://github.com/greenfield-inc/Pane) - terminal-first agent manager with remote phone access (moved from the dcouple org)
- [kaanozhan/Frame](https://github.com/kaanozhan/Frame) - spec-driven ADE
- [automagik-si/genie](https://github.com/automagik-si/genie) - CLI agent that dispatches parallel worktrees and reviews (moved from the automagik-dev org, link repointed 2026-11-17)
- [lanes-sh/app](https://github.com/lanes-sh/app) - mission control for parallel agents
- [andyrewlee/awesome-agent-orchestrators](https://github.com/andyrewlee/awesome-agent-orchestrators) - curated list for tracking the long tail
- [GitHub topic: ade](https://github.com/topics/ade) - the topic page that maps the category (fetched 200, 2026-11-01)
- [GitHub topic: parallel-agents](https://github.com/topics/parallel-agents) - the broader orchestration topic (fetched 200, 2026-11-01)
- [OpenCode ACP documentation](https://opencode.ai/docs/cli/acp/) - the shipped adapter that resolved the protocol-axis question (fetched 200, 2026-11-01, repointed 2026-11-19)
