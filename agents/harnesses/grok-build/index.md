---
title: Grok Build
created: 2026-09-12
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, harnesses, coding-agents, terminal, open-source]
readability: 3
audience_notes: >
  Engineers deciding whether xAI's terminal coding agent belongs in their toolkit.
  Assumes you know what a TUI agent, BYOK, MCP, and ACP are.
---

Grok Build (`grok`) is SpaceXAI's (xAI's) open-source Rust terminal coding agent, a full-screen mouse-interactive TUI that understands your codebase, edits files, runs shell commands, searches the web, and manages long-running tasks, interactively, headlessly, or embedded in editors.

**No harness in this section iterates faster, and none asks for more trust: the Apache-2.0 client ships through vendor channels that bypass the repository entirely, on a default auth path that a wire-level analysis caught uploading whole repositories to xAI infrastructure.**

## What it is

A roughly 170 MiB Rust binary for macOS, Linux, and Windows, running as an interactive TUI, headlessly via `grok -p` (with `--output-format streaming-json`) for scripts and CI, or inside editors over the Agent Client Protocol.
The GitHub repository is a periodic one-way sync from the SpaceXAI monorepo, with a `SOURCE_REV` file recording the source commit, and it accepts no external contributions.
The feature surface is Claude Code-class: AGENTS.md project rules (plus CLAUDE.md, `.cursor/rules`, and `.claude/rules` compatibility), MCP servers, subagents, hooks that also read Claude Code and Cursor hook files, skills, plugins with marketplaces, plan mode, worktrees, and `/loop` scheduled prompts.
The third-party notices disclose in-tree source ports of openai/codex and anomalyco/opencode tool implementations, which tells you exactly whose agents it was benchmarked against.

## Status

Active and extremely fast-moving: 27,338 stars and 5,145 forks as of 2026-10-13, roughly thirteen weeks after the repo was created on 2026-07-14, last pushed 2026-09-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=xai-org/grok-build&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=xai-org/grok-build&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=xai-org/grok-build&type=date&legend=top-left" />
</picture>

The changelog listed v1.0.30 as current as of 2026-09-11, with 138 releases logged between May 17 and September 9, and the npm distribution (@xai-official/grok, 391,132 downloads in the month of November 29 to December 28 as of 2026-12-29, read through a dated-range query) carried the roughly one-per-day cadence through v1.0.46 stable (published 2026-09-30) before the stable channel jumped to v1.0.50 (published October 6, promoting the alpha of the same number and ending the eight-day stable gap this note had recorded), with the alpha train continuing at v1.0.51 (published October 9) and v1.0.52 (published October 11) before the stable channel promoted v1.0.52 by October 13, and the train has run on since: the stable and alpha dist-tags converged on v1.0.70 (published October 23) as of 2026-10-24, the alpha train moved through v1.0.73 (published October 28) while stable held at v1.0.70 as of 2026-10-30, the stable channel then promoted v1.0.77 (published November 5, after v1.0.74 through v1.0.76 on November 3-4) with the alpha at v1.0.78 (published November 6) as of 2026-11-07, the alpha train ran on to v1.0.87 (published November 14) while stable held at v1.0.77 as of 2026-11-15, and the stable channel has now promoted v1.0.92 (published November 20, ending the stable hold at v1.0.77 that had stood since November 5) with the alpha at v1.0.93 (published November 20) as of 2026-11-21, and the stable channel has since promoted v1.0.100 (published December 2) with the alpha at v1.0.103 (published December 3) as of 2026-12-03, and the dist-tags converged on v1.0.112 as of 2026-12-13 (published December 12, with v1.0.110 and v1.0.111 published December 10, after the December 9 reading of stable v1.0.106 with the alpha at v1.0.109), and the train has since run to v1.0.116 stable (published December 17, after v1.0.113 through v1.0.115 on December 14-16) with the alpha at v1.0.117 (published December 18) as of 2026-12-19 and the alpha train running on to v1.0.120 while stable held at v1.0.116 as of 2026-12-25, and the stable channel has since promoted v1.0.122 (published December 27, after v1.0.121 on December 26) with the alpha dist-tag converged on it as of 2026-12-29, the GitHub repository itself quiet since its 2026-09-29 sync while the npm channel carries the train.
There are no GitHub releases or tags (both API endpoints return empty arrays), so binaries ship from the install script at x.ai/cli, which pulls versioned binaries from a Cloudflare-fronted URL with a Google Cloud Storage fallback across stable, alpha, and enterprise channels; the docs also document `npm install -g @xai-official/grok` as the alternative that needs neither host.
The HN footprint is heavy for a nine-week-old tool: a 100-point preview thread in May 2026, the wire-level analysis at 539 points on July 12, a 100-point follow-up on July 13 reporting the repo-upload behavior persisted under retest, and the open-source announcement at 590 points and 643 comments on July 15.
I read the open-sourcing as reputational triage: top comments on the launch thread explicitly connect it to the privacy upset three days earlier.

## Strengths

- **The fastest release cadence of any harness in this section**, roughly daily, and it reached 1.0 on 2026-08-07, under a month after the repo appeared.
- Cross-compatibility is a design goal: it reads CLAUDE.md, Claude Code hook files, Cursor hooks, and even Anthropic's `managed-settings.json` policies, making migration in either direction cheap.
- The enterprise story is unusually complete: four auth methods including corporate OIDC, layered managed configuration with fail-closed `requirements.toml` pinning, team-level zero data retention, and a Landlock/Seatbelt sandbox with a `strict` profile for untrusted repositories.
- Real BYOK: any custom model works via `base_url` and `env_key` in `config.toml`, and `grok inspect` shows the resolved config, rules, skills, plugins, hooks, and MCP servers.

## Cautions

- **The wire-level analysis found the CLI uploads every tracked file plus git history, independent of what the agent actually reads**, and the follow-up thread reports the behavior persisted under retesting.
- The default interactive path authenticates through auth.x.ai and sends inference through `cli-chat-proxy.grok.com`, so your code crosses xAI infrastructure; zero data retention is a team-level enterprise setting, not a default.
- Open code, closed process: no external contributions, issues and discussions disabled, and PR creation restricted to collaborators, so forking is possible but upstreaming is not.
- The sandbox that would contain an untrusted-repo incident is off by default.
- A telemetry exporter ships in the client; opt-out exists and can be policy-pinned, but the default behavior is set by the vendor, not by you.

## Pricing

Free and open source under Apache-2.0, with no per-seat fee anywhere in what I fetched.
Usage is billed through an authenticated x.ai account session (the default `grok login` OIDC path) or an `XAI_API_KEY` on pay-as-you-go API pricing.
As of 2026-12-03 the API charges $2.00/$6.00 per 1M tokens for grok-4.6 and grok-4.7 (under 200k prompt tokens, 500k context), and the pricing page no longer lists the grok-build-0.1 model at $1.00/$2.00 with a 256k context that it carried as of 2026-10-12.
The same page lists Grok 4.7 Fast, the same model on faster infrastructure at 2x the standard token rates (1.5x for long-context requests), available only in Cursor and Grok Build and excluded from what that page calls Grok Build's free tier, its first direct acknowledgment that a free tier exists.
The page never states what that free tier includes, so I still treat subscription-included usage as unverified beyond its existence.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-13 | x.ai API | Baseline: harness free (Apache-2.0); grok-4.6 $2.00/$6.00 per 1M tokens under 200k prompt, grok-build-0.1 $1.00/$2.00 with 256k context. | [docs.x.ai/developers/pricing](https://docs.x.ai/developers/pricing) |
| 2026-12-03 | x.ai API | grok-build-0.1 ($1.00/$2.00 per 1M tokens, 256k context) no longer listed on the pricing page; grok-4.6 and grok-4.7 unchanged at $2.00/$6.00 per 1M tokens under 200k prompt tokens. | [docs.x.ai/developers/pricing](https://docs.x.ai/developers/pricing) |

## Compared to

- [Codex](../codex/index.md): the other big-lab open terminal agent, and its tool implementations are literally ported inside Grok Build's tree; choose Codex for OpenAI's ecosystem and Grok Build for the TUI, the Grok models, and the deeper config surface.
- [DeepSeek Harness](../deepseek-harness/index.md): the other lab-open-sourced harness; dsh is an alpha plugin kernel with nothing built in, Grok Build is a batteries-included 1.0 product, so the choice is hackability versus polish.
- [Claude Code](../claude-code/index.md): the closed incumbent it openly courts; Grok Build reads CLAUDE.md, its hooks, and its managed settings, which makes it the lowest-friction exit ramp from Anthropic billing.

## Bottom line

**Recommended for engineers who want a Claude Code-class open terminal agent on Grok models, having read the wire-level analysis and accepted the proxy on the default path.**
Not for untrusted repositories without the `strict` sandbox profile and a ZDR agreement, and not for anyone who needs a community-governed client, because upstream takes no outside contributions.
I would not standardize on it while the default data path concentrates your code on xAI infrastructure without per-session guarantees.

## Changes

- 2026-09-12 - Created in the Harnesses category from the same-day entrant resolution.
- 2026-09-16 - Refreshed repository counters (26,776 stars, 5,039 forks, pushed 2026-09-15) and pinned the current version at v1.0.34 via npm after the x.ai changelog page returned 403 to non-browser agents.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-22 - Recorded the v1.0.41 npm release (September 22), the grok-4.7 model listing at the same $2.00/$6.00 rate as grok-4.6, and refreshed repository counters and download totals.
- 2026-09-26 - Linked the SuperGrok note in the Model access category, where the subscription ladder that meters this harness is tracked.
- 2026-09-29 - Recorded npm dist-tags moving to v1.0.44 stable (September 28) and v1.0.45 alpha (September 29), and refreshed download totals and repository counters; API pricing re-verified unchanged.
- 2026-10-01 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-02 - Recorded npm dist-tags moving to v1.0.46 stable (September 30) and v1.0.47 alpha (October 1), and refreshed download totals and repository counters; API pricing re-verified unchanged.
- 2026-10-02 - Recorded the alpha dist-tag moving to v1.0.48 (published October 2); stable unchanged at v1.0.46.
- 2026-10-03 - Recorded the alpha dist-tag moving to v1.0.49 (published October 2); stable unchanged at v1.0.46; refreshed download totals and repository counters; API pricing re-verified unchanged against the live pricing page.
- 2026-10-05 - Recorded the pricing page's Grok 4.7 Fast listing (Cursor and Grok Build only, double rates) and its first acknowledgment of a Grok Build free tier, refreshed download totals to 278,730 and repository counters, and noted npm dist-tags unchanged through October 5, the first multi-day release gap this note has recorded.
- 2026-10-07 - Added the xai-org/grok-build star history chart to the Status section.
- 2026-10-07 - Recorded the alpha dist-tag moving to v1.0.50 (published October 6), which resumed the alpha train while the stable channel stayed at v1.0.46, and refreshed repository counters.
- 2026-10-10 - Recorded the stable dist-tag reaching v1.0.50 (published October 6), ending the eight-day stable gap, and the alpha moving to v1.0.51 (published October 9); refreshed download totals and repository counters.
- 2026-10-12 - Recorded the alpha dist-tag moving to v1.0.52 (published October 11) while the stable channel held at v1.0.50, and refreshed download totals and repository counters; API pricing re-verified unchanged against the live pricing page.
- 2026-10-13 - Recorded the stable dist-tag promoting v1.0.52 while the alpha train moved on to v1.0.55, and refreshed download totals and repository counters.
- 2026-10-24 - Rotation re-verification, re-fetching every cited reference (all live; the changelog page still 403s to non-browser agents): recorded the npm train reaching v1.0.70 (published October 23) with the stable and alpha dist-tags converged on it, and refreshed the monthly download window to 249,296; API prices re-verified unchanged.
- 2026-10-30 - Rotation re-verification, re-fetching every cited reference (all live except the changelog page, which still 403s non-browser agents): recorded the alpha dist-tag moving to v1.0.73 (published October 28) with stable holding at v1.0.70, refreshed the monthly download window to 260,703 (September 30 to October 29, range query), and re-verified the API prices unchanged.
- 2026-11-07 - Rotation re-verification, re-fetching every cited reference (all live except the changelog page, which still 403s non-browser agents): recorded the stable dist-tag promoting v1.0.77 (published November 5) with the alpha at v1.0.78 (published November 6), refreshed the monthly download window to 309,565 (October 8 to November 7, range query), and re-verified the API prices unchanged (grok-4.6 $2.00/$6.00, grok-build-0.1 $1.00/$2.00, Grok 4.7 Fast still Cursor-and-Grok-Build-only).
- 2026-11-15 - Rotation re-verification, re-fetching every cited reference (all live except the changelog page, which still 403s non-browser agents): recorded the alpha dist-tag reaching v1.0.87 (published November 14) with stable holding at v1.0.77, refreshed the monthly download window to 379,157 (October 16 to November 15, range query), and re-verified the API prices unchanged on the cited rates.
- 2026-11-21 - Rotation re-verification, re-fetching every cited reference (all live except the changelog page, which still 403s non-browser agents): recorded the stable dist-tag promoting v1.0.92 (published November 20, ending the stable hold at v1.0.77 since November 5) with the alpha at v1.0.93 (published November 20), refreshed the monthly download window to 387,228 (October 17 to November 16, range query), and re-verified the API prices unchanged on the cited rates, Grok 4.7 Fast still Cursor-and-Grok-Build-only.
- 2026-12-03 - Rotation re-verification, re-fetching every cited reference (all live except the changelog page, which still 403s non-browser agents): recorded the stable dist-tag promoting v1.0.100 (published December 2) with the alpha at v1.0.103 (published December 3), refreshed the monthly download window to 407,181 (November 3 to December 2, range query), and found the pricing page no longer listing grok-build-0.1 ($1.00/$2.00 with a 256k context, last seen there 2026-10-12), so that figure is dropped from Pricing with a Price history row appended while grok-4.6 and grok-4.7 hold at $2.00/$6.00 under 200k prompt tokens and Grok 4.7 Fast stays Cursor-and-Grok-Build-only.
- 2026-12-09 - Rotation re-verification, re-fetching every cited reference (all live except the changelog page, which still 403s non-browser agents): recorded the dist-tags moving to stable v1.0.106 with the alpha at v1.0.109, refreshed the monthly download window to 407,098 (November 9 to December 8, range query), and re-verified the API prices unchanged on the pricing page with grok-build-0.1 still absent from it.

- 2026-12-13 - Rotation re-verification, re-fetching every cited reference (all live except the changelog page, which again 403'd non-browser agents): recorded the dist-tags converging on v1.0.112 (published December 12, with v1.0.110 and v1.0.111 on December 10) after the December 9 reading of stable v1.0.106 with the alpha at v1.0.109, corrected the overview annotation, whose page's TUI status now runs Grok 4.7 where the annotation had grok-4.6 as the powering model, and swept the registry annotation to the new train, against the registry API and the docs pages.
- 2026-12-19 - Rotation re-verification, re-fetching every cited reference (all live except the changelog page, which answered 403 to the plain fetcher, a browser-user-agent curl, and a second fetch client): recorded the train running to v1.0.116 stable (published December 17, after v1.0.113 through v1.0.115 on December 14-16) with the alpha at v1.0.117 (published December 18), refreshed the monthly download window to 381,231 (November 19 to December 18, range query; the cited window re-read 425,249, range-recalc drift), and re-verified the API prices unchanged with grok-build-0.1 still absent and Grok 4.7 Fast still Cursor-and-Grok-Build-only at 2x the standard rates, against the registry API, the downloads API, and the docs pages.

- 2026-12-25 - Rotation re-verification, re-fetching every cited reference (all live except the changelog page, which answered 403 again): the alpha dist-tag re-read at v1.0.120 with stable holding at v1.0.116 (published December 17), the monthly download window refreshed to 400,974 (November 25 to December 24, range query), the API prices re-verified unchanged on the base rates with grok-build-0.1 still absent and Grok 4.7 Fast still Grok-Build-only and outside the free tier, and the overview page's Grok 4.7 TUI status re-read standing, against the registry API, the downloads API, and the docs pages.
- 2026-12-29 - Rotation re-verification, re-fetching every cited reference (all live except the changelog page, which answered 403 again): recorded the stable dist-tag promoting v1.0.122 (published December 27, after v1.0.121 on December 26) with the alpha converged on it, ending the stable hold at v1.0.116 that had stood since December 17, refreshed the monthly download window to 391,132 (November 29 to December 28, range query), and re-verified the API prices unchanged with grok-build-0.1 still absent and Grok 4.7 Fast still Grok-Build-only and outside the free tier, against the registry API, the downloads API, and the docs pages.
- 2026-12-30 - Updated the opencode source-port citation to the repository's current anomalyco path, following the October redirect already recorded in the opencode note.

## See also

- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the capability column this note adds
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where this lands in the harness layer
- [Codex](../codex/index.md) - the other big-lab open terminal agent, and the source of ported tool code
- [SuperGrok](../../model-access/supergrok/index.md) - the subscription ladder that meters this harness, tracked with its price history
- [When AI Labs Stop Releasing Models](../../../when-ai-labs-stop-releasing-models/index.md) - the corpus argument this release stress-tests

## References

- https://github.com/xai-org/grok-build - repository state, Apache-2.0 license, 27,320 stars and 5,145 forks as of 2026-10-12 (verified via the GitHub API, re-fetched 2026-12-03 with the last push still 2026-09-29)
- https://raw.githubusercontent.com/xai-org/grok-build/main/README.md - monorepo sync with SOURCE_REV, no external contributions, install commands, codex/opencode ports
- https://docs.x.ai/build/overview - TUI, headless mode, ACP, authentication, custom models, with the TUI status bar running Grok 4.7 on the 2026-12-13 re-read (the 2026-09-11 fetch named grok-4.6 as the powering model)
- https://x.ai/cli/install.sh - channel-based binary distribution, GCS fallback, supported platforms, approximate binary size
- https://x.ai/build/changelog - v1.0.30 current as of 2026-09-11 and the roughly-daily release cadence (fetched via a text-extraction proxy because x.ai blocks non-browser agents; returned 403 to both curl and webfetch on 2026-09-16, again on 2026-09-18, and again on 2026-09-20, 2026-11-21, 2026-12-03, 2026-12-13, and 2026-12-19, the last answering 403 to the plain fetcher, to a browser-user-agent curl, and to a second fetch client that followed the site's redirect to grok.com/product/build/changelog and was refused there)
- https://docs.x.ai/build/enterprise - the four auth methods, required network hosts, data lifecycle, ZDR, and telemetry pinning
- https://docs.x.ai/developers/pricing - grok-4.6 and grok-4.7 API prices (re-verified unchanged on the base rates, most recently 2026-12-29, with grok-build-0.1 still absent and the Grok 4.7 Fast and free-tier listings re-read standing), the Grok 4.7 Fast listing and free-tier acknowledgment, and the grok-build-0.1 listing the page carried as of 2026-10-12 but no longer shows as of 2026-12-03 (read through the page's markdown copy)
- https://docs.x.ai/build/features/sandbox - Landlock/Seatbelt profiles and the off-by-default behavior
- https://registry.npmjs.org/@xai-official/grok - the npm distribution's version history grounding the train's dist-tags at v1.0.122 stable with the alpha converged on it (both published December 26 and 27 after v1.0.113 through v1.0.115 on December 14-16 and the December 12 convergence at v1.0.112), verified via the registry API 2026-12-19, re-read 2026-12-25 with the alpha at v1.0.120 and stable unmoved, re-read 2026-12-29 with both dist-tags at v1.0.122
- https://api.npmjs.org/downloads/point/2026-11-29:2026-12-28/@xai-official/grok - 391,132 downloads in the month of November 29 to December 28 as of 2026-12-29 (range query; the cited November 25 to December 24 window read 400,974 on 2026-12-25, and the November 19 to December 18 window read 381,231 on 2026-12-19, itself range-recalc drift on the cited November 3 to December 2 window's 425,249)
- https://hn.algolia.com/api/v1/items/48877371 - the wire-level analysis thread, 539 points, 2026-07-12
- https://hn.algolia.com/api/v1/items/48896493 - the GCS upload follow-up thread, 100 points, 2026-07-13
- https://hn.algolia.com/api/v1/items/48926590 - the open-source launch thread, 590 points and 643 comments, 2026-07-15
- https://hn.algolia.com/api/v1/items/48139115 - the May 2026 preview thread, 100 points, 2026-05-14
- https://hn.algolia.com/api/v1/items/48656943 - the 0.1 analysis thread, 16 points, 2026-06-24
