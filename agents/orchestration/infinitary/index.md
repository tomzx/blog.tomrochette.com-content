---
title: Infinitary
created: 2026-12-31
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, orchestration, agent-teams, desktop, open-source]
readability: 3
audience_notes: >
  Engineers considering a desktop app that orchestrates a crew of coding agents over their own machines and their own AI subscriptions.
  Assumes you run at least one coding-agent CLI, know what a git working copy is, and can judge an alpha-stage project without an independent test record.
---

Infinitary is a free, MIT-licensed desktop app for macOS, Linux, and Windows, with an iPhone and iPad companion, in which one "first mate" agent plans each ask and hands its tasks to a crew of "crewmate" agents, each task landing in its own working copy and coming back to you as a card.

**Its pitch is orchestration without babysitting: work returns as cards with evidence attached, a crewmate runs your project's own tests before you see a change, and the crew asks before it merges by default; the cost is that the project is six weeks old, runs a heavy alpha train, and has almost no independent coverage to check the pitch against.**

## What it is

Infinitary is built by Infinitary Labs, Inc., which licenses its own code and documentation under MIT with a NOTICE file naming separately licensed components, by the creator of firstmate (kunchenguid/firstmate), whose users the docs carry a migration page for.
The models run at your own providers: Claude (through your installed Claude Code), Codex (ChatGPT), Grok, Copilot, Kimi Code, OpenRouter, Amazon Bedrock, or a custom API, so the app carries no model markup and your work goes straight from your computer.
You can add your other Macs, Linux machines, and Windows PCs once, and they connect over your own private network; the first mate works while that main computer is awake.
Beyond the crew loop, the README names intelligent model routing across your providers, scheduled chores, research answers on cards, browser driving, custom panels, and per-project memory, and a registry branch shares panels and runbooks; installation is a signed download or the Homebrew cask `infinitary-labs/tap/infinitary`.

## Status

Active and young: created 2026-11-19 and pushed 2026-12-31, with 2,177 stars and 508 forks as of 2026-12-31 (GitHub API), six weeks after creation.
The release line is pre-1.0 and alpha-heavy: stable v0.8.24 published 2026-12-31 and v0.8.23 on 2026-12-28, with an alpha train running between and under them, thirty-one alpha builds (alpha.276 through alpha.306) published in the five days to 2026-12-30, and the docs keep an alpha page covering source-build updates.
The community footprint is thin: Hacker News carries one project story, a 1-point submission of 2026-11-30, and the Discord and X channels are vendor-run; the homepage's social proof is user testimonials, and I found no independent hands-on test or benchmark.
An installed build sends anonymous usage events with a random install ID and a daily first update check, both disclosed at first launch and switchable off in Settings; a source build sends nothing.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=infinitary-labs/infinitary-apps&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=infinitary-labs/infinitary-apps&type=date&theme=dark&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=infinitary-labs/infinitary-apps&type=date&legend=top-left" />
</picture>

## Strengths

- The bring-your-own-subscription model means no proxy markup and no code leaving your machines: the models bill to subscriptions, keys, or endpoints you already have.
- Task-per-working-copy isolation comes with enforcement, not just separation: a crewmate runs the project's own tests, an independent review pass is available, and the crew asks before merging by default, with how much it does autonomously configurable.
- Decisions arrive as cards carrying what changed and the evidence (pictures, recordings, test results), which targets the review-fatigue problem most parallel-agent desktops leave to you.
- It is cross-platform desktop plus a mobile companion, a combination in this category otherwise only the web-UI boards offer, and each task can ride a different provider through the built-in model routing.

## Cautions

- The project is weeks old with a pre-1.0 alpha train of hundreds of builds between stable tags, so expect behavior to move under you between updates.
- The independent record is one 1-point Hacker News submission; everything else is vendor-run channels and homepage testimonials, and the self-description ("the endgame harness for the most ambitious minds") sets expectations no outside source checks.
- Contributors sign a Contributor License Agreement per CONTRIBUTING.md, which matters if you plan to send patches back.
- Windows is experimental with an unsigned installer your OS warns about twice, and the first mate only works while its host computer stays awake, so a laptop-only setup needs a machine that does not sleep.

## Pricing

Pricing does not apply: the app is free and open source (MIT), and the AI costs ride the subscriptions, keys, or custom endpoints you already pay for.
No paid tier or hosted offering is advertised anywhere I fetched, as of 2026-12-31.

## Compared to

Munder Difflin (../munder-difflin/index.md) is the closest mechanic, a desktop boss-and-team harness over twelve coding CLIs, with a much larger community record (a 312-point Hacker News thread) and a source-available-versus-installer split to weigh.
Orkas (../orkas/index.md) runs similar desktop team pods with more maturity in months but the same zero-coverage start, while Conductor (../conductor/index.md) is the polished commercial macOS-only option for parallel Claude Code sessions.
Choose Infinitary for cross-platform desktop with a mobile companion on your own subscriptions; choose Munder Difflin for a proven community or Conductor for a commercial support surface.

## Bottom line

Recommended for engineers who want a desktop crew orchestrator that rides subscriptions they already pay for, and who can tolerate alpha churn on a six-week-old codebase.
Not for teams that need an independently tested tool, Windows-primary users needing a signed installer today, or anyone unwilling to keep a host machine awake.

## Changes

- 2026-12-31 - Created.

## See also

- [Munder Difflin](../munder-difflin/index.md) - the closest boss-and-team desktop mechanic, with the community record Infinitary lacks.
- [Orkas](../orkas/index.md) - the other recent desktop team-pod entry, admitted on the same line.
- [Agent Teams](../agent-teams/index.md) - the AGPL boss-and-team desktop whose mechanics this category's desktop entries share.
- [Conductor](../conductor/index.md) - the commercial macOS parallel-agent orchestrator, for readers who want a vendor on the hook.
- [OpenHarness](../openharness/index.md) - the standalone ADE that anchors this category's desktop wave.

## References

- https://github.com/infinitary-labs/infinitary-apps - repository, metadata, MIT and NOTICE licensing, README facts (first mate, crewmates, working copies, providers, privacy section).
- https://github.com/infinitary-labs/infinitary-apps/releases - the release line (v0.8.24 of 2026-12-31) and the alpha train cadence.
- https://getinfinitary.com/ - product positioning, testimonials, downloads, and the free-and-open-source statement.
- https://docs.getinfinitary.com/ - documentation structure: first mate, tasks and crewmates, cards, knowledge, runbooks, and the firstmate migration page.
- https://news.ycombinator.com/item?id=50708421 - the only project story on Hacker News (1 point, 2026-11-30), the thin-footprint signal.
- https://discord.gg/Wsy2NpnZDu - the vendor-run Discord community channel cited by the README.
