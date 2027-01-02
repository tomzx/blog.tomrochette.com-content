---
title: Frink
created: 2026-10-21
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, agentic-development-environments, llm=glm-5.3-flash, workflows, desktop, triggers]
readability: 3
audience_notes: >
  Engineers who want coding-agent runs to start themselves from tickets, errors, or schedules,
  and to stop for approval before anything ships. Assumes you already run Claude Code, Codex,
  OpenCode, GitHub Copilot, or Cursor and are comfortable reviewing diffs in a desktop app.
---

Frink is a free, MIT-licensed desktop app (macOS and Linux) that runs up to four coding agents side by side in worktrees and turns plain-language routines into Flows, multi-step workflows that start on a schedule, a webhook, or an event from tools like Linear, Shortcut, ClickUp, Sentry, PostHog, or Vercel.

**Frink's bet is that the trigger, not the session, is what turns an agent from a chat into infrastructure: define the routine once, and the app runs it, waits at approval steps, and queues everything that needs you.**

## What it is

A desktop app for macOS and Linux from benord-labs that runs up to four coding agents side by side in worktrees and turns plain-language routines into Flows, multi-step workflows that start on a schedule, a webhook, or an event from tools like Linear or Sentry.
Agent runs collect in a work queue where approvals and agent questions wait for you.
It is local-first with no account needed, storing everything on your own machine.
Free and open source under MIT.

## Status

**Active.**
Pushed 2026-12-30 (GitHub API, as of 2026-12-30).
Latest release 0.4.0, published 2026-10-16.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=benord-labs/frink&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=benord-labs/frink&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=benord-labs/frink&type=date&legend=top-left" />
</picture>

## Strengths

- The trigger catalog is the widest in its cohort: schedules, any webhook, and six named event sources feed the same Flow engine the chat can author in plain language.
- Approval steps are first-class Flow blocks, so unattended runs stop at named gates instead of finishing unreviewed.
- Worktree mode copies untracked files and runs committed setup commands, so an agent's checkout is usable the moment it opens.
- Per-agent diffs, a built-in editor, rollback, and the Work Queue cover the review loop inside one window.
- Custom steps are JavaScript ES modules in `~/.frink/nodes/` that you or the agent writes and reuses across Flows.

## Cautions

- Four weeks old, 58 stars, one organization, zero independent coverage: bus factor and longevity are unknowns.
- The product site's deployment was disabled on Vercel as of 2026-11-21 while the repository stays active, a split signal on a project this young.
- Flows run only on Claude or OpenAI accounts; a project on OpenCode, GitHub Copilot, or Cursor cannot run Flows yet (docs, as of 2026-10-21).
- Everything runs on your computer while Frink is open, so this is a desktop scheduler, not a server; nothing executes unattended with the app closed.
- Windows is announced on the pricing page but not shipped.
- The name collides with the Frink calculator language, which will hurt search and citation.

## Pricing

Free: every feature, no account, no card (frink.dev/pricing, as of 2026-10-21; the pricing page serves a Vercel DEPLOYMENT_DISABLED 402 on re-fetch 2026-11-21, so the recorded terms are the last fetched ones).
You bring your own agent subscriptions or API keys; a pasted API key is stored encrypted on your machine.

## Compared to

- [Archon](../../orchestration/archon/index.md): also trigger-led, with Slack, Telegram, GitHub, and Discord triggers, but it encodes workflows as committed YAML; choose Frink when you want the desktop app and plain-language flow authoring.
- [Conductor](../conductor/index.md): the deeper Mac review surface for parallel sessions, with no triggered automation; choose Frink when the runs should start themselves.
- [OpenChamber](../openchamber/index.md): scheduled sessions without a workflow engine; Frink's Flows chain agent, command, and approval steps under one trigger.

## Bottom line

Recommended for engineers who want ticket-, error-, and schedule-driven agent routines with human approval gates, on their own machine.
Not for headless or server-side automation, and not for anyone who needs a track record before adopting.

## Changes

- 2026-10-21 - Created.
- 2026-10-31 - Re-verified in rotation: every cited URL re-fetched live (repository, site, pricing, the 0.4.0 release line, the four user docs); no material change, with pushes still stopping at 2026-10-26.
- 2026-11-06 - Re-verified in rotation: every cited URL re-fetched live; no material change, pushes still stopping at 2026-10-26 and 0.4.0 still the latest release.
- 2026-11-14 - Re-verified in rotation: every cited URL re-fetched live; 0.4.0 still the latest release, and the default branch resumed with 2026-11-09 commits (Fable 5.2 in the model picker, bundled Claude Code 2.1.321), recorded in Status.
- 2026-11-21 - Rotation re-verification with a site finding: frink.dev and its pricing page serve a Vercel DEPLOYMENT_DISABLED 402 while the repository stays active (pushes through 2026-11-20, 0.4.0 still the latest release), recorded in Status, Cautions, and Pricing with the dead-site wall on the two frink.dev references.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-26, 0.4.0 still the latest release; main's unreleased batch recorded (Claude chats and terminal sessions messaging each other, hands-free voice conversations with any agent).
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched live; frink.dev and its pricing page still dark (Vercel 402 DEPLOYMENT_DISABLED), pushes through 2026-12-04, 0.4.0 still the latest release.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); frink.dev and its pricing page still dark (Vercel 402 DEPLOYMENT_DISABLED), pushes through 2026-12-22 on the default branch with the repository pushed 2026-12-23, and 0.4.0 still the latest release.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-24 (repo-level, GitHub API).
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api`); frink.dev and its pricing page still dark (Vercel 402 DEPLOYMENT_DISABLED, browser-UA curl included), the default branch and the repository both pushed 2026-12-30, and 0.4.0 (2026-10-16) still the latest release; the flows.md re-read still grounds the exactly-one-trigger rule.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the repository-creation date, the feature and plugin enumerations, the file names, and the pipeline walkthrough; the facts and the references that still ground claims are unchanged.
- 2027-01-02 - Moved to the agentic development environments category on the owner's instruction; See-also links repointed and the category tag swapped.

## See also

- [Orchestration Feature Matrix](../agentic-development-environments-feature-matrix/index.md) - the category comparison this note joins
- [Archon](../../orchestration/archon/index.md) - the YAML workflow engine with the closest trigger model
- [Conductor](../conductor/index.md) - the Mac parallel-session counterpart without triggers
- [Crewplane](../../orchestration/crewplane/index.md) - the CLI workflow runner that owns the same seat from the terminal
- [OpenChamber](../openchamber/index.md) - scheduled sessions, the lighter scheduling answer

## References

- https://github.com/benord-labs/frink - repository, feature table, supported agents, license, and install builds
- https://frink.dev/ - product page, download surfaces, and the no-account positioning (as of 2026-10-21); serving a Vercel 402 DEPLOYMENT_DISABLED since 2026-11-21 <!-- preflight-allow: https://frink.dev/ -->
- https://frink.dev/pricing - free, every feature, no account, no card (as of 2026-10-21); serving a Vercel 402 DEPLOYMENT_DISABLED since 2026-11-21 <!-- preflight-allow: https://frink.dev/pricing -->
- https://api.github.com/repos/benord-labs/frink - dates, license, and language (as of 2026-10-21)
- https://api.github.com/repos/benord-labs/frink/releases - the 0.2.0, 0.3.0, and 0.4.0 release train
- https://raw.githubusercontent.com/benord-labs/frink/main/user-docs/flows.md - flow anatomy, the one-trigger rule, and the Claude/OpenAI limitation
- https://raw.githubusercontent.com/benord-labs/frink/main/user-docs/plugins.md - the plugin kinds and the trigger catalog
- https://raw.githubusercontent.com/benord-labs/frink/main/user-docs/worktree-setup.md - worktree mode, .env copying, and setup commands
- https://raw.githubusercontent.com/benord-labs/frink/main/user-docs/task-lifecycle.md - task states and the approval model
