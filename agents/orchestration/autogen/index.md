---
title: AutoGen
created: 2026-09-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, orchestration, multi-agent, python, microsoft]
readability: 3
audience_notes: >
  Engineers who adopted Microsoft's conversational multi-agent framework and need to know what maintenance mode means for them.
  Assumes you know Python packaging and have used at least one agent framework.
---

AutoGen is Microsoft's Python framework for applications where multiple agents, and humans, talk to each other in conversations to finish tasks, and as of its own README it is archived: Microsoft provides no bug fixes, security fixes, new features, or support, and routes users to Microsoft Agent Framework.

**The most instructive fact in this note is that the best-known corporate multi-agent framework reached maintenance mode within three years of launch and archived itself within four, and Microsoft's own README now routes new users elsewhere.**

## What it is

A framework where AssistantAgent and UserProxyAgent converse, execute code, and iterate, with the v0.4+ architecture splitting an AgentChat high-level API from a Core event-driven runtime and shipping extensions per model provider.
It is Python (3.10+), installable as `autogen-agentchat` plus `autogen-ext`, with AutoGen Studio as the no-code GUI on top.
The repo sits at 61,411 stars with about 9.3k forks, created 2023-08-18 (GitHub API, as of 2026-10-15).
The published packages remain MIT (autogen-agentchat 0.7.5 on PyPI), while GitHub's license detection on the repo root now reports CC-BY-4.0, a quirk worth knowing before you vendor anything.
Its research lineage is real: the framework came out of Microsoft Research and Pennsylvania State University work on multi-agent conversations.

## Status

**Dead.**
Not active: the README declared the project archived on 2026-10-16 and the repository was last pushed 2026-11-12.
Issues and pulls remain open, with GitHub's archived flag reading true as of 2026-12-26.
Latest release python-v0.7.5, published 2025-09-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=microsoft/autogen&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=microsoft/autogen&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=microsoft/autogen&type=date&legend=top-left" />
</picture>

## Strengths

- **Conversation as the coordination primitive was the right abstraction for research**, and it made multi-agent experimentation accessible to thousands of teams that could not write their own message loop.
- The v0.4 rewrite was genuine infrastructure work: event-driven core, provider extensions, and observable tracing, done before abandonment rather than after.
- AutoGen Studio gave the no-code crowd a real on-ramp, which fed the 61k stars.
- The code is stable, MIT at the package level, and widely deployed, so existing deployments do not decay quickly.

## Cautions

- **Archived**: no fixes of any kind, security included, so anything you vendor from it is yours to patch; new projects here are dead ends.
- Migration is a rewrite, not an upgrade; the AutoGen-to-MAF guide exists precisely because the abstractions do not map one to one.
- The original launch drew a plagiarism accusation from the CAMEL authors in a small HN thread, which the discussion contested but never cleanly resolved.
- Corporate framework churn is the real lesson: AutoGen users were already migration veterans by the time Microsoft asked them to migrate again, this time to MAF.

## Pricing

Free and open source at the package level; your costs are model bills and whatever Azure services you attach.
Microsoft Agent Framework is likewise MIT and free.

## Compared to

- [MetaGPT](../metagpt/index.md): the pipeline rival; MetaGPT hard-codes a software company, AutoGen gives you conversations you assemble, and both are now past-tense frameworks.
- Microsoft Agent Framework: the successor; choose it for new .NET or Python work that wants Microsoft support, A2A, and MCP, at the cost of restarting your learning curve.
- [Claude Code](../../harnesses/claude-code/index.md): the counterargument from the harness world, where a single well-tooled agent made most conversational multi-agent orchestration unnecessary for coding work.

## Bottom line

Recommended for existing deployments that value stability, and for researchers who want the canonical conversational multi-agent codebase to read.
Not for new projects; start on Microsoft Agent Framework or a non-Microsoft stack entirely.
My disagreeable claim: conversation-first multi-agent programming, the pattern AutoGen mainstreamed, lost to single-agent harnesses for real work, and maintenance mode is Microsoft admitting it.

## Changes

- 2026-09-27 - Created when the owner's GitHub-stars scan surfaced it.
- 2026-10-07 - Added the microsoft/autogen star history chart to the Status section.
- 2026-10-12 - Refreshed the Microsoft Agent Framework successor counts (14,066 stars, pushed October 11).
- 2026-10-18 - Status moved from maintenance mode to archived: the 2026-10-16 README commit added a red archived badge and states Microsoft provides no bug, security, or feature fixes; the repository stays public and not GitHub-formally archived.
- 2026-10-29 - Re-verified in rotation: every cited URL re-fetched and live; a 2026-10-28 docs commit added the archive caution to the documentation landing page, recorded in Status.
- 2026-11-06 - Re-verified in rotation: every cited URL re-fetched and live; the archive caution gained an explicit advisory against production use, recorded in Status.
- 2026-11-14 - Re-verified in rotation: every cited URL re-fetched and live; the archive declaration stands unchanged (README badge and caution re-fetched), the successor MAF's push date refreshed to 2026-11-14.
- 2026-11-21 - Rotation re-verification (every cited URL re-fetched: the archived README, releases, docs, PyPI at 0.7.5 MIT, the migration guide, and all three HN threads); the archive declaration stands, and the successor microsoft/agent-framework repository went 404 with no redirect (satellite repos live, the Go port still naming it upstream, Learn docs serving 200), recorded in Status.
- 2026-11-29 - Rotation re-verification (every cited URL re-fetched; the successor API 404 re-confirmed and its reference marked preflight-allowed): the archive declaration and the un-archival record stand, the repository still pushed 2026-11-12 with python-v0.7.5 the latest release.
- 2026-12-12 - Rotation re-verified, every cited URL re-fetched live (the repo APIs behind the shared unauthenticated limit re-read through gh api); the 2026-11-21 reopen trigger met, microsoft/agent-framework back with 300 stars (a reset count), MIT, and 2026-12-08 releases on both trains, the archived-and-dead record on AutoGen itself unchanged.
- 2026-12-20 - Rotation re-verified, every cited URL re-fetched live; microsoft/agent-framework's python train advanced to python-1.29.0 (2026-12-18) past python-1.28.0 (2026-12-15) with the dotnet train still at dotnet-1.29.0 (2026-12-08), the archived-and-dead record on AutoGen itself unchanged.
- 2026-12-26 - Rotation re-verified: every cited URL re-fetched live; GitHub's archived flag reads true as of 2026-12-26 (repo API), the platform flag catching up with the project's own archive declaration while issues and pulls stay open, and the successor repository re-read at pushed 2026-12-24 with both release trains unchanged.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [MetaGPT](../metagpt/index.md) - the other museum-piece multi-agent framework from the same wave
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this column joins
- [Claude Code](../../harnesses/claude-code/index.md) - the single-agent harness that outcompeted the conversation pattern
- [Assistant runtimes](../../assistant-runtimes/_index.md) - where its successor's deploy targets live

## References

- https://api.github.com/repos/microsoft/autogen - GitHub API: created 2023-08-18, license detection CC-BY-4.0
- https://raw.githubusercontent.com/microsoft/autogen/main/README.md - archived badge and caution box, successor pointer, install and migration text (critical source)
- https://github.com/microsoft/autogen/releases - releases (200): python-v0.7.5 latest, published 2025-09-30
- https://microsoft.github.io/autogen/stable/ - official documentation, live (200)
- https://pypi.org/pypi/autogen-agentchat/json - PyPI metadata (200): autogen-agentchat 0.7.5, MIT, Python 3.10+
- https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/ - Microsoft's AutoGen to MAF migration guide (200)
- https://api.github.com/repos/microsoft/agent-framework - successor repository, MIT (GitHub API) <!-- preflight-allow: https://api.github.com/repos/microsoft/agent-framework -->
- https://hn.algolia.com/api/v1/items/37926741 - launch thread (200): 163 points, 54 comments, 2023-10-18
- https://hn.algolia.com/api/v1/items/38398775 - plagiarism-accusation thread (200): 8 points, 2023-11-23 (critical source)
- https://hn.algolia.com/api/v1/items/46377537 - Microsoft Agent Framework thread (200): 58 points, 27 comments, 2025-12-24
