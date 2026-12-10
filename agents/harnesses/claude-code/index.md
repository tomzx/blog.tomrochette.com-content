---
title: Claude Code
created: 2026-08-22
updated: 2026-12-10
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, anthropic, developer-tools]
readability: 3
audience_notes: >
  Engineers who already drive a terminal coding agent and are deciding whether to standardize on Anthropic's harness.
  Assumes familiarity with the edit-test-commit loop and MCP.

---

Claude Code is Anthropic's agentic coding tool: a terminal-first harness that also runs as IDE extensions, a desktop app, on the web, and from Slack.

**It is the most complete harness platform shipping today, and also the most expensive way to run the same tokens, because you pay a large per-request baseline for orchestration whether you use it or not.**

## What it is

The CLI (`claude`) runs the edit-test-commit loop locally with permissions, hooks, skills, subagents, and MCP support.
The same engine surfaces in VS Code and JetBrains extensions, a desktop app, the web (claude.ai/code), mobile, and Slack.
**Sessions move between them (`claude --teleport` pulls a web session back to the terminal).**
Routines run scheduled tasks in the cloud, and the Agent SDK wraps the harness for custom agents.
The npm install is deprecated in favor of a native installer; third-party providers (Bedrock, Vertex) work in the CLI and IDE extensions.

## Status

**Active and dominant.**
The `anthropics/claude-code` repository shows about 150.9k stars and about 15.0k open issues and pull requests as of 2026-10-15; it hosts plugins, docs, and the issue tracker rather than the CLI source, which is proprietary.
The vendor's official Code Review plugin had about 438,525 installs as of 2026-10-16 and runs five parallel reviewers, an in-product sibling recorded here as ecosystem evidence rather than profiled on its own.
Bello ([Makson179/Bello](https://github.com/Makson179/Bello)) is third-party wrapper tooling over this harness and Codex: it puts a supervisor, a reviewer, an adversary, and a log distiller around the coder, each optional and on its own model, so I record it here as ecosystem evidence rather than profiled on its own.
Continuous Claude ([AnandChowdhary/continuous-claude](https://github.com/AnandChowdhary/continuous-claude)) is third-party loop tooling over this harness: a Bash script that runs Claude Code on a new branch, opens a pull request with the GitHub CLI, watches its checks, and merges on success or discards on failure, with a shared markdown file carrying notes between iterations; its Show HN of November 15, 2025 drew 170 points and 62 comments, its eleven top-level comments all from other users, and it has its own note in the orchestration category, [Continuous Claude](../../orchestration/continuous-claude/index.md) (MIT, 1,387 stars as of 2026-12-05, v0.24.9 of September 27, 2026).
CC-Connect ([chenhg5/cc-connect](https://github.com/chenhg5/cc-connect)) is third-party chat-bridge tooling over this harness and other coding agents: its README describes bridging agents running on your machine into the messaging platforms you already use, and I record it here as ecosystem evidence rather than profiled on its own, at 16,582 stars and 1,809 forks as of 2026-12-05, v1.5.5 (December 4), a license the GitHub API does not detect beside an MIT badge in its README, and one 1-point Show HN thread.
Metabot ([xvirobotics/metabot](https://github.com/xvirobotics/metabot)) is third-party workbench and chat-bridge tooling over Codex, Kimi Code, and this harness: its README runs those engines from Lark, Telegram, Slack, WeChat, or a web console, with Codex the default engine, Kimi Code a first-class engine, and Claude Code kept as a compatible engine so existing sessions keep running, and I record it here as ecosystem evidence rather than profiled on its own (MIT, 1,015 stars and 167 forks as of 2026-12-05, v1.3.4 of October 26).
The vendor's older security path, the anthropics/claude-code-security-review GitHub Action (7,071 stars as of 2026-11-24, MIT), has had no commit since 2026-02-11 and carries 100 open issues, so I treat it as dormant, with the CLI's own `/security-review` command and the Code Review plugin carrying the function.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=anthropics/claude-code&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=anthropics/claude-code&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=anthropics/claude-code&type=date&legend=top-left" />
</picture>

Shipping pace in 2026 is high: projects for supervising groups of parallel agents (September 17), dynamic workflows across tens of parallel subagents (May 28), agent view (May 11), routines (April), computer use (March).
On models, Fable 5.2 (API ID `claude-fable-5-2`) is the vendor's pick for demanding reasoning and long-horizon agentic work at $8/$40 per Mtok with a 1M context window and a 128K token max output, the `fable` alias resolves to it outside Claude apps gateway sessions, and it requires Claude Code v2.1.321 or later (vendor docs read 2026-12-03).
The adoption story now has a practitioner field report behind it: PostHog's agent-factory write-up (October 21, 2026) describes engineers shipping 5x more pull requests on 1.5x the headcount with Claude Code and its Agent SDK at the core, Scout timers whose complexity hunters merged 47 pull requests in 30 days with other agents doing most of the reviewing, a StampHog auto-approver clearing about 30 percent of pull requests for about $910 a month in tokens, and a ReviewHog reviewer returning deep reviews in 30 minutes against half a day for humans, with reverts falling from 1.5 to 0.25 percent between January and August 2026.

## Strengths

- **The broadest surface coverage of any harness**: terminal, IDE, desktop, web, mobile, Slack, CI.
- Skills, hooks, subagents, and scheduled routines are the deepest operations layer in the field.
- Sessions are portable across surfaces in one product.
- First-party pairing with Claude models, which are trained against its tool syntax.

## Cautions

- **The harness baseline is heavy**: an independent proxy study measured about 33k input tokens sent before the user's prompt on a minimal task, versus about 7k for OpenCode.
The same study measured mid-session cache re-writes up to 54x and a 4.2x token multiplier on a two-subagent fan-out (July 2026 snapshot).
- The same study found 2.1.207 ignored `AGENTS.md` and only read `CLAUDE.md`, so cross-tool instruction files silently do nothing.
- The September 2026 `AGENTS.md` rollout repeated the pattern of silent partial support: the 2.1.277 feature shipped as a built-in plugin gated behind a remote flag that telemetry-disabled sessions could not fetch, so those installs had no `AGENTS.md` support until 2.1.281 enabled it with telemetry off ([issue 95690](https://github.com/anthropics/claude-code/issues/95690), [changelog](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)).
- The account email check widened in 2.1.334: it now also refuses your git email as a client's identity, and runs with an API key, Bedrock, or Google Cloud's Agent Platform; the Privacy plugin turns it off ([changelog](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)).
- Cloud sessions load the plugins and mods in a repository's `.claude/skills` (2.1.335), and a hook that reaches out of its plugin's folder with `../` fails there and can block shell commands, so a skills folder shared between local and cloud runs needs folder-relative hook paths ([changelog](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)).
- Since 2.1.337 (published December 4, 2026) the MCP server details that hooks receive carry `built_in`, a field Claude Desktop sets on its own servers, some of which run commands or control the computer ([changelog](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)).
- Auto mode's built-in safety check is ending for sessions that connect to Anthropic directly or through a gateway and do not get the server-side check that replaces it, a change 2.1.339 warns about, including for hooks that edit tool input after it ends ([changelog](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)).
- The client binary is closed; a June 2026 reverse-engineering post found hidden Unicode markers in the system prompt encoding the user's API base URL and timezone classification, and the March 31, 2026 npm sourcemap leak exposed roughly 512k lines of internals Anthropic had not documented.
- Cost complaints on API-billed usage are a running theme in community threads.

## Pricing

Included in Claude Pro ($17/month annual, $20 monthly), Max 5x ($100/month), and Max 20x ($200/month), subject to usage limits.
**Alternatively, pay per token through the Anthropic Console or a cloud provider.**
Price and plan changes are at Anthropic's discretion, per the product page.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | Claude plans | Baseline: included in Pro ($17/mo annual, $20 monthly), Max 5x $100/mo, Max 20x $200/mo, subject to usage limits; per-token billing via the Anthropic Console or cloud providers. | [claude.com/product/claude-code](https://claude.com/product/claude-code) |

## Compared to

- [Codex](../codex/index.md): the other subscription-first platform, but its CLI is Apache-2.0; choose it if you live on OpenAI models.
- [OpenCode](../opencode/index.md): the lean open alternative, roughly a fifth the baseline tokens in the July 2026 proxy study; choose it when you pay for tokens yourself.
- [Gemini CLI](../gemini-cli/index.md): was the free outlier, now consumer-superseded by Antigravity CLI.

## Bottom line

**Recommended for teams standardized on Claude models who will actually use the orchestration layer.**
I run it where someone else pays the token bill, and reach for OpenCode when I pay it myself.
Not for the token-frugal or for anyone who needs an open, auditable client.

## Changes

- 2026-08-22 - Created in the Harnesses category seed with the prompt-steganography and token-overhead findings recorded.
- 2026-08-22 - Removed the type field per the section-wide owner rules change.
- 2026-08-23 - Style conformance pass: bolded section key insights, split the longest sentences, named the proxy-study referent, and set the updated field.
- 2026-08-24 - Refreshed repository scale to about 142.8k stars and about 15.2k open issues and PRs, correcting a materially understated issue count.
- 2026-08-26 - Grounded the March 2026 sourcemap-leak caution with the dated event and HN thread, swapped a dead citation for its archive snapshot, and added a first-person bottom line.
- 2026-08-27 - Canonicalized the reference to claude.com after Anthropic's domain move.
- 2026-09-08 - Corrected two feature-timeline months against the cited product page (routines in May, computer use in April).
- 2026-09-10 - Canonicalized the sandboxing docs reference to code.claude.com.
- 2026-09-12 - Corrected two more feature-timeline months against the live product page.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-26 - Added the September 2026 caution that the 2.1.277 AGENTS.md rollout was gated behind a remote flag telemetry-disabled sessions could not fetch, fixed in 2.1.281, grounded in issue 95690 and the changelog, and refreshed repository scale.
- 2026-09-26 - Linked the Claude plans note in the new Model access category, where the subscription that meters this harness is tracked with its price history.
- 2026-09-29 - Refreshed repository scale (about 148.5k stars, about 13.6k open issues and pull requests).
- 2026-10-07 - Added the anthropics/claude-code star history chart to the Status section.
- 2026-10-16 - Recorded the official Code Review plugin (about 438,525 installs, five parallel reviewers) as ecosystem evidence in Status per the vendor-sibling fold precedent.
- 2026-10-25 - Rotation re-verification, every cited reference live and the changelog head confirming the v2.1.310 train; also repaired this Changes section's ordering, which had the 2026-10-16 bullet above the creation bullet against the oldest-first rule.
- 2026-10-27 - Recorded the v2.1.311 release (October 26), whose headline fix turns the 1M-context overage stop into an automatic compaction and continue, alongside self-hosted-runner idle-hold flags, subagent MCP connection-race fixes, and a MEMORY.md staleness fix after compaction.
- 2026-10-28 - Recorded the v2.1.312 release (October 27): gateway OIDC `user_id_claim`, click-to-send for queued messages, a fix for Claude overwriting a large CLAUDE.md or rules file it had only seen the start of, per-directory skills found after a deeper `cd`, and hook concurrency capped at 24 per session.
- 2026-10-28 - Folded the PostHog agent-factory field report (October 21, 2026) into Status as ecosystem evidence per the field-report ruling: 5x pull requests on 1.5x headcount, 47 complexity-hunter PRs in 30 days, StampHog auto-approving about 30 percent of PRs for about $910 a month, and reverts down from 1.5 to 0.25 percent.
- 2026-10-30 - Recorded the v2.1.314 release (October 30): `permissions.blockWritesOutsideWorkingDirectories` refusing out-of-working-directory writes in every permission mode, IdP-group-gated gateway upstreams, `guardrail_trace` for Bedrock upstreams, idle compaction in VS Code and Claude Desktop's Code tab, and the fix batch from effort-level retries and Bedrock image compaction to the `.git/index.lock` race.
- 2026-11-07 - Rotation re-verification, re-fetching every cited reference (all live): recorded the train moving from 2.1.315 (October 30) to 2.1.319 (November 6, npm latest; the stable dist-tag still parked at 2.1.311), whose headline items are MCP tasks backgrounded in the terminal, `permissions.denyInsteadOfPrompting`, auto mode going ask-or-deny with no classifier fallback when telemetry or feature flags are off (opt back in with `CLAUDE_CODE_AUTO_MODE_SERVER=1`), login-expiry visibility in `claude auth status` and `claude -p`, pooled group budgets and layered `policy_mode` on Claude apps gateways, and a check that asks before a web or shell tool call sends your account email to the network.
- 2026-11-11 - Recorded the train reaching v2.1.322 (November 10): Vertex fast mode in the global, us, and eu regions with standard-speed fallback (v2.1.322), Claude Fable 5.2 as the default Fable model at 1M context and $8/$40 per Mtok with `--settings` for remote-control and an MCP OAuth secret-leak fix (v2.1.321, November 9), gateway auto-mode hardening with an opt-out environment switch (v2.1.319, November 6), mod-permission records and `assume_role` on mantle upstreams (v2.1.318, November 4), and pooled group budgets with a `CLAUDE_CODE_DISABLE_ULTRATHINK` switch (v2.1.316, October 31).
- 2026-11-14 - Recorded the train reaching v2.1.325 (November 13, no v2.1.324 was published): Code Mode, an experimental opt-in where Claude writes JavaScript to call its tools, with plugin version-range gating through `engines["claude-code"]`, plugin-validate type checking of TypeScript hooks modules, a usage-credits options menu, 30-second hook progress heartbeats for SDK hosts, and `.docx` Artifact support in v2.1.323 (November 12), then a zstd response-decoding security fix, a policy-block continuation hint, bare-repository and `--separate-git-dir` worktree fixes for `/security-review`, per-model subagent context sizing fixes, and gateway context-length compaction recovery in v2.1.325, against the GitHub releases API.
- 2026-11-19 - Recorded the train reaching v2.1.328 (November 19): auto mode for Claude Opus 4.6 and Sonnet 4.6 on Bedrock, Agent Platform, Foundry, and the Claude apps gateway with interactive sessions starting in it when no permission mode is set, `"onFailure": "block"` for mcp_tool hooks, and fixes from zsh `=cmd` expansion stopping Bash commands and auto compaction reusing the session's earlier system prompt, to MCP tools whose input schema starts with anyOf, oneOf, or allOf going missing on third-party providers, after v2.1.327 (November 17) added `claude mcp add-json <name>` reading server JSON from stdin so tokens stay off the command line, a /status list of broken agent, skill, command, and output-style files with never-matching hook matchers, attributionProject billing-group naming for gateways, and an /export overwrite confirmation, against the changelog.
- 2026-11-20 - Recorded the train reaching v2.1.329 (published November 19): a trust dialog naming where a folder's hooks are declared, managed-settings hook-failure warnings in non-interactive hosts, /tasks listing this session's scheduled tasks, /loop wakeups, the goal, and conversation forks with x stopping one after asking, a Server message row in /mcp showing a remote HTTP server's JSON-RPC refusal, a Marketplace auto-update row in /status, Code Mode usable while OpenTelemetry events and metrics stay on with each tool call's code sending its events, and fixes from `~/.claude.json` resetting to defaults during unreadable saves and repeated macOS sign-outs to `/terminal-setup` corrupting VS Code settings files, IDE-diff saves losing trailing newlines and BOMs, and /teleport session picks replacing the open conversation, against the GitHub releases API.
- 2026-11-21 - Recorded the train reaching v2.1.330 (published November 20): sign-in for organizations managed in Anthropic's Enterprise Admin Console, with `claude auth login` applying the organization's settings and cloud provider or gateway, easel, a built-in mod that draws charts when asked and under MCP metrics results on Pro, Max, and where available Team and Enterprise on macOS and Linux (off in `/config`), `CLAUDE_CODE_FULL_SIGN_IN_LINK=1` for printing the full sign-in link, and a self-hosted-runner `--start-dir`/`SELF_HOSTED_RUNNER_START_DIR` starting work inside a chosen repository folder, against the GitHub releases API.
- 2026-11-24 - Recorded the train reaching v2.1.331 (published November 23): Code Mode in terminal sessions on Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, and Claude Platform on AWS, an API connectivity section in `claude doctor`, `oidc.groups_jsonpath` on Claude apps gateways, `gen_ai.usage.*` fields on `claude_code.llm_request` trace spans, `optionalDependencies` in plugin manifests, `CLAUDE_CODE_DISABLE_RESPONSE_COMPRESSION` for proxies that cut compressed responses, and a notice that managed `extraKnownMarketplaces` entries auto-update by default on or after November 30, 2026 unless opted out, with fixes from MCP tool calls hanging up to 30 minutes on malformed local or WebSocket replies to compaction losing quoted XML content and a rewind deleting files after a failed restore.
- 2026-11-24 - Recorded the vendor's claude-code-security-review GitHub Action (7,071 stars as of 2026-11-24, MIT, no commit since 2026-02-11) in Status as a dormant sibling of the Code Review plugin, resolving its 2026-10-28 report-only routing to code-review.
- 2026-11-25 - Rotation re-verification, re-fetching every cited reference (all live): recorded the train reaching v2.1.332 (published November 25): skills from MCP servers in beta, shown as `server:skill` in the `/` menu, a `PreSkillShellCommand` hook event that can refuse a skill or command's inline shell commands as it loads, "Always deliver" for held messages from other sessions, a footer line while a flagged message has the session on a different model until `/model` picks one, an OpenTelemetry `assistant_response` event for text sent through SendUserMessage or Cowork's message tool when response logging is on, and a batch of freeze fixes (permission rules with several wildcards checked against a long command, hooks that print without end, a local MCP server flooding its standard output, and opening a rewind point after a large tracked file was rewritten), against the GitHub releases feed.
- 2026-12-01 - Recorded the train reaching v2.1.333 (published November 30): REVIEW.md support in `/code-review`, so local reviews follow the root REVIEW.md on the default branch, stopping one running agent of a workflow while the others continue, a `spend_limit_reached` error code on the gateway's 429 for a reached spend limit, and `CLAUDE_CODE_DISABLE_POWERSHELL_PARSER_OVERLAP=1`.
- 2026-12-02 - Recorded the train reaching v2.1.334 (published December 1; npm latest and next, the stable dist-tag still 2.1.331): a `/model` search box once the list passes 25 models, an Auto-compact window row in `/config`, the per-model auto compaction setting moved to near 400K on most current 1M models (rolling out, already on with third-party providers or telemetry off), `placement: "full"` and `Client` `autoFocus` for a mod pane that fills the terminal in fullscreen mode, `cacheWrite5m`, `cacheWrite1h`, and `longPrompt` keys in `modelPricing` and gateway `pricing.overrides`, `claude gateway --config <file> --check config`, folder-level REVIEW.md files in `/code-review`, `/desktop` and `claude --desktop` on Windows Arm, One-time and Custom frequencies for cloud scheduled tasks, the account email check now also refusing the git email and running with an API key, Bedrock, or Agent Platform (the Privacy plugin turns it off), and fixes from a plugin's SessionStart hook skipped in terminal and background sessions when the plugin finished loading after the session started (a mod on that event can now hear it twice), `prompt.attachment` hooks not asked again on resume after a plugin update, `CwdChanged` and `FileChanged` hooks ignoring `watchPaths` from HTTP hooks, scheduled tasks with a cron step over 59 minutes or 23 hours listed at an interval they never run at, cloud tasks skipping a run when a saved GitHub token expired, Code Mode subagents failing in 2.1.333 with "Agent stalled", sessions with more than 4,096 skills losing prompt cache on every resume, needless auto-compaction after a response hit the output limit, resuming an unchanged worktree dropping an unpushed commit, and MCP servers at high CPU on a zero retry delay, against the GitHub releases API and the changelog.
- 2026-12-03 - Recorded the train reaching v2.1.335 (published December 3; npm latest and next, the stable dist-tag now 2.1.332): `claude mcp add --web` adding a remote MCP server as a claude.ai connector from the terminal on paid plans, Tab completion for `/model`, `/effort`, `/mcp`, `/advisor`, `/tui`, and `/color` arguments, click to view a file beside the chat in fullscreen, cloud sessions loading the plugins and mods in a repository's `.claude/skills`, `/claude-api harness-audit` finding agent harness code written for older models and proposing fixes as a diff, `/desktop` on Linux, and an `Interrupt` hook event naming who stopped the turn; lifted the account email check into Cautions, since 2.1.334 widened it to the git email and to API-key, Bedrock, and Agent Platform sessions, against the releases API, the changelog, and npm's dist-tags endpoint.
- 2026-12-03 - Added the Fable 5.2 lineup facts to Status against the vendor's model pages: the `claude-fable-5-2` API ID and the 128K token max output beside the 1M context and $8/$40 per Mtok, the `fable` alias resolving to it outside Claude apps gateway sessions, and the v2.1.321 minimum version.
- 2026-12-04 - Recorded the train reaching v2.1.336 (published December 3): hooks and a status line applied from an organization managed in Anthropic's Enterprise Admin Console, a base URL on Amazon Bedrock, Mantle, Google Cloud's Agent Platform, and Microsoft Foundry connections in those organizations, the `allowedAdminConsoleOrgUUIDs` managed setting, `BASH_DEFAULT_BACKGROUND_TIMEOUT_MS`, and fixes for a freeze on very large diffs, a worktree exit hanging on a blank prompt, and 30-second subagent delays where `git status` is slow; added the cloud `.claude/skills` hook `../` failure to Cautions.
- 2026-12-05 - Recorded the train reaching v2.1.337 (published December 4): `/plugin install <git address>` in the terminal for `git@`, `https://`, and `owner/repo` addresses, picture cards for mods, and mods' pane and UI additions; added Bello (Makson179/Bello) to Status as ecosystem evidence, a wrapper that drives Codex and Claude Code as its coders, per its README. Rotation re-verification: every cited reference re-fetched, the telemetry-gating HN thread re-read at 486 points.
- 2026-12-05 - Added the 2.1.337 "Run in background" entry to the release record: a running skill can keep running in the background in Desktop, cloud, and Remote Control sessions, except on third-party providers, and `background: false` in its frontmatter keeps it in the conversation.
- 2026-12-05 - Recorded CC-Connect (chenhg5/cc-connect) and Continuous Claude (AnandChowdhary/continuous-claude) in Status as ecosystem evidence rather than standalone notes: a chat bridge over locally running coding agents and a Bash loop that runs Claude Code to a merged or discarded pull request, per their READMEs and Continuous Claude's 170-point Show HN thread.
- 2026-12-05 - Pointed the Continuous Claude line at its new orchestration note and recorded Metabot (xvirobotics/metabot) in Status as ecosystem evidence rather than a standalone note: a self-hosted workbench and chat bridge over Codex, Kimi Code, and Claude Code, per its README.
- 2026-12-05 - Added the 2.1.337 `built_in` entry to the release record: the MCP server details that hooks receive now carry `built_in`, which Claude Desktop sets on its own servers, some of which run commands or control the computer.
- 2026-12-07 - Landed the 2.1.337 `built_in` hook detail in the body, which the 2026-12-05 bullet had recorded as added while no body text carried it: since 2.1.337 the MCP server details that hooks receive carry `built_in`, set by Claude Desktop on its own servers, some of which run commands or control the computer; the changelog Reference annotation now names it. Rotation re-verification: every cited reference re-fetched and its annotation's figures checked against the pages, the PostHog field-report source re-read.
- 2026-12-08 - Recorded the train reaching v2.1.339 (published December 7; npm next, with the latest dist-tag still 2.1.337 and stable 2.1.332): Haiku 5.5 in `/model` on Bedrock, Vertex and Foundry, a prompt before a conversation continues under a different account or organization, with `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` to turn the dialog off, Remote Control, `/background` and `/fork` in Code Mode, warnings that auto mode's built-in safety check is ending for sessions connecting directly or through a gateway, messages, tools and a `from` option in `$.model.complete` and `$.model.stream`, and fixes for worktrees removed with saved work in them, Edit rewriting every line ending in mixed CRLF and LF files, and a first message after a pause sent twice, against the GitHub releases API and npm's dist-tags endpoint.
- 2026-12-08 - Rotation re-verification, re-fetching every cited reference: the changelog reference now reads the train ending at 2.1.339, the 486-point telemetry thread and the 2,095-point sourcemap thread hold, and the ending of auto mode's built-in safety check moved into Cautions.
- 2026-12-09 - Recorded the train reaching v2.1.340 (published December 8; npm next, with the latest dist-tag still 2.1.337 and stable 2.1.332): `lockedEffortLevel` in managed settings locking the effort level for the organization, Google sign-in in `/login` for Vertex AI organizations managed in Anthropic's Enterprise Admin Console (used in place of the user's own gcloud credentials), warnings when an organization-set plugin cannot be installed and when `claude -p` cannot save its transcript, `managed.require_loaded_settings` refusing gateway requests from clients that have not loaded the organization's settings, sign-ins plus each request's IP address and user agent added to gateway audit events, startup warnings for four settings Claude Desktop stops accepting on December 17, 2026 (such as `chatTabEnabled`), and fixes for crashes in Intel (x64) Linux containers on Apple-silicon Macs, messages missing from a resumed conversation after a mid-response kill, and hangs when git does not respond, against the GitHub releases API and npm's dist-tags endpoint.

- 2026-12-10 - Recorded the train reaching v2.1.341 (published December 9; npm next, with the latest dist-tag still 2.1.337 and stable 2.1.332): `customHeadersHelper`, a setting for a command that adds HTTP headers to model requests for gateways that need a short-lived token, sessions no longer starting in auto mode when `"defaultMode": "default"` sits at the top level of managed or user settings, and a fix for plugins and skills from the claude.ai account not syncing when telemetry is disabled; repaired the Changes order that had the 2026-12-08 rotation bullet sitting after the 2026-12-09 release bullet.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where this harness sits in the four-layer map
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - the review surface this harness's output still has to survive
- [agent-skills-that-render](../../../agent-skills-that-render/index.md) - making the skills layer of this harness render correctly
- [OpenCode](../opencode/index.md) - the measured counterpoint on harness token overhead
- [Claude plans](../../model-access/claude-plans/index.md) - the subscriptions that meter this harness, now tracked with their price history

## References

- https://code.claude.com/docs/en/overview - surfaces, skills, hooks, subagents, routines, installation
- https://platform.claude.com/docs/en/about-claude/models/overview - Fable 5.2's `claude-fable-5-2` API ID, $8/$40 per MTok pricing, 1M context window, and 128K token max output, read 2026-12-03
- https://code.claude.com/docs/en/model-config - the `fable` alias resolving to Fable 5.2 outside Claude apps gateway sessions and the v2.1.321 minimum version, read 2026-12-03
- https://claude.com/product/claude-code - pricing tiers and 2026 feature timeline
- https://github.com/anthropics/claude-code - repository scale (about 150.9k stars) and npm deprecation, as of 2026-10-15
- https://github.com/anthropics/claude-code/issues/95690 - the report that AGENTS.md support was gated behind a remote flag only fetched when telemetry was on
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md - the 2.1.277 AGENTS.md addition and the 2.1.281 fix for telemetry-disabled sessions, re-fetched 2026-12-08 with the train ending at 2.1.339, whose `built_in` addition to the MCP server details hooks receive is carried in Cautions
- https://github.com/anthropics/claude-code-security-review - the dormant security-review GitHub Action behind the Status sentence: 7,071 stars as of 2026-11-24, MIT, last commit 2026-02-11, no releases
- https://news.ycombinator.com/item?id=49814947 - the 486-point September 23, 2026 thread that surfaced the telemetry gating
- http://web.archive.org/web/20260814104128/https://thereallo.dev/blog/claude-code-prompt-steganography - independent analysis of hidden prompt markers (archived; the live site blocks automated fetches)
- https://systima.ai/blog/claude-code-vs-opencode-token-overhead - measured baseline, cache, and subagent token costs (July 2026)
- https://news.ycombinator.com/item?id=47584540 - the March 31, 2026 npm sourcemap-leak discussion (2,095 points)
- https://pauldambra.dev/2026/10/machinists-not-tailors.html - the PostHog agent-factory field report: 5x PRs on 1.5x headcount, the 47-PR complexity hunters, StampHog's 30 percent auto-approval at about $910 a month, and the revert-rate trend (re-fetched 2026-12-07)
- https://github.com/Makson179/Bello - Bello's README: a supervisor, reviewer, adversary, and log distiller around a coder on Codex, Claude Code, or an API provider (fetched 2026-12-05)
- https://github.com/chenhg5/cc-connect - CC-Connect's README: a bridge carrying locally running coding agents into messaging platforms (fetched 2026-12-05)
- https://github.com/AnandChowdhary/continuous-claude - Continuous Claude's README: the branch, commit, pull request, checks, merge or discard loop (fetched 2026-12-05)
- https://github.com/xvirobotics/metabot - Metabot's README: the Codex, Kimi Code, and Claude Code engines and the chat platforms it bridges (fetched 2026-12-05)
- https://news.ycombinator.com/item?id=45938517 - Continuous Claude's Show HN of 2025-11-15, 170 points and 62 comments with eleven top-level comments from other users (read through the Algolia API 2026-12-05)
