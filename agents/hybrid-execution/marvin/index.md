---
title: Marvin
created: 2026-10-15
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, hybrid-execution, structured-outputs, pydantic, validation, agents]
readability: 3
audience_notes: >
  Python engineers who want typed values out of an LLM with the smallest possible API, and anyone comparing the validate-and-retry family.
  Assumes you know Pydantic and have used Instructor or an equivalent.
---

Marvin is Prefect's Apache-2.0 Python framework for producing structured outputs and building agentic workflows: four top-level functions (extract, cast, classify, generate) turn unstructured input into typed values, and a task-agent-thread layer ported from Prefect's archived ControlFlow project composes those calls into flows.

**Marvin is the validate-and-retry family's smallest API: Instructor gives one call a typed contract through a wrapped client, and Marvin gives the same post-hoc guarantee through four plain functions on Pydantic types, with an agentic layer attached that no other library member of this category ships.**

## What it is

A pip-installable Python framework by Prefect (the workflow-orchestration company), MIT of workflow tools rather than an AI vendor, Apache-2.0 licensed, currently at PyPI 3.3.2 (2026-12-01).
The structured-output half is the 2.x API kept at the package's top level: `marvin.extract` pulls native types from text, `marvin.cast` converts input into a TypedDict or Pydantic model, `marvin.classify` picks an enum label, and `marvin.generate` produces n typed objects from a description.
The agentic half arrived with 3.0, ported from ControlFlow, Prefect's separate agent framework whose repository is now archived: discrete `Task` objects describe objectives, `Agent`s (one per specialty) are assigned to them, and `Thread`s compose tasks into larger flows.
Under the model layer it is Pydantic AI all the way: the README states Marvin natively supports every model Pydantic AI supports, so the provider surface is that library's, OpenAI by default.

## Status

Active on a resumed train: 6,204 stars as of 2026-10-15, 437 forks and 179 open issues on the repository endpoint, which counts pull requests too, as of 2026-12-29, created 2023-03-10, pushed 2026-12-23 on branch activity with the default branch head still the 2026-12-10 turbopuffer dependency bump (#1481, one commit past the v3.3.2 release day's #1464) and v3.3.2 the latest release (GitHub API, as of 2026-12-29).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=PrefectHQ/marvin&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=PrefectHQ/marvin&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=PrefectHQ/marvin&type=date&legend=top-left" />
</picture>

The release train ran v3.2.5 through v3.2.7 between January 6 and March 4, 2026, went quiet for nearly eight months, and resumed on 2026-10-27 with three same-day releases (v3.2.8, v3.2.9, v3.2.10, PyPI at 3.2.10): the underlying commits support current AI dependencies without upper bounds, the current Qdrant memory APIs, and repair stale examples and the API-reference generation (#1408 through #1410), so the train's return is dependency and docs catch-up rather than new features.
v3.3.0 (2026-11-20) then made the resumed train's first platform release: Pydantic AI 2 is required (`pydantic-ai>=2.71`, the 1.x code paths removed), Python 3.11 or newer, the MCP surface moved to Pydantic AI 2's `MCPToolset` and FastMCP types with sanitized environments for stdio servers, and the locked dependencies refreshed (Prefect 3.9, fastmcp 4.2, mcp 2.3), with the release notes directing projects that cannot meet the requirements to stay on 3.2.10.
Two correctness releases followed, both on the agentic layer: v3.3.1 (2026-11-29) applies `MARVIN_AGENT_RETRIES` to the validation of typed agent results (ordinary tool calls and generic end-turn outputs keep their previous retry budgets, #1459), and v3.3.2 (2026-12-01) sends messages added through `Thread.add_system_message()` to the model, where earlier versions saved them but left them out of requests, with no storage migration and dependency requirements unchanged (#1464), so the four structured-output functions are untouched and the resumed train is now fixing the agent layer in place.
The project has twice rebuilt its identity: v1 launched on 2023-03-30 as "AI functions that use an LLM as a runtime" (a 127-point Show HN thread, still the project's largest forum footprint), v2.0 relaunched it as a multi-modal AI toolkit in January 2024 (a 20-point thread), and the 2024 ControlFlow spin-off was merged back in as the 3.0 agentic layer, with the repository description now reading "an ambient intelligence library".
I read the star count (6,204, the validate-and-retry family's second after Instructor) against that thin forum record (127 points is the ceiling across three launches) as a quietly used library rather than a debated one, and the March-to-October release gap, now closed by a one-day catch-up train, as the signal to keep watching.

## Strengths

- **The smallest usable API in this category's post-hoc family: four functions cover extraction, casting, classification, and generation with no client wrapping and no schema declaration ceremony, which is the whole pitch for scripts and notebooks.**
- Pydantic types are the contract in both directions (Pydantic AI beneath, Pydantic models as return values), so one type system runs from the model call to your validation.
- The task-agent-thread layer is the only agentic control flow a validate-and-retry library member carries, inherited from ControlFlow's design rather than invented for marketing.
- Complete free tier: Apache-2.0, no service, no metering, backed by a company whose main product (Prefect's orchestrator) does not depend on this library's monetization.

## Cautions

- **The guarantee is post-hoc, the same class as Instructor: a failed validation triggers a repair or a re-ask after you have paid for the call, and nothing constrains sampling, which native strict mode makes unnecessary on single-vendor stacks.**
- The library has twice rebuilt itself (2.0's toolkit rewrite, then the 3.0 ControlFlow merge), so code and tutorials from one era do not describe the next, and the current drift toward "ambient intelligence" positioning says the identity is not settled.
- The agentic layer duplicates what dedicated runtimes do better: the Instructor note's own advice points at Pydantic AI for agents, and Marvin sits on Pydantic AI anyway, so the middleman needs a justification per project.
- The release train's resumption was catch-up first (three same-day patch releases on 2026-10-27 after a near-eight-month gap) and is platform maintenance now (v3.3.0 on 2026-11-20 moves to Pydantic AI 2 with a Python 3.11 floor), not new capability, so the maintenance question is answered at the survival level only, and the forum footprint (127 points across three launches) gives no community pressure forcing either a faster train or a declared deprecation.

## Pricing

Pricing does not apply: the framework is Apache-2.0 and free, with no hosted service and no paid tier.
Costs are your model tokens, plus full-call retries on validation failures, the same bill every post-hoc member of this family pays.

## Compared to

- [Instructor](../instructor/index.md): the same validate-and-retry class with more surface (streaming, hooks, more providers); Marvin is the smaller API plus the agent layer, Instructor the extraction incumbent with the bigger ecosystem.
- [BAML](../baml/index.md): the same guarantee expressed as a language rather than a library; BAML carries validation in a compiler and toolchain, Marvin in an import.
- [Atomic Agents](../atomic-agents/index.md): the framework answer for pipelines of many typed calls; Marvin's tasks and threads cover some of the same ground from the opposite direction, tools first and structure second.

## Bottom line

**Recommended for Python engineers who want typed extraction, classification, or casting with the least ceremony, especially in scripts and notebooks already living on Pydantic.**
Not for decoding-time guarantees, not for production pipelines that need a maintained framework layer, and not for teams that cannot tolerate a library that has already rebuilt itself twice.
The disagreeable claim I will defend: Marvin's four-function API is the correct size for this category's job, and both Instructor's client wrapping and BAML's language are complexity added around the same post-hoc loop, which means the family's competition is over who admits the loop is small.

## Changes

- 2026-10-15 - Created from the entrant scan (the slavakurilyak/awesome-ai-agents structured-outputs section), admitted as the validate-and-retry family's AI-functions toolkit kind, with the twice-rebuilt history and the quiet 2026 release train recorded as the governing cautions.
- 2026-10-22 - Rotation re-verification: every cited URL re-fetched and holding (repository, README, PyPI at 3.2.7, the release train still ending at v3.2.7 of 2026-03-04, the project site, the archived ControlFlow, both HN threads at 127 and 20 points); nothing changed.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched and holding (repository still pushed 2026-09-23, README, PyPI at 3.2.7, the release train still ending at v3.2.7 of 2026-03-04, the project site redirecting to /welcome, the archived ControlFlow, both HN threads at 127 and 20 points); nothing changed.
- 2026-10-30 - Volatile re-verification after the 2026-10-27 push: the release train resumed with three same-day releases (v3.2.8, v3.2.9, v3.2.10, PyPI now 3.2.10) fixing current AI-dependency and Qdrant API drift and repairing stale examples and the API-reference generation (#1408 through #1410), the first release since v3.2.7 of 2026-03-04; the Status, caution, and What-it-is version figure updated, pushed date moved to 2026-10-27.
- 2026-11-05 - Rotation re-verification: every cited URL re-fetched and holding (repository pushed 2026-11-01 on branch activity with the default branch's newest commit still the 2026-10-27 Qdrant fix, README, PyPI at 3.2.10, the release train still ending at v3.2.10 of 2026-10-27, the project site redirecting to /welcome, the archived ControlFlow, both HN threads at 127 and 20 points); pushed date moved to 2026-11-01.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched and holding (repository still pushed 2026-11-01 with no new commit or release, README, PyPI at 3.2.10, the release train still ending at v3.2.10 of 2026-10-27, the project site redirecting to /welcome, the archived ControlFlow, both HN threads at 127 and 20 points); forks refreshed to 414 and open issues to 125; nothing else changed.
- 2026-11-20 - Volatile re-verification at the v3.3.0 release (2026-11-20, PyPI the same day): the resumed train's first platform release moves to Pydantic AI 2 (`pydantic-ai>=2.71`, the 1.x code paths removed) with a Python 3.11 floor, the MCP surface on `MCPToolset` and FastMCP types with sanitized stdio environments, and a locked-dependency refresh; forks re-read at 418 and open issues at 133, and the pushed date moved to 2026-11-20.
- 2026-12-02 - Rotation re-verification at the v3.3.2 release, every cited URL re-fetched and live (README, PyPI, the releases feed, the project site at /welcome, the archived ControlFlow, both HN threads at 127 and 20 points): v3.3.1 (2026-11-29) applies `MARVIN_AGENT_RETRIES` to the validation of typed agent results (#1459) and v3.3.2 (2026-12-01) sends `Thread.add_system_message()` messages to the model (#1464), the first two releases past the Pydantic AI 2 move and both agentic-layer fixes; forks re-read at 424 and open issues at 157, and the pushed date moved to 2026-12-01.
- 2026-12-04 - Rotation re-verification: every cited URL re-fetched and holding (repository still pushed 2026-12-01, v3.3.2 still the latest release, PyPI at 3.3.2, README, the project site at /welcome, the archived ControlFlow, both HN threads at 127 and 20 points); forks refreshed to 427 and open issues to 166 on the repository endpoint (76 issues by the search API); nothing else changed.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and holding (repository still pushed 2026-12-01, v3.3.2 still the latest release, PyPI at 3.3.2, the project site serving, ControlFlow still archived since its 2025-08-22 push, both launch threads at 127 and 20 points through the Firebase API); forks refreshed to 430 and open issues to 168 on the repository endpoint (76 issues by the search API); the README reference corrected to drop the ControlFlow lineage the README no longer carries.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and holding (the api.github.com releases line answered 403 to the unauthenticated batch and read through the authenticated API), the repository still pushed 2026-12-01 with the default branch head still the #1464 system-messages commit, v3.3.2 still the latest release, PyPI at 3.3.2, 430 forks and 169 open issues on the repository endpoint re-read, and issues-only up from 76 to 77.
- 2026-12-12 - Volatile re-verification after the pushed-date move to 2026-12-10: one default-branch commit past the v3.3.2 release-day head, a turbopuffer dependency bump to 3.2.2 (#1481, 2026-12-10), with v3.3.2 still the latest release; forks re-read at 433 and open issues at 170 on the repository endpoint, which counts pull requests too.
- 2026-12-16 - Volatile re-verification after the pushed-date move to 2026-12-15: branch activity, the default branch head still the 2026-12-10 turbopuffer bump (#1481), with v3.3.2 still the latest release; forks re-read at 434 and open issues at 171 on the repository endpoint, which counts pull requests too.
- 2026-12-23 - Rotation re-verification, every cited URL re-fetched and holding (repository, README, PyPI at 3.3.2, the releases feed still ending at v3.3.2 of 2026-12-01, the project site at /welcome, the archived ControlFlow, both HN threads at 127 and 20 points): the repository still pushed 2026-12-15 with no default-branch commit past the #1481 turbopuffer bump and no release past v3.3.2; forks re-read at 436 and open issues at 172 on the repository endpoint, which counts pull requests too; nothing else changed.
- 2026-12-29 - Rotation re-verification, every cited URL re-fetched and live (repository, README, PyPI at 3.3.2, the releases feed still ending at v3.3.2 of 2026-12-01, the project site at /welcome, the archived ControlFlow, both HN threads at 127 and 20 points): the repository pushed 2026-12-23 on branch activity with the default branch head still the #1481 turbopuffer bump and no release past v3.3.2; forks re-read at 437 and open issues at 179 on the repository endpoint, which counts pull requests too; nothing else changed.

## See also

- [Instructor](../instructor/index.md) - the extraction incumbent of the same post-hoc family
- [BAML](../baml/index.md) - the same guarantee class carried in a language instead of a library
- [Atomic Agents](../atomic-agents/index.md) - the framework layer for pipelines of typed calls
- [Guardrails](../guardrails/index.md) - the family's other composition layer, validator-hub kind
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/PrefectHQ/marvin - repository: Apache-2.0, created 2023-03-10, 6,204 stars, 434 forks, 171 open issues on the repository endpoint, pushed 2026-12-15 on branch activity with the default branch head still the 2026-12-10 turbopuffer bump (#1481) past the v3.3.2 release day's #1464 commit, described as "an ambient intelligence library" (GitHub API, as of 2026-12-23; 434 forks and 171 open issues on 2026-12-16, 433 and 170 on 2026-12-12, 430 and 168 on 2026-12-05; re-fetched 2026-12-29 with the pushed date at 2026-12-23 on branch activity, the head still #1481, 437 forks and 179 open issues)
- https://raw.githubusercontent.com/PrefectHQ/marvin/main/README.md - the four structured-output utilities (cast, extract, classify, and generate), the task-agent-thread layer, and the Pydantic AI model support (re-fetched 2026-12-05; the ControlFlow lineage this line once credited to the README is no longer in it, the archived parent staying on its own reference)
- https://pypi.org/pypi/marvin/json - the published package, 3.3.2 (3.3.1 published 2026-11-29 and 3.3.2 on 2026-12-01; fetched 2026-12-05)
- https://api.github.com/repos/PrefectHQ/marvin/releases - v3.2.5 through v3.2.7, 2026-01-06 through 2026-03-04, then v3.2.8 through v3.2.10 all published 2026-10-27, v3.3.0 published 2026-11-20, v3.3.1 on 2026-11-29, and v3.3.2 on 2026-12-01 (fetched 2026-12-04)
- https://askmarvin.ai/ - the project site (fetched 200, redirecting to /welcome, 2026-12-04; re-fetched 2026-12-05)
- https://github.com/prefecthq/controlflow - the archived parent of the 3.0 agentic layer: 1,387 stars, archived, last pushed 2025-08-22 (GitHub API, re-read 2026-12-05)
- https://news.ycombinator.com/item?id=35366838 - the 127-point launch thread (2023-03-30, fetched via the Algolia items API, re-read 2026-12-05 through the Firebase API), the project's largest forum footprint and its critical source
- https://news.ycombinator.com/item?id=39036670 - the 20-point Marvin 2.0 relaunch thread (2024-01-18, fetched via the Algolia items API, re-read 2026-12-05 through the Firebase API)
