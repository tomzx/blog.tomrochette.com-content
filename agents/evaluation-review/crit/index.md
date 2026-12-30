---
title: Crit
created: 2026-10-12
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, evaluation-review, code-review, human-in-the-loop, open-source]
readability: 3
audience_notes: >
  Engineers who review coding-agent output in a browser and want their comments to reach the agent without copy-paste, including review of the running app the agent is building.
  Assumes you know what a git diff and a pull request review are.
---

Crit is a local-first browser review surface for coding-agent output: a single Go binary renders the agent's plans, branch diffs, running dev servers, and static HTML pages into reviewable pages, your line comments collect into a structured review file, and the agent reads that file on its next turn.

**Crit is the fourth human-review surface in this category and the first whose surface extends past the text the agent wrote to the app the agent is writing: you can pin a comment to a button in the running app, not only to the line that produced it.**

## What it is

An MIT tool from Tomasz Tomczyk, a solo staff engineer, distributed as one Go binary through Homebrew core, go install, Nix, an Arch AUR package, and Windows releases, with an optional hosted sharing service (crit.md) and a self-hostable server (crit-web).
Five review modes: plans and docs render markdown with per-line comments, code mode auto-detects git, jj, or sapling changes into syntax-highlighted diffs with a round-to-round view, story mode adds an LLM-authored chaptered overview of a branch, PR, or range, live mode proxies a running dev server behind a comment layer you can pin to DOM elements, and preview mode renders static HTML in an iframe.
v0.24.0 joined a sixth rendering surface: Excalidraw scenes (`excalidraw` fences, `*.excalidraw` and `*.excalidraw.json` files) render as drawings in Excalidraw's own style on a pannable canvas, with comments pinned to individual shapes and carried into shares.
The protocol is a file: reviews live under ~/.crit/reviews/ isolated per branch, and any agent that can read a file and run a command can consume them, which `crit install` wires for fourteen named agents (Claude Code, Cursor, GitHub Copilot, Codex, OpenCode, Gemini, Qwen, Hermes, Pi, Grok, Amp, Windsurf, Cline, and Aider), with OMO and omp listed in the README besides.
Beyond the local loop it syncs both ways with GitHub PRs and GitLab MRs (pull replies and discussion state, push comments and approve or request-changes outcomes), supports experimental send-to-agent live threads through a global-only agent_cmd, and shares reviews as public or organization-scoped URLs.

## Status

Active and steadily growing: 1,209 stars, 97 forks, and 15 open issues as of 2026-10-13, created 2026-02-16, pushed 2026-12-25 (the default branch's latest commits, 2026-12-24: commit parameters that git would read as options rejected, PR 1310, origin/HEAD kept out of the remote branch lists, PR 1309, and non-ASCII gitattributes patterns matched, PR 1308, after trailing blank context lines preserved in ParseUnifiedDiff, PR 1311, merge and root commits listing their files, PR 1307, and zero-context hunk joins corrected, PR 1306, after 2026-12-22: antigravity review skills added, PR 1301, and the crit-web finish-wait and Finish-dialog shortcut fixes, PRs 1302 and 1303, after the 12-19 --title flag setting the review tab title, PR 1299, with the eslint dev bump, then the 12-17 through 12-19 commits: hunks whose context lines touch merged, PR 1284, git status stopped from running back to back on large repositories, PR 1295, and the eslint, shiki, and dompurify dev bumps, PRs 1297, 1281, and 1282, after the 12-16 commits: response states and remote finish with `crit fetch --wait`, PR 1276, the comments export omitting delete_token, PR 1292, and the comment-form flash's background tint dropped, PR 1293, after the 12-11 and 12-12 commits: slashes kept in the default branch name, PR 1277, and the stylelint dev-dependency bump from 18.1.0 to 18.2.0, PR 1280, after the 12-09 batch: the v0.25.0 and v0.25.1 Nix flake release bumps, release-audit cleanups in focus carry-forward, daemon, and share, PR 1274, range comments carried forward when the branch is rebased, PR 1254, line comments rejected on stale file snapshots, PR 1243, every state folder read with an empty ~/.crit migrated and the repo name sent on share, PR 1272, all eager jj files diffed with one command, PR 1270, and web fixes for copy fallback on plain http, pinned-template toasts, and visible live pin highlights, PRs 1271 and 1259, after the 12-05 eslint dev-dependency bump from 10.15.0 to 10.16.0, PR 1269, after the 12-03 and 12-04 commits: crit story kept from writing .crit/ into the working directory, PR 1266, the repository name shown in the web header and tab title, PR 1262, the project config read from the repository root in every command, PR 1261, a suggestion's original text kept after it is applied, PR 1260, fullscreen diagrams panned with the wheel, PR 1250, Grok CLI version output recognized by the installer, PR 1252, and jj commit ids not re-resolved, PR 1257, after the 11-28 dev-dependency stylelint bump, PR 1248; the default branch's earlier moves are 11-24 and 11-25: a security fix sandboxing preview content so it cannot act as the daemon origin, PR 1235, quotes and comments linked both ways in code and story view with `#<comment-id>` URLs, `crit push --commit` pinning the reviewed commit, XDG base directories for config and state, the prompt no longer copied to the clipboard on Finish Review by default, and CLI comments shown on GitLab MR reviews, after the 2026-11-21 dev-dependency bump, eslint, PR 1216, after the release), with v0.25.1 released 2026-12-09 (the focus range-comment carry-forward fix and release-audit cleanups) after v0.25.0 the same day (every comment card carrying a link button that copies the page URL with the comment id, links jumping to the comment and opening its chapter in story view, and markdown comment-body links jumping in the page) after v0.24.0 released 2026-11-20 (the Excalidraw renderer with canvas preview and shareable canvas, an outside contribution from ashi-2107, plus release-audit fixes, language hints carried into shares, and prompt-validation fixes) after v0.23.3 (2026-11-13) and v0.23.2 (2026-10-31), and the author claiming a weekly release cadence.
v0.23.3 syncs viewed files with GitHub PRs in both directions (`crit push --viewed` ticks on GitHub what you marked viewed locally, `crit pull --viewed` brings GitHub's ticks back), with viewed marks saved in the review file so they survive restarts (PR 1150).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=tomasz-tomczyk/crit&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=tomasz-tomczyk/crit&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=tomasz-tomczyk/crit&type=date&legend=top-left" />
</picture>

The growth happened without a launch thread: a Hacker News search finds no dedicated Show HN for crit, only the author's comments in Ask HN threads (April and May 2026), a Homebrew core acceptance he announced in May 2026, and testimonials on the product site.

## Strengths

- The five modes cover the whole agent output range, and live mode is the only surface in this category that reviews the running app itself.
- The file protocol keeps it agent-agnostic: no API, no SDK, and the fourteen installers are the widest browser-surface coverage here.
- Two-way forge sync means crit comments can be pushed into GitHub PRs and GitLab MRs as ordinary review comments, approve and request-changes included, instead of living in a parallel silo.
- Local-first discipline: loopback binding, zero telemetry, one version-check request, and a global-only trust boundary for the agent-executing agent_cmd.

## Cautions

- Story mode is model spend on your own key, about $1 to $1.40 per complex PR on Claude Opus 5 by the project's own estimate, and it is an explainer, not a verdict.
- The author's own HN comment (2026-09-26) says he now uses crit less for plans because models increasingly get it on the first pass, and he wonders whether the review space is shrinking; the tool's plan-review core is aimed at a practice its own author sees fading.
- Solo maintainer, pre-1.0, weekly releases: config keys, share behavior, and installer paths should be expected to move.
- Sharing uploads to crit.md by default with a GitHub OAuth account; staying fully local means never clicking Share, or self-hosting crit-web.

## Pricing

Free and MIT, with no paid tier recorded as of 2026-10-12.
The costs are your own model tokens in story mode and, if you use them, the hosted crit.md share service, which publishes no prices in the fetched material.

## Compared to

- [Plannotator](../plannotator/index.md): the closest sibling, also a browser review surface feeding the agent; Plannotator intercepts plans through harness hooks, plugins, and slash commands across ten agents and diffs plan revisions, while crit is invoked explicitly and adds running apps, story chapters, and forge two-way sync.
- [Hunk](../hunk/index.md): the terminal answer to the same problem; choose Hunk when the loop never leaves the terminal, crit when line-precise comments on long plans and live pages pay for the browser context switch.
- [PR Lens](../pr-lens/index.md): both add an LLM-authored comprehension layer (story chapters versus animated diagrams), but PR Lens renders a verdict-free walkthrough on the pull request while crit keeps review anchored to your local lines and comments.

## Bottom line

**Recommended for engineers whose agent loop produces plans, diffs, and running apps and who want one local browser surface to push all three back to the agent.**
Not for terminal-only workflows (Hunk), not for CI gating (nothing here exits nonzero on failure), and not for anyone needing a team layer today, since the sharing service is early and unpriced.

## Changes

- 2026-10-12 - Created from the entrant resolution pass, admitted as the fourth human-review surface next to Plannotator, Hunk, and PR Lens, with the author's plan-mode skepticism recorded as the critical angle.
- 2026-10-17 - Recorded the v0.23.0 release (2026-10-16).
- 2026-10-25 - Recorded the v0.23.1 release (2026-10-23) and refreshed the activity line, in rotation with every cited URL re-fetched and live.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart light-source markup (the light source carried the dark-theme parameter; it now points at the default chart).
- 2026-11-01 - Recorded the v0.23.2 release (2026-10-31, review-page reload-and-toast fixes) and refreshed the activity line and the releases reference.
- 2026-11-05 - Refreshed the activity line: the default branch moved 2026-11-04 with test-stability and dedup fixes, v0.23.2 still the newest release.
- 2026-11-08 - Refreshed the activity line: the default branch moved 2026-11-07 with a dev-dependency bump (eslint, PR 1151), v0.23.2 still the newest release.
- 2026-11-13 - Refreshed the activity line: the default branch moved 2026-11-12 with pinned-commit UI work (the pinned commit's message card and the receding scope toggle), v0.23.2 still the newest release.
- 2026-11-14 - Recorded the v0.23.3 release (2026-11-13): two-way GitHub viewed-file sync (`crit push --viewed` and `crit pull --viewed`, viewed marks saved in the review file, PR 1150); pushed date moved to 2026-11-13 and no commits have landed after the release.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched and live (repository, README, API state, release line, product site, and the zero-thread HN search), recorded the v0.24.0 release (2026-11-20): the Excalidraw renderer with comment-pinned canvas preview and shareable canvas (an outside contribution), added the Arch AUR package to the distribution list and the sixth rendering surface to What it is.
- 2026-11-22 - Refreshed the activity line: pushed date moved to 2026-11-21 with a dev-dependency bump (eslint, PR 1216), v0.24.0 still the newest release.
- 2026-11-24 - Corrected the Plannotator harness count in the Compared to and See also lines from nine to ten, matching Plannotator's README table after DeepSeek Harness joined through a plugin (merged 2026-10-28).
- 2026-11-27 - Refreshed the activity line: the default branch moved 2026-11-24 and 11-25 (a security fix sandboxing preview content so it cannot act as the daemon origin, two-way quote-and-comment links with `#<comment-id>` URLs, `crit push --commit` pinning the reviewed commit, XDG base directories, and CLI comments on GitLab MR reviews); v0.24.0 still the newest release.
- 2026-11-29 - Refreshed the activity line: pushed moved to 2026-11-28 on a dev-dependency stylelint bump (PR 1248); the default branch's latest moves stay 11-24 and 11-25, and v0.24.0 is still the newest release.
- 2026-12-01 - Rotation re-verification: every cited URL re-fetched and live (repository, README, releases, crit.md, and the footprint scan, which still shows no dedicated thread), v0.24.0 (2026-11-20) still the newest release; pushed moved to 2026-12-01 on a side-branch push with the default branch's latest moves still 11-24 and 11-25.
- 2026-12-03 - Refreshed the activity line: pushed moved to 2026-12-02 on a side-branch push with the default branch's latest commit still the 2026-11-28 stylelint bump (PR 1248); v0.24.0 still the newest release.
- 2026-12-05 - Refreshed the activity line: pushed moved to 2026-12-04 with the default branch's 12-03 and 12-04 fixes (crit story no longer writing .crit/ into the working directory, the repository name in the web header and tab title, the project config read from the repository root); v0.24.0 still the newest release.
- 2026-12-09 - Refreshed the activity line: pushed moved to 2026-12-05 with the eslint dev-dependency bump from 10.15.0 to 10.16.0 (PR 1269); v0.24.0 still the newest release.

- 2026-12-11 - Recorded the v0.25.0 and v0.25.1 releases (2026-12-09, comment-card links and the focus carry-forward fixes) and the default branch's 2026-12-09 batch they packaged.
- 2026-12-13 - Refreshed the activity line: pushed moved to 2026-12-12 with the default branch's 12-11 and 12-12 commits (slashes kept in the default branch name, PR 1277, and the stylelint dev-dependency bump to 18.2.0, PR 1280); v0.25.1 still the newest release.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the GitHub API URLs answer the shared unauthenticated limit in the batch and were read through the authenticated API); pushed stays 2026-12-12 and v0.25.1 stays the newest release, nothing changed since the 12-13 refresh.
- 2026-12-19 - Refreshed the activity line: pushed moved to 2026-12-19 with the touching-context hunk merge fix (PR 1284), the large-repository git-status throttle fix (PR 1295), and the eslint, shiki, and dompurify dev bumps; v0.25.1 still the newest release.

- 2026-12-23 - Refreshed the activity line: pushed moved to 2026-12-22 with the antigravity review skills addition (PR 1301) and the crit-web finish-wait and Finish-dialog shortcut fixes (PRs 1302 and 1303), with the 12-19 --title flag (PR 1299) recorded alongside; v0.25.1 still the newest release.

- 2026-12-25 - Refreshed the activity line: the default branch moved 2026-12-24 with the vcs diff-parsing fixes (trailing blank context lines preserved, merge and root commit file lists, and zero-context hunk joins); v0.25.1 still the newest release.

- 2026-12-30 - Rotation re-verification: every cited URL re-fetched and live (repository, README, API state, releases, crit.md, and the footprint scan, which still shows no dedicated thread), and refreshed the activity line: pushed moved to 2026-12-25 with the default branch's 12-24 batch completed (commit parameters that git would read as options rejected, PR 1310, origin/HEAD kept out of the remote branch lists, PR 1309, and non-ASCII gitattributes patterns matched, PR 1308); v0.25.1 still the newest release.

## See also

- [Plannotator](../plannotator/index.md) - the hook-intercepting sibling with ten-harness coverage
- [Hunk](../hunk/index.md) - the terminal diff stream for the same loop
- [PR Lens](../pr-lens/index.md) - the verdict-free PR walkthrough with diagrams
- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/tomasz-tomczyk/crit - repository: license, stars, forks, and dates as of 2026-10-12
- https://raw.githubusercontent.com/tomasz-tomczyk/crit/main/README.md - the five modes, integrations, forge sync, agent_cmd trust boundary, and the story-mode cost estimate
- https://api.github.com/repos/tomasz-tomczyk/crit - stars, forks, issues, creation and push dates as of 2026-10-12
- https://api.github.com/repos/tomasz-tomczyk/crit/releases - the release line and cadence, v0.24.0 published 2026-11-20
- https://crit.md - the five-mode product surface, founder context, the weekly-release claim, and crit-web self-hosting
- https://hn.algolia.com/api/v1/search?query=crit.md&hitsPerPage=5 - the footprint scan: no dedicated thread, the author's Ask HN comments, and the 2026-09-26 plan-mode skepticism
