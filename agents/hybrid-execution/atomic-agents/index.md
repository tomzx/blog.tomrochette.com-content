---
title: Atomic Agents
created: 2026-10-07
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, hybrid-execution, structured-outputs, python-framework]
readability: 3
audience_notes: >
  Python engineers building agent pipelines on typed components, and anyone comparing the validate-and-retry family.
  Assumes you know Pydantic and have used Instructor or an equivalent.
---

Atomic Agents is the MIT Python framework that assembles agents, tools, and context providers as small schema-validated components, built directly on Instructor and Pydantic so every component's input and output is a declared schema with retry when validation fails.

**Atomic Agents is the framework-layer member of the validate-and-retry family: Instructor gives one call a typed contract, and Atomic Agents gives the whole pipeline one, which makes it the closest thing this category has to an opinionated reference architecture for the post-hoc side of the guarantee spectrum.**

## What it is

A pip-installable Python framework by Kenny Vaneetvelde and Eigenwise, MIT licensed, with Sphinx documentation, a cookbook, and an Atomic Assembler CLI that downloads community tools (6,283 stars as of 2026-10-15, pushed 2026-10-20).
Components are single-purpose and composable: an `AtomicAgent` is generic over its input and output schemas, chat history and context providers are injected, and providers arrive through Instructor's integrations (OpenAI, Anthropic, Groq, Gemini, Ollama for local models).
All control flow is plain Python, deliberately: no graphs, no runtime DSL, the framework's stated bet being that familiar software-engineering practice beats orchestration frameworks for most pipelines.
Example projects ship for RAG chatbots, web search, deep research, orchestration agents, and MCP, and a Reddit community (r/AtomicAgents) has grown around the framework.

## Status

Active: created 2024-06-03, 6,283 stars as of 2026-10-15, three releases on 2026-10-19 (v2.12.1, v2.13.0, and v2.13.1) followed by v2.14.0 on 2026-10-20, v2.15.0 on 2026-10-21, v2.16.0 on 2026-11-14, and v2.16.1 and v2.16.2 on 2026-11-17, v2.16.3 on 2026-12-20, and v2.17.0 on 2026-12-22, PyPI at 2.17.0, pushed 2026-12-31 (ten same-day commits: the docs-trained plugin skills checked on every pull request (#601), the Python 3.12 to 3.14 test matrix with refreshed locks (#599), every example running with its README command (#598), unknown-config and missing-model warnings (#596), component schemas on the class with shared types (#595), dict input acceptance (#594), and example, error-handling, and Instructor-mode fixes), as of 2026-12-31.
The 2.11.0 release added an optional OpenInference instrumentor (`atomic-agents[observability]`) that emits AGENT and TOOL spans for Arize Phoenix, and 2.12.0 hardened the MCP surface (tool pagination, schema-reference resolution, error-result propagation) alongside new Firecrawl Search and FXMacroData tools.
The 2026-10-19 train then un-pinned the foundation: 2.12.1 capped `mcp` below 2.0 so fresh installs can import the connector, 2.13.0 replaced the exact Instructor pin with `instructor>=1.17.0,<2` while documenting Instructor 1.17's changed `max_retries` counting (a value of 3 now permits three retries after the first attempt, so older budgets shrink by one), and 2.13.1 made two agent-config fields type-checker-friendly under Pyright and Pylance.
The 2026-10-20/21 train rebuilt the observability layer: v2.14.0 activates the framework through the standard `opentelemetry-instrument` launcher with both OpenTelemetry and Phoenix discovery entry points, and v2.15.0 moved tracing onto `opentelemetry-api` alone, emitting OpenTelemetry GenAI semantic-convention spans that any OTLP backend reads (a plain collector, Grafana Tempo, Sentry, Datadog, Honeycomb, PostHog, Jaeger, Arize Phoenix, Langfuse), so Phoenix and the OpenInference packages are no longer required, with one `chat {model}` CLIENT span per Instructor attempt carrying per-attempt and total token usage, the responding model, attempt count, and validation errors as events.
The 2026-11-14 v2.16.0 release moved the framework's defaults and hardened its edges: `AgentConfig.model` now defaults to `gpt-5.6-terra` (the old default `gpt-5-mini` sits on OpenAI's deprecation list with a 2026-12-11 shutdown, so an upgrade that never set a model switches the model underneath you), an agent's `mode` now comes from its Instructor client with a warning on explicit disagreement, `ChatHistory(max_messages=...)` rejects non-int and negative capacities and trims an oversize snapshot right after loading, media on `exclude=True` fields is no longer sent to the model, MCP endpoint URLs keep their query strings and pass through paths already ending in `/mcp` or `/sse` unchanged, and a failed Atomic Assembler clone or tool copy cleans up after itself so it can be retried.
The two 2026-11-17 point releases then patched the 2.15/2.16 window: v2.16.1 fixes a tracing privacy leak (with `hide_inputs` on and outputs visible, a failed tool call, agent run, or model attempt wrote the raw exception message and stack trace to the span's exception event, and a Pydantic validation error quotes the rejected input, so hidden tool arguments could land in traces recorded by 2.15.0 and 2.16.0), and v2.16.2 validates `max_context_tokens` as positive-or-None instead of silently trimming, makes `TokenCounter.count_text()` count the text alone (it used to wrap the text in a chat message, so budgets calibrated against the old numbers drop by that overhead), and stops MCP server arguments named `tool_name`, `resource_name`, or `prompt_name` from being overwritten by the routing fields.
Past v2.16.2 the default branch carries an unreleased batch that landed later on 2026-11-17 (an MCP fix preserving recursive schemas and explicit object data (#389), schema resolution through generic component subclasses (#348), dropping the user turn when an agent run fails (#481), and sub-day datetime shifts applied as elapsed time (#353), with PDF-reader, weather, and chat-history fixes merged the same afternoon) and a 2026-11-22 publication-process change keeping version bumps local behind a reviewed publication plan (#500), 24 commits ahead of the release tag with no release past v2.16.2.
A docs-and-plugin-fix batch landed 2026-12-17 (the basic-chatbot quickstart paths and a README table-of-contents sync, the plugin skill documenting which system-prompt sections can be omitted, and fixes for searxng result titles carrying empty metadata, weather coordinates rejected instead of geocoded, fractional seconds retained in human-readable datetime differences, and provider errors preserved with zero-capacity history, #493, #502, #503, #504, #505, #507, #511), taking the default branch 31 commits past the release tag with still no release past v2.16.2 (as of 2026-12-18). The 2026-12-20 v2.16.3 release then shipped that whole unreleased set, and the 2026-12-22 v2.17.0 release ships the same-day batch: AtomicDecision, a decision-model component joining the framework's surface (#544), an Instructor floor of 1.18 with Instructor 1.18's strict OpenAI JSON_SCHEMA documented (optional fields become required, free dictionaries raise, and `model_api_parameters={"strict": False}` restores the earlier format, #542), reasoning turned off for gpt-5.6-terra so agents work again (#545), and type checkers accepting async clients in AgentConfig (#546), with the release commit #547 the newest on the default branch.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Eigenwise/atomic-agents&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Eigenwise/atomic-agents&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Eigenwise/atomic-agents&type=date&legend=top-left" />
</picture>

Development is steady rather than explosive: a maintained 2.x line, documentation current with releases, and a maintainer-visible community.
Its Hacker News footprint is negligible, so adoption evidence is the star and PyPI record, not forum debate.

## Strengths

- Inherits Instructor's provider breadth and reask mechanics, so the typed contract works across 15-plus providers including local Ollama.
- The atomic-component discipline (single-purpose, schema-bounded, composable) is a maintainability argument the one-call libraries never make.
- Plain-Python control flow keeps the whole pipeline debuggable with ordinary tooling, and the docs treat that as the design center, not a limitation.
- Complete free tier: MIT, no service, no metering.

## Cautions

- The guarantee is post-hoc: validation catches a bad output after you have paid for it, with reask retries billing full calls, exactly the mechanism native strict mode makes unnecessary on single-vendor stacks.
- It is a thin layer over Instructor and Pydantic, so most of its value is structure and defaults, and a skeptical team can assemble the same structure itself.
- Community scale is modest next to LangChain-class frameworks, which shows in ecosystem tooling and third-party integrations.
- Bus factor concentrates on one lead maintainer.

## Pricing

Free and open source under MIT; there is no paid tier, so pricing does not apply.
Costs are your model tokens, plus full-call retries on validation failures.

## Compared to

- [Instructor](../instructor/index.md): the library underneath, one typed call at a time; add Atomic Agents when many such calls need to compose into one maintainable pipeline.
- [Outlines](../outlines/index.md): the decoding-time alternative that makes invalid output impossible to emit; choose it when the schema must be guaranteed rather than checked.
- [OpenAI Structured Outputs](../openai-structured-outputs/index.md): the native strict mode that makes both libraries unnecessary on a single-vendor stack.

## Bottom line

**Recommended for Python teams standardizing a multi-component agent pipeline on typed schemas across several providers, reading the framework as conventions and glue rather than magic.**
Not for anyone who can stay on one provider's native strict mode, and not for guarantees at sampling time, which this family's mechanism cannot give.

## Changes

- 2026-10-07 - Created.
- 2026-10-17 - Volatile re-verification after the 2026-10-15 pushes: recorded the same-day v2.11.0 (Arize Phoenix / OpenInference tracing, an observability extra with a new docs guide and example) and v2.12.0 (MCP hardening plus Firecrawl Search and FXMacroData tools) releases, PyPI now at 2.12.0, repository pushed 2026-10-15.
- 2026-10-20 - Volatile re-verification after the 2026-10-19/20 pushes: recorded the three same-day 2026-10-19 releases (v2.12.1 capping mcp below 2.0, v2.13.0 relaxing the Instructor pin to 1.17-plus with the max_retries counting change documented, v2.13.1's Pyright and Pylance fixes), PyPI now at 2.13.1, pushed 2026-10-20.
- 2026-10-22 - Volatile re-verification after the v2.14.0 (2026-10-20) and v2.15.0 (2026-10-21) releases: recorded the rebuilt observability layer, `opentelemetry-instrument` launcher activation and OpenTelemetry GenAI semantic-convention spans on `opentelemetry-api` alone readable by any OTLP backend, with Phoenix and the OpenInference packages no longer required and per-attempt usage carried on one CLIENT span per Instructor call; PyPI now at 2.15.0, pushed 2026-10-21.
- 2026-10-25 - Volatile re-verification after the 2026-10-24 pushes (no release since v2.15.0): generic agent subclasses now resolve their schemas (#328), Instructor callbacks pause when agent hooks are disabled (#327), the quickstart defaults to MiniMax M3.1 Flash, and the docs cover generic schema resolution and hook pausing; pushed date moved to 2026-10-24.
- 2026-10-30 - Volatile re-verification after the 2026-10-27 to 10-29 pushes (no release since v2.15.0): scalar enum and const constraints are preserved in MCP schemas (#300), an agent's mode is derived from its client with a mismatch warning (#293), and the quickstart's retired Anthropic and Groq model IDs were replaced (#331); pushed date moved to 2026-10-29.
- 2026-11-01 - Rotation re-verification: all five cited URLs re-fetched and live, the repository still pushed 2026-10-29 with no new commit or release, the release train still topping out at v2.15.0 (2026-10-21), PyPI still at 2.15.0, and the documentation site current at 2.15.0 with the OpenTelemetry observability guide live; nothing material moved.
- 2026-11-11 - Rotation re-verification: all five cited URLs re-fetched and live, the repository still pushed 2026-10-29 with no new commit or release, the release train still topping out at v2.15.0 (2026-10-21), PyPI still at 2.15.0, and the documentation site live; nothing material moved.
- 2026-11-13 - Volatile re-verification after the 2026-11-13 pushes (no release since v2.15.0): scraped Markdown content is preserved during whitespace cleanup (#343), legacy arXiv archive names survive version-suffix removal (#365), and the Wikipedia tool fetches the first result's full text (#366); pushed date moved to 2026-11-13.
- 2026-11-15 - Volatile re-verification at the v2.16.0 release (2026-11-14): the default `AgentConfig.model` moved to `gpt-5.6-terra` (the old default gpt-5-mini sits on OpenAI's deprecation list with a 2026-12-11 shutdown), an agent's mode comes from its Instructor client with a mismatch warning (#293), ChatHistory capacity validation tightened with oversize snapshots trimmed at load (#356), media on exclude=True fields no longer sent (#359), MCP endpoint URLs keep their query strings and pass through /mcp- or /sse-suffixed paths as given (#364), and failed Assembler clones and tool copies clean up for retry (#350); PyPI now at 2.16.0, pushed date moved to 2026-11-14.
- 2026-11-18 - Volatile re-verification at the 2026-11-17 point releases: v2.16.1 fixes a tracing privacy leak (failed calls wrote raw exception messages and stack traces into span events, and Pydantic validation errors quote the rejected input, so hidden tool arguments could reach traces recorded by 2.15.0 and 2.16.0), and v2.16.2 validates `max_context_tokens` as positive-or-None, makes `TokenCounter.count_text()` count text alone (token budgets calibrated earlier drop by the wrapping overhead), and stops MCP server arguments named `tool_name`, `resource_name`, or `prompt_name` from being overwritten; PyPI now at 2.16.2, pushed date moved to 2026-11-17.
- 2026-11-24 - Volatile re-verification after the 2026-11-22 push (no release past v2.16.2): recorded the unreleased default-branch batch that landed after the v2.16.2 publish on 2026-11-17 (an MCP fix preserving recursive schemas and explicit object data (#389), schema resolution through generic component subclasses (#348), dropping the user turn when an agent run fails (#481), and sub-day datetime shifts (#353)) and the 2026-11-22 publication-process change keeping version bumps local behind a reviewed publication plan (#500); pushed date moved to 2026-11-22.
- 2026-12-04 - Rotation re-verification: every cited URL re-fetched and live, the repository still pushed 2026-11-22 with no new commit or release, v2.16.2 (2026-11-17) still the latest release, PyPI and the documentation site both still at 2.16.2; nothing material moved.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and live, the repository still pushed 2026-11-22 with no new commit or release (the default branch head still the #500 publication-plan commit of 2026-11-22), v2.16.2 (2026-11-17) still the latest release, PyPI still at 2.16.2, and the documentation site serving the Atomic Assembler and Instructor-plus-Pydantic pages; nothing material moved.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live (the two api.github.com reference lines answered 403 to the unauthenticated batch and read through the authenticated API), the repository still pushed 2026-11-22 with the default branch head still the #500 publication-plan commit, v2.16.2 (2026-11-17) still the latest release and the PyPI version, MIT asserted.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched and live (the two api.github.com reference lines read through the authenticated API this run), the repository still pushed 2026-11-22 with the default branch head still the #500 publication-plan commit of 2026-11-22, v2.16.2 (2026-11-17) still the latest release and the PyPI version, and the documentation site serving; nothing material moved.
- 2026-12-18 - Volatile re-verification after the pushed-date move to 2026-12-17 (no release past v2.16.2, PyPI re-read at 2.16.2): a docs-and-plugin-fix batch on the default branch (quickstart paths, a README table-of-contents sync, the plugin skill's omittable system-prompt sections, and the searxng empty-metadata, weather invalid-coordinate, datetime fractional-seconds, and zero-capacity provider-error fixes), 31 commits past the release tag at this read.
- 2026-12-20 - Volatile re-verification at the v2.16.3 release (published 2026-12-20, PyPI now at 2.16.3): the release ships the whole batch the 2026-12-18 read held unreleased (the reviewed publication plan, the quickstart paths, the README table-of-contents sync, the plugin skill's omittable system-prompt sections, and the searxng, weather, datetime, and zero-capacity fixes) plus the pdf-reader's layout-preserving text extraction and embedded citation link targets, the weather city disambiguation with a country filter, the history nested-schema resolution restricted to classes, YouTube timestamp preservation with closed metadata transports, bounded webpage streams, plugin skills looking up context providers through the agent API (#484), unfinished streaming turns discarded (#508), the Atomic Forge's Datacircle tool (#413), and forge-tool tests in CI (#517); two commits sit unreleased past the release commit (the YouTube transcript tool's share, Shorts, embed, live, and scheme-less links, #521, and the FastAPI memory example's three session bugs, #522).
- 2026-12-23 - Volatile re-verification at the v2.17.0 release (published 2026-12-22, PyPI the same day, the documentation site re-read at 2.17.0): the release ships the whole unreleased set the 2026-12-20 read held (the YouTube link handling and the FastAPI memory fixes) plus the 2026-12-22 batch - AtomicDecision, a decision-model component joining the framework's surface (#544), the Instructor floor raised to 1.18 with strict OpenAI JSON_SCHEMA documented and the `model_api_parameters={"strict": False}` escape hatch (#542), reasoning turned off for gpt-5.6-terra so agents work again (#545), and async clients accepted in AgentConfig (#546) - with the release commit #547 the newest on the default branch.
- 2026-12-25 - Volatile re-verification after the pushed-date move to 2026-12-25 (no release past v2.17.0): four commits join the unreleased set past the v2.17.0 release commit #547, the inline object-schema field fix (#340), the datetime elapsed-time and missing-clock-time-offset fixes (#550, #531), and the wikipedia failed-query reporting (#538), four unreleased past the release commit at this read; fetched and re-cited.
- 2026-12-27 - Volatile re-verification after the pushed-date move to 2026-12-26 (no release past v2.17.0, PyPI re-read at 2.17.0): two commits join the unreleased set past the v2.17.0 release commit #547, untitled nested MCP objects named after their field (#558) and the Windows assembler's temporary clone deleted on failure (#553), six unreleased past the release commit at this read; fetched and re-cited.

- 2026-12-31 - Volatile re-verification after the pushed-date move to 2026-12-31 (no release past v2.17.0): ten same-day commits (docs-trained plugin skills checked on every pull request #601, the Python 3.12 to 3.14 test matrix with refreshed locks #599, every example running with its README command #598, component schemas on the class #595, and dict input acceptance #594 among them); pushed date moved to 2026-12-31.

## See also

- [Instructor](../instructor/index.md) - the validate-and-retry library this framework is built on
- [Outlines](../outlines/index.md) - the decoding-time counterpart in the same category
- [OpenAI Structured Outputs](../openai-structured-outputs/index.md) - the native feature that shrinks this family's niche
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/Eigenwise/atomic-agents - repository, MIT license, component model, and the Instructor-plus-Pydantic foundation (fetched 2026-10-22, re-fetched 2026-12-05 with the pushed date still 2026-11-22; re-fetched 2026-12-23 with the pushed date at 2026-12-22)
- https://api.github.com/repos/Eigenwise/atomic-agents - stars, created date, and push date for the as-of status (fetched 2026-10-22, re-fetched 2026-12-05; re-fetched 2026-12-23)
- https://eigenwise.github.io/atomic-agents/ - the framework documentation: schema-bounded components, provider integrations, the Atomic Assembler CLI, and example projects (fetched 200, 2026-10-17; re-fetched 2026-12-05, the site at 2.16.2; re-fetched 2026-12-23, the site at 2.17.0)
- https://pypi.org/pypi/atomic-agents/json - the published package, 2.17.0 since 2026-12-22 (fetched 2026-10-22 at 2.16.2; re-fetched 2026-12-05 and 2026-12-23; 2.16.3 published 2026-12-20)
- https://api.github.com/repos/Eigenwise/atomic-agents/releases - the v2.12.1 through v2.15.0 releases of 2026-10-19 to 10-21 and the release cadence (fetched 2026-10-22, re-fetched 2026-12-05 with v2.16.2 (2026-11-17) still the latest release, v2.16.1 and v2.16.2 published the same day; re-fetched 2026-12-23 with v2.17.0 (2026-12-22) the latest release, after v2.16.3 on 2026-12-20)
