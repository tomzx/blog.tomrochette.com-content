---
title: LangGraph
created: 2026-10-06
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, agent-framework, graph-runtime, durable-execution, python, typescript]
readability: 3
audience_notes: >
  Engineers choosing a runtime for agents they will build themselves, who need to know how a framework compares to the session orchestrators around it.
  Assumes you know what an agent loop is and are comfortable writing code against a library.
---

LangGraph is LangChain's MIT-licensed, low-level orchestration runtime for building stateful agents as graphs, with durable execution, streaming, human-in-the-loop interrupts, and persistence as the core primitives.

**LangGraph is the most-installed orchestration option in this category at about 3.7 million npm downloads a week, and the least orchestration-like: it hands you a state machine instead of a team, and its own documentation treats LangSmith, the commercial layer, as the place where a serious deployment ends up.**

## What it is

A Python and JavaScript library from LangChain that builds agents as graphs of steps and model calls coordinated through shared state.
The documentation's pitch is durable execution, real-time streaming, human-in-the-loop interrupts, and persistence, which is the machinery the session-oriented columns in the orchestration matrix implement for you.
The core is open source under MIT; LangChain's commercial LangSmith platform is a separate product the documentation references throughout, and I record no prices for it here.
LangGraph shows up in eight other section articles (this category's feature matrix, the Agno and LangChain notes, and the control-planes coverage among them) without having had a note of its own until now.

## Status

Active and enormous: 43,293 stars, 7,364 forks, and 100+ contributors as of 2026-10-15, with the repository created in August 2023.

As of 2026-12-16 the CLI line has moved to cli==0.5.2 (2026-12-15), with 1.3.3 still the newest core release, per the GitHub releases feed.
As of 2026-12-17 the core line has moved to 1.3.4 (2026-12-16) past 1.3.3, with the checkpoint package at checkpoint==4.4.1 (2026-12-16) past checkpoint==4.4.0 (2026-12-14), per the GitHub releases feed.
As of 2026-12-23 the core line has moved to 1.3.6 (2026-12-22) past 1.3.5, with the checkpoint package at checkpoint==4.4.2 (2026-12-22) past checkpoint==4.4.1, per the GitHub releases feed.
As of 2026-12-15 the package lines have moved past it, checkpoint==4.4.0 and checkpointconformance==0.0.3 (both 2026-12-14), with 1.3.3 still the newest core release, per the GitHub releases feed.
  As of 2026-12-12 LangGraph's release line stands at 1.3.3 (2026-12-12, v3 event streaming deprecated, with fixes keeping two runs on one TranscriptChannel thread from cutting each other off), per the GitHub releases feed.
As of 2026-12-19 the core line has moved to 1.3.5 (2026-12-18) past 1.3.4, with the prebuilt package at prebuilt==1.2.0 (2026-12-18), per the GitHub releases feed.
As of 2026-12-20 the repository reads pushed 2026-12-20 with main's head commit 2026-12-19 (side branches) with 1.3.5 (2026-12-18) still the core-line head and prebuilt==1.2.0 (2026-12-18) beside it (GitHub API), per the GitHub releases feed.
As of 2026-12-29 the core line still stands at 1.3.6 (2026-12-22) with checkpoint==4.4.2 (2026-12-22) and prebuilt==1.2.0 (2026-12-18) beside it, and the releases list's newest tag, checkpointpostgres==3.3.1 (2026-12-29), opens a checkpointpostgres package line, per the GitHub releases feed.
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=langchain-ai/langgraph&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=langchain-ai/langgraph&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=langchain-ai/langgraph&type=date&legend=top-left" />
</picture>

Release 1.2.24 shipped 2026-11-20 (a `REMOVE_ALL_MESSAGES` fix in `_messages_delta_reducer` and `None`-checkpoint handling in `DeltaChannel`, PyPI matching at 1.2.24) after 1.2.23 (2026-11-19, Send-dispatched tool calls carrying the same state as an edge, dynamic-schema warning races closed, and `langgraph-prebuilt` 1.1.3 in step), 1.2.22 (2026-11-14), 1.2.21 (2026-11-12), 1.2.20 (2026-11-05), 1.2.19 (2026-10-30), and 1.2.18 (2026-10-26, an error_handler that recovers on every path with failed task results streamed, and delta snapshots defaulting to a full snapshot every 100 updates instead of 1,000, faster reads on long threads at the cost of storage, tunable through snapshot_frequency), 1.2.17 (2026-10-24), and 1.2.16 (2026-10-16, GitHub and PyPI alike), continuing a 1.2.x line that has run all year, with the default branch's newest commit on 2026-11-20 (a CLI fix omitting an empty secrets list when updating a deployment) and repository-level pushes through 2026-11-24 on other branches (GitHub API, as of 2026-11-24); the separate `langgraph-sdk` package sits at 0.4.14 (2026-11-06) and the `langgraph-cli` line at 0.4.43 (2026-11-12).
As of 2026-11-27 the CLI line has moved to cli==0.4.44 (2026-11-25, the URL added to `deploy list --json` and an empty secrets list omitted when updating a deployment) while 1.2.24 remains the newest core release (GitHub releases feed).
As of 2026-12-11 the CLI line has run to cli==0.5.1 (2026-12-11, the inmem extra requiring langgraph-api 0.20.1 or newer and the agent server type honored for implied deployments), now the release feed's head, per the GitHub releases feed.
As of 2026-12-03 the core line has moved to 1.2.25 (2026-12-01, `add_messages` writes and StateGraph input message ids fixed) and the CLI line to cli==0.4.45 (2026-12-01, unchanged create-only flags accepted when updating an Agent Server), per the GitHub releases feed.

npm `@langchain/langgraph` served 3,725,541 downloads in the week ending 2026-10-07, down from 4,552,953 the week before, 3,765,811 in the week ending 2026-10-08, 3,789,072 in the week ending 2026-10-09, 3,802,787 in the week ending 2026-10-10, 3,795,517 in the week ending 2026-10-11, and 3,741,572 in the week ending 2026-10-12, so the dip held roughly flat in the 3.7 to 3.8 million band rather than deepening (npm API, as of 2026-10-17), and then 5,114,655 in the week ending 2026-11-22, a step above that band (npm API, fetched 2026-11-24), and 4,811,350 in the week ending 2026-12-27, back under the step (npm API, fetched 2026-12-28).
**For scale: that is more weekly installs than any other column in this matrix by a wide margin, and probably more than the rest of the table combined.**

As of 2026-12-28 the repository reads pushed 2026-12-27 (repo-level) with 1.3.6 (2026-12-22) still the latest release and PyPI matching at 1.3.6 (GitHub API).

## Strengths

- Distribution and ecosystem: 4.5 million installs a week means hiring, examples, and answered questions are not a problem here.
- The primitives production agents need (durable execution, interrupts, persistence) are the library's core, not plugins.
- MIT across the core, with a release train that keeps shipping.
- Practitioner validation: qodo's 83-point write-up of building a coding agent on LangGraph is the most substantive engineering discussion in this category outside Scion's launch thread.

## Cautions

- It is not an out-of-the-box coding-team runner: no worktrees, no external-CLI harness driving, no review surface, because you build the team and the matrix's session columns do the rest.
- The documentation's visible LangSmith upsell blurs the line between the free core and the commercial product exactly where procurement questions start.
- Low-level by design: expect to write and own the graph, the state schema, and the failure handling.
- 820 open issues as of 2026-10-05 against that install base is a small ratio, but the issues that matter to you may sit in the closed-source platform, not the repo.

## Pricing

The open source core is free under MIT.
LangChain sells LangSmith separately as the commercial layer for deployment, tracing, and management; its pricing page, read with a renderer on 2026-12-03 because scripted passes return navigation only, names Developer at $0 a seat a month (one seat, up to 5K base traces a month), Plus at $39 a seat a month with unlimited seats (up to 10K base traces a month), and Enterprise at custom pricing (as of 2026-12-03).
Traces past the included amounts pay as you go in LangChain Standard Units at $1.00 a unit (an additional trace at 0.005 units), and Agent Servers bill by resource usage, serverless or dedicated.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-03 | Developer, Plus, Enterprise | first price reading after the note's no-price-table state: Developer $0/seat/month (one seat), Plus $39/seat/month, Enterprise custom | https://www.langchain.com/pricing (rendered fetch) |

## Compared to

- [Agno](../agno/index.md): the other Python option, with a runtime and a paid control plane attached; choose Agno for a platform you can deploy and bill against, LangGraph for raw graph control you own.
- [Mastra](../mastra/index.md): the TypeScript sibling with evals and a supported platform; choose Mastra in TypeScript stacks, LangGraph in Python ones.
- [CrewAI](../crewai/index.md): role-based crews assembled in minutes; choose CrewAI for speed of assembly, LangGraph for control over state, interrupts, and recovery.

## Bottom line

**Recommended for Python or TypeScript teams building custom multi-step agents who want durable-execution primitives under an MIT license.**
Not for engineers who want a dashboard, worktrees, and a review flow around existing coding CLIs, because that is what the rest of this category does.

## Changes

- 2026-10-06 - Created.
- 2026-10-07 - Added the langchain-ai/langgraph star history chart to the Status section.
- 2026-10-09 - Refreshed the tracked weekly npm figure to 3,725,541 (week ending October 7, down from 4,552,953) and the star count to 42,930 as of 2026-10-09.
- 2026-10-10 - Added the week-ending-October-8 figure (3,765,811) showing the dip holding roughly flat rather than deepening.
- 2026-10-11 - Added the week-ending-October-9 figure (3,789,072), holding the flat line, and refreshed stars to 43,038.
- 2026-10-12 - Added the week-ending-October-10 figure (3,802,787), holding the flat line, and refreshed stars to 43,102.
- 2026-10-13 - Added the week-ending-October-11 figure (3,795,517), holding the flat line, recorded release 1.2.15 (October 12), and refreshed stars to 43,170.
- 2026-10-25 - Recorded release 1.2.17 (2026-10-24) on the release train.
- 2026-10-27 - Recorded 1.2.18 (2026-10-26, error_handler recovery fix and the 100-update delta-snapshot default).
- 2026-11-01 - Recorded 1.2.19 (2026-10-30) as the latest release.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04 and the langgraph-sdk package recorded at 0.4.12 (2026-11-03); the core line still ends at 1.2.19.
- 2026-11-06 - Volatile refresh: Recorded `langgraph-sdk` moving to 0.4.14 (2026-11-06).
- 2026-11-13 - Volatile refresh: Recorded 1.2.20 (2026-11-05) and 1.2.21 (2026-11-12) on the core line and the `langgraph-cli` line at 0.4.43 (2026-11-12), the push date refreshed to 2026-11-13.
- 2026-11-16 - Recorded 1.2.22 (2026-11-14) on the core line, the release the Status prose had gained without its bullet, the commit line refreshed to 2026-11-15.
- 2026-11-19 - Volatile refresh: Recorded 1.2.23 (2026-11-19, Send-dispatched tool calls carrying the same state as an edge) on the core line with `langgraph-prebuilt` 1.1.3 in step and PyPI at 1.2.23, the push date refreshed to 2026-11-19.
- 2026-11-21 - Volatile refresh: Recorded 1.2.24 (2026-11-20, the `REMOVE_ALL_MESSAGES` and `None`-checkpoint fixes) on the core line, PyPI matching at 1.2.24.
- 2026-11-24 - Re-verified in rotation: every cited URL re-fetched live (repo API, docs, releases, the npm last-week endpoint, PyPI, the HN thread); 1.2.24 still the newest release with PyPI matching, the CLI and SDK package lines unmoved, and the docs and the qodo thread as recorded; the npm week ending 2026-11-22 read 5,114,655 downloads, a step above the October band, and main's newest commit is 2026-11-20 with later pushes on other branches.
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched and live (the api.github.com citations behind the shared unauthenticated limit and re-read through `gh api`); recorded cli==0.4.44 (2026-11-25) on the CLI line with core 1.2.24 unchanged.
- 2026-12-03 - Volatile refresh: recorded 1.2.25 and cli==0.4.45 (both 2026-12-01) on the core and CLI lines.
- 2026-12-03 - LangSmith pricing recorded from the script-rendered page (Developer $0 a seat, Plus $39 a seat a month, Enterprise custom; traces past the included 5K and 10K a month pay as you go in LangChain Standard Units at $1.00 a unit); Price history seeded.
- 2026-12-09 - Volatile refresh: recorded the release line advancing to 1.3.0 (2026-12-08).
- 2026-12-10 - Volatile refresh: recorded the release line advancing to 1.3.1 (2026-12-10, message-write and superstep index performance fixes).
- 2026-12-11 - Volatile refresh: recorded the CLI line at cli==0.5.1 (2026-12-11), now the release feed's head.

- 2026-12-12 - Volatile refresh: recorded the release line advancing to 1.3.3 (2026-12-12, v3 event streaming deprecated).
- 2026-12-15 - Recorded the package-line tags checkpoint==4.4.0 and checkpointconformance==0.0.3 (both 2026-12-14) beside the 1.3.3 core head.
- 2026-12-16 - Recorded the CLI line at cli==0.5.2 (2026-12-15).
- 2026-12-17 - Recorded core 1.3.4 (2026-12-16) past 1.3.3 and the checkpoint package at checkpoint==4.4.1 (2026-12-16).
- 2026-12-23 - Volatile refresh: recorded the core line at 1.3.6 and the checkpoint package at checkpoint==4.4.2 (both 2026-12-22).
- 2026-12-28 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api); the npm last-week endpoint re-read at 4,811,350 downloads for the week ending 2026-12-27 and the push refreshed to 2026-12-27 (repo-level), with 1.3.6 still the latest release and PyPI matching.
- 2026-12-29 - Volatile refresh: recorded the checkpointpostgres package line opening at checkpointpostgres==3.3.1 (2026-12-29).

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [Agno](../agno/index.md) - the Python platform alternative
- [Mastra](../mastra/index.md) - the TypeScript sibling framework
- [CrewAI](../crewai/index.md) - the assembly-speed alternative
- [LangChain](../../retrieval/langchain/index.md) - the parent project this runtime grew out of

## References

- https://api.github.com/repos/langchain-ai/langgraph - stars, forks, open issues, MIT license, and push date as of 2026-10-05
- https://docs.langchain.com/oss/python/langgraph/ - durable execution, streaming, human-in-the-loop, persistence, and the LangSmith references throughout
- https://api.github.com/repos/langchain-ai/langgraph/releases - release 1.2.14 (2026-10-06) and the cadence behind it
- https://api.npmjs.org/downloads/point/last-week/@langchain/langgraph - 3,795,517 downloads in the week ending 2026-10-11, after 4,552,953 the week ending 2026-10-04; re-fetched 2026-11-24 at 5,114,655 for the week ending 2026-11-22
- https://pypi.org/pypi/langgraph/json - PyPI version 1.2.15, re-fetched 2026-11-24 at 1.2.24
- https://news.ycombinator.com/item?id=43468435 - qodo's "We chose LangGraph to build our coding agent" at 83 points, the practitioner discussion
- https://www.langchain.com/pricing - LangSmith Developer, Plus, and Enterprise plans and the LangChain Standard Unit rates (rendered fetch, 2026-12-03)
