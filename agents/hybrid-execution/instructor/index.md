---
title: Instructor
created: 2026-08-24
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.4, llm=glm-5.3-flash, structured-outputs, pydantic, validation]
readability: 3
audience_notes: >
  Python engineers who want typed, validated LLM outputs across multiple providers.
  Assumes working knowledge of Pydantic and of at least one provider API.

---

Instructor is an MIT-licensed Python library (with TypeScript, Go, Ruby, Elixir, and Rust ports) that returns Pydantic objects from LLM calls and re-asks the model when validation fails.

**Its core loop, validate-then-reask with the error fed back to the model, remains the portable way to enforce rules no vendor schema constraint can express, even after native structured outputs absorbed the baseline JSON-validity problem.**

## What it is

**A thin patch over provider SDKs, not a framework.**
You wrap a client with `instructor.from_provider("openai/gpt-4o")`, pass `response_model=SomePydanticModel`, and get a typed instance back, with the same interface covering 15+ providers including Anthropic, Gemini, Ollama, vLLM, and LiteLLM.
Failed Pydantic validations trigger automatic retries (default `max_retries=3`) that send the validation error back to the model.
It also streams partial objects, iterates lists, exposes hooks for logging and monitoring, and was created by Jason Liu; it now lives under the 567-labs organization.

## Status

**Active and mainstream.**
The repository shows about 14.0k stars and 1,672 commits as of 2026-10-15, and PyPI shows release 1.18.0 uploaded 2026-11-26, following 1.17.0 on September 9 and 1.16.0 on August 27, in a cadence of monthly-plus releases stretching back to 2023; the pushed date has moved to 2026-12-29 on branch activity, where the default branch's newest commit is still the 2026-11-26 documentation pass (search metadata and clarified Python guides, #3130) past the release (GitHub API, as of 2026-12-30).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=567-labs/instructor&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=567-labs/instructor&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=567-labs/instructor&type=date&legend=top-left" />
</picture>

The README claims 3M+ monthly downloads and use inside OpenAI, Google, Microsoft, and AWS teams; PyPI counters with roughly 9.1M downloads over the last month as of 2026-12-30 (9,085,704, up from the 8,963,841 of 2026-12-28, which eased from the 10,047,750 of 2026-12-13, which eased from the 10,357,846 of 2026-12-12, which rose from the 10,065,926 of 2026-12-07, which eased from the 10,446,910 of 2026-12-05 and the 10,525,607 of 2026-12-04 with no release in between, no trend read; the 2026-12-04 figure had risen from the 10,415,422 of 2026-11-29 with no release in between either; the 2026-11-29 figure had risen from the 10,353,022 of 2026-11-20 with the 1.18.0 release in between; the window had risen from the 9,726,757 of 2026-11-15 after easing from the 9,829,816 of 2026-11-14 following the flat 8,516,567 stretch that followed the steep September slide from roughly 22M), so the README claim remains conservative.
OpenAI publicly credited Instructor as inspiration for its native SDK structured-output helpers at the August 2024 Structured Outputs launch, and the project's own README now steers agent use cases to PydanticAI, the Pydantic team's agent runtime.
The 1.18 line, consolidated on the main branch since 2026-10-10 and released as 1.18.0 on 2026-11-26, adds OpenAI Decisions support under shared provider contracts, extending the validate-and-retry layer to the vendor's bounded-decision endpoint alongside the structured-output surfaces; the release also lists a cache mapping-key collision fix, token-budget policy separated from retry execution, provider modules owning their SDK construction and request configuration, a fix to custom-policy retry terminal hooks with HTTP attempts counted, Responses wire contracts and a reproducible offline performance baseline in the tests, and the 1.17.1 streaming and GenAI documentation consolidation.

## Strengths

- **Validation beyond the schema**: field validators encode business rules (age must be positive, hours in 0.5 increments) that grammar constraints cannot express.
- One `response_model` interface across hosted and local providers, which matters when you switch models or run Ollama.
- Reasking with the error message fixes semantic problems (wrong field meaning), not just syntax.
- Small enough to read and debug, which is exactly how its README positions it against LangChain and LlamaIndex.

## Cautions

- **Every retry is a full model call**, so latency and token cost scale with failure count; constrained decoding beats it for pure schema compliance.
- On OpenAI and Anthropic the library's value shrank once those APIs enforced schemas natively; it is now chiefly the cross-provider and business-rules layer.
- Adoption numbers are vendor marketing until independently verified.
- The maintainers themselves recommending PydanticAI for agents signals the scope ceiling they see for this library.

## Pricing

MIT-licensed and free.
You pay only the underlying provider's token costs, including any retry calls.

## Compared to

- Native OpenAI or Anthropic structured outputs: enforce schema at decoding time with no retries; choose them first for pure schema compliance on those providers.
- Outlines: constrained decoding for models you serve yourself, guaranteeing at generation instead of validating afterward.
- PydanticAI: the maintainer-recommended escalation when extraction grows into agents with tools, evals, and observability.

## Bottom line

**Recommended as the default extraction layer for multi-provider Python code, and as the only layer when your constraints are semantic rather than structural.**
The disagreeable part: I think most single-provider Instructor deployments written after 2025 are incidental complexity, and the minimal correct design is native structured outputs plus a thin Pydantic validation step.
Not for teams that need agents, evals, or hard latency budgets.

## Changes

- 2026-08-24 - Created among the seed notes of the Hybrid execution category.
- 2026-09-16 - Refreshed the monthly PyPI download count from roughly 22.3M to roughly 21.2M.
- 2026-09-18 - Refreshed the monthly PyPI download count from roughly 21.2M to roughly 20.3M.
- 2026-09-20 - Refreshed the monthly PyPI download count from roughly 20.3M to roughly 16.7M.
- 2026-09-22 - Refreshed the monthly PyPI download count from roughly 14.2M to roughly 10.0M, continuing the decline.
- 2026-09-25 - Refreshed the monthly PyPI download count from roughly 10.0M to roughly 8.4M, continuing the decline.
- 2026-10-02 - Revised the download-trend claim: monthly PyPI downloads read roughly 8.4M for a second consecutive check, flat against September 25, so the steep September decline has paused.
- 2026-10-07 - Added the 567-labs/instructor star history chart to the Status section.
- 2026-10-17 - Volatile re-verification after the 2026-10-14 push: recorded the unreleased 1.18 line adding OpenAI Decisions support under shared provider contracts (consolidated on main 2026-10-10, release 1.17.0 still latest); monthly PyPI downloads re-read at roughly 8.5M, flat.
- 2026-10-24 - Volatile re-verification after the 2026-10-20 release-engineering push (the 1.18 line's correctness and docs fixes): monthly PyPI downloads re-read at 8,516,567, flat for a third consecutive check.
- 2026-10-30 - Rotation re-verification: all five cited URLs re-fetched and live (the repository pushed 2026-10-26 on branch activity with the default branch's newest commit still the 2026-10-20 release-engineering merge), PyPI still at 1.17.0 with the docs' PydanticAI steering unchanged, and monthly PyPI downloads re-read at 8,516,567, flat for a fourth consecutive check; nothing else changed.
- 2026-11-01 - Rotation re-verification: all five cited URLs re-fetched and live, the repository still pushed 2026-10-26 with no new commit or release, PyPI still at 1.17.0 (September 9, 2026) with 1.16.0 behind it, the docs' PydanticAI steering statement and from_provider interface unchanged, and the native strict-mode guide holding; nothing material moved.
- 2026-11-05 - Volatile re-verification after the 2026-11-03 push: the default branch gained three fixes on the unreleased 1.18 line (Bedrock caller tool choice preserved in tool modes, raw response logging made opt-in with disk caches ignored, legacy responses restored in the cache for envelope field names), pushed date moved to 2026-11-03, PyPI still at 1.17.0, and monthly downloads re-read at 8,516,567, flat for a fifth consecutive check.
- 2026-11-07 - Volatile re-verification after the 2026-11-06 push: the default branch gained unreleased 1.18-line work (OpenAI Decisions docs on SDK usage and version availability, Decisions support extended to native OpenAI clients and inputs, a registry-decorator test isolation fix), pushed date moved to 2026-11-06, PyPI still at 1.17.0, and monthly downloads re-read at 8,516,567, flat for a sixth consecutive check.
- 2026-11-11 - Volatile re-verification after the pushed_at move to 2026-11-10: branch activity, the default branch's newest commits still the 2026-11-06 unreleased 1.18-line work, PyPI still at 1.17.0, and monthly downloads re-read at 8,516,567, flat for a seventh consecutive check.
- 2026-11-13 - Volatile re-verification after the pushed_at move to 2026-11-12: branch activity, the default branch's newest commits still the 2026-11-06 unreleased 1.18-line work, PyPI still at 1.17.0, and monthly downloads re-read at 9,807,511, the rolling window up from the 8,516,567 that had held flat for seven checks (no release in between, no trend read).
- 2026-11-14 - Volatile re-verification after the pushed_at move to 2026-11-14: the default branch gained two unreleased 1.18-line OpenAI performance commits (a strict-schema copying speedup and sync partials yielded as chunks arrive), PyPI still at 1.17.0, and monthly downloads re-read at 9,829,816, the second consecutive rise with no release in between (no trend read).
- 2026-11-15 - Volatile re-verification after the pushed_at move to 2026-11-15: the default branch gained the unreleased 1.18 line's community batch (CLI, batch, token limits, provider, and DSL fixes, #3056), PyPI still at 1.17.0, and monthly downloads re-read at 9,726,757 (fetched 2026-11-15, the rolling window easing from 9,829,816 with no release in between, no trend read).
- 2026-11-20 - Volatile re-verification after the pushed_at move to 2026-11-19: the default branch gained the unreleased 1.18 line's 2026-11-18 work (a partial-streaming optimization and the native-model migration to Luna and Haiku, #3041), PyPI still at 1.17.0, and monthly downloads re-read at 10,353,022, the rolling window rising again with no release in between (no trend read).
- 2026-11-29 - Volatile re-verification at the release: 1.18.0 shipped 2026-11-26 (GitHub release and PyPI), carrying the unreleased line this note tracked (OpenAI Decisions support under shared provider contracts, the 2026-11-03 and 11-06 fixes, the 11-15 community batch, and the 11-18 streaming and native-model work) plus a cache mapping-key collision fix, token-budget policy separated from retry execution, provider modules owning their SDK construction and request configuration, a custom-policy retry terminal-hook fix with HTTP attempts counted, and Responses wire contracts and an offline performance baseline in the tests; the default branch's newest commit is the 2026-11-26 documentation pass (#3130); monthly downloads re-read at 10,415,422; pushed date moved to 2026-11-27.
- 2026-12-02 - Rotation re-verification, every cited URL re-fetched and live: 1.18.0 still the latest release with the default branch head still the 2026-11-26 documentation pass (#3130); pushed date moved to 2026-11-30 on branch activity.
- 2026-12-04 - Rotation re-verification, every cited URL re-fetched and live: 1.18.0 still the latest release with the default branch head still the 2026-11-26 documentation pass (#3130), the README's PydanticAI steering and the docs' from_provider interface unchanged, and monthly downloads re-read at 10,525,607 (from 10,415,422 on 2026-11-29, no release in between, no trend read); pushed date moved to 2026-12-03 on branch activity.
- 2026-12-05 - Rotation re-verification, every cited URL re-fetched and live: 1.18.0 (published 2026-11-26) still the latest release and PyPI version, the repository pushed 2026-12-03 on branch activity with no new default-branch commit past the 2026-11-26 documentation pass, the docs, the Willison record, and the OpenAI guide holding, the README still steering agent use cases to PydanticAI and claiming 3M+ monthly downloads, and the monthly download figure re-read at 10,446,910 (easing from 10,525,607 on 2026-12-04 with no release in between).
- 2026-12-07 - Rotation re-verification, every cited URL re-fetched and live: 1.18.0 (published 2026-11-26) still the latest release and PyPI version, the default branch head still the 2026-11-26 documentation pass (pushed 2026-12-03 on branch activity), the README still claiming 3M+ monthly downloads and steering agent use cases to PydanticAI, and the monthly download figure re-read at 10,065,926 (easing from 10,446,910 on 2026-12-05 with no release in between).
- 2026-12-12 - Volatile re-verification after the pushed-date move to 2026-12-12: branch activity with the default branch's newest commit still the 2026-11-26 documentation pass (#3130), 1.18.0 still the latest release, and the monthly download figure re-read at 10,357,846 (rising from 10,065,926 with no release in between, no trend read).

- 2026-12-14 - Volatile re-verification after the pushed-date move to 2026-12-13: branch activity with the default branch's newest commit still the 2026-11-26 documentation pass (#3130), 1.18.0 still the latest release and PyPI version, and the monthly download figure re-read at 10,047,750 (easing from 10,357,846 with no release in between, no trend read).
- 2026-12-18 - Drift pass at the rotation handoff (the slice was already re-verified 2026-12-14): the pushed date moved to 2026-12-14 on branch activity with the default branch's newest commit still the 2026-11-26 documentation pass (#3130), 1.18.0 still the latest release and PyPI version.
- 2026-12-23 - Volatile re-verification after the pushed-date move to 2026-12-22: branch activity with no default-branch commit past the 2026-11-26 documentation pass (#3130), 1.18.0 still the latest release and the PyPI version.
- 2026-12-28 - Rotation re-verification, every cited URL re-fetched and live: pushed 2026-12-22 on branch activity with no default-branch commit past the 2026-11-26 documentation pass (#3130), 1.18.0 still the latest release and the PyPI version, the monthly download figure re-read at 8,963,841 (easing from 10,047,750 with no release in between, no trend read), and the docs landing's example-model lead re-grepped reading gpt-6-luna on this read (the What-it-is `from_provider` example illustrative and unchanged).
- 2026-12-30 - Volatile re-verification after the pushed-date move to 2026-12-29: branch activity with no default-branch commit past the 2026-11-26 documentation pass (#3130), 1.18.0 still the latest release and the PyPI version, and the monthly download figure re-read at 9,085,704 (up from the 8,963,841 of 2026-12-28, no release in between, no trend read).

## See also

- [OpenAI Structured Outputs](../openai-structured-outputs/index.md) - the native feature that absorbed much of Instructor's original job
- [Anthropic structured outputs](../anthropic-structured-outputs/index.md) - the other native constraint layer Instructor sits above
- [LangChain](../../retrieval/langchain/index.md) - the framework alternative Instructor explicitly positions against
- [LlamaIndex](../../retrieval/llamaindex/index.md) - the other major framework with its own structured output tooling

## References

- https://github.com/567-labs/instructor - repo: stars, license, retry and streaming features, PydanticAI positioning (as of 2026-10-15; re-fetched 2026-12-12 with pushed_at 2026-12-12 on branch activity and the default branch's newest commit still the 2026-11-26 documentation pass past the v1.18.0 release; re-fetched 2026-12-23 with pushed_at 2026-12-22 on branch activity and the default-branch head unchanged, still the 2026-11-26 documentation pass (#3130) past the v1.18.0 release; re-fetched 2026-12-28 unchanged)
- https://github.com/567-labs/instructor/releases/tag/v1.18.0 - the 1.18.0 release record (2026-11-26): the cache, retry, provider-module, and test changes listed in Status (fetched 2026-11-29; re-fetched 2026-12-05)
- https://python.useinstructor.com/ - official docs: from_provider interface, reasking, hooks, provider list (fetched 200, 2026-10-15; re-fetched 2026-12-05, the from_provider interface and the reasking pages serving, with the PydanticAI steering statement re-read the same day in the README, which steers agent use cases to PydanticAI; re-fetched 2026-12-28, the landing's example-model lead reading gpt-6-luna on this read)
- https://pypi.org/project/instructor/ - release cadence (1.18.0 uploaded 2026-11-26, the latest as of 2026-12-05, after 1.17.0 on 2026-09-09 and 1.16.0 on 2026-08-27)
- https://pypistats.org/api/packages/instructor/recent - the monthly download figure (8,963,841 as of 2026-12-28, easing from the 10,047,750 of 12-13 with no release in between; fetched 2026-12-28; 10,047,750 on 2026-12-13, 10,357,846 on 2026-12-12)
- https://simonwillison.net/2024/Aug/6/openai-structured-outputs/ - independent record that OpenAI credited Instructor as inspiration for its SDK helpers (fetched 200, 2026-10-15; re-fetched 2026-12-05)
- https://platform.openai.com/docs/guides/structured-outputs - the native strict mode that changed Instructor's niche (fetched 200, 2026-10-15; re-fetched 2026-12-05)
