---
title: Claude Code routines
created: 2026-10-06
updated: 2027-01-02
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

A routine packages a prompt, chosen GitHub repositories, and MCP connectors into a saved configuration that runs as a full unattended Claude Code session on Anthropic-managed cloud infrastructure.
One routine can fire on a schedule, on an authenticated API call, or on GitHub repository events such as pull requests, releases, and issues, and is managed from the claude.ai web app.
It is made by Anthropic, runs in research preview, and is proprietary hosted software included with paid Claude plans.

## Status

**Active.**
Scheduled-task changelog work ran through v2.1.354 (2026-12-21), and the train has carried no scheduled-task content since v2.1.358 (2026-12-24).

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
- 2026-12-19 - Fully re-verified in rotation with every cited URL re-fetched: the docs page (dateModified 2026-12-16, the Usage and limits table still carrying the caps), the launch announcement, the fire reference (still experimental, the dated beta header still optional), the independent post-mortem, and the 720-point launch thread (still 720 points, re-read through Algolia) all re-confirmed; recorded the v2.1.348, v2.1.349, v2.1.352, and v2.1.353 changelog batch of scheduled-task changes (the repeating usage-limit wake message fixed, cancelled cloud runs no longer shown as failed, org-disabled-model tasks falling back to the newest allowed model, the first-20 listing cap fixed, and run-started-then-failed notifications).
- 2026-12-23 - Fully re-verified in rotation with every cited URL re-fetched: the docs page (dateModified 2026-12-22, the Usage and limits table's four cap rows unchanged: 100 scheduled runs per account-hour, 30 per scheduled-task hour shared across Run now, API fires, and one-off re-arms, 100 for Run now and one-off re-arms, 100 for API fires counted separately), the launch announcement, the fire reference (still experimental, the dated beta header still optional), the independent post-mortem, and the 720-point launch thread (re-read through Algolia, still 720 points) all re-confirmed; recorded the v2.1.354 changelog item (the scheduled-wakeup keep-alive fix for `claude -p` runs) and that v2.1.355 through v2.1.357 carry no scheduled-task content.
- 2026-12-28 - Fully re-verified in rotation with every cited URL re-fetched: the docs page (dateModified 2026-12-27) re-confirmed with the Usage and limits table's four cap rows unchanged (100 scheduled runs per account-hour, 30 per scheduled task shared by Run now, API fires, and one-off re-arms, 100 per account-hour for Run now and one-offs, 100 per account-hour for API fires counted separately from Run now), the metered-overage and rejected-without-credits sentences, and the 72-hour GitHub-disconnect auto-off; the launch announcement, the fire reference (still experimental, the dated beta header still optional), the independent post-mortem, and the 720-point launch thread (still 720 points, re-read through Algolia) all re-confirmed; the changelog's v2.1.358 entry (2026-12-24) carries only a Windows auto-mode `rm` fix, no scheduled-task content, extending the recorded run to v2.1.358.
- 2027-01-01 - Fully re-verified in rotation with every cited URL re-fetched: the docs page (dateModified 2026-12-28) re-confirmed with the Usage and limits table's four cap rows unchanged (100 scheduled runs per account-hour with the run waiting until the limit resets, 30 per scheduled task shared by Run now, API fires, and one-off re-arms with the action failing until the reset, 100 per account-hour for Run now and one-off re-arms, 100 per account-hour for API fires counted separately from Run now, and no overage on any of them), the hourly floor (expressions running more often than once per hour rejected), and the 72-hour GitHub-disconnect auto-off; the launch announcement, the fire reference (still experimental, the dated beta header still optional, the page still naming the 30-fires-per-routine-hour shared limit and the 100-per-account-hour API-fire limit), the independent post-mortem, and the 720-point launch thread (re-read through Algolia, still 720 points) all re-confirmed; the changelog train still ends at v2.1.358 (2026-12-24), carrying no scheduled-task content since.
- 2027-01-02 - Reduced the Status section to the activity verdict and the last changelog activity per the owner Status ruling, removing the changelog-train narrative and the rename and community commentary, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the launch-date history, the creation-surface and version-gate enumerations, the Enterprise carve-out detail, and the plan list the Pricing section already carries.

## See also

- [GitHub Copilot automations](../copilot-automations/index.md) - the GitHub-side hosted sibling, whose shared type now covers part of the governance hole routines still have
- [Claude Code hooks](../claude-code-hooks/index.md) - the in-session event surface these out-of-session triggers complement
- [GitHub Agentic Workflows](../github-agentic-workflows/index.md) - the in-repo, versioned route to the same chores
- [Claude Code](../../harnesses/claude-code/index.md) - the harness every routine run instantiates
- [OpenChamber](../../agentic-development-environments/openchamber/index.md) - self-hosted cron scheduling on your own machine, outside any subscription

## References

- https://code.claude.com/docs/en/routines - triggers, autonomy model, limits, plan availability, the Enterprise Chat-and-Cowork general-availability carve-out, and the scheduled-tasks rename (re-fetched 2027-01-01, dateModified 2026-12-28 with the Usage and limits table unchanged)
- https://claude.com/resources/articles/introducing-routines-in-claude-code - the April 2026 announcement and launch limits (the former claude.com/blog path now redirects here; re-fetched 2027-01-01)
- https://platform.claude.com/docs/en/api/claude-code/routines-fire - the /fire endpoint contract and the API trigger's untrusted-data wrapping (re-fetched 2027-01-01; still flagged experimental, and the page still states the endpoint accepts requests with and without the dated `anthropic-beta: experimental-cc-routine-2026-04-01` header)
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md - the scheduled-task changelog entries through v2.1.354 (2026-12-21), with the train ending at v2.1.358 (2026-12-24) and no scheduled-task content since
- https://runbook.scosovan.com/claude-code-routine-reported-success-did-nothing/ - independent post-mortem on silent failures and the connector default (critical source, re-fetched 2027-01-01)
