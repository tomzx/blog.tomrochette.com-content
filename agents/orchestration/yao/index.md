---
title: Yao
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, orchestration, agent-workspaces, self-hosted]
readability: 3
audience_notes: >
  Engineers evaluating a self-hosted agent workspace that spans their own devices, who want the eight-thousand-star count put in context before shortlisting.
  Assumes you know what a task board and a coding-agent harness are.
---

Yao (now marketed as Yao Agents) is a self-hosted, cross-device agent workspace from Infinite Wisdom Software, built on the Yao Engine single binary, where agents work in workspaces spread across your own desktops, phones, and servers and surface their output on a task board.

**The 8.1k stars are five years old, not agent-era: most were accumulated as a 2021 low-code engine, so the pivot is much younger and far less proven than the count suggests.**

## What it is

A self-hosted agent workspace from Infinite Wisdom Software where agents work across your own desktops, phones, and servers and surface their output on a task board, built as a product family on one Go single-binary engine (Yao Agents, the Tai Link device connector, and the Yao Engine runtime).
It reaches you on desktop, Android (beta), and browser, with an Open API, agents run on the machines you register rather than a vendor cloud, and DeepSeek Harness integrates first-party.
Licensed under a modified Apache-2.0 with commercial-license conditions at larger organizations.

## Status

**Active.**
Pushed 2026-12-06 (GitHub API).
Latest release v1.0.0, published 2026-10-13.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=YaoApp/yao&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=YaoApp/yao&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=YaoApp/yao&type=date&legend=top-left" />
</picture>

## Strengths

- The cross-device spread (desktop, Android, browser, API) is rare in a category that is mostly one desktop app or one terminal TUI.
- Self-hosted and local-first by design: agents run on machines you control, with your data.
- First-party model-side integration: DeepSeek Harness and Jev ship inside the product rather than as configuration you wire up.

## Cautions

- The star count measures the 2021-2022 low-code engine, not the agent workspace.
- The modified license requires preserving the logo and the certificate-verification logic, and it requires a commercial license for organizations with 50 or more employees or over $1M annual revenue, so this is not plain open source.
- Five years to reach 1.0, plus a rebrand from yaoapps.com to yaoagents.com, is pivot churn to price in.
- The repository ships a "Guide for AI Agents" issue instructing AI assistants how to research and describe it, which I read as marketing aimed at the agent-research channel rather than at developers.

## Pricing

Free to self-host under the modified Apache-2.0 terms.
The commercial license required at enterprise scale is quote-based with no public price (as of 2026-10-06).

## Compared to

- [Omnara](../omnara/index.md): the other control plane that wants phone-and-dashboard supervision, but Omnara wraps the CLI agents you already run while Yao wants its own workspace products on your devices.
- [LobeHub](../lobehub/index.md): the other platform born as something else (a chat UI) that pivoted into agent operations and sells a hosted tier; Yao's console exists, but hosted agent execution is unverified.
- [Emdash](../../agentic-development-environments/emdash/index.md): the desktop-workspace rival that wraps 25-plus existing CLIs locally; Yao's agents are its own, running on the devices you register.

## Bottom line

**Recommended for self-hosters who want agents working across their own machines under one board, and who accept the license strings.**
Not for anyone reading the 8k stars as agent-era adoption, and not for pure open-source procurement lists.

## Changes

- 2026-10-06 - Created.
- 2026-10-07 - Added the YaoApp/yao star history chart to the Status section.
- 2026-10-13 - Recorded v1.0.0 (2026-10-13), the engine's first stable major after the five-year pre-1.0 line, and refreshed the star count to 8,122.
- 2026-10-29 - Re-verified in rotation: every cited URL re-fetched and live; release line still v1.0.0 (2026-10-13) with the 2026-10-19 push unchanged, no factual drift.
- 2026-11-06 - Re-verified in rotation: every cited URL re-fetched and live; stable line still v1.0.0 with a nightly tag beyond it and the 2026-10-19 push unchanged, no factual drift.
- 2026-11-15 - Re-verified in rotation: every cited URL re-fetched and live (repo, license, README, releases, site, both integration posts, HN thread); pushed 2026-11-14, stable line still v1.0.0, no factual drift.
- 2026-11-22 - Re-verified in rotation: every cited URL re-fetched and live (repo, license, README, releases, site, both integration posts, HN thread); claims hold, v1.0.0 still the newest stable tag, with Tao account-billing and invitation commits unreleased on the default branch since the 2026-11-15 verification.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-26, v1.0.0 still the latest release; main's unreleased batch recorded (cloud worker loop panics contained and the worker recovered when the app database closes).
- 2026-12-12 - Rotation re-verified: every cited URL re-fetched live (the repo, license, and releases APIs behind the shared unauthenticated limit re-read through gh api); pushed 2026-12-06, v1.0.0 still the latest stable, no factual drift.
- 2026-12-22 - Rotation re-verified: every cited URL re-fetched live (the repo, license, and releases APIs behind the shared unauthenticated limit re-read through gh api); pushed 2026-12-06 with v1.0.0 still the latest stable, no factual drift.
- 2026-12-27 - Rotation re-verified: every cited URL re-fetched live (api.github.com citations re-read through `gh api`); claims hold, v1.0.0 (2026-10-13) still the latest release, pushed 2026-12-06 unchanged.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the announcement dates and the license-reporting detail; the facts and the references that still ground claims are unchanged.

## See also

- [DeepSeek Harness](../../harnesses/deepseek-harness/index.md) - the harness Yao integrates first-party
- [Omnara](../omnara/index.md) - the open-source cross-device control plane counterpart
- [LobeHub](../lobehub/index.md) - the other pivoted platform in the category
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the comparison this note joins

## References

- https://api.github.com/repos/YaoApp/yao - repository metadata, counts, and topics as of 2026-10-06
- https://api.github.com/repos/YaoApp/yao/readme - the Yao Agents product surface: workspaces, task board, Open API, and the DeepSeek Harness and Jev announcements
- https://api.github.com/repos/YaoApp/yao/license - the modified Apache-2.0 terms, including the 50-employee and $1M commercial-license conditions <!-- preflight-license: unknown -->
- https://api.github.com/repos/YaoApp/yao/releases - the release line, latest stable v1.0.0 (2026-10-13)
- https://yaoagents.com - the product family (Yao Agents, Tai Link, Yao Engine) and self-hosting positioning
- https://yaoagents.com/blog/en-us/2026/release/deepseek-harness - the DeepSeek Harness integration, dated 2026-08-18
- https://yaoagents.com/blog/en-us/2026/release/jev - the Jev typed-decision integration through Tao, dated 2026-09-24
- https://hn.algolia.com/api/v1/items/30699919 - the 2022 low-code launch thread, 2 points and zero comments, cited as the thin-footprint signal
