---
title: Claude Code routines
created: 2026-10-06
updated: 2026-12-12
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, executions, claude-code, scheduling]
readability: 3
audience_notes: >
  Teams on Claude subscriptions who want Claude Code sessions to start themselves on schedules, API calls, or GitHub events, without a machine left awake.
  Assumes you know what a Claude Code session is and how GitHub branch protections work.
---

Claude Code routines are saved prompt, repository, and connector configurations that run as unattended Claude Code cloud sessions on a schedule, on an API call, or on GitHub events.

**Routines complete Claude Code's execution story with the scheduled half, and their default posture (full autonomy, every connector attached, green status on mere infrastructure success) makes them the highest-blast-radius unattended agent in this category.**

## What it is

A routine packages a prompt, one or more GitHub repositories, and a set of MCP connectors, then runs as a full Claude Code session on Anthropic-managed cloud infrastructure (or a routed self-hosted environment), so nothing depends on your laptop being open.
One routine can combine three trigger types: a schedule (hourly minimum, presets, custom cron, and one-offs), an API endpoint that fires on an authenticated POST, and GitHub repository events (pull request, release, and now issue events, with author, label, branch, draft, and regex filters).
It shipped in research preview on 2026-04-14, is available on Pro, Max, Ultra, Team, and Enterprise plans, and is managed at claude.ai/code/routines, from the Desktop app's Code tab, or conversationally from the CLI with `/schedule` (the CLI path creates the scheduled kind; API triggers are added from the web, and GitHub triggers are added from the web or the CLI at v2.1.225 or later); on Enterprise plans with Chat and Cowork unified turned on, the claude.ai-chat and Cowork kind of cloud scheduled tasks is generally available, a carve-out beside the research-preview default.

## Status

**Active and invested, in research preview.**
The docs now lead with the name scheduled tasks and keep routines in the web address, the CLI alias, and the API paths, a rename worth pricing into any script or doc that touches the feature.
The April 2026 launch drew a 720-point Hacker News thread, and the docs record steady churn since (the CLI's `/schedule` arrived in v2.1.225, run-history inspection and the server-side org-toggle wiring in v2.1.227, with a later gate at v2.1.268).
The v2.1.333 and v2.1.334 changelogs (2026-11-30 and 2026-12-01) carry a batch of Claude Code on the web scheduled-task work: the task list can now say a cloud task's last run failed, did not run, or needs input, one-time and custom frequencies joined the new-task dialog, a run skipped on an expired GitHub token is fixed, and most cloud tasks set up manually without a repository are now Claude Code tasks rather than Chat tasks.
The v2.1.339 and v2.1.340 changelogs (2026-12-07 and 2026-12-08) carry the follow-up batch: recurring tasks no longer skip a run after a resume or restart or fire extra times on `*/11` and `*/55` schedules, draft-pull-request tasks run again and one-time tasks no longer vanish from the Scheduled tasks page while they run, a task that cannot run because GitHub is disconnected usually says so on its page, a scheduled run that nobody answers about opening a web page now searches for the page instead, and accept-edits mode now asks before every `mv`, which headless, background, and scheduled runs must cover with an allow rule.
The v2.1.341 (2026-12-09) and v2.1.345 (2026-12-10) changelogs carry the next batch: scheduled tasks no longer sometimes run in several sessions at once or miss a restarted background session, recurring web tasks no longer get skipped when their session cannot start or show as finished while subagents still run, subagents in a scheduled task no longer receive the whole task and sometimes do all of it, and one-time, Run now, and API-triggered web runs that hit a temporary problem while starting are now retried.
The `/fire` endpoint is still flagged experimental, though the dated beta header is now optional.
Anthropic published free routine templates around it and third parties already sell hardened routine packs, which is community traction of a kind.

## Strengths

- **One routine, three trigger kinds**: the same definition can run nightly, fire from a deploy script, and react to new pull requests.
- GitHub filters go deep: author, title, body, base and head branch, labels, draft, and merged state, with regex on any field.
- The API trigger wraps caller-supplied text in an untrusted-data block, so a leaked token delivers labeled context rather than instructions.
- Runs are full sessions you can open, read, and continue by hand, and the org-level kill switch is server-side, so an owner can actually stop them.

## Cautions

- **There is no permission-mode picker**: a routine starts in auto mode, where a classifier model allows or blocks each action and a prompt appears only on ask rules or after repeated blocks, and all of your account's connectors are included by default, write scopes included.
- A run is creator-private (Copilot automations now offer a shared type beside this): routines belong to the individual claude.ai account, are not shared with teammates, and admins get only the scheduled-tasks toggle at Organization settings > Capabilities > Remote sessions. Anything a run does through your connected GitHub identity or connectors appears as you.
- Green run status means the session started and exited without an infrastructure error, not that the task succeeded (the docs now carry the same caveat in their run-history section: an outcome records how the session ended, not whether the work was done), and independent practitioners document silent-failure modes (unreadable sources rendered as empty results, delayed fires, dropped GitHub events at the caps).
- Caps are hard, now tabulated in the page's Usage and limits section: 100 scheduled runs per hour per account (a run waits until the limit resets), 30 per hour per scheduled task shared across Run now, API fires, and re-arming a one-off (the action fails), 100 per hour per account for Run now and one-offs, and 100 per hour per account for API fires counted separately from Run now. Without usage credits, additional runs are rejected once the subscription limit is hit. A stale GitHub connection is a hard stop too: runs skip for up to 72 hours and then the routine switches itself off.
- Scheduled intervals bottom out at one hour, and an exactly-on-the-hour start can slip several minutes late (Anthropic suggests 9:07 over 9:00).

## Pricing

Included with Claude Pro, Max, Ultra, Team, and Enterprise plans; there is no separate routines tier.
Runs draw down subscription usage like interactive sessions, and organizations with usage credits enabled can keep running on metered overage past the subscription limit.

## Compared to

- [GitHub Copilot automations](../copilot-automations/index.md): the hosted sibling on GitHub's side, whose new shared type now offers the team-visible governance routines still lack.
- [Claude Code hooks](../claude-code-hooks/index.md): event triggers inside a live session; routines start whole sessions from outside any session.
- [GitHub Agentic Workflows](../github-agentic-workflows/index.md): the in-repo, versioned alternative when the automation logic itself should be reviewed like code.

## Bottom line

**Recommended for Claude-subscribed teams that need nightly maintenance or PR-event sessions and will contain writes with branch protections and pruned connectors.**
Not for anyone who needs automations a team can audit, or who cannot tolerate research-preview churn in the trust model.
My disagreeable claim: shipping every account connector into an unattended run by default, with no per-run approval gate, is Anthropic optimizing for a magic demo over safe defaults, and the fire-payload wrapping shows the team knows unattended input is hostile territory.

## Changes

- 2026-10-06 - Created.
- 2026-10-17 - Fully re-verified in rotation with every cited URL re-fetched: the research-preview status, the trust-model versions (v2.1.213, v2.1.225, v2.1.227), the caps, the autonomy default, and plan availability all re-confirmed; added the Desktop app as a creation surface and the 72-hour GitHub-disconnect auto-disable.
- 2026-10-20 - Repointed the launch-announcement reference to its current claude.com/resources path after the claude.com/blog path began redirecting; the new target re-fetched and live.
- 2026-10-25 - Fully re-verified in rotation with every cited URL re-fetched: recorded the docs' rename to scheduled tasks (routines kept in the URL, CLI alias, and API), added issue events to the GitHub trigger list, re-grounded the autonomy caution on the current auto-mode wording (classifier decisions, prompts on ask rules and repeated blocks), and replaced the stale v2.1.213 trust-model reference, which left the current page, with the version gates it now carries (v2.1.211, v2.1.225, v2.1.227, v2.1.268); the caps, the 72-hour GitHub-disconnect auto-off, the fire-payload wrapping, the optional beta header, and the 720-point launch thread all re-confirmed.
- 2026-11-01 - Fully re-verified in rotation with every cited URL re-fetched: the scheduled-tasks rename, the three trigger kinds with issue events and filters, the auto-mode autonomy default, the connector default, the caps, the 72-hour auto-off, the fire-payload wrapping, the optional beta header (re-confirmed on the platform's fire reference), the green-status semantics from the independent post-mortem, and the 720-point launch thread all re-confirmed; added Ultra to the plan list (docs and launch announcement both carry it) and dropped the v2.1.211 gate, which left the live docs page.
- 2026-11-05 - Corrected the three sibling-characterization claims against Copilot automations' new personal-versus-shared types (the creator-private caution, the comparison, and the See also line), re-verified out of rotation on the automations docs signal; the routines-specific claims held from the 2026-11-01 full re-verification.
- 2026-11-11 - Fully re-verified in rotation with every cited URL re-fetched: the scheduled-tasks rename, the research-preview status, the three trigger kinds with issue events and filters, the auto-mode autonomy default, the all-connectors default with write scopes, the creator-private storage and server-side org toggle, the caps (100 scheduled runs per account-hour, 30 fires per routine-hour, GitHub events dropped past the caps, no overage), the 72-hour GitHub-disconnect auto-off, the hourly floor and the 9:07 late-start advice, the fire-payload wrapping, the optional dated beta header (re-confirmed on the platform fire reference), the green-status semantics from the independent post-mortem, and the 720-point launch thread all re-confirmed unchanged.
- 2026-11-15 - Fully re-verified in rotation with every cited URL re-fetched: the scheduled-tasks rename, the research-preview status, the three trigger kinds with issue events and filters, the auto-mode autonomy default, the all-connectors default with write scopes, the creator-private storage and server-side org toggle, the caps (100 scheduled runs per account-hour, 30 fires per routine-hour shared with Run now and one-shot re-arms, GitHub events dropped past the caps, no overage), the 72-hour GitHub-disconnect auto-off, the hourly floor and the 9:07 late-start advice, the fire-payload wrapping, the optional dated beta header (re-confirmed on the platform fire reference), the green-status semantics from the independent post-mortem, and the 720-point launch thread (720 points, 413 comments) all re-confirmed unchanged.
- 2026-11-21 - Fully re-verified in rotation with every cited URL re-fetched: the scheduled-tasks rename, the research-preview status, the three trigger kinds with issue events and filters, the auto-mode autonomy default, the all-connectors default with write scopes, the creator-private storage and server-side org toggle, the caps, the 72-hour GitHub-disconnect auto-off, the hourly floor and the 9:07 late-start advice, the fire-payload wrapping, the optional dated beta header (the platform fire reference states the endpoint accepts requests with and without it), the green-status semantics (the docs' run-history section now states the same beside the post-mortem), and the 720-point launch thread all re-confirmed; corrected the trigger-management claim (API triggers are web-only, GitHub triggers are added from the web or the CLI at v2.1.225 or later).
- 2026-12-02 - Fully re-verified in rotation with every cited URL re-fetched: the scheduled-tasks rename, the research-preview status, the three trigger kinds with issue events and filters, the auto-mode autonomy default, the all-connectors default with write scopes, the creator-private storage and server-side org toggle, the caps, the 72-hour GitHub-disconnect auto-off, the hourly floor and the 9:07 late-start advice, the fire-payload wrapping, the optional dated beta header, the green-status semantics, and the 720-point launch thread all re-confirmed unchanged; recorded the v2.1.333 and v2.1.334 changelog batch of Claude Code on the web scheduled-task changes (run-failed and needs-input statuses in the task list, one-time and custom frequencies, the expired-token skip fix).
- 2026-12-09 - Fully re-verified in rotation with every cited URL re-fetched: the scheduled-tasks rename, the research-preview status, the three trigger kinds with issue events and filters, the auto-mode autonomy default, the all-connectors default with write scopes, the creator-private storage and server-side org toggle, the caps (100 scheduled runs per account-hour and 30 fires per routine-hour both still on the page), the 72-hour GitHub-disconnect auto-off, the hourly floor and the 9:07 late-start advice, the fire-payload wrapping, the optional dated beta header, the green-status run-history caveat, and the 720-point launch thread (still 720 points) all re-confirmed; recorded the docs' Enterprise carve-out (on plans with Chat and Cowork unified turned on, the claude.ai-chat and Cowork kind is generally available while the Claude Code kind stays preview) and the v2.1.339 and v2.1.340 changelog batch of scheduled-task fixes.
- 2026-12-12 - Fully re-verified in rotation with every cited URL re-fetched: the docs page (dateModified 2026-12-11) restructured the caps into a Usage and limits table, and the caution re-grounded on it (the GitHub-events-overflow clause the note carried, events dropped past the caps until the window resets, is no longer on the page and was dropped by name); the scheduled-tasks rename, the research-preview status now worded as including Enterprise plans, the three trigger kinds with the Pull request, Release, and Issue events table, the auto-mode autonomy default, the all-connectors default with write scopes, the creator-private storage with the admin toggle now named (Organization settings > Capabilities > Remote sessions) and the appears-as-you attribution added, the 72-hour GitHub-disconnect auto-off, the hourly floor and the 9:07 late-start advice, the fire-payload wrapping, the optional dated beta header, the green-status run-history caveat, the metered-overage wording, and the 720-point launch thread (still 720 points) all re-confirmed; recorded the v2.1.341 and v2.1.345 changelog batch of scheduled-task fixes (duplicate, skipped, and whole-task runs, and retries on temporary start failures).

## See also

- [GitHub Copilot automations](../copilot-automations/index.md) - the GitHub-side hosted sibling, whose shared type now covers part of the governance hole routines still have
- [Claude Code hooks](../claude-code-hooks/index.md) - the in-session event surface these out-of-session triggers complement
- [GitHub Agentic Workflows](../github-agentic-workflows/index.md) - the in-repo, versioned route to the same chores
- [Claude Code](../../harnesses/claude-code/index.md) - the harness every routine run instantiates
- [OpenChamber](../../surfaces/openchamber/index.md) - self-hosted cron scheduling on your own machine, outside any subscription

## References

- https://code.claude.com/docs/en/routines - triggers, autonomy model, limits, plan availability, the Enterprise Chat-and-Cowork general-availability carve-out, and the scheduled-tasks rename (re-fetched 2026-12-09 and 2026-12-12, the second fetch catching the new Usage and limits table that restructured the caps)
- https://claude.com/resources/articles/introducing-routines-in-claude-code - the April 2026 announcement and launch limits (the former claude.com/blog path now redirects here; re-fetched 2026-12-09 and 2026-12-12)
- https://news.ycombinator.com/item?id=47768133 - the 720-point launch discussion (re-fetched 2026-12-09 and 2026-12-12 via the Algolia item API, still 720 points)
- https://platform.claude.com/docs/en/api/claude-code/routines-fire - the /fire endpoint contract, token scoping, and rate limits (re-fetched 2026-12-09 and 2026-12-12; still flagged experimental, and the page still states the endpoint accepts requests with and without the dated `anthropic-beta: experimental-cc-routine-2026-04-01` header)
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md - the v2.1.333 and v2.1.334 entries (2026-11-30 and 2026-12-01): the Claude Code on the web scheduled-task changes (run-failed and needs-input statuses, one-time and custom frequencies, the expired-token skip fix, manual tasks without a repository now Claude Code tasks); the v2.1.339 and v2.1.340 entries (2026-12-07 and 2026-12-08): the recurring-run skip and extra-fire fixes, the draft-pull-request and one-time task fixes, the disconnected-GitHub page notice, and the open-a-page ask falling back to search (fetched 2026-12-02 and 2026-12-09); the v2.1.341 entry (2026-12-09) fixing scheduled tasks sometimes running in several sessions at once or missing a restarted background session, and recurring web tasks skipped when their session could not start or shown finished while subagents still ran; the v2.1.345 entry (2026-12-10) fixing scheduled-task subagents receiving the whole task and sometimes doing all of it, and retrying one-time, Run now, and API-triggered web runs that hit a temporary problem while starting (fetched 2026-12-12)
- https://runbook.scosovan.com/claude-code-routine-reported-success-did-nothing/ - independent post-mortem on silent failures and the connector default (critical source, re-fetched 2026-12-09 and 2026-12-12)
