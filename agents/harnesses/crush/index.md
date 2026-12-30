---
title: Crush
created: 2026-08-22
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, terminal, go]
readability: 3
audience_notes: >
  Terminal-heavy engineers evaluating Charm's LSP-enhanced coding agent.
  Assumes you know what a language server does and what FSL licensing means.

---

Crush is Charm's terminal coding agent: a single Go binary that pulls context from language servers, runs any provider including local models, and carries the [FSL-1.1-MIT](https://fsl.software/) license (the Functional Source License, Version 1.1, with MIT as its future license, per the repository's LICENSE.md read 2026-12-01).

**Crush is the best-looking and most portable harness in the field, and a license plus an origin story that community has not forgotten will keep it the second choice for teams that audit provenance.**

## What it is

**An LSP-enhanced TUI: language servers feed it context the way they would an IDE, on top of multi-model chat with mid-session model switching.**
It speaks MCP (stdio, http, sse, with OAuth), supports the Agent Skills standard including Claude-format skill directories, and initializes projects with an AGENTS.md (plus CRUSH.md for Crush-specific rules).
Configuration is a `crushrc`, which is literally Bash, and its model catalog auto-updates from [Catwalk](https://github.com/charmbracelet/catwalk), a community database.
It runs on macOS, Linux, Windows, Android, and the BSDs.

## Status

**Active.**
About 28.6k stars and 2.3k forks as of 2026-10-17, and 5,376 commits as of 2026-12-28, launched July 30, 2025, with v1.2.1 (December 24, 2026) the latest release, after v1.2.0 (December 24, 2026) put Crush inside editors like Zed and JetBrains IDEs through ACP and roughly halved the tokens sent before you have typed a word, after v1.1.0 (December 17, 2026) redacted secrets in tool output before the model sees them, showing the images an agent views right in the chat, and letting attachments flip without the mouse, with fixes for long sessions and MCP servers, after v1.0.0 (December 10, 2026), a symbolic v1 cut whose body announces Crush's own docs website (crush.charm.land, with the docs living in this repository so PRs can fix them) and interactive terminal support (a terminal you and Crush both run, with Crush seeing all its output), after v0.105.0 (December 3, 2026), which introduced plugins (Bash scripts in `~/.config/crush/plugins/` or a project's `.crush/plugins/` that add OAuth providers and custom tools, installed from GitHub through `crush plugin install`), with speed work across the app, after v0.104.0 (November 27, 2026), a first onboarding pass (always shown on new installations, environment API keys reused without a paste, a taller list, and mouse support on the provider list and models dialog) plus a Fantasy update fixing vision attachments on Gemini and the GPG passphrase hint kept out of terminal scrollback, after v0.103.0 (November 26, 2026), adding restoration through the Program Resume Protocol (OSC 7577) so a terminal restart lands in the same session and project folder, and client/server mode turned on as an experimental crushrc option (`option experimental client-server true` with server-ready-timeout, server-idle-timeout, and server-detach-grace settings), after v0.102.0 (November 19, 2026), adding bring-your-own prompts (replacing the system prompts for the main agent and for subagents, planning, compaction, session titles, and `crush init` through `option prompt` in global config, per-project local config, or `--prompt name=path`), automatic Nerd Font detection with icons for LSP status and Git over SSH sessions needing `option ui nerd-fonts true`, a KITT theme plus Rosé Pine Classic, Moon, and Dawn, and server hardening, after v0.101.0 (November 12, 2026), which added skill toggles in the command palette (broken skills marked with a red cross and their failure reason), a live timer on every running tool call, and request compression to Hyper, after v0.100.0 (November 5, 2026), which added background subagents (a team you can watch, send mid-run follow-ups, stop, or move to a different model), more flexible permissions, and GPG and SSH authentication prompts inside Crush, after v0.99.0 (October 29, 2026), the Catwalk v3 rework: the provider `type` now names the API format a provider speaks (`completions`, `responses`, or `messages`) with config migrated automatically on load, hooks follow the whole run (sessions, turns, permissions, and more) validated against a known-events list, a client/server mode arrived, `--can-reason` became `--thinking always|never|toggleable`, and `--max-attachments` plus friendly reasoning-level names in the picker landed, after v0.98.2 (October 23, 2026) added the built-in `keanu` theme and OpenRouter sticky-routing headers, re-signed-in every OAuth provider on a rejected credential, and fixed a crash when parallel tool calls finish together, after v0.98.1 (October 9) routed newer Copilot models through the Responses API and v0.98.0 the day before.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=charmbracelet/crush&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=charmbracelet/crush&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=charmbracelet/crush&type=date&legend=top-left" />
</picture>

It is the continuation of the original opencode-ai repository: creator Kujtim Hoxha joined Charm, and the repo moved with him.
After the dispute that split the community, Charm renamed it Crush while the other developers kept the OpenCode name.
Charm's own telling is ["Crush, come home"](https://charm.land/blog/crush-comes-home/); the other side's version lives in [the launch thread](https://news.ycombinator.com/item?id=44736176).

## Strengths

- **The LSP integration is the differentiator**: definitions and diagnostics as context, not just grep.
- A Go binary with no runtime dependency chain, on more platforms than anyone else bothers to support.
- Reads AGENTS.md, CLAUDE.md conventions via global config, and even Cursor and Claude skill directories.
- FSL-1.1-MIT converts every version to real MIT two years after release.

## Cautions

- **Not open source by OSI definitions**: FSL restricts competing use for two years per version; some teams will fail policy on it.
- The 2025 fork fight (repository move, history edits alleged, name split) still colors trust, and you should read both accounts before standardizing on it.
- Launch-era reviews reported weaker planning, more tokens, and rough edges versus OpenCode; verify against current releases before relying on those impressions either way.
- No subscription login: providers need API keys, including Anthropic.
- `crushrc` is arbitrary shell code; the [README](https://github.com/charmbracelet/crush) itself warns not to launch Crush in an unreviewed directory.

## Pricing

The tool is free under FSL-1.1-MIT.
**BYOK means your providers bill you directly**; Charm sells Hyper, its own subscription provider with a free tier and zero data retention, pitched as the optimized default.
No stable public pricing page existed at verification time, per the README.

## Compared to

- [OpenCode](../opencode/index.md): same ancestor, MIT, bigger community; the safer institutional pick.
- [aider](../aider/index.md): also BYOK, REPL-feel; choose aider when you want no frills.
- [Claude Code](../claude-code/index.md): subscription platform; the comparison is polish versus portability.

## Bottom line

**Recommended for engineers who want the best-looking terminal, LSP lovers, and local-model users.**
Not for license-restricted organizations or communities that relitigate 2025.

## Changes

- 2026-08-22 - Created in the Harnesses category seed.
- 2026-08-22 - Removed type: post per the section-wide owner rules change.
- 2026-08-23 - Style conformance pass: sources hyperlinked, per-section insights bolded, sentences split, showy wording replaced.
- 2026-09-16 - Refreshed repository scale to about 28.1k stars and 4,181 commits.
- 2026-10-07 - Added the charmbracelet/crush star history chart to the Status section.
- 2026-10-17 - Recorded the v0.98.0 and v0.98.1 releases (October 8 and 9, the latter routing newer Copilot models through the Responses API), refreshed the commit count, and re-fetched every cited reference in the rotation pass.
- 2026-10-24 - Recorded the v0.98.2 release (October 23): the built-in `keanu` theme, OpenRouter app-attribution and sticky-routing headers, OAuth sign-in and credential-refresh fixes, and a crash fix for parallel tool calls finishing together.
- 2026-10-29 - Rotation re-verification, re-fetching every cited reference (all live) and refreshing the commit count to 4,375, with v0.98.2 still the newest release.
- 2026-10-30 - Recorded the v0.99.0 release (October 29): the Catwalk v3 provider-model rework with automatic config migration, run-wide hooks validated against a known-events list, a client/server mode, and `--thinking` replacing `--can-reason`; commits refreshed to 4,390.
- 2026-11-06 - Recorded the v0.100.0 release (November 5): background subagents with mid-run follow-ups, stops, and model moves, more flexible permissions, and GPG and SSH authentication inside Crush.
- 2026-11-13 - Recorded the v0.101.0 release (November 12): skill toggles in the command palette with broken skills marked and explained, live per-tool-call timers, and request compression to Hyper.
- 2026-11-17 - Rotation re-verification, re-fetching every cited reference (all live): commits refreshed to 4,533, with v0.101.0 still the newest release and the default branch carrying patch-fix flow with no v0.102.0 out.
- 2026-11-20 - Recorded the v0.102.0 release (published November 19): bring-your-own prompts replacing the system prompts for the main agent, subagents, planning, compaction, session titles, and `crush init`, automatic Nerd Font support with LSP and Git icons, the KITT and Rosé Pine themes, and server hardening, against the GitHub releases API.
- 2026-11-27 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v0.103.0 release.
- 2026-11-27 - Recorded the v0.103.0 release (published November 26): session restore through the Program Resume Protocol (OSC 7577) in terminals that support it, and client/server mode turned on as an experimental crushrc option with its timeout settings, against the GitHub releases API.
- 2026-11-29 - Recorded the v0.104.0 release (published November 27): the onboarding pass (always shown for new installations, environment keys reused, mouse support on the models dialog), the Fantasy update fixing Gemini vision attachments, and the pinentry scrollback fix; repaired two 2026-11-27 bullets that had been fused on one line, against the GitHub releases API.
- 2026-12-01 - Settled the preflight license finding against the repository's LICENSE.md: the Functional Source License, Version 1.1, MIT Future License (FSL-1.1-MIT), which GitHub reports as NOASSERTION; v0.104.0 remains the newest release.
- 2026-12-04 - Recorded the v0.105.0 release (published December 3): plugins, Bash scripts in `~/.config/crush/plugins/` or `.crush/plugins/` that add OAuth providers and custom tools and install from GitHub, with the release's caution that a plugin is ordinary Bash running with your permissions, unsigned and unsandboxed.

- 2026-12-10 - Rotation re-verification, re-fetching every cited reference (all live): v0.105.0 still the newest release on the feed (published December 3, the plugins release) with the rolling `nightly` tag beside it, the plugins claim re-read against the release notes, and the repository pushed 2026-12-10 (GitHub API).

- 2026-12-11 - Recorded the v1.0.0 release (published December 10; the default branch pushed 2026-12-11, the rolling `nightly` tag beside it): a symbolic v1 cut whose body announces Crush's own docs website at crush.charm.land with the docs living in the repository, and interactive terminal support, a terminal you and Crush both run with Crush seeing its full output, against the GitHub releases API.
- 2026-12-18 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v1.1.0 release (published December 17): secret redaction keeping credentials out of the model's tool output (a `.env` read shows `[REDACTED:...]` tokens), images the agent views rendered in the chat, and mouse-free attachment flipping, with fixes for long sessions and MCP servers; commits refreshed to 5,149, the default branch pushed 2026-12-18 (GitHub API), and both star-history chart variants answered 403 on the first sweep and 200 on retry (transient rate limiting, not dead), against the GitHub releases API.
- 2026-12-23 - Rotation re-verification, re-fetching every cited reference (all live): commits refreshed to about 5,333 (from 5,149 as of 2026-12-18), the default branch pushed 2026-12-23, v1.1.0 still the newest release with the rolling nightly tag beside it, and the FSL page, the charm.land welcome-home post, the launch thread (Algolia), and the catwalk model database re-read live, against the GitHub API and the fetched pages.

- 2026-12-25 - Recorded the v1.2.0 release (published December 24: Crush working inside editors like Zed and JetBrains IDEs through ACP, about half the tokens sent before you have typed a word, and a much smaller system prompt) and the v1.2.1 release (published December 24, the Cyberpunk theme added on request), with the rolling nightly tag beside them, the default branch pushed 2026-12-25 (GitHub API), against the GitHub releases API.
- 2026-12-28 - Rotation re-verification, re-fetching every cited reference (all live): v1.2.1 (published December 24) still the newest release with the rolling nightly tag (December 27) beside it, commits refreshed to 5,376 (GitHub API, as of 2026-12-28, from about 5,333 as of 2026-12-23), the default branch pushed 2026-12-28, and the FSL page, the charm.land welcome-home post, the catwalk model database, and the launch thread re-read live, against the GitHub API and the fetched pages.
- 2026-12-30 - Volatile pass: the default branch pushed 2026-12-30 (GitHub API), with v1.2.1 (published December 24) still the newest stable on the releases feed, against the GitHub API.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - Crush in the independent tail of the harness layer
- [Iterating on Agent Skills](../../../iterating-on-agent-skills/index.md) - the skill format Crush adopted
- [The Shifting Bottleneck](../../../the-shifting-bottleneck/index.md) - why context quality (LSP) matters more than generation
- [OpenCode](../opencode/index.md) - the sibling it split from

## References

- https://github.com/charmbracelet/crush - features, license, provider matrix, as of 2026-10-17; the LICENSE.md is the Functional Source License, Version 1.1, MIT Future License (FSL-1.1-MIT), re-read 2026-12-01, which GitHub reports as NOASSERTION <!-- preflight-license: unknown -->
- https://news.ycombinator.com/item?id=44736176 - launch thread with the full origin story and early comparisons
- https://fsl.software/ - what FSL-1.1-MIT permits and when it converts
- https://charm.land/blog/crush-comes-home/ - Charm's account of the project joining the company
- https://github.com/charmbracelet/catwalk - the community model database behind provider auto-update
