---
title: Run Gemini CLI
created: 2026-10-11
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, executions, github-actions, gemini, scheduling]
readability: 3
audience_notes: >
  Maintainers considering Google's Gemini for automated issue triage and pull request review on GitHub.
  Assumes you know Actions workflows, API keys versus workload identity federation, and what a slash command is.
---

Run Gemini CLI is Google's official GitHub Action that runs Gemini CLI inside repository workflows, shipped with a copyable suite of dispatch, issue-triage, pull-request-review, and assistant workflows triggered by mentions, repository events, and schedules.

**It is the batteries-included one of the three official vendor Actions, and also the neglected one: the workflow suite is the product, while the action repository's release train stopped in April and its default branch went quiet from August until three fixes landed across November and early December, none with a release.**

## What it is

An action (`google-github-actions/run-gemini-cli`) plus a set of prebuilt workflows you copy into `.github/workflows`, with `gemini-dispatch.yml` routing events and comment commands to the right one.
Mentioning @gemini-cli in an issue or pull request starts a conversational assistant, with slash commands such as `/review` and `/triage`; issues and pull requests also fire automated triage and review workflows, and schedules cover nightly runs.
A `GEMINI.md` file in the repository carries project instructions, and Gemini CLI extensions and tool calling (including the `gh` CLI) extend what a run can do.
Authentication is the deepest of the trio: a free-tier Gemini API key from AI Studio, Vertex AI, workload identity federation, or Gemini Code Assist, and observability ships OpenTelemetry traces, metrics, and logs to your own Google Cloud project.
It is Apache-2.0, published by the google-github-actions organization, and set up from Gemini CLI with `/setup-github`.

## Status

**Shipped and widely starred, with a stalled action repo and a fast product behind it.**
2,105 stars as of 2026-10-13, 297 forks and 89 open issues and pull requests as of 2026-12-31 (GitHub API), created 2025-07-11.
The release train stopped at v0.1.22 (2026-04-24), more than eight months before this check, after monthly releases through the winter, and the default branch went quiet from 2026-08-21 until a security fix landed on 2026-11-19 (binding `/approve` plan execution to a verified comment and pruning excess MCP tools), the first default-branch commit in ninety days, followed by one more fix on 2026-11-29 (#542, installing extensions with non-interactive consent) and a third on 2026-12-18 (#549, declaring `includeTools` for the issue-fixer workflow's GitHub MCP server); none came with a release.
The wrapped product, google-gemini/gemini-cli, is enormous and active (about 107.3k stars as of 2026-10-13, pushed 2026-12-31 UTC), so the CLI keeps moving while the action layer it powers on GitHub moved three times across November and December 2026 after three silent months, and no dedicated Hacker News thread exists as of 2026-12-31 searches.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=google-github-actions/run-gemini-cli&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=google-github-actions/run-gemini-cli&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=google-github-actions/run-gemini-cli&type=date&legend=top-left" />
</picture>

## Strengths

- **The only one of the three official Actions shipping a full workflow suite**: dispatch router, issue triage, pull request review, and a conversational assistant, all copyable and meant to be customized.
- The @gemini-cli mention flow gives it the conversational feel of Claude Code Action without any app install.
- Auth flexibility is the trio's deepest, from a free AI Studio key to Vertex AI and workload identity federation, so the same workflow moves from hobby to enterprise credentials.
- OpenTelemetry observability into your own Google Cloud project is unique among the official Actions.

## Cautions

- **The action layer is going stale in public**: no release since v0.1.22 on 2026-04-24, and the default branch carried three commits between 2026-08-21 and 2026-12-18 (the security fix, an extension-install fix, and an issue-fixer workflow tweak), as of 2026-12-27.
- There is no runtime sandbox; the workflow token's declared permissions are the boundary, and the best-practices doc leans on version pinning, branch protection, and restricted approvers.
- Google's own agentic-workflows product (GitHub Agentic Workflows) deprecated its built-in Gemini engine in favor of its Agy engine, so Google's bet inside the compiler layer has moved off the CLI this action runs.
- The settings JSON, extensions, and CLI-version inputs inherit Gemini CLI's fast churn, and a stalled action repo is a slow responder to that churn.

## Pricing

The action is free and Apache-2.0.
Runs cost GitHub Actions minutes plus Gemini usage: the AI Studio API key carries free-of-charge quotas, while Vertex AI and Code Assist routes bill normally, so scheduled triage at scale is a billing decision.

## Compared to

- [Claude Code Action](../claude-code-action/index.md): the mention-driven sibling with app-based scoping; this one copies plain workflows and asks no app install, but ships no injection-specific mitigations.
- [Codex Action](../codex-action/index.md): the security-first sibling with no suite; pick it when the key proxy matters more than ready-made triage.
- [GitHub Agentic Workflows](../github-agentic-workflows/index.md): the compiler layer, whose safe outputs and cost caps this suite lacks, and whose Gemini engine is now deprecated.

## Bottom line

**Recommended for Google-stack teams that want issue triage and PR review running on Gemini, on their own runners, and will own the workflow files afterward.**
Not for anyone needing an actively shipping action layer or runtime sandboxing.
My disagreeable claim: this is the README I would copy from among the three official Actions, and the action I would least want to pin unattended automation to, because more than eight months without a release is how drift starts.

## Changes

- 2026-10-11 - Created from the 2026-10-11 official-Actions family admission, with the stalled action repo recorded as the critical angle.
- 2026-10-18 - Fully re-verified in rotation with every cited URL re-fetched: the stalled-repo status (last push still 2026-08-21, releases still stopping at v0.1.22), the README claims (workflow suite, mention commands, auth options, observability), the wrapped CLI's activity, and the still-missing dedicated HN thread all re-confirmed; refreshed the as-of dates, the fork count (287 to 288), and the stale-duration figures.
- 2026-10-24 - Fully re-verified in rotation with every cited URL re-fetched: the stalled-repo status (last push still 2026-08-21, the release train still stopping at v0.1.22), the README claims (the workflow suite, @gemini-cli commands, GEMINI.md, the four auth paths, OpenTelemetry observability), the wrapped CLI's continued activity, and the still-missing dedicated HN thread all re-confirmed; the counters refreshed (290 forks, 86 open issues and pull requests) and the stale durations re-dated.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-31 - Fully re-verified in rotation with every cited URL re-fetched: the stalled-repo status (last push still 2026-08-21, the release train still stopping at v0.1.22), the README claims (the workflow suite, @gemini-cli commands, GEMINI.md, the four auth paths, OpenTelemetry observability), the wrapped CLI's continued activity, and the still-missing dedicated HN thread all re-confirmed; the counters refreshed (289 forks, 86 open issues and pull requests) and the stale durations re-dated.
- 2026-11-07 - Fully re-verified in rotation with every cited URL re-fetched: the stalled-repo status (last push still 2026-08-21, the release train still stopping at v0.1.22), the README claims (the workflow suite, @gemini-cli commands, GEMINI.md, the four auth paths, OpenTelemetry observability), the wrapped CLI's continued activity, and the still-missing dedicated HN thread all re-confirmed; the counters refreshed (292 forks, 88 open issues and pull requests) and the stale durations re-dated.
- 2026-11-13 - Fully re-verified in rotation with every cited URL re-fetched: the stalled-repo status (last push still 2026-08-21, eighty-four days before this check, the release train still stopping at v0.1.22), the README claims (the workflow suite with dispatch, triage, review, and assistant workflows, @gemini-cli commands, GEMINI.md, the four auth paths, OpenTelemetry observability), the wrapped CLI's continued activity (pushed 2026-11-13 UTC), and the still-missing dedicated HN thread (one unrelated hit) all re-confirmed; the counters re-verified unchanged (292 forks, 88 open issues and pull requests) and the stale durations re-dated.
- 2026-11-20 - Fully re-verified in rotation with every cited URL re-fetched, and the stalled-repo record broke: a security fix landed on the default branch 2026-11-19 after ninety days of silence (binding `/approve` plan execution to a verified comment and pruning excess MCP tools, unaccompanied by a release), so the intro, Status, and stale-layer caution were rewritten around the quieter-but-not-dead record; the release train still stops at v0.1.22 (2026-04-24), the README claims (the workflow suite, @gemini-cli commands, GEMINI.md, the four auth paths, observability) re-confirmed, the wrapped CLI's activity re-confirmed (pushed 2026-11-20 UTC), the counters refreshed (292 to 293 forks), and the still-missing dedicated HN thread re-confirmed.
- 2026-12-02 - Fully re-verified in rotation with every cited URL re-fetched: the stalled record loosened by one commit, a 2026-11-29 fix installing extensions with non-interactive consent (#542) on top of the 2026-11-19 security fix, so the intro, Status, and stale-layer caution now read as two commits since August with still no release (the train stops at v0.1.22 of 2026-04-24, more than seven months); the README claims (the workflow suite, @gemini-cli commands, GEMINI.md, the four auth paths, observability) re-confirmed, the wrapped CLI's activity re-confirmed (pushed 2026-12-02 UTC), the counters refreshed (88 to 87 open issues and pull requests), and the still-missing dedicated HN thread re-confirmed.
- 2026-12-09 - Fully re-verified in rotation with every cited URL re-fetched: the stalled record unchanged (the release train still stops at v0.1.22 of 2026-04-24, more than seven months, and the default branch still carries exactly the two commits since August, the 2026-11-19 security fix and the 2026-11-29 extension-install fix, neither with a release), the README claims (the workflow suite with dispatch, triage, review, and assistant workflows, @gemini-cli commands, GEMINI.md, the four auth paths, observability) re-confirmed, the wrapped CLI's activity re-confirmed (pushed 2026-12-09 UTC), the counters refreshed (293 to 297 forks, 87 to 89 open issues and pull requests), and the still-missing dedicated HN thread re-confirmed.
- 2026-12-13 - Fully re-verified in rotation with every cited URL re-fetched: the stalled record unchanged (the release train still stops at v0.1.22 of 2026-04-24, more than seven months, and the default branch still carries exactly the two commits since August, the 2026-11-19 security fix and the 2026-11-29 extension-install fix, neither with a release), the README claims (the workflow suite with dispatch, triage, review, and assistant workflows, @gemini-cli commands, GEMINI.md, the four auth paths, observability) re-confirmed, the wrapped CLI's activity re-confirmed (pushed 2026-12-13 UTC), the counters re-verified unchanged (297 forks, 89 open issues and pull requests), and the still-missing dedicated HN thread re-confirmed.
- 2026-12-18 - Fully re-verified in rotation with every cited URL re-fetched: the stalled record unchanged (the release train still stops at v0.1.22 of 2026-04-24, more than seven months, and the default branch still carries exactly the two commits since August, the 2026-11-19 security fix and the 2026-11-29 extension-install fix, neither with a release), the README claims (the workflow suite with dispatch, triage, review, and assistant workflows, @gemini-cli commands, GEMINI.md, the four auth paths, observability) re-confirmed, the wrapped CLI's activity re-confirmed (pushed 2026-12-18 UTC), the counters refreshed (89 to 90 open issues and pull requests), and the still-missing dedicated HN thread re-confirmed.
- 2026-12-22 - Fully re-verified in rotation with every cited URL re-fetched, and the stalled record loosened by one more commit: a 2026-12-18 workflow tweak declaring `includeTools` for the issue-fixer workflow's GitHub MCP server (#549) on top of the November security fix and the extension-install fix, so the intro, Status, and stale-layer caution now read as three commits since August with still no release (the train stops at v0.1.22 of 2026-04-24, more than eight months); the README claims (the workflow suite, @gemini-cli commands, GEMINI.md, the four auth paths, observability) re-confirmed, the wrapped CLI's activity re-confirmed (pushed 2026-12-21 UTC), the counters re-verified unchanged (297 forks, 90 open issues and pull requests), and the still-missing dedicated HN thread re-confirmed.
- 2026-12-27 - Fully re-verified in rotation with every cited URL re-fetched: the stalled record unchanged (the release train still stops at v0.1.22 of 2026-04-24, more than eight months, and the default branch still carries exactly the three commits since August, none with a release, pushed_at still 2026-12-18), the README claims (the workflow suite with dispatch, triage, review, and assistant workflows, @gemini-cli commands, GEMINI.md, the four auth paths, observability) re-confirmed, the wrapped CLI's activity re-confirmed (pushed 2026-12-24 UTC), the counters refreshed (296 to 297 forks, 90 to 89 open issues and pull requests), and the still-missing dedicated HN thread re-confirmed.
- 2026-12-31 - Fully re-verified in rotation with every cited URL re-fetched: the stalled record unchanged (the release train still stops at v0.1.22 of 2026-04-24, more than eight months, and the default branch still carries exactly the three commits since August, none with a release, pushed_at still 2026-12-18), the README claims (the workflow suite with dispatch, triage, review, and assistant workflows, @gemini-cli commands, GEMINI.md, the four auth paths, observability) re-confirmed, the wrapped CLI's activity re-confirmed (pushed 2026-12-31 UTC), the counters re-verified unchanged (297 forks, 89 open issues and pull requests), and the still-missing dedicated HN thread re-confirmed.

## See also

- [Gemini CLI](../../harnesses/gemini-cli/index.md) - the harness this action runs
- [GitHub Agentic Workflows](../github-agentic-workflows/index.md) - the compiler layer that deprecated its Gemini engine
- [Claude Code Action](../claude-code-action/index.md) - the Anthropic sibling
- [Codex Action](../codex-action/index.md) - the OpenAI sibling

## References

- https://github.com/google-github-actions/run-gemini-cli - repository, 2,105 stars as of 2026-10-13, Apache-2.0 license, as of 2026-10-13 (re-fetched 2026-12-22, 2026-12-26, 2026-12-27, and 2026-12-31)
- https://api.github.com/repos/google-github-actions/run-gemini-cli - exact counters (2,105 stars as of 2026-10-13, 297 forks, 89 open issues and pull requests, pushed 2026-12-18, created 2025-07-11; re-verified 2026-12-31)
- https://api.github.com/repos/google-github-actions/run-gemini-cli/commits?per_page=5 - the default branch's quiet stretch (2026-08-21 to 2026-11-19), the security fix that broke it (#541, verified-comment gating and MCP-tool pruning), the follow-up fix of 2026-11-29 (#542, extensions installed with non-interactive consent), and the third commit of 2026-12-18 (#549, `includeTools` declared for the issue-fixer workflow's GitHub MCP server; fetched 2026-12-09 and re-fetched 2026-12-22, 2026-12-26, 2026-12-27, and 2026-12-31)
- https://raw.githubusercontent.com/google-github-actions/run-gemini-cli/main/README.md - the workflow suite, mention commands, GEMINI.md context, auth options, and observability (re-fetched 2026-12-22, 2026-12-26, 2026-12-27, and 2026-12-31)
- https://api.github.com/repos/google-github-actions/run-gemini-cli/releases?per_page=5 - the release train stopping at v0.1.22 (2026-04-24, re-verified 2026-12-22, 2026-12-26, 2026-12-27, and 2026-12-31)
- https://api.github.com/repos/google-gemini/gemini-cli - the wrapped product's scale and activity (about 107.3k stars as of 2026-10-13, pushed 2026-12-31 UTC)
- https://hn.algolia.com/api/v1/search?query=run-gemini-cli - the coverage scan finding no dedicated thread (re-checked 2026-12-31: one story hit, the 5-point Show HN about running Gemini CLI in the browser, none about this action), the missing-footprint record
