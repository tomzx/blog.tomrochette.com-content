---
title: Claude Code hooks
created: 2026-08-24
updated: 2026-12-16
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, executions, claude-code, hooks]
readability: 3
audience_notes: >
  Engineers already running Claude Code who want deterministic control over what the agent does between prompts.
  Assumes you know the JSON settings files and can write a small shell script.
---

Claude Code hooks are user-defined shell commands, HTTP endpoints, or LLM prompts that Claude Code runs automatically at specific points in its lifecycle, turning the harness itself into an event-driven system.

**Hooks are the only mechanism in Claude Code that gives you deterministic control, and I consider them mandatory before pointing the harness at anything you care about.**

## What it is

Hooks live in JSON settings files at four scopes (user, project, local, and organization-managed policy) plus plugin manifests, skill frontmatter, and subagent frontmatter, and plugins can also register hooks as JavaScript functions in their own process (the docs' mods surface).
**The event surface has grown to 35 lifecycle points**: session start and end, prompt submit, before and after every tool call, permission requests, compaction, subagent start and stop, file changes on disk, config changes, and, since v2.1.332 (2026-11-25), `PreSkillShellCommand`, which can refuse a skill or command's inline shell commands as it loads.
The reference table now also lists `Interrupt`, fired when an interrupt ends the main conversation's turn, taking the count from 34 to 35 (2026-12-11); the v2.1.335 changelog entry (2026-12-03) had announced the event while the table still carried 34 rows.
The v2.1.339 entry (2026-12-07) fixes Stop hooks receiving an earlier turn's reply in `last_assistant_message` when a turn ended with no text, and changes how HTTP hooks are sent behind a company proxy with the Bash sandbox on, with each hook's host now listed in `sandbox.network.allowedDomains`.
The same entry adds a warning about what will change for hooks that edit tool input once auto mode's built-in safety check ends, for sessions that connect to Anthropic directly or through a gateway, and v2.1.338 has no changelog heading and no release, so the train reads as skipping it (2026-12-08).
The v2.1.340 entry (2026-12-08) fixes auto mode refusing many actions that a hook had changed, fixes HTTP hooks at `localhost` being refused on some computers and SessionStart hooks' output not reaching Claude after an earlier message is edited in the desktop app, and has Windows sessions using about a quarter less memory with faster hook starts on Bedrock, Vertex, and Foundry.
The v2.1.341 entry (2026-12-09) fixes freezes in sessions where a turn changes thousands of files a `FileChanged` hook watches, beside fixes for scheduled tasks and auto mode, with no new hook event.
The v2.1.345 entry (2026-12-10) adds `model` and `context_window.context_window_size` to what tool, permission, and Stop hooks receive, makes background hooks fail visibly (an `async` hook exiting with code 2 now gets its message to Claude), fixes `$CLAUDE_PROJECT_DIR` for project-settings hooks after `/cd`, and stops auto mode from honoring approvals granted by skill, command, and agent hooks (settings and plugin hooks still approve), with the changelog train itself reading as skipping v2.1.342 through v2.1.344 (no headings, no release tags).
The v2.1.347 entry (2026-12-14) fixes SessionStart hooks appending duplicate lines to `CLAUDE_ENV_FILE` at every resume and compaction (which could make every Bash command fail), SessionStart hook messages not showing after `/clear`, plain text from `mcp_tool` hooks not reaching Claude, plugin `InstructionsLoaded` hooks not running as `claude -p` starts, and typing freezing when a hook's `watchPaths` names a huge folder, with mods' compaction-hook messages no longer returning on resume; no new hook event.
Handlers come in five types: shell commands, HTTP POSTs, MCP tool calls, single-turn prompt evaluations, and experimental multi-turn agent hooks.
The same hook events fire in the terminal, IDE extensions, the desktop app, and Claude Code on the web, and they also fire inside subagents.

## Status

**Active and heavily invested in.**
The feature ships in the proprietary CLI tracked by the `anthropics/claude-code` repository (about 150.7k stars as of 2026-10-13, roughly 12.3k open issues as of 2026-12-16), whose LICENSE.md reserves all rights (Anthropic PBC) and makes use subject to Anthropic's Commercial Terms of Service, so no open-source license applies.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=anthropics/claude-code&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=anthropics/claude-code&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=anthropics/claude-code&type=date&legend=top-left" />
</picture>

A third-party ecosystem exists: an HN search surfaces several hundred stories mentioning Claude Code hooks as of 2026-11-01, including dedicated tooling like Graft, whose August 2026 launch thread drew 44 comments.
Anthropic's own security-guidance plugin is built entirely on hooks (SessionStart, UserPromptSubmit, PostToolUse, Stop), which signals production commitment.

## Strengths

- **Determinism where the model cannot be trusted to behave**: formatting after edits, blocking destructive commands, re-injecting context after compaction, and desktop notifications all run whether or not the model remembers.
- Handler diversity (command, HTTP, MCP tool, prompt, agent) covers both deterministic rules and judgment calls in one config system.
- Enterprise controls exist: `allowManagedHooksOnly` restricts hooks to managed policy, and HTTP hooks require URL allowlists with env-var interpolation limits.
- Async and `asyncRewake` hooks run in the background and can wake Claude when a long check fails, so guardrails do not block the loop.

## Cautions

- **The `if` filter fails open**: the docs say plainly that because it is best-effort, you should use the permission system, not a hook, to enforce a hard allow or deny.
- Matcher semantics are version-gated and event-specific (FileChanged and StopFailure accept only pipe separators while every other event also accepts commas, StopFailure's `cloud_credential_error` matcher needs v2.1.267 or later, and the `onFailure` block-on-failure field v2.1.295), so a config can silently change meaning across client versions, and agent hooks are experimental.
- Cloud sessions do not read `~/.claude/settings.json`, so your personal hooks quietly disappear on the web.
- Prompt and agent handlers add model calls: Anthropic's own plugin docs estimate roughly one review call per turn that changes files plus a deeper review per commit.

## Pricing

Included with Claude Code, so the pricing is the harness's (Pro, Max, or API billing), but prompt and agent hooks consume usage like any other request.
There is no separate hooks tier.

## Compared to

- GitHub Copilot hooks: the same lifecycle-trigger idea in Copilot cloud agent and CLI, but bound to GitHub's ecosystem rather than your local shell.
- [Claude Code routines](../claude-code-routines/index.md): scheduled execution in Claude's cloud; hooks are event-triggered inside a session, routines are cron outside it.
- [OpenChamber](../../surfaces/openchamber/index.md): schedules prompts on cron across sessions, but does not intercept the tool loop itself.

## Bottom line

**Recommended for every team running Claude Code on real repositories; policy enforced in hooks and permission rules is the only enforcement that survives an indifferent model.**
Not for one-off interactive use, where the config overhead buys little.
I would go further: a team that relies on prompt instructions instead of PreToolUse hooks has not yet adopted agentic coding safely, and readers who think prompts are enough may disagree.

## Changes

- 2026-08-24 - Created in the Executions category seed.
- 2026-08-30 - Corrected the open-issue count from 5k+ to about 15k after it proved materially wrong.
- 2026-09-18 - Refreshed the repository counters (about 145.2k to about 146k stars, roughly 12.4k to roughly 12.5k open issues).
- 2026-09-29 - Refreshed the repository counters (about 148.5k stars, roughly 13.6k open issues) and re-dated the reference.
- 2026-10-06 - Refreshed the event count to 33 per the current reference table, re-grounded the matcher version-gating caution on the current docs after the older version claims left the page, and linked the new Claude Code routines note.
- 2026-10-07 - Added the anthropics/claude-code star history chart to the Status section.
- 2026-10-11 - Refreshed the repository counters (about 150.0k to about 150.1k stars) and corrected the HN story count from roughly 500 to roughly 450 against the current search; the 33-event count and all doc claims re-verified unchanged.
- 2026-10-18 - Replaced the churning HN story count with "several hundred" (the same query moved between about 450 and about 500 within the month) and refreshed the open-issue count to roughly 15.2k; the 33-event surface and the five handler types re-verified against the live reference after the 2026-10-17 push.
- 2026-10-25 - Fully re-verified in rotation with every cited URL re-fetched: the 33-event surface, the five handler types, the four scopes plus skill and subagent frontmatter, the fail-open `if` filter, the FileChanged/StopFailure pipe-only matcher rule, and the security-guidance hook map all re-confirmed against the live docs; replaced the stale v2.1.214 `if` directory-pattern example, which left the current page, with the version gates the page now carries (StopFailure's `cloud_credential_error` matcher at v2.1.267, `onFailure` at v2.1.295), added the plugin mods function-hook surface, and re-dated the counters and HN footprint (517 stories, several hundred).
- 2026-11-01 - Fully re-verified in rotation with every cited URL re-fetched: the 33-event table, the five handler types, the fail-open `if` filter, the FileChanged/StopFailure pipe-only matcher rule, the v2.1.267 and v2.1.295 gates, the plugin mods function-hook surface, and the security-guidance hook map all re-confirmed against the live docs; the Graft thread (44 comments) and the HN footprint (523 stories, several hundred) re-confirmed, and the open-issue counter refreshed to roughly 16.2k.
- 2026-11-07 - Re-verified out of rotation after the v2.1.319 release: the 33-event table, the five handler types, the fail-open `if` filter, the FileChanged/StopFailure pipe-only matcher rule, and the v2.1.267 and v2.1.295 gates all still present on the live docs, and the open-issue counter refreshed to roughly 16.8k.
- 2026-11-11 - Re-verified out of rotation after the v2.1.322 release: the 33-event table, the five handler types, the fail-open `if` filter, the FileChanged/StopFailure pipe-only matcher rule, and the v2.1.267 and v2.1.295 gates all still present on the live docs, and the open-issue counter refreshed to roughly 16.9k.
- 2026-11-13 - Re-verified out of rotation after the v2.1.323 release (2026-11-12): the 33-event table, the five handler types, the fail-open `if` filter, the FileChanged/StopFailure pipe-only matcher rule, and the v2.1.267 and v2.1.295 gates all still present on the live docs, and the open-issue counter refreshed to roughly 17.1k.
- 2026-11-14 - Re-verified out of rotation after the v2.1.325 release (2026-11-13): the 33-event table, the five handler types, the fail-open `if` filter, the FileChanged/StopFailure pipe-only matcher rule, and the v2.1.267 and v2.1.295 gates all still present on the live docs, and the open-issue counter refreshed to roughly 17.2k.
- 2026-11-20 - Re-verified out of rotation after the v2.1.329 release (2026-11-19): the 33-event table, the five handler types, the fail-open `if` filter, the FileChanged/StopFailure pipe-only matcher rule, and the v2.1.267 and v2.1.295 gates all still present on the live docs, and the open-issue counter refreshed to roughly 17.1k.
- 2026-11-22 - Re-verified out of rotation after the v2.1.330 release (2026-11-20): the 33-event table, the five handler types, the fail-open `if` filter, the FileChanged/StopFailure pipe-only matcher rule, and the v2.1.267 and v2.1.295 gates all still present on the live docs, and the open-issue counter refreshed to roughly 16.0k.
- 2026-11-25 - Fully re-verified in rotation after the v2.1.332 release (2026-11-25): the event count moved from 33 to 34 with the new `PreSkillShellCommand` event, which can refuse a skill or command's inline shell commands as it loads (on 2.1.331 and older a settings file naming it opens a dialog at start); the five handler types, the fail-open `if` filter, the FileChanged and StopFailure pipe-only matcher rule, the v2.1.267 and v2.1.295 gates, the plugin mods function-hook surface, and the security-guidance hook map all re-confirmed against the live docs, the Graft thread (44 comments) and the HN footprint (452 stories, several hundred) re-confirmed, and the open-issue counter refreshed to roughly 16.2k.
- 2026-12-02 - Settled the preflight license finding against the repository's LICENSE.md: all rights reserved by Anthropic PBC with use subject to Anthropic's Commercial Terms of Service, so the CLI is proprietary with no open-source license, now recorded in Status; the CHANGELOG pointer extended to the v2.1.333 and v2.1.334 hook fixes.
- 2026-12-04 - Extended the CHANGELOG pointer to the v2.1.335 and v2.1.336 entries (both 2026-12-03): an `Interrupt` hook event the changelog announces but the 34-event reference table did not yet list, and hooks with a status line that Claude Code now applies from an organization managed in Anthropic's Enterprise Admin Console; the counters refreshed (roughly 16.1k open issues, pushed 2026-12-04).
- 2026-12-05 - Extended the CHANGELOG pointer to the v2.1.337 entry (2026-12-04): hooks now receive `built_in` in the MCP server details, which Claude Desktop sets on its own servers, some of which run commands or control the computer; the event table still lists 34 events with `Interrupt` not yet listed; the counters refreshed (roughly 15.6k open issues, pushed 2026-12-05).
- 2026-12-08 - Extended the CHANGELOG pointer to the v2.1.339 entry (2026-12-07): Stop hooks no longer receive an earlier turn's reply in `last_assistant_message` when a turn ended with no text, HTTP hooks behind a company proxy change with the Bash sandbox on (`sandbox.network.allowedDomains`), and a coming auto-mode safety-check change is flagged for hooks that edit tool input; v2.1.338 recorded as unpublished (no changelog heading, release tag 404), and the `Interrupt` event is still absent from the 34-event table.
- 2026-12-09 - Extended the CHANGELOG pointer to the v2.1.340 entry (2026-12-08): auto mode no longer refuses many actions a hook had changed, HTTP hooks at `localhost` are no longer refused on some computers, SessionStart hooks' output reaches Claude again after an earlier message is edited in the desktop app, and Windows sessions use about a quarter less memory with faster hook starts on Bedrock, Vertex, and Foundry; the event table still lists 34 events with no `Interrupt` row, and the open-issue counter refreshed to roughly 14.0k.
- 2026-12-10 - Extended the CHANGELOG pointer to the v2.1.341 entry (2026-12-09): freezes fixed for sessions where a turn changes thousands of files a `FileChanged` hook watches, beside scheduled-task and auto-mode fixes, with no new hook event; the reference table re-confirmed still without an `Interrupt` row, and the open-issue counter refreshed to roughly 13.4k.
- 2026-12-11 - Fully re-verified in rotation with every cited URL re-fetched: the reference table now lists `Interrupt`, taking the event count from 34 to 35 (the v2.1.335 entry had announced it against the 34-event table), and the v2.1.345 entry (2026-12-10) adds `model` and `context_window.context_window_size` to tool, permission, and Stop hook payloads, surfaces failing background hooks (an `async` exit-code-2 message now reaches Claude), fixes `$CLAUDE_PROJECT_DIR` after `/cd` for project-settings hooks, and stops auto mode honoring approvals from skill, command, and agent hooks; the changelog train reads as skipping v2.1.342 to v2.1.344 (no headings, no release tags); the five handler types, the fail-open `if` filter, the FileChanged and StopFailure pipe-only matcher rule, the v2.1.267 and v2.1.295 gates, the plugin mods surface, and the security-guidance hook map all re-confirmed, the hooks-guide reference annotation re-grounded after its usage-cost clause left the page (the review-call estimate now grounds on the security-guidance page), the Graft thread re-confirmed at 44 comments, and the open-issue counter refreshed to roughly 13.1k.
- 2026-12-13 - Re-verified out of rotation after the v2.1.346 release: the 2026-12-12 annotation's no-hooks claim on that entry corrected against the re-fetched changelog, which does carry hooks content (InstructionsLoaded hooks now fire for a subfolder's `AGENTS.md` after `/cd`, built-in commands such as `/plan` and `/goal` no longer run twice when a new message interrupts a `UserPromptSubmit` hook, and auto mode checks Claude's edits to scripts that `PreToolUse` and `PermissionRequest` hooks run), with no new hook event and the 35-event reference table re-confirmed; the open-issue counter refreshed to roughly 12.4k.
- 2026-12-15 - Extended the CHANGELOG pointer to the v2.1.347 entry (2026-12-14): SessionStart hooks no longer append duplicate lines to `CLAUDE_ENV_FILE` at every resume and compaction (which could make every Bash command fail), SessionStart hook messages show again after `/clear`, plain text from `mcp_tool` hooks reaches Claude, plugin `InstructionsLoaded` hooks run as `claude -p` starts, and the `watchPaths` freeze is fixed, with mods' compaction-hook messages no longer returning on resume; no new hook event and the 35-event reference table re-confirmed; the open-issue counter refreshed to roughly 12.1k.

- 2026-12-16 - Extended the CHANGELOG pointer to the v2.1.348 entry (2026-12-15): `attachments` added to the `UserPromptSubmit` hook input (the images and documents sent with the prompt, with a file path for each image), a stderr warning when `claude -p` continues although a managed hook could not run, timed out, or returned invalid JSON, and auto mode no longer refusing Claude's first edit to common project files just because `PreToolUse` or `PermissionRequest` hooks mention them (a 2.1.346 regression); no new hook event and the 35-event reference table re-confirmed; the open-issue counter refreshed to roughly 12.3k.
## See also

- [Claude Code](../../harnesses/claude-code/index.md) - the harness these triggers live inside
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where the harness sits in the four-layer map
- [OpenChamber](../../surfaces/openchamber/index.md) - the cron-style counterpart for scheduled runs outside the session
- [Claude Code routines](../claude-code-routines/index.md) - the hosted scheduler that fires whole sessions where hooks fire inside one

## References

- https://code.claude.com/docs/en/hooks - event reference, handler types, matcher semantics, fail-open caution (re-fetched 2026-12-11 through the page's markdown form; the summary table now 35 events with `PreSkillShellCommand` and `Interrupt`, the five handler types, and the v2.1.267 and v2.1.295 matcher and `onFailure` gates all still present)
- https://code.claude.com/docs/en/hooks-guide - quickstart and deterministic-control framing (re-fetched 2026-12-11; the usage-cost clause the earlier reads cited is gone from the page)
- https://code.claude.com/docs/en/security-guidance - the official plugin built entirely on hooks (re-fetched 2026-12-11; the SessionStart, UserPromptSubmit, PostToolUse, Stop hook map and the one-review-call-per-turn estimate still present)
- https://github.com/anthropics/claude-code - repository scale, as of 2026-12-05 (open-issue counter re-verified 2026-12-11)
- https://raw.githubusercontent.com/anthropics/claude-code/main/LICENSE.md - the license file, two sentences reserving all rights (Anthropic PBC) and making use subject to Anthropic's Commercial Terms of Service, so GitHub reports no license (fetched 2026-12-02) <!-- preflight-license: unknown -->
- https://news.ycombinator.com/item?id=49299985 - third-party hooks tooling (Graft) and community scrutiny of its benchmark claims (re-fetched 2026-11-25, 44 comments)
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md - the v2.1.332 entry (2026-11-25) adding the `PreSkillShellCommand` hook event and its 2.1.331-and-older dialog note (fetched 2026-11-25); the v2.1.333 and v2.1.334 entries (2026-11-30 and 2026-12-01) with their hook fixes (a late-loading plugin's SessionStart hook, `/hooks` hiding matcher-gated plugin hooks, HTTP-hook `watchPaths` on `CwdChanged` and `FileChanged`, and an eight-wake cap on an `asyncRewake` exit loop; fetched 2026-12-02); the v2.1.335 entry (2026-12-03) announcing an `Interrupt` hook event absent from the reference table as of 2026-12-05, and the v2.1.336 entry (2026-12-03) adding hooks and a status line managed through Anthropic's Enterprise Admin Console and keeping an organization's `ANTHROPIC_BASE_URL` from managed hooks; the v2.1.337 entry (2026-12-04) adding `built_in` to the MCP server details hooks receive, set by Claude Desktop on its own servers, some of which run commands or control the computer (re-fetched 2026-12-05; the v2.1.339 entry (2026-12-07) fixing Stop hooks receiving an earlier turn's reply in `last_assistant_message`, changing how HTTP hooks are sent behind a company proxy with the Bash sandbox on, and adding the auto-mode warning for hooks that edit tool input, with v2.1.338 absent (no changelog heading and no release on 2026-12-08); the v2.1.340 entry (2026-12-08) fixing auto mode's refusal of hook-changed actions, HTTP hooks at `localhost`, SessionStart hooks' output after an edited earlier message, and Windows memory use and hook-start times (fetched 2026-12-09); the v2.1.341 entry (2026-12-09) fixing freezes for sessions where a turn changes thousands of files a `FileChanged` hook watches, beside scheduled-task and auto-mode fixes (fetched 2026-12-10); the v2.1.345 entry (2026-12-10) adding `model` and `context_window.context_window_size` to what tool, permission, and Stop hooks receive, surfacing failing background hooks (an `async` hook exiting with code 2 now gets its message to Claude), fixing `$CLAUDE_PROJECT_DIR` for project-settings hooks after `/cd`, and changing auto mode to ignore approvals from hooks of skills, commands, and agents (re-fetched 2026-12-11; the train carries no v2.1.342 to v2.1.344 headings; the v2.1.346 entry (2026-12-11) carries no new hook event but does carry hooks content (InstructionsLoaded hooks now fire for a subfolder's `AGENTS.md` after `/cd`, built-in commands such as `/plan` and `/goal` no longer run twice when a new message interrupts a `UserPromptSubmit` hook, and auto mode now checks Claude's edits to scripts that `PreToolUse` and `PermissionRequest` hooks run; re-fetched 2026-12-13; the v2.1.347 entry (2026-12-14) fixing SessionStart hooks' duplicate `CLAUDE_ENV_FILE` appends at every resume and compaction, SessionStart hook messages after `/clear`, plain text from `mcp_tool` hooks reaching Claude, plugin `InstructionsLoaded` hooks running as `claude -p` starts, and the `watchPaths` freeze on a huge folder, with mods' compaction-hook messages no longer returning on resume, and no new hook event (fetched 2026-12-15)
