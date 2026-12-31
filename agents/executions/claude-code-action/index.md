---
title: Claude Code Action
created: 2026-10-11
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, executions, github-actions, claude-code, scheduling]
readability: 3
audience_notes: >
  Maintainers who already use Claude Code and want it answering issues and reviewing pull requests unattended.
  Assumes you know GitHub Actions workflows, secrets, and what installing a GitHub App grants.
---

Claude Code Action is Anthropic's official GitHub Action that runs Claude Code inside your repository's workflows, answering @claude mentions, working issues, and turning them into pull requests without a person starting each run.

**It is the reference event-triggered coding agent on GitHub: official, the largest in its class by stars, and the path Claude's own docs recommend, and its guardrails are opt-in workflow flags rather than a compiled gate, so the security posture is exactly what the workflow author configures.**

## What it is

One action (`anthropics/claude-code-action`) you wire into `.github/workflows`, installed against a GitHub App whose setup is a single `/install-github-app` command from Claude Code.
Interactive mode fires on the trigger phrase (@claude by default, customizable) in issues, pull requests, and comments, plus optional label and assignment triggers; automation mode takes an explicit `prompt` input and runs on whatever event you attach, including cron schedules.
It executes entirely on your own Actions runners and authenticates to Claude through an Anthropic API key, a Claude subscription, or one of the cloud providers (Amazon Bedrock, Google Vertex AI, Microsoft Foundry).
It is MIT-licensed, built by Anthropic, and versioned through a dense v1.0.x release train (v1.0.298 on 2026-12-12), with a documented migration path from the 2025 beta; the GitHub Latest badge still sits on the v1.0 announcement release of 2025-08-26.

## Status

**Active, official, and large.**
9,497 stars as of 2026-10-13, 2,452 forks and 1,043 open issues and pull requests as of 2026-12-31 (GitHub API), created 2025-05-19 and pushed 2026-12-30, with the default branch's head the 2026-12-29 commit adding repository context to agent mode prompts (#2253), above the 2026-12-24 bump to Claude Code 2.1.358 and Agent SDK 0.3.358, above the 2026-12-23 bump to Claude Code 2.1.357 and Agent SDK 0.3.357, the same-day bump to Claude Code 2.1.357, the 2026-12-22 bump to Claude Code 2.1.356 and Agent SDK 0.3.356, and the 2026-12-22 bump to Claude Code 2.1.355 and Agent SDK 0.3.355, above the 2026-12-21 bump to Claude Code 2.1.354 and Agent SDK 0.3.354, above the 2026-12-18 bump to Claude Code 2.1.353 and Agent SDK 0.3.353, above the 2026-12-17 commit pinning the action's GitHub Actions to commit SHAs (#1293), the bump to Claude Code 2.1.351 and Agent SDK 0.3.351 (2026-12-16), and the commit starting Bun in the action's directory (#2186), the 2026-12-15 bump to Claude Code 2.1.348 and Agent SDK 0.3.348, and the revert commit of the same day above the .gitattributes check that a partial git add can drop files (#2163) of 2026-12-12.
The release train is the opposite of stalled: the repo publishes a v1.0.x release per merge (v1.0.298 on 2026-12-12, which adds an approvals policy, above v1.0.297's Claude Code 2.1.345 bump of 2026-12-11 and v1.0.296 of 2026-12-05), while the Latest badge stays pinned to the v1.0 announcement release of 2025-08-26, so a `/releases/latest` check reads this action as frozen when it ships almost daily.
Hacker News has no dedicated launch thread; the most substantive coverage is a February 2026 security writeup that chained an external prompt injection through a PR-title race condition (TOCTOU) into remote code execution inside the privileged workflow, rated CVSS 7.7 (high) by Anthropic and fixed only in January 2026 after a months-long remediation, and beside it a July 2025 post describing an accidental prompt injection through the action (8 points, zero comments); both are the representative failure modes for every mention-triggered agent.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=anthropics/claude-code-action&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=anthropics/claude-code-action&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=anthropics/claude-code-action&type=date&legend=top-left" />
</picture>

## Strengths

- **The trigger surface is the smoothest in the category**: one command installs the app, workflow, and secret, and @claude then works in issues, pull requests, and comments, with the phrase, labels, and assignments all configurable.
- Interactive and automation modes are the same action, so a mention bot and a scheduled maintenance task share one setup.
- The docs' solutions guide ships ready-made workflows for scheduled maintenance, issue triage and labeling, path-scoped reviews, and external-contributor handling.
- Runs land on your own runners with four provider paths, so inference follows whichever Claude channel your team already pays for.

## Cautions

- **The security docs flag their own sharp edges in capitals**: `allowed_non_write_users` is marked RISKY, and `allowed_bots: '*'` on a public repository lets any external GitHub App trigger the action with a prompt it controls.
- Prompt injection through untrusted issue and comment content stays the documented residual risk; secret scrubbing and optional bubblewrap PID-namespace isolation "reduces but does not eliminate" it, in the docs' own words, so workflow permissions must be minimized by hand. A February 2026 writeup made the risk concrete: an external attacker raced a legitimate PR title into an injection payload after a maintainer triggered the run, got Claude to overwrite the `bun` executable, and reached RCE inside the workflow (CVSS 7.7, fixed January 2026).
- **Fork pull requests are skipped by default since v1.0.288 (2026-11-23)**: the action checks nothing out and starts no Claude for a pull request whose branch lives in another repository, including comments on it and `workflow_run` events for its runs, and a skip is green and quiet (a warning in the run, no comment, no Claude outputs), so a required check built on the action alone passes without a review and working a fork's pull request needs an explicit `allow_fork_prs` opt-in.
- Claude Code only: no engine choice and no safe-outputs compilation, which is the gap GitHub Agentic Workflows sells against.
- 1,043 open issues and pull requests (as of 2026-12-31) is a heavy backlog for an official action at this scale.

## Pricing

The action is free and MIT-licensed.
Runs cost GitHub Actions minutes plus Claude usage billed to whichever channel you configure: an Anthropic API key, a Claude subscription, or Bedrock, Vertex AI, and Foundry equivalents.

## Compared to

- [GitHub Agentic Workflows](../github-agentic-workflows/index.md): the multi-engine compiler with safe outputs, cost caps, and a firewall; choose it when guardrails and engine choice matter more than the mention workflow.
- [Run Gemini CLI](../run-gemini-cli/index.md) and [Codex Action](../codex-action/index.md): the Google and OpenAI parallels, each single-engine like this one.
- [GitHub Copilot automations](../copilot-automations/index.md): the hosted sibling with no workflow files, private repositories only.

## Bottom line

**Recommended for repositories already committed to Claude Code that want issue triage and PR review on mentions, on their own runners.**
Not for multi-engine shops (GitHub Agentic Workflows fits) or anyone unwilling to treat the RISKY flags as untouchable.
My disagreeable claim: the mention workflow is the best default in this category, and it is also the easiest one to configure dangerously, because the flag that lets outsiders trigger Claude is one line long.

## Changes

- 2026-10-11 - Created from the 2026-10-11 official-Actions family admission, with the injection surface recorded as the critical angle.
- 2026-10-17 - Corrected the release story: the action ships a dense v1.0.x train (v1.0.252 on 2026-10-16) rather than holding at the 2025-08-26 v1 tag, whose announcement release merely keeps the Latest badge; found by the volatile pass after new releases landed.
- 2026-10-24 - Fully re-verified in rotation with every cited URL re-fetched: the README, the security docs (the RISKY flags, secret scrubbing, bubblewrap isolation, the bot-allowlist warning, and the new per-actor comment filters), the usage docs, the official GitHub Actions docs, the repo page, the no-dedicated-launch-thread search, and the July 2025 injection report (8 points, zero comments) all re-confirmed; the release train moved to v1.0.261 (2026-10-23) and the counters refreshed (2,213 forks, 835 open issues and pull requests).
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-27 - Refreshed the release train to v1.0.263 (2026-10-26) and the counters (2,221 forks, 852 open issues and pull requests); the Latest badge still sits on the v1.0 announcement release.
- 2026-10-30 - Refreshed the release train to v1.0.265 (2026-10-30) and the counters (2,233 forks, 850 open issues and pull requests); the Latest badge still sits on the v1.0 announcement release.
- 2026-11-01 - Refreshed the release train to v1.0.266 (2026-10-31) and the counters (2,237 forks, 853 open issues and pull requests); the Latest badge still sits on the v1.0 announcement release.
- 2026-11-05 - Refreshed the release train to v1.0.268 (2026-11-04, following v1.0.267 on 2026-11-03) and the counters (2,246 forks, 856 open issues and pull requests); the Latest badge still sits on the v1.0 announcement release.
- 2026-11-07 - Refreshed the release train to v1.0.269 (2026-11-06) and the counters (2,254 forks, 858 open issues and pull requests); the Latest badge still sits on the v1.0 announcement release.
- 2026-11-11 - Refreshed the release train to v1.0.271 (2026-11-10, following v1.0.270 on 2026-11-09) and the counters (2,254 to 2,270 forks, 858 to 879 open issues and pull requests); the Latest badge still sits on the v1.0 announcement release (re-checked via /releases/latest).
- 2026-11-13 - Refreshed the release train to v1.0.275 (2026-11-12, following v1.0.274 and v1.0.273 the same day) and the counters (2,270 to 2,275 forks, 879 to 906 open issues and pull requests, pushed 2026-11-13); the Latest badge still sits on the v1.0 announcement release.
- 2026-11-14 - Fully re-verified out of rotation after the coverage scan surfaced a critical source the note missed: added the February 2026 Stawinski writeup (an external prompt injection raced into a PR title reaching workflow RCE by overwriting the `bun` executable, CVSS 7.7 rated by Anthropic, reported August 2025, fixed January 2026), recorded it as the most substantive coverage beside the July 2025 accidental-injection post (8 points, zero comments, re-confirmed); the release train moved to v1.0.276 (2026-11-13), the Latest badge still sits on the v1.0 announcement release, the README, security, usage, and official-docs claims all re-confirmed unchanged, and the counters refreshed (2,275 to 2,274 forks, 906 open issues and pull requests unchanged).
- 2026-11-20 - Refreshed the release train to v1.0.284 (2026-11-19) and the counters (2,274 to 2,284 forks, 906 to 964 open issues and pull requests, pushed 2026-11-19); the Latest badge still sits on the v1.0 announcement release.
- 2026-11-22 - Refreshed the release train to v1.0.286 (2026-11-20, following v1.0.285 the same day) and the counters (2,284 to 2,289 forks, 964 to 972 open issues and pull requests, pushed 2026-11-21); the Latest badge still sits on the v1.0 announcement release.
- 2026-11-24 - Fully re-verified in rotation with every cited URL re-fetched: the README (mention, assignment, and automation triggers, the provider paths, the `/install-github-app` quickstart, the v1.0 migration guide, and the solutions catalog), the security docs (the RISKY flags, secret scrubbing, bubblewrap isolation, and the bot-allowlist warning), the usage docs, the official GitHub Actions docs, the repo page, the no-dedicated-launch-thread search, and the July 2025 injection report (8 points, zero comments) and the February 2026 Stawinski writeup (CVSS 7.7) all re-confirmed; recorded the breaking change shipped in v1.0.288 (2026-11-23, pull request 2114) that skips pull requests from forks by default, added the `allow_fork_prs` opt-in and the green-and-quiet skip to the cautions, and reworded the backlog caution to carry the current count; the release train moved to v1.0.289 (2026-11-23), the Latest badge still sits on the v1.0 announcement release, and the counters refreshed (2,289 to 2,292 forks, 972 to 966 open issues and pull requests, pushed 2026-11-24).
- 2026-11-29 - Volatile re-verification: the counters refreshed (2,294 to 2,310 forks, 968 to 970 open issues and pull requests) with the release train re-confirmed unchanged (v1.0.290 of 2026-11-25 still the newest cut, the default branch's head the same day's Claude Code 2.1.332 bump).
- 2026-12-05 - Fully re-verified in rotation with every cited URL re-fetched: the README (mention, assignment, and automation triggers, provider paths, the `/install-github-app` quickstart, the migration guide, and the solutions catalog), the security docs (the RISKY flags, secret scrubbing, bubblewrap isolation, the bot-allowlist warning, and the fork-skip section), the usage docs, the official GitHub Actions docs, the repo page, the no-dedicated-launch-thread search, the July 2025 injection report (8 points, zero comments), the February 2026 Stawinski writeup (CVSS 7.7), and pull request 2114 all re-confirmed; the release train moved to v1.0.295 (2026-12-04), the Latest badge still sits on the v1.0 announcement release, and the counters refreshed (2,322 to 2,326 forks, 966 to 963 open issues and pull requests, pushed 2026-12-05).
- 2026-12-08 - Re-verified in rotation with every cited URL re-fetched: the README's migration guide, solutions guide, and automation triggers, the security doc's RISKY flag and `allow_fork_prs` upgrade note (the fork-pull-request skip of #2114, still merged), and the cited HN thread still live (read through Algolia after the item page answered 429); v1 still the only release and the counters refreshed (2,326 to 2,340 forks, 963 to 975 open issues and pull requests, pushed 2026-12-07 with that push landing off the default branch, whose head is the 2026-12-05 #2135 commit).
- 2026-12-10 - Recorded the v1.0.296 release (2026-12-05), published after the 2026-12-05 train fetch and missed by the 2026-12-08 re-verification, which re-checked only the releases/latest endpoint this repository pins to the 2025 v1 announcement; the counters refreshed (2,340 to 2,343 forks, 975 to 976 open issues and pull requests, pushed 2026-12-10 again off the default branch, whose head stays the 2026-12-05 #2135 commit).
- 2026-12-12 - Release train moved to v1.0.298 (2026-12-12), which adds an approvals policy, above v1.0.297 (2026-12-11, the Claude Code 2.1.345 bump), and commits returned to the default branch (head #2163) after the 2026-12-10 push had landed off it.
- 2026-12-15 - Volatile re-verification after the 2026-12-15 push: the counters refreshed (2,343 to 2,357 forks, 976 to 977 open issues and pull requests) with the default branch's head a revert commit dated 2026-12-15, and the release train re-confirmed unchanged (v1.0.298 of 2026-12-12 still the newest cut, the Latest badge still pinned to the 2025 v1 announcement).

- 2026-12-16 - Volatile refresh after the 2026-12-16 push: the default branch's head moved to a commit starting Bun in the action's directory (#2186), above the 2026-12-15 bump to Claude Code 2.1.348 and Agent SDK 0.3.348 and the hidden-text revert of the same day; the release train re-confirmed unchanged (v1.0.298 of 2026-12-12 still the newest cut, the Latest badge still pinned to the 2025 v1 announcement), and the counters refreshed (2,357 to 2,362 forks, 977 to 993 open issues and pull requests, pushed 2026-12-16).
- 2026-12-17 - Fully re-verified in rotation with every cited URL re-fetched: the README (triggers, provider paths, the `/install-github-app` quickstart, the solutions catalog), the security docs (the RISKY flag, secret scrubbing, bubblewrap isolation, the fork-pull-request section and its `allow_fork_prs` opt-in), the usage docs, and the official docs re-confirmed in content, with the remaining cited URLs (the coverage searches, the July 2025 injection thread, the Stawinski writeup, pull request 2114) re-fetched answering 200; the release train re-confirmed unchanged (v1.0.298 of 2026-12-12 still the newest cut, the Latest badge still pinned to the 2025 v1 announcement); the counters refreshed (2,362 to 2,364 forks, 993 to 998 open issues and pull requests) with the default branch's head moving to the Claude Code 2.1.351 and Agent SDK 0.3.351 bump, above the Bun-start commit (#2186).
- 2026-12-19 - Volatile refresh after the 2026-12-18 push: the default branch's head moved to the 2026-12-18 bump to Claude Code 2.1.353 and Agent SDK 0.3.353, above the 2026-12-17 commit pinning the action's GitHub Actions to commit SHAs (#1293); the release train re-confirmed unchanged (v1.0.298 of 2026-12-12 still the newest cut, the Latest badge still pinned to the 2025 v1 announcement), and the counters refreshed (2,364 to 2,367 forks, 998 to 999 open issues and pull requests).
- 2026-12-22 - Volatile refresh after the 2026-12-22 push: the default branch's head moved to the 2026-12-22 bump to Claude Code 2.1.355 and Agent SDK 0.3.355, above the 2026-12-21 bump to Claude Code 2.1.354 and Agent SDK 0.3.354; the release train re-confirmed unchanged (v1.0.298 of 2026-12-12 still the newest cut, the Latest badge still pinned to the 2025 v1 announcement), and the counters refreshed (2,367 to 2,377 forks, 999 to 1,004 open issues and pull requests).
- 2026-12-23 - Volatile refresh after the 2026-12-23 push: the default branch's head moved to the 2026-12-23 bump to Claude Code 2.1.357 and Agent SDK 0.3.357, above the same-day bump to Claude Code 2.1.357 and the 2026-12-22 bump to Claude Code 2.1.356 and Agent SDK 0.3.356; the release train re-confirmed unchanged on a re-read of the releases feed (v1.0.298 of 2026-12-12 still the newest cut, the Latest badge still pinned to the 2025 v1 announcement), and the counters refreshed (2,377 to 2,380 forks, 1,004 to 1,019 open issues and pull requests).
- 2026-12-25 - Volatile refresh after the 2026-12-24 push: the default branch's head moved to the 2026-12-24 bump to Claude Code 2.1.358 and Agent SDK 0.3.358, above the two 2026-12-23 bumps to Claude Code 2.1.357; the release train re-confirmed unchanged on a re-read of the releases feed (v1.0.298 of 2026-12-12 still the newest cut, the Latest badge still pinned to the 2025 v1 announcement), and the counters refreshed (2,380 to 2,389 forks, 1,019 to 1,026 open issues and pull requests).
- 2026-12-29 - Volatile refresh after the 2026-12-29 push: the default branch's head moved to the commit adding repository context to agent mode prompts (#2253), above the 2026-12-24 bump to Claude Code 2.1.358 and Agent SDK 0.3.358; the release train re-confirmed unchanged on a re-read of the releases feed (v1.0.298 of 2026-12-12 still the newest cut, the Latest badge still pinned to the 2025 v1 announcement), and the counters refreshed (2,389 to 2,444 forks, 1,026 to 1,036 open issues and pull requests).
- 2026-12-31 - Volatile refresh after the 2026-12-30 push: the pushed_at moved with the default branch's head unchanged (still the repository-context commit #2253 of 2026-12-29), a push off main under the standing reading; the release train re-confirmed unchanged on a re-read of the releases feed (v1.0.298 of 2026-12-12 still the newest cut, the Latest badge still pinned to the 2025 v1 announcement), and the counters refreshed (2,444 to 2,452 forks, 1,036 to 1,043 open issues and pull requests).
## See also

- [GitHub Agentic Workflows](../github-agentic-workflows/index.md) - the multi-engine compiled alternative on the same platform
- [Claude Code](../../harnesses/claude-code/index.md) - the harness this action runs
- [Claude Code routines](../claude-code-routines/index.md) - scheduled Claude sessions without workflow files
- [Claude Code hooks](../claude-code-hooks/index.md) - in-session lifecycle triggers versus repository events

## References

- https://github.com/anthropics/claude-code-action - repository, 9,497 stars, MIT license, as of 2026-10-13
- https://api.github.com/repos/anthropics/claude-code-action - exact counters (9,497 stars pinned at their 2026-10-13 fetch, 2,452 forks, 1,043 open issues and pull requests, pushed 2026-12-30, created 2025-05-19; re-verified 2026-12-31)
- https://raw.githubusercontent.com/anthropics/claude-code-action/main/README.md - trigger detection, provider paths, v1.0 migration note, solutions catalog (re-fetched 2026-11-24 and 2026-12-05)
- https://raw.githubusercontent.com/anthropics/claude-code-action/main/docs/security.md - the RISKY flags, secret scrubbing, bubblewrap PID-namespace isolation, and bot-allowlist warnings (re-fetched 2026-11-24 and 2026-12-05; the new Pull requests from forks section and the `allow_fork_prs` opt-in recorded)
- https://raw.githubusercontent.com/anthropics/claude-code-action/main/docs/usage.md - label and phrase triggers, automation prompts, plugin inputs (re-fetched 2026-11-24 and 2026-12-05, the `allow_fork_prs` input now listed)
- https://code.claude.com/docs/en/github-actions - official docs: interactive and automation modes, write-access checks, schedule runs, CLAUDE.md standards (re-fetched 2026-11-24 and 2026-12-05)
- https://api.github.com/repos/anthropics/claude-code-action/releases?per_page=100 - the v1.0.x release train (v1.0.298 on 2026-12-12 the newest cut, re-fetched 2026-12-15, 2026-12-17, 2026-12-23, and 2026-12-25, the train unchanged; re-fetched 2026-12-29, the train unchanged) and the v1.0 announcement release still carrying the Latest badge (2025-08-26, re-verified via the releases list and the releases/latest endpoint 2026-11-24)
- https://hn.algolia.com/api/v1/search?query=claude%20code%20github%20actions&tags=story - the coverage scan finding no dedicated launch thread (2026-10-11, re-checked 2026-11-24 and 2026-12-05)
- https://news.ycombinator.com/item?id=44527916 - the July 2025 accidental prompt-injection report (8 points, zero comments, re-fetched 2026-11-24 and 2026-12-05)
- https://johnstawinski.com/2026/02/05/trusting-claude-with-a-knife-unauthorized-prompt-injection-to-rce-in-anthropics-claude-code-action/ - the February 2026 critical writeup: external prompt injection via a PR-title TOCTOU race reaching RCE through the `bun` executable, CVSS 7.7 rated by Anthropic, the August 2025-to-January 2026 remediation timeline (fetched 2026-11-14, re-fetched 2026-11-24 and 2026-12-05)
- https://api.github.com/repos/anthropics/claude-code-action/pulls/2114 - the breaking change that skips pull requests from forks by default (`allow_fork_prs` now defaults to false), its migration, and the green-and-quiet skip (merged 2026-11-23; fetched via the API 2026-11-24 and 2026-12-05)
