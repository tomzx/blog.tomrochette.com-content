---
title: ChatDev
created: 2026-10-28
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, orchestration, multi-agent, python, openbmb]
readability: 3
audience_notes: >
  Engineers weighing the large multi-agent frameworks and wondering what ChatDev's 34k stars buy today.
  Assumes you know what a multi-agent framework is and have met AutoGen or CrewAI.
---

ChatDev is OpenBMB's Apache-2.0 multi-agent platform, a zero-code YAML workflow engine for building and running multi-agent systems.

## What it is

ChatDev is a platform for building and running multi-agent systems as zero-code YAML workflow graphs, assembled on a drag-and-drop web console from agents, Python, tooling, and human nodes, with memory and thinking modules and MCP tool integration.
The original 2023 project, where role-playing agents simulated a software company, survives as one demo workflow.
It runs self-hosted from Docker Compose or a local development setup and brings your own model keys.
Free and open source under Apache-2.0, made by OpenBMB, the research collaboration of Tsinghua's THUNLP and ModelBest behind the original project.

## Status

**Active.**
Main pushed 2026-10-30, the repository 2026-11-06 on side branches (GitHub API, as of 2026-12-27).
Latest release is the v2.2.0 tag (2026-03-23), tag-only with no GitHub release objects.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=OpenBMB/ChatDev&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=OpenBMB/ChatDev&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=OpenBMB/ChatDev&type=date&legend=top-left" />
</picture>

## Strengths

- The deepest research pedigree in the framework tier: the ACL 2024 paper plus follow-ups on experiential co-learning, MacNet scaling, and Puppeteer orchestration give it a real citation trail.
- 2.0's workflow engine is a genuine generalization: Tarjan cycle detection, Map/Tree dynamic parallel execution, pluggable memory stores, and a documented YAML authoring contract.

## Cautions

- The pivot is young and the old product is a branch: the software-company pipeline that earned the stars survives only as `ChatDev_v1.yaml` inside a platform whose featured demos are data visualization, 3D generation, and deep research.
- The paper's own evaluation produced small apps (average 132 lines), and a published paper review reported a failed run on the reviewer's machine, so the demo-to-production distance is real.
- 1.0 executed generated code directly on the user's machine with no sandbox, a critique worth checking against any workflow that runs Python nodes.

## Pricing

Does not apply: Apache-2.0, self-hosted, and you bring your own model keys.

## Compared to

MetaGPT is the same 2023 software-company genre and went dormant; ChatDev is the one that moved to a maintained platform, at half MetaGPT's stars.
CrewAI fits when you want roles and crews in Python code; ChatDev 2.0 fits when you want zero-code YAML workflows in a web console.
Archon is the closer neighbor in spirit, YAML workflows around coding agents, where ChatDev 2.0 generalizes past software development to any multi-agent scenario.

## Bottom line

Recommended for research and experimentation on multi-agent workflow design, and for reading 1.0 as the clearest artifact of the 2023 role-play wave.
Not for teams wanting a maintained software-company pipeline, because that product is the maintenance branch, and not for anyone who needs independently validated adoption.

## Changes

- 2026-10-28 - Created.
- 2026-11-04 - Re-verified in rotation: all cited sources re-fetched and live (repo, arXiv, the DevAll user guide, PyPI, HN, the critical review); the main push date refreshed to 2026-10-30, v2.2.0 still the newest tag, and the HN record unchanged (24-point 2023 Show HN, 2-point 2.0 thread).
- 2026-11-12 - Rotation re-verification (every cited URL re-fetched live: repository, arXiv, the DevAll user guide, PyPI, HN, the critical review); no factual drift, main still pushed 2026-10-30 with later repository pushes on side branches, v2.2.0 still the newest tag.
- 2026-11-17 - Rotation re-verification (every cited URL re-fetched live: repository, arXiv, the DevAll user guide, PyPI at 0.1.0, the HN record still the 24-point 2023 Show HN and 2-point 2.0 thread, the critical review); no factual drift.
- 2026-11-29 - Re-verified in rotation: every cited URL re-fetched live; the repository pushed 2026-11-06 with v2.2.0 (2026-03-23) still the latest release, no factual drift.
- 2026-12-13 - Re-verified in rotation: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); the repository quiet since 2026-11-06 with v2.2.0 (2026-03-23) still the latest release, no factual drift..
- 2026-12-22 - Rotation re-verified: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit re-read through gh api); the repository quiet since 2026-11-06 with v2.2.0 still the newest tag, no factual drift.
- 2026-12-27 - Rotation re-verified: every cited URL re-fetched live (api.github.com citations re-read through `gh api`); claims hold, v2.2.0 (2026-03-23) still the latest release, pushed 2026-11-06 unchanged.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the version-history narrative, the install requirements, and the package version; the facts and the references that still ground claims are unchanged.

## See also

- [MetaGPT](../metagpt/index.md) - the dormant 2023 peer that stayed a software company instead of pivoting.
- [AutoGen](../autogen/index.md) - the conversational multi-agent incumbent whose self-archival marks the tier's generational shift.
- [CrewAI](../crewai/index.md) - the funded role-and-crew framework that inherited the tier's production mindshare.
- [Archon](../archon/index.md) - the YAML workflow engine built around coding agents rather than generic agents.

## References

- https://github.com/OpenBMB/ChatDev - repository, the 2.0 announcement, and license.
- https://arxiv.org/abs/2307.07924 - the ChatDev paper (ACL 2024) grounding the chat-chain lineage.
- https://raw.githubusercontent.com/OpenBMB/ChatDev/main/docs/user_guide/en/index.md - the DevAll backend user guide grounding the workflow-engine description.
- https://pypi.org/project/chatdev/ - the Python SDK, 0.1.0, released 2026-03-21.
- https://hn.algolia.com/api/v1/search?query=ChatDev&tags=story - the 24-point 2023 Show HN and the 2-point 2.0 thread, the thin HN record behind the adoption caution.
- https://edforson.substack.com/p/paper-review-chatdev - the critical paper review grounding the sandbox and failed-run cautions.
