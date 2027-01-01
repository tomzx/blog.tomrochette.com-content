---
title: Open Interpreter
created: 2026-09-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, harnesses, coding-agents, open-source, harness-emulation]
readability: 3
audience_notes: >
  Engineers choosing a terminal coding agent to drive open-weight or low-cost
  models. Assumes you know what a harness, BYOK, AGENTS.md, MCP, and ACP are.
---

Open Interpreter is an Apache-2.0 terminal coding agent relaunched in July 2026 as a Rust fork of OpenAI's Codex CLI, positioned as the agent layer for low-cost and open-weight models like Kimi K3 and GLM.

**The 2023 code-execution chat agent is gone: today's Open Interpreter bets that the harness, not the model, is the product, and emulates whichever harness each model was trained on.**

## What it is

A terminal agent installed by a curl script and run as `interpreter` or `i`, built on the Codex CLI core and inheriting its interface, app-server protocol, and cross-platform sandboxing.
Its distinguishing feature is `/harness`, which switches the active emulation among native, claude-code, claude-code-bare, zcode, kimi-code, kimi-cli, qwen-code, deepseek-tui, swe-agent, and minimal profiles (the zcode and kimi-code entries mirror sibling harnesses this section profiles).
The pitch is that Claude drives a Claude Code-like harness, GPT drives the Codex harness, and Kimi, Qwen, and DeepSeek drive emulations of their provider-recommended harnesses instead of one generic tool set.
The portability story is explicit: repository `AGENTS.md`, shared `.agents/skills` directories, MCP, ACP for editors, and a one-line `codexPathOverride` for existing Codex SDK users.
A separate Open Interpreter Desktop app covers cross-app knowledge work (spreadsheets, PDFs, email, browsers) with profiles, voice mode, approvals, and subagents.
The fork is documented rather than hidden: FORK_DELTA.md, at the repository root on 2026-12-08 in place of the FORK_BRANDING.md this note cited before (404 now), pins the official Codex base commit and lists each upstream-tracked path the fork changed, moved, or removed with its reason, beside the install scripts upstream does not track.
The release tags keep the `rust-v` prefix, the commands are `interpreter` or `i`, and `~/.openinterpreter` is the product home, per the README.

## Status

Active and fast-moving again after roughly nineteen quiet months: 68,554 stars and 5,892 forks as of 2026-10-12, 40 open issues and pull requests as of 2026-12-12 (GitHub API, re-read through the authenticated API, up from 14 open issues at the 2026-10-12 reading), with pushes continuing through 2026-12-14, which tells you issue intake is tightly curated.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=openinterpreter/openinterpreter&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=openinterpreter/openinterpreter&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=openinterpreter/openinterpreter&type=date&legend=top-left" />
</picture>

The latest release is rust-v0.0.71 (published 2026-12-07: the Codex 0.166 compatibility profile makes newer models selectable for eligible ChatGPT accounts, with GPT-6.2 Sol validated on a turn that executed a tool, and the standard archives omit `llama-server` and GGUF model files because no release manifest is published for the optional llama.cpp engine download, so local GGUF models need a compatible `llama-server` you supply), after rust-v0.0.70 (published 2026-12-04, carrying protected runtime maintenance updates with model and provider behavior preserved, reconciling a claimed admission from the exact native client receipt after response loss without resubmitting the effect, and retaining the admission claim across a cold runtime reopen), after rust-v0.0.66 through rust-v0.0.69, which carry no release notes, and rust-v0.0.65 (published 2026-11-28, adding MiniMax M3.1 Flash to the provider catalogs, keeping model aliases from overriding canonical model ids and honoring provider API URL overrides when generating catalogs, the immutable Goal id in thread Goal update notifications, and caller policy attestation reported through agent execution), then rust-v0.0.64 (published 2026-11-26, adding a maximum yield time setting for code-mode cells and building the macOS release binaries on standard runners, with no model-catalog or request-admission changes), then rust-v0.0.61 (published 2026-11-11, attesting the Linux archives and their checksum manifest in the original tagged build and verifying build provenance before republishing existing artifacts, with no model-catalog changes), then rust-v0.0.60 (published 2026-11-09, adding one canonical file-backed managed-Goal creation contract for an explicit authenticated absent/noGoal state, with creation IDs durable across response loss and restarts), then rust-v0.0.59 (published 2026-11-04, adding an owner-bound read-only background-terminal status with bounded terminal metrics and fail-closed thread ownership on the app server, with no model-catalog changes), then rust-v0.0.58 (published 2026-11-01, re-validating the maintained Codex 0.159.0 compatibility profile for model discovery and request admission and preserving legacy feedback delivery alongside optional signed attachment uploads), then rust-v0.0.57 (published 2026-10-31, validating the maintained Codex 0.159.0 compatibility profile for Open Interpreter model discovery and request admission), then rust-v0.0.56 (published 2026-10-07, adding GPT-6.1 Sol metadata, the current claude-sonnet-5-5 Anthropic choice with existing catalog safeguards, and a fix that rebinds shell-environment values when resuming an eligible idle thread), then rust-v0.0.54 and rust-v0.0.55, both published 2026-09-30: 0.0.54 bundles the maintained Codex 0.156.1 client with GPT-6 Astra, Sol, and Luna metadata and refreshes the Kimi, Qwen, DeepSeek, and Anthropic model catalogs, and 0.0.55 fixes offline model listing for configured non-OpenAI providers.
The legacy Python line is stranded: PyPI shows open-interpreter 0.4.3, the last of 130 releases, uploaded 2024-10-26.
The history matters: a Show HN on 2023-08-30 (82 points), a 117-point thread in November 2023, a 72-point "natural language interface for computers" thread in November 2024, then silence until the relaunch post of 2026-07-13.
The README now opens by calling the project "a coding agent optimized for low-cost models", with the "Today: Kimi K3 is here" callout (the reimplementation of the provider-recommended Kimi Code harness in Rust) directly below it.

## Strengths

- **Harness emulation is a genuinely different bet: instead of one generic agent loop, each model gets the tool behavior, system instructions, and compaction workflow its RL environment resembled.**
- The portability list is checkable rather than aspirational: AGENTS.md, `.agents/skills`, MCP, ACP, and the Codex exec protocol, with a script (`scripts/test-codex-sdk-compat.sh`) that verifies SDK compatibility without a provider.
- BYOK breadth reaches the cheap end of the market, down to Z.AI's lightweight `glm-4.7-flash`, and local models work through any OpenAI-compatible Chat Completions endpoint.
- A computer-use QA skill (driving web apps through agent-browser and native apps through trycua) ships in the box, a niche most terminal agents leave to plugins.

## Cautions

- **The star count flatters the present: most of the 68k stars date to the 2023 hype cycle, and the current user base is whoever adopted a July 2026 fork, not the historical total.**
- It is a downstream fork of Codex, pinned to upstream base commit 6837a0f9 in FORK_DELTA.md as of 2026-12-28 (re-read, unchanged), a base the fork moved up from 90b9cdaa on a December sync that no release has carried (rust-v0.0.71, published December 7, still the newest), and advertising a Codex 0.166 compatibility profile in rust-v0.0.71, so OpenAI owns the core and Open Interpreter's differentiation is a provider, harness, and branding layer on top.
- The evidence for harness emulation is vendor-run: the relaunch post reports the project's own Terminal-Bench 2.1 measurement of DeepSeek V4 Flash, unverified independently.
- The identity churn is three pivots deep (code interpreter, OS-mode natural language interface, Codex fork), so anything built on its platform story should expect another turn.
- An installer that pipes `curl | sh` from the project's own domain, for a binary fork of a fast-moving upstream, is a supply-chain surface worth pinning.

## Pricing

Free and open source under Apache-2.0, and I found no Open Interpreter-operated hosted or metered tier anywhere I fetched: the sitemap scan of 2026-09-27 lists no pricing pages, and the desktop FAQ describes a pure BYOK model where data goes only to the provider in your active profile.
Usage therefore bills at whatever provider the profile points at (Z.AI, DeepSeek, OpenAI, Anthropic, Google, or a local Ollama or LM Studio endpoint), so no prices belong in this note and no price history table applies.

## Compared to

- [OpenCode](../opencode/index.md): the established open terminal agent with an original codebase; choose OpenCode for community governance and a longer track record, Open Interpreter if the open-model harness-emulation pitch fits your stack.
- [Grok Build](../grok-build/index.md): the other fork-lineage terminal agent in this section; Grok Build is a vendor monorepo sync that takes no contributions, while Open Interpreter is an Apache-2.0 fork you can patch.
- [Codex](../codex/index.md): the upstream itself; the shared exec protocol and SDK override mean you can run both, and Open Interpreter is best described as a tuned Codex distribution for cheap models.

## Bottom line

**Recommended for engineers standardizing on open-weight or low-cost models who want a maintained terminal agent without building one, and who accept that the core is Codex's.**
Not for anyone needing a mature plugin ecosystem today (the old Python one is stranded), and not as evidence of community health via its star count.
My disagreeable claim: harness emulation is a configuration layer rather than new research, and its long-term value depends on whether upstream Codex eventually makes per-model harnesses easy for everyone.

## Changes

- 2026-09-27 - Created when the owner's GitHub-stars scan surfaced it.
- 2026-10-01 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-02 - Recorded the rust-v0.0.54 and rust-v0.0.55 releases (both September 30), which bundled the maintained Codex 0.156.1 client with GPT-6 model metadata, refreshed the provider model catalogs, and fixed offline model listing, and refreshed repository counters.
- 2026-10-07 - Added the openinterpreter/openinterpreter star history chart to the Status section.
- 2026-10-07 - Recorded the rust-v0.0.56 release (October 7), which added GPT-6.1 Sol metadata and the claude-sonnet-5-5 catalog choice and fixed shell-environment rebinding on idle-thread resume, and refreshed repository counters.
- 2026-10-19 - Updated the `/harness` emulation list to the README's current ten profiles, which added claude-code-bare, zcode, and kimi-cli since the last check; all cited URLs re-fetched and live.
- 2026-10-27 - Rotation re-verification, re-fetching every cited reference (all live): the README's headline changed to "a coding agent optimized for low-cost models" with the Kimi K3 callout retained below it, rust-v0.0.56 remains the newest release, and the push date holds at 2026-10-11.
- 2026-11-01 - Rotation re-verification, re-fetching every cited reference (all live): recorded the rust-v0.0.57 release (October 31), which validated the maintained Codex 0.159.0 compatibility profile for model discovery and request admission, and refreshed push activity to 2026-11-01.
- 2026-11-04 - Recorded the rust-v0.0.59 (November 4, an owner-bound read-only background-terminal status with bounded metrics and fail-closed thread ownership, no catalog changes) and rust-v0.0.58 (November 1, the Codex 0.159.0 profile re-validated, legacy feedback delivery preserved alongside optional signed attachment uploads) releases, and refreshed push activity to 2026-11-04.
- 2026-11-11 - Recorded the rust-v0.0.61 (November 11, Linux archive attestation with checksum manifest and provenance verification, no catalog changes) and rust-v0.0.60 (November 9, the canonical file-backed managed-Goal creation contract with durable creation IDs) releases, refreshed push activity to 2026-11-11, and re-fetched every cited reference live in the rotation pass.
- 2026-11-16 - Rotation re-verification, re-fetching every cited reference (all live): rust-v0.0.61 remains the newest release, the README's low-cost-models headline and Kimi K3 callout are unchanged, the legacy PyPI line still ends at 0.4.3 (2024-10-26), and pushes refreshed to 2026-11-15.
- 2026-11-22 - Rotation re-verification, re-fetching every cited reference (all live): rust-v0.0.61 still the newest release, the README's ten-profile `/harness` list and Kimi K3 callout unchanged, the legacy PyPI line still ending at 0.4.3 (2024-10-26), the relaunch post, fork-branding and release-notes files, and the 82/117-point threads re-confirmed, and pushes refreshed to 2026-11-22.
- 2026-11-27 - Recorded the rust-v0.0.64 release (published November 26: a maximum yield time setting for code-mode cells and macOS binaries built on standard runners, with no model-catalog changes; 0.0.62 and 0.0.63 are not on the releases feed); refreshed the push date to 2026-11-27, against the GitHub releases API.
- 2026-11-29 - Recorded the rust-v0.0.65 release (published November 28: MiniMax M3.1 Flash in the provider catalogs, aliases kept from overriding canonical model ids, the Goal id in thread Goal notifications, and caller policy attestation); refreshed the push date to 2026-11-28, against the GitHub releases API.
- 2026-12-03 - Refreshed the push date to 2026-12-03 (the default branch's HEAD commit), with rust-v0.0.65 (published 2026-11-28) still the newest release on the feed, against the GitHub API.
- 2026-12-04 - Recorded rust-v0.0.70 (published December 4) as the latest release, with rust-v0.0.66 through rust-v0.0.69 carrying no release notes: protected runtime maintenance updates, an admission reconciled from the native client receipt after response loss, and the admission claim retained across a cold runtime reopen.
- 2026-12-04 - Rotation re-verification, every cited reference live (the star-history charts 403 in the batch and 200 on a solo retry): pushed 2026-12-04, the license still Apache-2.0, and the README still leading on the Kimi K3 harness reimplementation in Rust, against the GitHub API.
- 2026-12-08 - Recorded the rust-v0.0.71 release (published December 7: the Codex 0.166 compatibility profile, GPT-6.2 Sol validated on a tool-executing turn, and standard archives omitting `llama-server` and GGUF files); replaced the dead FORK_BRANDING.md and RELEASE_NOTES.md citations with FORK_DELTA.md (the Codex base commit and per-path fork delta), dropped the 0.0.43 baseline sentence the release-notes file had grounded, moved the Cautions baseline claim to the current Codex base, and refreshed the push date to 2026-12-08.
- 2026-12-12 - Rotation re-verification, re-fetching every cited reference (the api.github.com ones through the authenticated API, the rest all live): FORK_DELTA.md's pinned Codex base moved to 90b9cdaa (a288a05d at the 2026-12-08 reading), a sync no release has carried with rust-v0.0.71 (published December 7) still the newest, the open issue count re-read at 40 issues and pull requests (14 as of 2026-10-12), pushes still ending 2026-12-09, and the README's low-cost-models headline, Kimi K3 callout, ten-profile `/harness` list, the legacy PyPI line (0.4.3, 130 releases, last upload 2024-10-26), the 82 and 117-point threads, the 72-point November 2024 thread, the desktop FAQ's BYOK frame, and the no-pricing sitemap all re-confirmed.

- 2026-12-16 - Rotation re-verification, re-fetching every cited reference (all live): the repository facts re-read through the authenticated API (pushed 2026-12-14, 36 open issues and pull requests), the FORK_DELTA.md and README re-read live, and the releases endpoint still answering with rust-v0.0.71, against the GitHub API.
- 2026-12-20 - Rotation re-verification, re-fetching every cited reference (all live; the dark star-history variant 403 in the batch and 200 on retry): the repository facts re-read through the authenticated API (pushed 2026-12-14, rust-v0.0.71 still the newest release) and FORK_DELTA.md re-read with its pinned Codex base moved again to 6837a0f9 (90b9cdaa at the 2026-12-12 reading), still a sync no release has carried, against the GitHub API and the repository files.
- 2026-12-23 - The repository pushed 2026-12-22 (GitHub API, re-read through the authenticated API), with rust-v0.0.71 still the newest release on the feed.
- 2026-12-27 - Rotation re-verification, re-fetching every cited reference (all live; the api.github.com references answered the plain fetcher's 403 and were re-read through the authenticated API): the repository pushed 2026-12-27 with the default branch's last commit still December 14, rust-v0.0.71 (published December 7) still the newest release, and FORK_DELTA.md re-read with its pinned Codex base commit unchanged at 6837a0f9, against the GitHub API and the repository files.
- 2027-01-01 - Refreshed the push date to 2026-12-28 (GitHub API), with rust-v0.0.71 (published December 7) still the newest release and the default branch's last commit still December 14, against the GitHub API.

## See also

- [OpenCode](../opencode/index.md) - the category's reference open terminal agent, and the comparison point for original codebase versus fork
- [Grok Build](../grok-build/index.md) - the other fork-lineage harness, with the opposite contribution model
- [OpenRouter](../../model-access/openrouter/index.md) - the open-model access layer this agent's BYOK profiles typically bill through
- [Model selection for coding tasks](../../model-selection-for-coding-tasks/index.md) - the section-root guide to picking the models these harnesses drive

## References

- https://api.github.com/repos/openinterpreter/openinterpreter - 68,554 stars, 5,892 forks, Apache-2.0, pushed 2026-10-11, 14 open issues, as of 2026-10-12; re-read 2026-12-16 through the authenticated API (pushed 2026-12-14, 36 open issues and pull requests; re-read 2026-12-23: pushed 2026-12-22; re-read 2026-12-27: pushed 2026-12-27, the default branch's last commit still December 14; re-read 2026-12-28: pushed 2026-12-28, FORK_DELTA.md's base unchanged at 6837a0f9)
- https://raw.githubusercontent.com/openinterpreter/openinterpreter/main/README.md - the Kimi K3 note, the `/harness` list, ACP and Codex SDK compatibility, and the portability story
- https://www.openinterpreter.com/blog/open-interpreter - the 2026-07-13 relaunch post: Apache-2.0, built on Codex CLI, and the harness-emulation rationale (the page is JS-rendered, so I extracted its text through a proxy; the direct fetch returned 200 with only the title)
- https://raw.githubusercontent.com/openinterpreter/openinterpreter/main/FORK_DELTA.md - the fork delta: the official Codex base commit and the per-path list of upstream files the fork changed, moved, or removed, as of 2026-12-27, the base commit re-read at 6837a0f9 (90b9cdaa at the 2026-12-12 reading, a288a05d at the 2026-12-08 reading)
- https://api.github.com/repos/openinterpreter/openinterpreter/releases/latest - rust-v0.0.71, published 2026-12-07 (re-read 2026-12-27 through the authenticated API, still the newest)
- https://pypi.org/pypi/open-interpreter/json - the legacy Python line: 0.4.3, 130 releases, last upload 2024-10-26
- https://hn.algolia.com/api/v1/items/37315866 - the Show HN of 2023-08-30, 82 points, the original CodeLlama terminal CLI
- https://hn.algolia.com/api/v1/items/38242343 - the 2023-11-12 thread, 117 points, carrying the early local-execution skepticism
- https://hn.algolia.com/api/v1/search?query=%22open%20interpreter%22&tags=story - the HN footprint scan, including the 72-point thread of 2024-11-18
- https://www.openinterpreter.com/docs/desktop/faq - the desktop app's BYOK data handling and local-model profiles
- https://www.openinterpreter.com/sitemap.xml - the surface scan (terminal and desktop docs, downloads, no pricing pages) as of 2026-09-27
