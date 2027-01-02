---
title: AG2
created: 2026-10-07
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, multi-agent, python, fork, autogen]
readability: 3
audience_notes: >
  Engineers maintaining AutoGen-lineage code or choosing a multi-agent framework,
  who need to know which fork of the AutoGen story is alive and who backs it.
  Assumes basic Python and familiarity with the AutoGen name.
---

AG2 is the community-run fork of AutoGen that continued the original line as an open-source AgentOS after Microsoft froze AutoGen and pointed its users at Microsoft Agent Framework.

## What it is

The repository, created 2024-11-11, describes itself as "AG2 (formerly AutoGen)" and continues the conversational multi-agent framework that Microsoft's original project abandoned to the v0.4 rewrite and later the Microsoft Agent Framework merge.
It is Apache-2.0, Python-first, installable as `ag2` from PyPI, and documents itself at docs.ag2.ai with a playground and examples repository beside it.
For this category it fills the successor slot on the community side of the AutoGen story: the [AutoGen](../autogen/index.md) note records the vendor path, this note records the fork path.

## Status

**Active.**
Pushed 2026-12-30 (GitHub API, as of 2026-12-31).
Latest release v1.4.5, published 2026-12-30.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ag2ai/ag2&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ag2ai/ag2&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ag2ai/ag2&type=date&legend=top-left" />
</picture>

## Strengths

- Continuity for AutoGen 0.2-era and v0.4-era codebases that do not want to migrate to Microsoft Agent Framework.
- Active releases and PyPI publishes on a steady cadence through 2026.
- Clean Apache-2.0 licensing with no commercial gate on the framework itself.

## Cautions

- Identity confusion is the operating cost: three projects share the AutoGen story, and search results mix them freely.
- The fork's governance and backing are thinner than the vendor successor's, which matters for teams that need long-term support promises.
- Community momentum flows to the framework with the most docs and hiring, and Microsoft owns that side of the split.

## Pricing

Free, open source under Apache-2.0; no paid tier found.

## Compared to

AutoGen upstream is the frozen project this fork continues; read its note for the maintenance-mode record.
Microsoft Agent Framework is the vendor successor with the enterprise support path; choose it when vendor backing outweighs migration cost.
CrewAI is the role-based alternative when crews and roles fit better than conversation-based agents.

## Bottom line

Recommended for teams holding AutoGen-lineage code who want the community line to keep moving without a vendor migration.
Not for greenfield projects that can pick a single supported path from day one.

## Changes

- 2026-10-07 - Created.
- 2026-10-12 - Recorded v1.2.0 (October 11, OpenAI Decisions API, multi-replica A2A servers, Anthropic cache diagnostics, and the toolkit-composition breaking change) and refreshed star and push counts.
- 2026-10-15 - Corrected the PyPI tracking claim: `ag2` on PyPI has stayed at 1.1.2 since the v1.2.0 release, so the package line no longer tracks the GitHub release line.
- 2026-10-22 - Recorded v1.2.1 (2026-10-21) and corrected the PyPI claim: `ag2` on PyPI caught back up at 1.2.1 after sitting at 1.1.2 through v1.2.0, so the PyPI line tracks the GitHub release line again.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup (the light source carried the dark-theme parameter; the theme parameter now sits only on the dark source).
- 2026-11-01 - Rotation re-verification (every cited URL re-fetched live); the release line and the PyPI tracking claim stand at v1.2.2/1.2.2, with pushes continuing on 2026-11-01, and the stale PyPI reference description corrected.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; v1.2.2 still the latest release on GitHub and PyPI.
- 2026-11-06 - Volatile refresh: Recorded v1.3.0 (2026-11-04) as the new latest release, PyPI tracking at 1.3.0.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched live; the release line and the PyPI tracking claim stand at v.1.3.1/1.3.1, the push date refreshed to 2026-11-14.
- 2026-11-16 - Recorded v1.3.2 (2026-11-15, one decision agent answering several questions in a single request through a flat response schema), PyPI tracking at 1.3.2.
- 2026-11-21 - Volatile refresh: Recorded v1.3.3 (2026-11-19, the `google-genai` cap lifted to `<4` so Gemini users install the current 3.x SDK), PyPI tracking at 1.3.3.
- 2026-11-24 - Volatile refresh: Recorded v1.3.4 (2026-11-22, knowledge callbacks stopped after subscription close, turn-within expectations on workflow and discussion channels, ACPConfig as a ModelConfig), PyPI tracking at 1.3.4, the push date refreshed to 2026-11-23.
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); v1.3.4 still the latest release, the default branch's latest commit refreshed to 2026-11-24 (the repository-level push on 2026-11-27 landed on a side branch), main's newest commits recorded (a bogus kwargs property dropped for **kwargs tools, the Mistral provider requiring mistralai 3.9 or later, NUL paths refused in the shell ignore check on Windows, OpenBot mentioned in the AG-UI overview).
- 2026-11-29 - Recorded v1.4.0 (2026-11-29, the breaking Responses-API minor with OpenAICompletionsConfig as the Chat Completions path, anthropic 2.x, and google-genai 3.2+) as the latest release, after v1.3.4.
- 2026-12-07 - Volatile refresh: recorded AG2 advancing to v1.4.1 (2026-12-06, Anthropic Files, Skills, and Code Execution on stable APIs without the old beta headers, signed thinking blocks replayed with tool results).
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit, their facts re-grounded through the authenticated API); PyPI re-read at 1.4.1, tracking the v1.4.1 release, the repository pushed 2026-12-10.
- 2026-12-14 - Recorded the v1.4.2 release (2026-12-13).
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); the repository pushed 2026-12-22 (default branch head 2026-12-22) with v1.4.4 (2026-12-18) still the latest release.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched and live (repo state and PyPI through gh api); the push refreshed to 2026-12-28 (repo-level) with v1.4.4 still the latest release and PyPI matching.
- 2026-12-31 - Recorded the release head moving to v1.4.5 (2026-12-30) past v1.4.4 (GitHub releases feed).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [AutoGen](../autogen/index.md) - the frozen upstream whose maintenance-mode declaration is the reason this fork exists.
- [CrewAI](../crewai/index.md) - the role-based alternative in the same Python framework family.
- [CAMEL](../camel/index.md) - the other 2023-lineage framework that kept shipping while AutoGen froze.
- [Agno](../agno/index.md) - the AgentOS-positioned platform competing for the same "operating system for agents" framing.

## References

- https://github.com/ag2ai/ag2 - the repository, its "formerly AutoGen" framing, license, and release line.
- https://docs.ag2.ai/ - the project documentation.
- https://www.ag2.ai/ - the project site and playground links.
- https://pypi.org/project/ag2/ - the PyPI package, installable as `ag2`.
- https://news.ycombinator.com/item?id=42131736 - the 2-point November 2024 launch thread, the record of how little press attention the fork got.
