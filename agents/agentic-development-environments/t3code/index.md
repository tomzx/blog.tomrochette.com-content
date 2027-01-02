---
title: T3 Code
created: 2026-10-07
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, agentic-development-environments, llm=glm-5.4, mobile-client, control-surface]
readability: 3
audience_notes: >
  Engineers supervising coding agents from phones or a second machine, and anyone comparing session multiplexers.
  Assumes you already run at least one coding CLI on your own subscription.
---

T3 Code is Ping.gg's MIT-licensed control surface for agent harnesses: one server drives Claude Code, Codex, Cursor, Grok Build, OpenCode, and Antigravity on your machine, from iOS, Android, web, and Electron desktop clients.

**T3 Code is the mobile-client family's bet-the-company entrant, the first with native apps on every surface and a 400,000-developer reach claim, built on the same bring-your-own-subscription rule Happy Coder established and priced at zero because it resells no tokens.**

## What it is

A local server by T3 Tools Inc (Theo Browne's company) that drives your installed coding-agent harnesses, including Claude Code, Codex, Cursor, OpenCode, and Antigravity, across your existing subscriptions with no key resale.
You supervise and drive sessions from native iOS and Android apps, a web app, and an Electron desktop build, and a finished thread turns into a GitHub pull request with inline diff review.
Free and open source under MIT with a fork-first policy.

## Status

**Active.**
Pushed 2027-01-01 (GitHub API).
Latest release v0.1.18, published 2026-12-26.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=pingdotgg/t3code&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=pingdotgg/t3code&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=pingdotgg/t3code&type=date&legend=top-left" />
</picture>

## Strengths

- The widest harness coverage in the mobile-client family: six harnesses today, with new ones described as shipping weekly.
- Native clients on all four surfaces, where the family's incumbents are web-app-in-a-shell or Telegram bots.
- The thread-to-branch-to-PR flow makes the phone a review surface, not just a prompt screen.
- MIT and fork-forward: the README's stated exit is that you keep everything needed to build your own editor if they go astray.

## Cautions

- Self-described as very early with nightly releases plus a single stable V2 tag and a closed-to-contributors main repo, so the bus factor is one company.
- The 400,000-developer claim is unaudited marketing.
- Nothing in the model is exclusive: every harness here ships or partners toward its own remote surface, so the moat is UX and harness breadth, both copyable.
- Remote access to a machine that runs authenticated agents is a high-value target; the security policy exists but the surface is young.

## Pricing

Free and open source under MIT; the clients, server, and updates cost nothing because T3 Code resells no tokens, so pricing does not apply.
Your only spend is the harness subscriptions you already pay for.

## Compared to

- [Happy Coder](../../orchestration/happy-coder/index.md): the family's incumbent mobile client, encrypted and Claude Code plus Codex focused; choose T3 Code for six-harness breadth and native apps, Happy Coder for its longer mobile track record.
- [Omnara](../../orchestration/omnara/index.md): the YC control plane that supervises agents from dashboard, phone, CLI, API, and Slack with YAML-defined agents; T3 Code is the consumer-polished client for harnesses you already run.
- [Conductor](../conductor/index.md): the macOS-only parallel-session workspace; T3 Code is what you reach for when the session has to be supervised away from the desk.

## Bottom line

**Recommended for engineers who supervise agent sessions from a phone or a second machine and want one client across every harness they pay for, accepting nightly-grade software from a single company.**
Not for teams needing audited remote access today, and not for anyone who wants to contribute patches, because the project is not taking them yet.

## Changes


- 2026-10-07 - Created.
- 2026-10-17 - Recorded v0.1.0 (October 15) as the first stable release of Orchestrator V2 after the nightly-only line.
- 2026-10-25 - Recorded v0.1.2 (2026-10-22) as the newest stable.
- 2026-10-27 - Recorded v0.1.3 (2026-10-27) as the newest stable.
- 2026-11-01 - Recorded v0.1.4 through v0.1.6 as the stable line and the nightlies moving to v0.1.7.
- 2026-11-04 - Recorded v0.1.7 (2026-11-04) as the newest stable on the nightly line, the push date refreshed to 2026-11-04.
- 2026-11-13 - Rotation re-verification (every cited URL re-fetched live); no factual drift, the push date already refreshed to 2026-11-13 in the volatile pass.
- 2026-11-17 - Recorded v0.1.10 (2026-11-17, response replies and theme customization) as the newest stable, the nightlies moved onto the v0.1.11-preview line, the push date refreshed to 2026-11-17.
- 2026-11-21 - Volatile refresh: the nightly train's tags moved onto `v0.1.12-nightly`, v0.1.10 still the newest stable.
- 2026-11-25 - Volatile refresh: recorded v0.1.12 (2026-11-25, multi-repository projects, durable workflows with schedules, webhooks, and human approvals in beta, linked threads across machines, MCP sign-in from a thread warning, 1,092 changes from 226 contributors) as the newest stable, the push date refreshed to 2026-11-25.
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); recorded v0.1.13 (2026-11-26) as the newest stable after v0.1.12.
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v0.1.15 (2026-12-08).
- 2026-12-13 - Volatile refresh: recorded v0.1.16 (2026-12-12, thread groups and thread windows in beta) as the newest stable.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); main pushed 2026-12-23 with v0.1.17 (2026-12-19) still the newest stable.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-26 - Volatile refresh: recorded v0.1.18 (2026-12-26) as the release line head past v0.1.17 (2026-12-19) with the push refreshed to 2026-12-26 (GitHub API).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install commands, the version history, the star figures, and the README quotations; the facts and the references that still ground claims are unchanged.
- 2027-01-02 - Moved to the agentic development environments category on the owner's instruction; See-also links repointed and the category tag swapped.

## See also

- [Happy Coder](../../orchestration/happy-coder/index.md) - the mobile-client family member T3 Code's launch chased
- [Omnara](../../orchestration/omnara/index.md) - the control-plane sibling with the same supervise-from-anywhere goal
- [Conductor](../conductor/index.md) - the desktop-bound parallel-session incumbent
- [Orchestration Feature Matrix](../agentic-development-environments-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/pingdotgg/t3code - repository, MIT license, harness list, install paths, and the early-stage and no-contributions notices (fetched 200, 2026-10-07)
- https://api.github.com/repos/pingdotgg/t3code - stars, created date, and push date for the as-of status (fetched 200, 2026-10-07)
- https://t3.codes - the four client surfaces, the bring-your-own-subscription rule, the thread-to-PR flow, and the 400,000-developer claim (fetched 200, 2026-10-07)
- https://api.github.com/repos/pingdotgg/t3code/releases - the release line, latest v0.1.18 (2026-12-26)
