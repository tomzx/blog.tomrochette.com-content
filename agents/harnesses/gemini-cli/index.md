---
title: Gemini CLI
created: 2026-08-22
updated: 2027-01-02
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

A TypeScript CLI from Google that runs the Gemini models in your terminal, open source under Apache-2.0, with file, shell, and web tools, Google Search grounding, MCP support, and conversation checkpointing.
It served individuals free through Google sign-in at 60 requests a minute and 1,000 a day until Google moved them to its successor, and enterprises on Code Assist licenses or paid API keys still use it.

## Status

**Superseded.**
Active: pushed 2026-12-28 (GitHub API), with enterprises on Code Assist licenses and paid API keys still served after the June 18, 2026 consumer cutoff.
Latest release v0.74.1, published December 17, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=google-gemini/gemini-cli&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=google-gemini/gemini-cli&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=google-gemini/gemini-cli&type=date&legend=top-left" />
</picture>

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
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the command and file names and the tool enumeration; the facts and the references that still ground claims are unchanged.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the harness layer map this note belongs to
- [my-ai-workflow](../../../my-ai-workflow/index.md) - a rotation that treated Gemini tools as one option among several
- [ai-tools-i-have-used](../../../ai-tools-i-have-used/index.md) - how fast tool recommendations go stale, this note being the proof
- [OpenCode](../opencode/index.md) - keeping Gemini models with a vendor-neutral harness

## References

- https://github.com/google-gemini/gemini-cli - repository, README, release channels
- https://api.github.com/repos/google-gemini/gemini-cli/releases - the releases feed: v0.74.1 the newest stable (published December 17, 2026)
- https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ - the May 19, 2026 transition and June 18, 2026 consumer cutoff
- https://blog.google/technology/developers/introducing-gemini-cli-open-source-ai-agent/ - the June 25, 2025 launch announcement
- https://developers.google.com/gemini-code-assist/docs/gemini-cli - current enterprise documentation and quota model
- https://news.ycombinator.com/item?id=44376919 - launch-day discussion, enthusiasm and failures side by side
