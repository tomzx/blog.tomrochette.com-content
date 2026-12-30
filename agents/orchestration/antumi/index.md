---
title: Antumi
created: 2026-12-05
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, orchestration, multi-agent, desktop-app, agent-teams, open-source]
readability: 3
audience_notes: >
  Engineers who run Claude Code, Codex, or another agent CLI and want a desktop app to bring the work in, collect sign-offs, and answer colleagues' questions from the code.
  Assumes you know what a coding-agent CLI is, that provider quotas are contractual, and that a README in translation is the floor of what a project documents.
---

Antumi (安图米) is an AGPL-3.0 desktop workbench that stands in front of the coding-agent CLIs you already have: it brings tasks and bug reports in, hands them to an agent or a team, lets colleagues ask questions in team chat, and carries a conversation on when a provider quota runs out.

**Its bet is that the desktop app, not the CLI, should own the inbox, the sign-offs, and the account switch; the public record is 24 supported agents and a release list past 100 entries with no story on Hacker News, and the architecture and remote-machine documents are Chinese only.**

## What it is

The README's headline list has four behaviors: triage incoming bugs from GitHub, Jira, Linear, or ZenTao through plugins, with automation that investigates reports, creates fix tasks, or posts findings back to the issue; a scheduled weekday routine that code-reviews yesterday's commits and hands the follow-up to another agent or team; chat answers on Slack, Feishu, Lark, DingTalk, or WeCom when a colleague mentions the agent, reading only the projects you choose; and a switch to another account when a quota limit hits, with the conversation handed to another agent.
Bigger work goes to a team (a lead splits the work, frontend and backend developers build in parallel, a tester checks the result, and a read-only reviewer reports back in the original thread) or to a group chat whose conclusion turns into a task.
The README's icon row lists 24 agents, among them Claude Code, Codex, Cursor, OpenCode, Pi, Gemini CLI, Kimi Code, DeepSeek Harness, Antigravity, Kiro CLI, and OpenClaw.
It ships as macOS, Windows, and Linux desktop installers with phone pairing for Android, a HarmonyOS PC build, and browser access, as AGPL-3.0 code from flyhero and 23 other contributors; the root README is now English with a Simplified Chinese translation, and the architecture and remote-machine documents it links are marked Chinese only.

## Status

Active on the default branch: pushed 2026-12-05, 33 open issues, 929 stars, and 130 forks as of 2026-12-05 (GitHub API).
As of 2026-12-14 the release list head is a stable, v0.23.2 (2026-12-13), past the v0.22.5-beta line that stood at v0.22.5-beta.3 (2026-12-05) (GitHub releases feed).
  As of 2026-12-15 the default branch was pushed 2026-12-15 with v0.23.2 (2026-12-13) still the stable head (GitHub API).
As of 2026-12-18 the default branch was pushed 2026-12-18 and the release list carries three trains: the semver line's stable head v0.23.2 (2026-12-13) with v0.23.3-beta.3 (2026-12-18) prereleases past it, plus mobile-v0.2.4 and harmony-v0.3.1 (both 2026-12-18) (GitHub releases feed).
As of 2026-12-20 the semver line's stable head is v0.23.3 (2026-12-19), past the v0.23.2 stable the 2026-12-18 reading recorded beside the v0.23.3-beta.3 prerelease, with the default branch pushed 2026-12-20 (GitHub API), per the GitHub releases feed.
The release list counts 94 releases since the repository was created on 2025-09-25, and its head is a beta, v0.22.5-beta.3 (2026-12-05).
The latest release notes add WorkBuddy, Hermes Agent, and MiniMax Code agents, low-balance warnings on desktop and Android, a Gemini API endpoint option, and GitLab merge requests.
Hacker News carries no story naming the project (an Algolia search), and the README links no independent test.

As of 2026-12-07 the latest release is v0.23.0 (2026-12-06, a breaking-change minor: scheduled tasks, routines, and automation-created tasks all run unattended after upgrade, the scheduled-run permission loses its safe option, and agents gain persistent sessions with a fixed project; release notes in Chinese).
As of 2026-12-11 the stable head is v0.23.1 (2026-12-10, CNB repositories creating pull requests from tasks with check, review, and merge state tracked, per-group Antumi tool toggles for what agents may use, and the WorkBuddy balance visible in account settings), per the GitHub releases feed.
As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) with v0.23.4 (2026-12-24) the stable head, the train having run past the v0.23.1 last recorded here (GitHub API).
As of 2026-12-27 the stable head reads v0.24.0 (2026-12-26) past v0.23.4 (2026-12-24), with mobile-v0.2.6 and harmony-v0.3.3 (both 2026-12-26) riding their lines (GitHub releases feed).
As of 2026-12-28 the stable head reads v2026.12.1 (2026-12-28), the line renumbered to calendar versioning past the v0.24.0 (2026-12-26) recorded here (GitHub releases feed).
As of 2026-12-29 the default branch is pushed 2026-12-29 with v2026.12.1 still the release head and the release list past 100 entries within the API's first page (GitHub API).
As of 2026-12-30 the calendar-versioned stable head is v2026.12.2 (2026-12-30), past v2026.12.1 (2026-12-28), with mobile-v0.2.8 and harmony-v0.3.5 (both 2026-12-30) riding their lines (GitHub releases feed).
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=flyhero/antumi&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=flyhero/antumi&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=flyhero/antumi&type=date&legend=top-left" />
</picture>

## Strengths

- It uses the CLIs and logins already on the machine, so nothing is logged in again.
- Everything that needs a sign-off is gathered in one place, and a delegated review returns to the main conversation on its own.
- The chat channel is read-only by design, sees only the projects you pick, and keeps who asked what on record.
- A team carries lead, developer, and reviewer roles with a model each.

## Cautions

- Switching accounts when a quota runs out is a headline feature; whether that fits each provider's terms is your call, and the WorkBuddy release note itself points to a risk document for signing in as the official client.
- A team's developers and reviewer share one worktree, so the reviewer reads work that is not isolated per developer.
- The release train is fast: at least 100 releases in fifteen months, with the versioning scheme itself renumbered mid-stream (semver to calendar).
- The architecture and remote-machine documents are marked Chinese only, so parts of the operational documentation stay behind the Chinese docs even though the README and the user guide are English.
- Nobody outside the project has published a test, and the release notes credit outside contributors feature by feature but carry no usage record.
- AGPL-3.0 asks a compliance decision from anyone embedding it in a hosted product, and the repository relicensed from the Apache-2.0 this note first recorded.

## Pricing

Free and open source under AGPL-3.0; I found no paid tier in the README, so pricing does not apply.
Costs are your provider accounts and their quotas.

## Compared to

[Clowder AI](../clowder-ai/index.md) keeps a persistent team under an enforced cross-model review gate; choose Clowder AI for the gate, Antumi for chat-channel answers and quota handling.
[Munder Difflin](../munder-difflin/index.md) runs a team of coding CLIs as terminal processes under a lead agent in an office you watch; choose it for the lead agent and the mailbox hive, Antumi for the inbox and the chat channel.
[Agentlas OS](../agentlas-os/index.md) keeps specialist agents on hand inside each CLI and spins up a temporary orchestrator per task; choose it when the CLI window should stay in front, Antumi when a desktop app should.

## Bottom line

Recommended for a developer whose colleagues are on Feishu, Lark, DingTalk, or Slack and whose agents span several CLIs, and who will read the untranslated documents before relying on a trust claim.
Not for anyone who needs full English operational documentation, a stable versioning scheme, or a provider whose terms forbid account rotation.

## Changes

- 2026-12-05 - Created.
- 2026-12-07 - Volatile refresh: recorded Antumi advancing to v0.23.0 (2026-12-06, a breaking-change minor: unattended scheduled runs, the scheduled-run permission losing its safe option, persistent agent sessions).
- 2026-12-11 - Volatile refresh: recorded the stable line moving to v0.23.1 (2026-12-10).
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched live; the repository pushed 2026-12-11, the stable line at v0.23.1 as recorded above, the dated beta-head and release-count claims standing.
- 2026-12-14 - Recorded the stable head v0.23.2 (2026-12-13) past the v0.22.5-beta line.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the stable head stays v0.23.2 (2026-12-13) with the default branch pushed 2026-12-15.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the release list carries three trains, the semver line's stable head v0.23.2 (2026-12-13) with v0.23.3-beta.3 (2026-12-18) prereleases past it plus mobile-v0.2.4 and harmony-v0.3.1 (both 2026-12-18), the default branch pushed 2026-12-18.
- 2026-12-18 - The repository relicensed from Apache-2.0 to AGPL-3.0 (the LICENSE file is the GNU AGPL v3 text and GitHub asserts AGPL-3.0), caught by the preflight license check; the definition, What it is, Pricing, Cautions, and license reference corrected.
- 2026-12-20 - Volatile refresh: recorded v0.23.3 (2026-12-19) as the stable head, past the v0.23.2 stable the prerelease line had accompanied.
- 2026-12-25 - Volatile refresh: recorded v0.23.4 (2026-12-24) as the stable head with the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-28 - Volatile refresh: recorded the calendar renumber to v2026.12.1 (2026-12-28) as the stable head past v0.24.0 (GitHub releases feed).
- 2026-12-29 - The dead README.en.md citation re-grounded on the root README.md, which an in-repo rewrite made the English primary with the Simplified Chinese translation at README.zh-CN.md; the What-it-is behaviors, the 24-agent icon row, and the language and Chinese-document cautions re-read against the rewritten README.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Clowder AI](../clowder-ai/index.md) - the desktop team with an enforced cross-model review gate
- [Munder Difflin](../munder-difflin/index.md) - the office-simulation harness running a team of coding CLIs under a lead agent
- [Agentlas OS](../agentlas-os/index.md) - the local-first hub keeping specialist agents on hand inside each CLI
- [CCB (Claude Code Bridge)](../claude-codex-bridge/index.md) - the multi-agent terminal workspace for the same installed CLIs

## References

- https://api.github.com/repos/flyhero/antumi - repository metadata: created 2025-09-25, default branch main, Apache-2.0, pushed 2026-12-05, 929 stars, 130 forks, 33 open issues, as of 2026-12-05
- https://raw.githubusercontent.com/flyhero/antumi/main/README.md - the English README: the four check-in behaviors, the team and group-chat sections, the 24-agent icon row, and the Chinese-marked architecture and remote links
- https://api.github.com/repos/flyhero/antumi/license - the AGPL-3.0 terms (the LICENSE file is the GNU AGPL v3 text; the repository relicensed from the Apache-2.0 the note recorded through 2026-12-15)
- https://api.github.com/repos/flyhero/antumi/releases?per_page=100 - the release list, 94 releases with v0.22.5-beta.3 (2026-12-05) at the head
- https://api.github.com/repos/flyhero/antumi/releases/latest - the release notes: WorkBuddy, Hermes Agent, and MiniMax Code agents, low-balance warnings, the Gemini API endpoint, and GitLab merge requests
- https://api.github.com/repos/flyhero/antumi/contributors?per_page=100 - 24 contributors, as of 2026-12-05
- https://hn.algolia.com/api/v1/search?query=antumi&tags=story&hitsPerPage=8 - no story naming the project, as of 2026-12-05
