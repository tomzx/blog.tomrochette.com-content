---
title: Gemini CLI
created: 2026-08-22
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, google, developer-tools]
readability: 3
audience_notes: >
  Engineers who keep hearing Gemini CLI recommended as the free open-source terminal agent.
  Assumes you know the terminal agent pattern and what a free-tier rate limit is.

---

Gemini CLI is Google's open-source terminal agent for Gemini, Apache-2.0, launched June 25, 2025, and superseded for individual users by Antigravity CLI on June 18, 2026.

**Every 2025 recommendation of Gemini CLI as the free terminal agent is dead advice for individuals: Google stopped serving free and AI Pro/Ultra users on June 18, 2026, and moved the product to Antigravity.**

## What it is

A TypeScript CLI (`gemini`) running a ReAct loop with built-in file, shell, web-fetch, and Google Search grounding tools, GEMINI.md project context, MCP support, conversation checkpointing, and a GitHub Action for issue triage and PR review.
It authenticated three ways: **Google OAuth (the famous free tier of 60 requests/minute and 1,000/day)**, a Gemini API key, or Vertex AI.

## Status

**Superseded for consumers, alive for enterprises.**
On May 19, 2026, Google announced it was unifying terminal agent work into Google Antigravity, whose Antigravity CLI (written in Go, multi-agent, sharing a harness with the Antigravity 2.0 desktop app) carries over skills, hooks, subagents, and extensions.
On June 18, 2026, Gemini CLI and the Gemini Code Assist IDE extensions stopped serving requests for Google AI Pro and Ultra subscribers and free individual users.
Enterprise Code Assist Standard/Enterprise licenses and paid API keys keep working, and the repository is still active: about 107.4k stars as of 2026-10-20, about 6,687 commits as of 2026-12-23, nightly and preview release channels with v0.74.1 (December 17, 2026, a patch cut cherry-picked onto v0.74.0), after v0.74.0 (December 15, 2026, a changelog-rollup cut whose visible fixes add a time limit to web search and stop retries on abort and ship the bundled CLI on a clean multi-stage Node 22 runtime), after v0.73.0 (December 8, 2026, a changelog-rollup cut whose visible fixes quote the IDE CLI command path on Windows for cmd.exe, normalize hook command names with leading environment variable assignments, inspect shell wrapper variants for command substitution and policy checks, cover all extension content in install and update consent, and enforce origin consistency with the endpoint origin displayed in the MCP OAuth flow) the latest tagged release after v0.72.1 (December 7, 2026, a cherry-pick patch cut onto the v0.72.0 release branch) and v0.72.0 (December 2, 2026), a fix cut handling nested .gitignore negations under `dir/**` patterns and expanding Windows home-relative paths with tilde and backslash, after v0.71.1 (November 24, 2026), a patch cherry-picking the a2a-server bearer-token authentication and request-input validation fix onto the release branch, after v0.71.0 (also November 24, 2026), a changelog-rollup cut whose one visible fix parses PowerShell commands asynchronously so the UI spinner stops freezing, after v0.70.0 (November 19, 2026), a changelog-rollup cut whose visible fixes preserve Unicode prompts and strip ANSI fragments in session previews, keep the selected worktree across authentication restarts, preserve interrupted placeholders after empty model responses to tool turns, apply `${VAR:-default}` defaults when the variable is set but empty, scale undici body timeouts when a request exceeds the 300-second default, report accurate output token limits in the models list, restore workspace directories only after resumeChat succeeds, skip system MCP servers with insecure command permissions, disclose canonical link paths with consent defaulting to no, detect a local git clone from the CLI path instead of the working directory, and keep ASK_USER for shell commands with unresolved expansions, after v0.69.0 (November 19, 2026), a changelog-rollup cut whose visible fixes stop silent multi-minute loading hangs on network failures, cap multi-hour quota retries with ACP clients notified, add a /stats heatmap subcommand for daily token usage, standalone theme.json custom themes, and an overridable API headers timeout (model.requestTimeoutMs), after v0.68.0 (November 10, 2026).
Google's own enterprise documentation now opens with a banner saying Gemini CLI is not optimized for the latest Gemini models and pointing to Antigravity CLI, so even the enterprise path is being steered to the successor (docs updated October 16, 2026).
Third-party harnesses drive the Antigravity CLI as an agent backend, among them Codeg, whose v0.50.2 release notes let you install the Antigravity CLI from inside Codeg, with Nimbalyst, Athas, and bb recorded in the [Antigravity](../../surfaces/antigravity/index.md) note.
The November 25 security-minded fixes on main, held with no newer stable release as of 2026-11-27 (MCP OAuth enforcing origin consistency and showing the endpoint origin #30454, shell wrapper variants inspected for command substitution and policy checks #30451, and all extension content covered by install and update consent #30441), shipped in v0.73.0, whose visible fixes quote exactly them.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=google-gemini/gemini-cli&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=google-gemini/gemini-cli&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=google-gemini/gemini-cli&type=date&legend=top-left" />
</picture>

The README still advertises the free tier, which is stale for individuals; treat the README as the enterprise path's documentation.

## Strengths

- **The first Apache-2.0 CLI from a major lab, and until June 2026 the most generous free tier in the field.**
- Gemini 3 models with a 1M-token context window, unmatched for whole-repository prompting.
- Google Search grounding built in, not bolted on.
- Continuity for enterprise Code Assist customers is explicitly guaranteed by Google.

## Cautions

- **The consumer shutdown is the caution**: a product individuals built workflows around redirected them to a successor that did not ship 1:1 feature parity at transition.
- The launch thread was full of first-day quality complaints (failed edits, quota errors, weaker than Claude Code on hard tasks) alongside the enthusiasm; Gemini CLI was never the best harness, only the free one.
- Workspace account billing was confusing from day one and stays confusing in the enterprise paths.
- Quotas are shared between Gemini CLI and Gemini Code Assist agent mode, so the two products eat one allowance.

## Pricing

**For individuals: nothing to pay anymore, because there is no service**; Antigravity CLI is the successor product.
For enterprises: Gemini Code Assist Standard or Enterprise licensing, or pay-as-you-go Gemini API keys, with Vertex AI for regulated setups.

## Compared to

- [Antigravity](../../surfaces/antigravity/index.md): its CLI is the official successor, Go-based and multi-agent; individuals should start there, not with Gemini CLI.
- [Codex](../codex/index.md): still a genuinely open big-lab CLI with a consumer free tier.
- [OpenCode](../opencode/index.md): the provider-neutral way to keep using Gemini models from a terminal without Google's harness decisions.

## Bottom line

**Recommended only for organizations holding Code Assist licenses or paid API budgets.**
Not for individuals, whatever the 2025 blog posts (several of which I believed at the time) told you.

## Changes

- 2026-08-22 - Created as one of the eight seed notes of the Harnesses category, recording the superseded-for-individuals status.
- 2026-08-26 - Review-driven pass: strength claim qualified from only to first, the Antigravity sibling note linked, and a first-person admission added.
- 2026-09-16 - Refreshed repository scale to about 107.0k stars and 6,417 commits.
- 2026-10-07 - Added the google-gemini/gemini-cli star history chart to the Status section.
- 2026-10-20 - Rotation re-verification: recorded the enterprise docs' "not optimized for the latest Gemini models" banner steering even licensed users to Antigravity CLI, and refreshed the commit count.
- 2026-10-27 - Rotation re-verification, re-fetching every cited reference (all live) and confirming the enterprise docs still carry the not-optimized banner steering to Antigravity CLI.
- 2026-11-01 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the commit count to about 6,569 and confirmed the enterprise docs still carry the not-optimized banner steering to Antigravity CLI.
- 2026-11-08 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the commit count to 6,600 exactly, named v0.67.0 (November 4, 2026) as the latest tagged release, and confirmed the enterprise docs still carry the not-optimized banner steering to Antigravity CLI.
- 2026-11-14 - Recorded the v0.68.0 tagged release (published November 10, 2026), a changelog-rollup cut whose visible fixes bound inline history re-rendering after terminal width changes and preserved literal `$` characters during template placeholder replacement, which the Status prose had already carried, and refreshed the commit count to about 6,611 as of 2026-11-11.
- 2026-11-19 - Recorded the v0.69.0 tagged release (published November 19, 2026), a changelog-rollup cut whose visible fixes prevent silent multi-minute loading hangs on network failures and multi-hour quota retries (ACP clients notified on retry), with the /stats heatmap subcommand, standalone theme.json custom themes, and the overridable API headers timeout added, and refreshed the commit count to about 6,631 as of 2026-11-19.
- 2026-11-20 - Recorded the v0.70.0 tagged release (published November 19, 2026), a changelog-rollup cut whose visible fixes preserve Unicode prompts and the selected worktree across authentication restarts, keep interrupted placeholders after empty model responses, apply `${VAR:-default}` on empty-set variables, scale undici body timeouts past the 300-second default, report accurate output token limits, skip system MCP servers with insecure command permissions, default link-consent to no, and keep ASK_USER for unresolved shell expansions, against the GitHub releases API.
- 2026-11-24 - Recorded the v0.71.0 and v0.71.1 tagged releases (both published November 24): v0.71.0, a changelog-rollup cut whose one visible fix parses PowerShell commands asynchronously to stop the UI spinner freezing, and v0.71.1, a patch cherry-picking the a2a-server bearer-token authentication and request-input validation fix onto the release branch, against the GitHub releases API and npm's dist-tags.
- 2026-11-27 - Recorded main's unreleased security fixes after v0.71.1 (as of November 27: MCP OAuth origin consistency, shell wrapper inspection for command substitution, and extension content in install and update consent), per the default branch's merge titles.
- 2026-12-05 - Recorded v0.72.0 (published December 2) as the latest tagged release over v0.71.1: nested .gitignore negations under `dir/**` patterns handled and Windows home-relative paths expanded with tilde and backslash; added the third-party Antigravity CLI usage sentence to Status with Codeg's v0.50.2 release notes as its source. Rotation re-verification: every cited reference re-fetched and holding.
- 2026-12-08 - Recorded the v0.72.1 patch release (published December 7, a cherry-pick onto the v0.72.0 release branch whose body carries only the version bump) as the latest tagged release, after v0.72.0 (December 2).
- 2026-12-08 - Rotation re-verification, re-fetching every cited reference: the releases reference's annotation now carries v0.72.1 (published December 7), after it still ended at v0.72.0 from 2026-12-05; the enterprise docs still carry the "not optimized for the latest Gemini models" banner.
- 2026-12-09 - Recorded the v0.73.0 release (published December 8), a changelog-rollup cut whose visible fixes quote the IDE CLI command path on Windows for cmd.exe, normalize hook command names with leading environment variable assignments, inspect shell wrapper variants for command substitution and policy checks, cover all extension content in install and update consent, and enforce origin consistency with the endpoint origin displayed in the MCP OAuth flow, against the GitHub releases feed.
- 2026-12-12 - Rotation re-verification, re-fetching every cited reference (the api.github.com ones through the authenticated API, the rest all live): v0.73.0 still the newest tagged stable with the December 10-12 nightlies prerelease-flagged above it, the commit count refreshed to about 6,667 (from about 6,631 as of 2026-11-19), the enterprise docs still carrying the not-optimized banner (re-read from the page's inlined payload), the May 19 announcement and June 18 cutoff re-read in the transition post, and the Status sentence on the November 25 security fixes updated to their v0.73.0 landing.

- 2026-12-16 - Recorded the v0.74.0 release (published December 15): a changelog-rollup cut whose visible fixes add a time limit to web search and stop retries on abort and ship the bundled CLI on a clean multi-stage Node 22 runtime, with the v0.75.0-preview.0 prerelease of the same day and the nightly train prerelease-flagged above it; the releases reference annotation swept to v0.74.0, against the GitHub releases API.

- 2026-12-16 - Rotation re-verification, re-fetching every cited reference (the api.github.com ones through the authenticated API, the rest all live): the commit count refreshed to about 6,675 (from about 6,667 as of 2026-12-12), the enterprise docs re-read still opening with the not-optimized-for-the-latest-models banner pointing to Antigravity CLI, and the v0.74.0 release recorded beside it this run, against the GitHub API and the docs.
- 2026-12-17 - Recorded the v0.75.0-preview.0 cut (published December 15) opening the 0.75 preview line beside the unchanged v0.74.0 stable, with the nightly train running through v0.76.0-nightly.20261217 (December 17), against the GitHub releases API.
- 2026-12-23 - Rotation re-verification, re-fetching every cited reference (all live): recorded the v0.75.0-preview.1 cut (published December 17) beside the unchanged v0.74.1 stable with the nightly train running through v0.76.0-nightly.20261218 (December 18), commits refreshed to about 6,687 (from about 6,675 as of 2026-12-16), the enterprise docs re-read still carrying the not-optimized-for-the-latest-Gemini-models banner, the releases reference annotation swept to v0.74.1 with the 0.75 preview line and the nightly head named, and the transition post, launch post, launch thread, and Codeg v0.50.2 notes re-read live, against the GitHub API and the fetched pages.
- 2026-12-18 - Recorded the v0.74.1 stable (published December 17, a patch cut cherry-picked onto v0.74.0) beside the 0.75 preview line and the nightly train (v0.76.0-nightly.20261217 on December 17, v0.76.0-nightly.20261218 on December 18), against the GitHub releases API.

- 2026-12-25 - Refreshed the push date to 2026-12-24 (GitHub API), with v0.74.1 (published December 17) still the newest release.
- 2026-12-28 - Refreshed the push date to 2026-12-28 (GitHub API), with v0.74.1 (published December 17) still the newest release.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the harness layer map this note belongs to
- [my-ai-workflow](../../../my-ai-workflow/index.md) - a rotation that treated Gemini tools as one option among several
- [ai-tools-i-have-used](../../../ai-tools-i-have-used/index.md) - how fast tool recommendations go stale, this note being the proof
- [OpenCode](../opencode/index.md) - keeping Gemini models with a vendor-neutral harness

## References

- https://github.com/google-gemini/gemini-cli - repository, README free-tier claims, release channels, as of 2026-10-20
- https://api.github.com/repos/google-gemini/gemini-cli/releases - the v0.71.0 and v0.71.1 tagged releases (both published November 24, 2026), v0.72.0 (published December 2, 2026), v0.72.1 (published December 7, 2026), and v0.73.0 (published December 8, 2026), and v0.74.0 (published December 15, 2026), and v0.74.1 (published December 17, 2026), fetched 2026-12-09, re-read 2026-12-23 through the authenticated API (v0.74.1 the newest stable, the v0.75.0-preview.0 and v0.75.0-preview.1 prereleases of December 15 and 17 and the nightly train through v0.76.0-nightly.20261218 above it prerelease-flagged)
- https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ - the May 19, 2026 transition and June 18, 2026 consumer cutoff (re-fetched 2026-10-20)
- https://blog.google/technology/developers/introducing-gemini-cli-open-source-ai-agent/ - the June 25, 2025 launch announcement
- https://developers.google.com/gemini-code-assist/docs/gemini-cli - current enterprise documentation and quota model, carrying the "not optimized for the latest Gemini models" banner (re-fetched 2026-10-20)
- https://news.ycombinator.com/item?id=44376919 - launch-day discussion, enthusiasm and failures side by side
- https://api.github.com/repos/spacering-net/codeg/releases/tags/v0.50.2 - Codeg's v0.50.2 release notes: the Antigravity CLI installable from inside Codeg (fetched 2026-12-05, re-read 2026-12-12 through the authenticated API)
