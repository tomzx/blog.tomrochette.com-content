---
title: CrewAI
created: 2026-09-29
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, multi-agent, python]
readability: 3
audience_notes: >
  Engineers choosing between Python multi-agent frameworks who need to know which ones survived 2026.
  Assumes you have used at least one agent framework and know what a role-based crew looks like.
---

CrewAI is the MIT-licensed Python framework for orchestrating role-playing autonomous AI agents, and at 59,709 stars it is now the most-starred multi-agent framework of the post-AutoGen generation (GitHub API, as of 2026-10-15).

**CrewAI is the rare framework whose community outgrew its launch wave: it kept shipping while AutoGen froze, and a real enterprise platform now funds the open source.**

## What it is

A Python (3.10 to 3.13) framework where you compose agents with roles, goals, and backstories into crews that run tasks sequentially or in parallel.
It is built by CrewAI Inc, a San Francisco and Brazil company founded by João Moura, with the open source framework launched in late 2023.
The platform side adds a visual editor, an AI copilot, GitHub integration, and enterprise governance (SSO, RBAC, PII redaction).
The repo sits at 59,709 stars with 8,729 forks, MIT licensed, created 2023-10-27 (GitHub API, as of 2026-10-15).

## Status

Active and heavily maintained: last push 2026-11-25, an unreleased main commit that saves HTML or Markdown output as a PDF artifact, latest release 1.15.44 on 2026-11-19 (files saved as versioned, shareable artifacts, plus fixes for inline agent and crew action references and chunk-merge separators) after 1.15.43 (2026-11-19, a Claude 5 multimodal-support detection fix) after 1.15.42 (2026-11-18, ChromaDB an optional extra with default knowledge moved to local Qdrant and standalone agents able to pick tools later), 1.15.41 (2026-11-12), 1.15.40 (2026-11-11), 1.15.39 (2026-11-09), 1.15.38 (2026-11-08), and 1.15.37 (2026-11-07), and `crewai` 1.15.44 on PyPI (GitHub API, PyPI, as of 2026-11-24), continuing the near-daily patch train after 1.15.33 (2026-10-29), 1.15.32 (2026-10-27), 1.15.28 (2026-10-14), and 1.15.23 (2026-09-28).
As of 2026-12-01 the latest releases are 1.15.46 (2026-11-30, the Jev Choice decision tool, a temporary account when deploy or evals need a login, and typed state for conversational agents) and 1.15.47 (2026-11-30, the litellm model catalog refresh and changelog), and main stands at the 1.15.47 docs snapshot with nothing unreleased past it (GitHub API).
As of 2026-12-03 1.15.48 (2026-12-02, tool calls and results kept across conversational turns, a turn pausing for approval before listed tools run, `load_skill` reading a skill's reference files, and the semver bump for GHSA-3qgw-g8j9-rcg4) is the latest release, per the GitHub releases feed.
As of 2026-12-05 1.15.49 (2026-12-03, state tools offered only when the agent may change a field, RAG parsing BOM-prefixed XML bodies, and a faster resolution of an agent's platform apps) and 1.15.50 (2026-12-04, an approval stand-in naming the reason for a resumed call, managed agents saving state once per turn, and transformers held at 5.17.0 or later on a security advisory) are the latest releases, per the GitHub releases feed.
The company raised $18M across seed and Series A in October 2024, led by Insight Partners and boldstart ventures, with Andrew Ng and HubSpot co-founder Dharmesh Shah as angels (SiliconANGLE).
Company claims include 65 percent of the Fortune 500 using the platform (the pricing page as of 2026-10-11, up from roughly half at the September baseline) and 10 million+ agents executed monthly; I could not independently verify either number.

As of 2026-12-12 CrewAI's release line stands at 1.15.52 (2026-12-11, conversational agents and agent projects graduated out of experimental), per the GitHub releases feed.
As of 2026-12-18 the default branch pushed 2026-12-18, 1.15.52 (2026-12-11) still the latest release on GitHub and PyPI, per the GitHub API.
As of 2026-12-19 the latest release is 1.15.54 (2026-12-19) past 1.15.53 (2026-12-18), with the default branch pushed 2026-12-19 (GitHub API), per the GitHub releases feed.
As of 2026-12-20 main pushed 2026-12-20 with 1.15.54 (2026-12-19) still the latest release (GitHub API), per the GitHub releases feed.
As of 2026-12-25 the repository reads pushed 2026-12-25 (repo-level) (GitHub API).
As of 2026-12-27 1.15.55 (2026-12-26) is the latest release past 1.15.54 (2026-12-19), with the repository pushed 2026-12-27 (repo-level) (GitHub API and releases feed).
As of 2026-12-28 1.15.56 (2026-12-27) is the latest release past 1.15.55 (2026-12-26), with the repository pushed 2026-12-28 (repo-level) (GitHub API and releases feed).
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=crewAIInc/crewAI&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=crewAIInc/crewAI&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=crewAIInc/crewAI&type=date&legend=top-left" />
</picture>

## Strengths

- **The role-and-crew abstraction is the most copied metaphor in multi-agent tooling**, and it made multi-agent automation legible to teams that never wanted to write a message loop.
- The dual open source plus enterprise motion is real: $18M raised, 150 enterprise beta customers claimed in the first year, and the OSS still ships weekly.

- MIT at the package level, so vendoring and embedding carry no license surprises.

## Cautions

- **Independent critique is thin relative to the star count**: the largest HN threads are hobby showcases (26 points at best), not technical debates, so the community is bigger than its public scrutiny.
- Headline traction numbers ("nearly half the Fortune 500", "10 million+ agents per month") are company marketing.
- The OSS is the funnel for an enterprise platform, so expect platform-first decisions in the roadmap.
- It is a general task-automation framework, not a coding-agent orchestrator; there is no worktree, session, or repository model here.
- Its April 2026 Wikipedia article was deleted on 2026-10-30 as expired LLM-generated content under Wikipedia's LLMPROD policy, so even the third-party coverage it had is gone.

## Pricing

The open source framework is free under MIT.
The CrewAI platform has a Basic plan at $0 (visual editor, AI copilot, GitHub integration, 50 workflow executions per month) and Enterprise at custom pricing (SSO, RBAC, workload identity, PII redaction, flexible deployment).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-29 | Basic | observed at $0 with 50 workflow executions/month | https://www.crewai.com/pricing |
| 2026-09-29 | Enterprise | observed at custom quote-based pricing | https://www.crewai.com/pricing |

## Compared to

- [AutoGen](../autogen/index.md): the conversation-first predecessor, now in maintenance mode; CrewAI is where much of that community went.
- [Agno](../agno/index.md): the performance-pitch Python rival, with its own runtime and control plane; choose Agno for self-hosted serving, CrewAI for role-based crews with an enterprise console.
- [Mastra](../mastra/index.md): the TypeScript peer; choose it if your stack is Node and you want evals built in.

## Bottom line

Recommended for Python teams automating multi-step role-based work who want a free framework with a credible enterprise on-ramp.
Not for coordinating parallel coding agents (that is the rest of this category), and not for buyers who need independently verified enterprise traction.

## Changes

- 2026-09-29 - Created when the deferred framework-tier pile from the 2026-09-27 triage resolved.
- 2026-10-07 - Added the crewAIInc/crewAI star history chart to the Status section.
- 2026-10-08 - Recorded 1.15.25 (October 7) as the new latest release on GitHub and PyPI.
- 2026-10-09 - Recorded 1.15.26 (October 8) as the new latest release on GitHub and PyPI.
- 2026-10-10 - Recorded 1.15.27 (October 9) as the new latest release on GitHub and PyPI.
- 2026-10-11 - Recorded the vendor's adoption claim moving to 65 percent of the Fortune 500 on the pricing page, up from roughly half at the September baseline.
- 2026-10-25 - Recorded 1.15.30 (2026-10-24) as the latest release on GitHub and PyPI.
- 2026-11-01 - Rotation re-verification (every cited URL re-fetched live); recorded 1.15.33 (2026-10-29) as the latest release on GitHub and PyPI.
- 2026-11-01 - Removed the Wikipedia reference and the strengths bullet citing it: the article was deleted 2026-10-30 as expired LLM-generated content (WP:LLMPROD), with the deletion log cited in its place and the fact recorded as a caution.
- 2026-11-04 - Recorded 1.15.35 (2026-11-03) as the latest release on GitHub and PyPI, the push date refreshed to 2026-11-04.
- 2026-11-06 - Volatile refresh: Recorded 1.15.36 (2026-11-06) as the new latest release, PyPI tracking.
- 2026-11-13 - Volatile refresh: Recorded 1.15.41 (2026-11-12) as the latest release on GitHub and PyPI, PyPI tracking, the push date refreshed to 2026-11-13.
- 2026-11-19 - Volatile refresh: Recorded 1.15.42 (2026-11-18, ChromaDB an optional extra and knowledge storage moved to local Qdrant) and 1.15.43 (2026-11-19, the Claude 5 multimodal-support fix) as the newest releases on GitHub and PyPI, the push date refreshed to 2026-11-19.
- 2026-11-21 - Volatile refresh: Recorded 1.15.44 (2026-11-19, versioned shareable artifacts) as the newest release on GitHub and PyPI.
- 2026-11-24 - Re-verified in rotation: every cited URL re-fetched live (repo API, releases API, docs, pricing page, PyPI, the funding report, the Wikipedia deletion log, the HN thread); 1.15.44 still the newest release on GitHub and PyPI, the Basic plan's 50 monthly executions and the Enterprise quote unchanged, the 65 percent Fortune 500 claim as recorded; the push date refreshed to 2026-11-23, an unreleased PDF-artifact commit on main.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-25, 1.15.45 still the latest release; main's unreleased batch recorded (Flow.install_persistence for late-bound backends, Bedrock Converse usage keys read into UsageMetrics, CLI deploy-list API errors reported instead of no crews).
- 2026-12-01 - Volatile refresh: recorded 1.15.46 and 1.15.47 (both 2026-11-30) as the latest releases, the 1.15.45 unreleased batch shipped in them and main standing at the 1.15.47 docs snapshot.
- 2026-12-03 - Volatile refresh: recorded 1.15.48 (2026-12-02, the tool-call retention and approval-pause features plus the semver security bump) as the latest release.
- 2026-12-05 - Volatile refresh: recorded 1.15.49 (2026-12-03) and 1.15.50 (2026-12-04, the approval stand-in and the transformers security floor) as the latest releases.
- 2026-12-09 - Volatile refresh: recorded the release line advancing to 1.15.51 (2026-12-08).

- 2026-12-12 - Volatile refresh: recorded the release line advancing to 1.15.52 (2026-12-11, conversational agents and agent projects out of experimental).
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit, repo state re-read through `gh api`); the pricing page re-read with Basic free (the 50 monthly executions) and Enterprise custom unchanged and the 65 percent Fortune 500 claim standing, the default branch pushed 2026-12-18, 1.15.52 still the latest release on GitHub and PyPI.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-25 (repo-level, GitHub API).
- 2026-12-28 - Volatile refresh: recorded 1.15.56 (2026-12-27) as the latest release with the push refreshed to 2026-12-28 (repo-level, GitHub API).

## See also

- [AutoGen](../autogen/index.md) - the maintenance-mode framework CrewAI displaced in mindshare
- [Agno](../agno/index.md) - the Python framework rival with the performance-first pitch
- [Mastra](../mastra/index.md) - the TypeScript counterpart from the Gatsby team
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this column joins

## References

- https://api.github.com/repos/crewAIInc/crewAI - GitHub API (200): 59,157 stars, 8,601 forks, MIT, pushed 2026-09-29, created 2023-10-27 (as of 2026-09-29)
- https://docs.crewai.com/introduction - official documentation, live (200)
- https://www.crewai.com/pricing - pricing page (200): Basic $0 with 50 workflow executions/month, Enterprise custom
- https://pypi.org/pypi/crewai/json - PyPI metadata (200): crewai 1.15.23, Python >=3.10,<3.14 (re-fetched 2026-11-13 reading 1.15.41)
- https://api.github.com/repos/crewAIInc/crewAI/releases/latest - releases API (200): 1.15.23, published 2026-09-28 (re-fetched 2026-11-13 reading 1.15.41, published 2026-11-12)
- https://siliconangle.com/2024/10/22/agentic-ai-startup-crewai-closes-18m-funding-round/ - $18M seed and Series A, Insight Partners and boldstart, angels Andrew Ng and Dharmesh Shah (200)
- https://en.wikipedia.org/w/api.php?action=query&list=logevents&letitle=CrewAI&format=json - the English Wikipedia deletion log (fetched 2026-11-01): the CrewAI article was deleted 2026-10-30 as expired LLM-generated content (WP:LLMPROD)
- https://hn.algolia.com/api/v1/items/43354219 - largest CrewAI HN thread (200): 26 points, hobby-workflow showcase (critical source: thin independent critique relative to star scale)
