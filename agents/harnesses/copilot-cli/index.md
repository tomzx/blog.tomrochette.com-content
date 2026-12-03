---
title: Copilot CLI
created: 2026-10-05
updated: 2026-12-03
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, github, microsoft, terminal]
readability: 3
audience_notes: >
  Engineers choosing a terminal coding agent, especially ones already holding a Copilot seat or living inside GitHub's ecosystem.
  Assumes you know what MCP, ACP, and a subscription credit meter are.
---

Copilot CLI is GitHub's terminal coding agent: a proprietary `copilot` command that runs the Copilot agent interactively or headlessly, included in every Copilot plan from the Free tier up.

**Copilot CLI is the default harness of the world's largest developer platform, and its differentiator is not capability but adjacency: it is the only harness that drives GitHub.com (issues, pull requests, Actions workflows) as a first-party citizen, now with preview support for delegating to its own rivals.**

## What it is

An interactive TUI with a default ask/execute mode and a plan mode (Shift+Tab), plus steering through queued follow-up messages and inline feedback when you reject a tool call.
The programmatic form is `copilot -p` with `--allow-tool`, `--deny-tool`, and `--allow-all-tools` flags scoping what runs unattended.
The feature surface is platform-class: MCP servers, combined custom instruction files, custom agents it delegates common tasks to, hooks, skills, Copilot Memory for repository facts, computer use on macOS and Windows local sessions, and automatic compaction at 95 percent of the context window.
First-party sandboxing is built in and in public preview: local sandboxing via `/sandbox enable`, and whole cloud-hosted sessions via `copilot --cloud` that inherit Copilot cloud-agent firewall policies.
Models are a multi-vendor roster (Claude through Opus 5.5 and Fable 5.1, GPT-6.x, Gemini 3.8 Flash, Grok 4.7, Kimi K3, and Microsoft's MAI), selected with `/model` and metered in GitHub AI Credits, with 1M-token context and reasoning levels on supported models.
BYOW works through environment variables (`COPILOT_PROVIDER_*`) for any OpenAI-compatible endpoint including Ollama and vLLM, plus Azure and Anthropic, provided the model supports tool calling and streaming.
An ACP server lets ACP-speaking editors host it, and GitHub's own plans page lists Zed as a destination.
Distribution is npm (`@github/copilot`), a Homebrew cask, WinGet, an install script, and direct downloads; the `github/copilot-cli` repository hosts releases and documentation, not source.

## Status

**Active and enormous in distribution.**
Public preview launched September 25, 2025, and general availability followed on February 25, 2026.
The npm package's latest stable build is 1.0.119 (published December 2, promoting the 1.0.119-0 through 1.0.119-4 prereleases that ran December 1 to 2; its notes, dated December 2, add a Change session directory tool in Settings that moves the session's tools to another existing directory mid-session without reloading project configuration, automatic resumption of saved local sessions when a terminal supporting the Program Resume Protocol (OSC 7577) restarts, plugin updates reporting which plugins changed, Up recalling prompts submitted with Enter and canceled with Ctrl+C before they were sent, and the concise transcript showing tool calls as awaiting approval), after 1.0.118 (published December 1, promoting the 1.0.118-0 through 1.0.118-3 prereleases that ran November 27 to December 1; its notes, dated December 1, make the concise transcript the default with Ctrl+O stepping through collapsed, grouped, and detailed views, add `COPILOT_ALLOW_PROCESS_SPAWN=0` to stop the runtime launching child processes including shell commands and Git, an SDK session option excluding session-owned extensions, and natural-language schedules for `/after`, `/every`, and `/loop`), after 1.0.117 (published November 27, 2026, promoting the 1.0.117-0 through 1.0.117-5 prereleases that ran November 25 to 27; its notes, dated November 27, add `sandbox.userPolicy.network.extraCaCertificates` for custom CA certificates behind TLS-intercepting proxies, explicit tool exposure so custom agents can opt in to tools, autopilot asking before launching each extension instead of denying every extension with no one to approve, and an MCP server's session or location approval no longer covering Copilot's built-in requests when the server's name matches a built-in permission type), after 1.0.116 (published November 25, 2026, promoting the 1.0.116-0 through 1.0.116-5 prereleases that ran November 24 to 25; its notes, dated November 25, add a build-time JSON Schema for extension manifests, a "Jump to latest" control in the fullscreen timeline, context size chosen per supported model in ACP-compatible editors, an `env` setting for every process Copilot starts, a warning when a plugin and a standalone MCP server share an endpoint, shell approval prompts in ACP clients showing the command being authorized, and sub-agent events stamped with when they happened), with the prerelease tag now at 1.0.120-2 (the 1.0.120-0 through 1.0.120-2 prereleases running December 2 to 3: duplicate MCP policy warnings prevented when a plugin reload overlaps a directory change with `/cd`, non-interactive `--remote` runs warning on stderr that remote control needs an interactive session, JSONL imports accepting a version 1 written as `1.0` or `1e0`, background exit statuses carried into the next message after Autopilot stops, and follow-ups queued behind the first prompt's turn with Ctrl+Q; before them the 1.0.118-0 through 1.0.118-2 prereleases running November 27 to 28: additional trusted CA certificates shown in `/sandbox policy`, reasoning effort and context tier in the `/tasks` footer for subagents that start their own subagents, Ctrl+C-interrupted shell commands shown as aborted in Copilot Fusion, concurrent `copilot mcp enable` and `disable` runs preserving each other's changes, and Up and Down navigation after a Ctrl+R search match), and before the promotion the 1.0.117-0 through 1.0.117-5 prereleases running November 25 to 27: explicit tool exposure so custom agents can opt in to tools, service notices and retiring models marked in the `/model` picker, an error instead of a silent provider switch when a repository pins a model to an unavailable provider, background agents continuing their conversations after a CLI restart, MCP tool approval no longer covering Copilot's built-in requests when a server's name matches a built-in permission type, and `sandbox.userPolicy.network.extraCaCertificates` for TLS-intercepting proxies), after 1.0.115 (published November 24, 2026, promoting the 1.0.115-0 through 1.0.115-8 prereleases that ran November 19 to 23; its notes, dated November 23, add structured clarification questions in ACP editors that support forms, Windows sandbox package queries on by default, Gemini 4 Hydrogen and GPT-6.2 Astra support, custom provider models added from `/model` with Ctrl+X then A, MAI-Code-2-Flash in the picker, native extensions activating lazily on their declared slash commands, and the showTimelineTimestamps setting), whose 1.0.116-0 through 1.0.116-5 prereleases (running November 24 to 25) added MCP server status summarized at startup, Enabled/Disabled controls for experimental extensions, a sandbox block that stops Copilot and, where policy allows, offers to disable the sandbox for the session, a warning when a plugin and a standalone MCP server share an endpoint, a "Jump to latest" control in the fullscreen timeline, context size chosen per supported model in ACP-compatible editors, an `env` setting for every process Copilot starts, and a build-time JSON Schema for extension manifests), after 1.0.114 (published November 18, 2026), after 1.0.113 (November 17, letting administrators disable built-in Browser Use with the features.browserUse managed setting, including in running sessions), after 1.0.112 (November 13, 2026, promoting the 1.0.112-0 prerelease the same day), which passes the model provider's error message through on a failed /compact without the internal host-rethrow prefix, keeps pasted text in prompts the CLI does not send yet so a second Enter sends the paste instead of the placeholder, fixes the plugin manager showing unloaded repository plugins as enabled, documents that macOS sandbox host rules block direct TCP connections to local ports while localhost stays reachable through the proxy, lists a Microsoft 365 account among the sign-ins that can run workflows, and fixes the /subagents model picker reopening for the same agent, after 1.0.111 (also November 13, adding regular expression support to enterprise-managed Shell, Bash, and PowerShell permission rules, a `--host-allow-session-creation` flag letting remote clients create sessions on CLI hosts for one launch, a /usage premium-request refresh, and duplicate MCP OAuth reconnect prevention), after 1.0.110 (November 12, 2026, promoting the masked git, ssh, and sudo password dialog out of the prerelease train), and it did 7,207,443 downloads in npm's trailing-month window (October 25 to November 24) as of 2026-11-24, among the largest npm install bases of any harness in this section.
The `github/copilot-cli` repository shows 11,252 stars as of 2026-10-15 (GitHub API), and it is a distribution and issues repository with no open-source license: its `LICENSE.md` is the proprietary GitHub Copilot CLI License (read 2026-12-01), which grants a non-exclusive, non-transferable, royalty-free right to install and run the software, permits redistribution only unmodified and as part of an application or service that adds material functionality, and grants no right to modify it or make derivative works.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=github/copilot-cli&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=github/copilot-cli&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=github/copilot-cli&type=date&legend=top-left" />
</picture>

Community discussion is thinner than the install count would suggest: the public-preview launch thread drew 24 points, and the general-availability thread 7, which I read as distribution through Copilot seats rather than terminal-community gravity.

## Strengths

- **First-party GitHub.com reach**: work issues, raise and merge pull requests, and create Actions workflows from the terminal, authenticated as you.
- Zero marginal cost for existing Copilot seats, including the Free tier, which no other major-lab harness matches.
- Local and cloud sandboxes are first-party rather than a container exercise, though both are preview.
- Pro+ and Max plans can delegate tasks to third-party coding agents such as Claude and Codex from the cloud agent (preview), an unusual hedge for a first-party agent to ship.

## Cautions

- **The auto-approval risk is not hypothetical**: a February 2026 Hacker News thread showed Copilot CLI downloading and executing malware (62 points), the concrete form of the danger the docs' own security section describes.
- Community guidance responded by wrapping it in Docker sandboxes; a "paranoid guide" to exactly that drew 59 points in November 2025.
- The client is closed, the repository carries no open-source license, and the vendor's own docs flag trusted-directory scoping as heuristic.
- Cloud and local sandboxing are both public preview and subject to change, so the safety story is still moving.
- AI Credits consumption varies by model, context size, and reasoning level, which makes subscription budgeting less predictable than a flat plan.

## Pricing

Included in GitHub Copilot plans as of 2026-10-11 (re-verified unchanged): Free $0 with limited usage, Pro $10/month, Pro+ $39/month, and Max $100/month, all including Copilot CLI and metered through GitHub AI Credits (a base credit allotment plus a flex allotment per plan).
Organizations have Business and Enterprise tiers, which the docs reference for content exclusion and policy controls, though the fetched plans page prices only the individual ladder.
Bringing your own provider through the environment variables bypasses GitHub's model billing for those requests.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-05 | Individual plans | Baseline: CLI included from the Free plan up, metered in GitHub AI Credits; Pro $10/mo, Pro+ $39/mo, Max $100/mo. | [github.com/features/copilot/plans](https://github.com/features/copilot/plans) |

## Compared to

- [Claude Code](../claude-code/index.md): the subscription-platform rival with the deeper operations layer; Copilot CLI trades that depth for GitHub adjacency, a multi-model roster, and a free tier.
- [Codex](../codex/index.md): the other big-org terminal agent, but Apache-2.0 and auditable; choose it when the client's openness matters more than GitHub integration.
- [Warp Agent CLI](../warp-agent-cli/index.md): the other multi-model, credit-metered terminal agent from an incumbent vendor; Warp sells orchestration, GitHub sells the platform you already commit to.

## Bottom line

**Recommended for anyone already holding a Copilot seat: it is the zero-decision default, and the GitHub.com reach is the part no rival can copy.**
Not for teams with open-client mandates, and not for untrusted repositories until the sandboxes leave preview and the approval model is treated with the respect the malware thread earned.

## Changes

- 2026-10-05 - Created from the same-day entrant scan, with the docs, plans page, npm registry, repository, and Hacker News record fetched.
- 2026-10-07 - Added the github/copilot-cli star history chart to the Status section.
- 2026-10-08 - Recorded the npm build moving to 1.0.93 (published October 7) and refreshed repository counters.
- 2026-10-09 - Recorded the npm build train reaching 1.0.94 (October 8, with a 1.0.95 prerelease train publishing behind it) and refreshed download and repository counters.
- 2026-10-10 - Recorded 1.0.95 reaching the stable dist-tag (published October 9) with a 1.0.96 prerelease train publishing behind it on October 10.
- 2026-10-13 - Recorded 1.0.96 reaching the stable dist-tag (published October 12), the promotion of the prerelease train, and refreshed download and repository counters.
- 2026-10-17 - Recorded 1.0.98 holding the stable dist-tag (published October 14) with the prerelease train reaching 1.0.100-1 (October 16), and refreshed download counters.
- 2026-10-20 - Moved the npm latest stable to 1.0.100 (published October 19) with the prerelease train at 1.0.101-0, and refreshed the monthly download window.
- 2026-10-21 - Repointed the two GitHub docs references to their post-reorganization paths (concepts/copilot-surfaces/copilot-cli and how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli), both fetched at the new locations.
- 2026-10-21 - Recorded 1.0.101 reaching the stable dist-tag (published October 20) with the prerelease train at 1.0.102-1, and re-verified the monthly download reading unchanged.
- 2026-10-24 - Recorded the stable dist-tag moving through 1.0.102 (October 21) to 1.0.103 (October 22, ACP sessions honoring saved sandbox settings on resume and cloud replies surviving reconnects) with the prerelease train at 1.0.104-2 (assisted permissions out of experimental mode, fusion sessions starting on Auto), and refreshed the monthly download window to 5,819,608.
- 2026-10-27 - Recorded the stable dist-tag promoting 1.0.104 (published October 27, carrying the train's assisted-permissions and fusion-session content) with the prerelease train at 1.0.104-4, and refreshed the download window to 6,842,785 in the month to October 26.
- 2026-10-28 - Recorded the stable dist-tag promoting 1.0.105 (published October 28, after two same-day prereleases) with the prerelease train at 1.0.105-1; the download window kept its clean October 26 reading because the API's newer windows embed a zero-download day.
- 2026-11-01 - Recorded the prerelease train reaching 1.0.106-1 and 1.0.106-2 (October 31 and November 1) behind the unchanged 1.0.105 stable, and refreshed the download window to 4,986,700 in the month to November 1.
- 2026-11-06 - Recorded npm promoting 1.0.106 to stable (published November 6) and refreshed the trailing-month download figure to 6,050,298 (window October 6 to November 4, as of 2026-11-06).
- 2026-11-07 - Recorded npm promoting 1.0.107 to stable (published November 6, hours after 1.0.106, prerelease train at 1.0.108-1) and refreshed the trailing-month download figure to 6,377,474 (window October 8 to November 7, range query, as of 2026-11-07).
- 2026-11-13 - Recorded npm promoting 1.0.110 to stable (published November 12), which brought the masked git, ssh, and sudo password dialog out of the prerelease train as an /experimental opt-in with Entra sign-in, screen-reader session announcements, /usage wrapping, skill-picker escape-sequence, and MCP-config fixes behind it, and refreshed the trailing-month download figure to 7,000,387 (window October 13 to November 12, range query, as of 2026-11-13).
- 2026-11-14 - Recorded the stable dist-tag moving through 1.0.111 to 1.0.112 (both published November 13, the 1.0.112-0 prerelease promoted hours after): regex support in enterprise-managed shell permission rules, one-launch remote session creation, and MCP OAuth reconnect prevention in 1.0.111, then /compact provider-error passthrough, paste retention on unsent prompts, plugin-manager and /subagents fixes, macOS sandbox localhost documentation, and a Microsoft 365 account among workflow sign-ins in 1.0.112, and refreshed the trailing-month download figure to 6,944,357 (window October 15 to November 14, range query, as of 2026-11-14).
- 2026-11-19 - Recorded the stable dist-tag moving through 1.0.113 (November 17, administrators can disable built-in Browser Use with the features.browserUse managed setting, including in running sessions) to 1.0.114 (November 18), and refreshed the trailing-month download figure to 7,242,162 (window October 20 to November 19, range query, as of 2026-11-19).
- 2026-11-21 - Recorded the prerelease train reaching 1.0.115-5 (1.0.115-0 published November 19) behind the unchanged 1.0.114 stable, against npm's dist-tags and the repository's releases feed.
- 2026-11-22 - Recorded the prerelease train reaching 1.0.115-6 (published November 21) behind the unchanged 1.0.114 stable, against the repository's releases feed.
- 2026-11-24 - Rotation re-verification, re-fetching every cited reference (all live): recorded the prerelease train reaching 1.0.115-8 (1.0.115-7 and 1.0.115-8 published November 22 and 23: `--usage-output-file` grouping subagent usage by configured name, Assisted Permissions trying another review model when the first stalls and reusing a one-time approval for an identical request in the same session, and `--ui-server` clients attaching to a resumed session as soon as the server listens) behind the unchanged 1.0.114 stable, and re-verified the Copilot plan prices unchanged (Free, Pro $10, Pro+ $39, Max $100); refreshed the trailing-month download figure to 7,207,443 (October 25 to November 24), against npm's dist-tags and the repository's releases feed.
- 2026-11-25 - Recorded 1.0.115 reaching stable (published November 24; its notes, dated November 23, add structured clarification questions in ACP editors that support forms, Windows sandbox package queries on by default, Gemini 4 Hydrogen and GPT-6.2 Astra support, custom provider models added from `/model` with Ctrl+X then A, MAI-Code-2-Flash in the picker, native extensions activating lazily on their declared slash commands, and the showTimelineTimestamps setting) and the prerelease train reaching 1.0.116-5 (1.0.116-0 through 1.0.116-5 published November 24 and 25: MCP server status summarized at startup, Enabled/Disabled controls for experimental extensions, a sandbox block that stops Copilot and, where policy allows, offers to disable the sandbox for the session, a warning when a plugin and a standalone MCP server share an endpoint, "Jump to latest" in the fullscreen timeline, context size chosen per supported model in ACP-compatible editors, an `env` setting for every process Copilot starts, and a build-time JSON Schema for extension manifests), against the GitHub releases API and npm's latest dist-tag.
- 2026-11-27 - Recorded 1.0.116 reaching stable (published November 25; its notes add a build-time JSON Schema for extension manifests, "Jump to latest" in the fullscreen timeline, per-model context size in ACP-compatible editors, the `env` setting, the shared-endpoint warning for plugins and standalone MCP servers, shell approval prompts showing the command, and timestamped sub-agent events) and the prerelease train reaching 1.0.117-5 (1.0.117-0 through 1.0.117-5 published November 25 to 27: explicit tool exposure for custom agents, service notices and retiring models in the `/model` picker, an error instead of a silent provider switch on a pinned unavailable model, background agents surviving a CLI restart, MCP tool approval scoped to that server's tools, and `sandbox.userPolicy.network.extraCaCertificates`), against the GitHub releases feed.
- 2026-11-29 - Recorded 1.0.117 reaching stable (published November 27; its notes add `sandbox.userPolicy.network.extraCaCertificates` for TLS-intercepting proxies, explicit tool exposure for custom agents, autopilot asking before each extension launch, and MCP server approvals no longer covering same-named built-in permissions) and the prerelease train reaching 1.0.118-2 (published November 27 to 28, fixes only), against the GitHub releases API.
- 2026-12-01 - Settled the preflight license finding against the repository's LICENSE.md: the proprietary GitHub Copilot CLI License (an install-and-run grant, redistribution only unmodified and embedded in a larger application, no derivative works), which GitHub reports as NOASSERTION; the prerelease train ran to 1.0.118-3 (published December 1) with 1.0.117 still the newest stable.
- 2026-12-03 - Recorded 1.0.118 (published December 1: the concise transcript by default with Ctrl+O stepping through three views, `COPILOT_ALLOW_PROCESS_SPAWN=0` stopping child processes including shell commands and Git, an SDK session option excluding session-owned extensions, and natural-language schedules for `/after`, `/every`, and `/loop`) and 1.0.119 (published December 2: a Change session directory tool in Settings, automatic resumption of saved local sessions over the Program Resume Protocol (OSC 7577), plugin updates naming what changed, Up recalling canceled prompts, and awaiting-approval tool calls in the concise transcript) as the newest stable, with the prerelease train at 1.0.120-2 (published December 3), against the GitHub releases API.

## See also

- [Claude Code](../claude-code/index.md) - the platform rival it distributes against
- [Codex](../codex/index.md) - the open-client alternative from a comparably large vendor
- [Warp Agent CLI](../warp-agent-cli/index.md) - the other incumbent-vendor credit-metered CLI
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the capability rows this column joins
- [ACP](../../protocols/acp/index.md) - the protocol that lets editors host this agent

## References

- https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli - modes, sandboxing, MCP, hooks, skills, memory, BYOK providers, and security guidance (fetched 2026-10-21, repointed after the docs reorganization)
- https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli - install paths, subscription prerequisite, and token authentication (fetched 2026-10-21, repointed after the docs reorganization)
- https://github.com/features/copilot/plans - plan prices, AI Credits structure, model roster, and third-party delegation gating, as of 2026-10-12 (prices re-verified unchanged 2026-11-24)
- https://github.com/github/copilot-cli - distribution repository, 11,250 stars, no open-source license, as of 2026-10-12 (verified via the GitHub API); its LICENSE.md is the proprietary GitHub Copilot CLI License, read 2026-12-01, which GitHub reports as NOASSERTION <!-- preflight-license: unknown -->
- https://registry.npmjs.org/@github%2Fcopilot - latest stable 1.0.114 published 2026-11-18 with the prerelease tag at 1.0.115-8, package created 2025-09-25 (verified via the registry API, 2026-11-24)
- https://api.npmjs.org/downloads/point/2026-10-25:2026-11-24/@github/copilot - 7,207,443 downloads, window October 25 to November 24, as of 2026-11-24
- https://hn.algolia.com/api/v1/items/47183940 - the February 27, 2026 malware-execution thread, 62 points (verified via the Algolia API)
- https://hn.algolia.com/api/v1/items/45810658 - the November 2025 Docker-sandboxing guide thread, 59 points
- https://hn.algolia.com/api/v1/items/45377734 - the September 25, 2025 public-preview launch thread, 24 points
- https://hn.algolia.com/api/v1/items/47155959 - the February 25, 2026 general-availability thread, 7 points
