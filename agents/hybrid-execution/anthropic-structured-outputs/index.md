---
title: Anthropic structured outputs
created: 2026-08-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, structured-outputs, anthropic, tool-calling, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers building extraction or agent tooling on Claude models through the Messages API.
  Assumes you know JSON Schema and have called the Anthropic API before.

---

Anthropic structured outputs is the Claude API feature that constrains responses and tool inputs to a JSON Schema via grammar-constrained decoding, split into JSON outputs (`output_config.format`) and strict tool use (`strict: true` on tools).

**Anthropic arrived more than a year after OpenAI (public beta November 2025, GA February 2026), and the gap still shows in the schema subset and complexity limits, but strict tool use targets the failure that hurts agents most: malformed tool arguments mid-loop.**

## What it is

Two independent halves of the Claude API from Anthropic that compose in one request: JSON outputs and strict tool use.
JSON outputs guarantee that Claude's text response matches a JSON Schema, and strict tool use validates tool names and inputs at sampling time, so an agent loop stops failing on malformed tool arguments.
Both run on Anthropic's hosted Claude API through its official SDKs, with nothing to install, as a proprietary feature of the paid platform.

## Status

**Active.**
The docs are the activity signal: the supported-model list last grew at the 2026-12-26 read, and the schema-rules page had replaced its published complexity numbers by the 2027-01-01 read.
GA since February 4, 2026.

## Strengths

- **Strict tool use guarantees type-correct function arguments every call**, removing the validate-and-retry machinery from the agent loop.
- Compiled grammars are cached server-side for 24 hours from last use, so repeated schemas skip first-request latency.
- The Python, TypeScript, Ruby, and PHP SDKs transform schemas that exceed the supported subset (dropping `minimum`, moving constraints into field descriptions), the Java, C#, and Go SDKs derive or accept schemas natively, and all of them still validate the full rule set client-side.
- Batch processing takes 50% off, same as the rest of the Batch API.

## Cautions

- **The schema subset is narrower than Pydantic users assume**: no recursive schemas, no numeric or string-length constraints, `minItems` only 0 or 1, regex without lookaround or backreferences, and `additionalProperties` must be false.
- Hard per-request limits: one explicit limit, 256 strict tools per request, with undocumented internal compiled-schema size limits behind it (a 400 "Schema is too complex for compilation" error) and a 180-second compilation timeout as the final limit; the per-number guidance the docs carried through 2026-12-26 (20 strict tools, 24 optional parameters, 16 union-typed parameters) is gone from the schema rules, and on Claude 5.5 and earlier models nullable properties count toward a per-model union-type limit documented on an earlier-models page.
- Enum capitalization is explicitly not guaranteed, so enum values differing only by case can silently collide.
- Requests carry an injected structured-outputs system prompt (billed like any other), and changing `output_config.format` invalidates the conversation's prompt cache.
- Refusals return HTTP 200 with `stop_reason: "refusal"` and non-schema output you must handle yourself, and the computer and browser toolsets reject `strict: true`.

## Pricing

**No feature surcharge, but the meter runs in the small print.**
You pay normal per-model token rates plus the injected prompt tokens; the tool-use docs quantify the tool-use system prompt alone at roughly 286 to 675 input tokens per request depending on model and `tool_choice` (for example 286 for Opus 5 and Opus 5.5 with `auto`, 675 for Opus 4.7) as of 2026-12-20.
Batch discounts structured output requests by 50%.

## Compared to

- OpenAI Structured Outputs: the older, broader implementation of the same idea; choose it when you need ecosystem maturity or a larger supported-model surface.
- Instructor: the library route (Pydantic validation plus re-ask retries over plain tool use), still useful for business rules and for Claude models without native support.
- Forced tool use via `tool_choice`: the zero-infrastructure fallback on older models, at the cost of retries when the model drifts off schema.

## Bottom line

**Recommended for Claude-based agents whose tool arguments must never fail to parse, which I consider the highest-value use of the feature.**
The disagreeable part: I think strict tool use matters more here than JSON outputs, because response formatting was always solvable with retries while a malformed call in the middle of an agent loop was not.
Not for schemas that lean on numeric constraints, recursion, or dozens of optional fields, where the grammar limits and complexity caps will fight you.

## Changes

- 2026-08-24 - Created in the Hybrid execution category seed.
- 2026-09-06 - Recorded the docs dropping the Microsoft Foundry limit and adding Google Cloud plus 7+ SDK surfaces.
- 2026-09-08 - Recorded the docs listing Opus 4.7/4.8 and Mythos Preview as supported.
- 2026-09-09 - Recorded the docs listing Mythos 5, 5.1, and Preview as supported.
- 2026-09-22 - Recorded the docs leading with Opus 5.5 and the supported list adding Opus 5.5, Opus 4.6, and Sonnet 4.6.
- 2026-09-29 - Recorded Sonnet 5.5 joining the supported-model list.
- 2026-10-08 - Recorded Haiku 5.5 joining the supported-model list (the list had held unchanged since 2026-09-29); the docs' supportedPlatforms and schema-subset text re-verified unchanged.
- 2026-10-18 - Rotation re-verification: all five cited URLs re-fetched (both platform.claude.com docs pages, the launch blog, the tool-use overview, and the Willison post), and the supported-model list held unchanged since 2026-10-11 with no new model families.
- 2026-10-24 - Rotation re-verification: all five cited URLs re-fetched and live, and the supported-model list re-read unchanged (Fable 5 and 5.1, Mythos 5, 5.1, and Preview, Opus 4.5 through 5.5, Sonnet 4.5 through 5.5, Haiku 4.5 and 5.5, across Claude API, Bedrock, Google Cloud, and Foundry); nothing else changed.
- 2026-10-30 - Rotation re-verification: all five cited URLs re-fetched and live, the supported-model list unchanged on both docs pages (the same seventeen models across Claude API, Bedrock, Google Cloud, and Foundry), the launch blog and Willison post holding, and the tool-use token table still reading 286 tokens for Opus 5 and 5.5 and 675 for Opus 4.7 with auto; nothing else changed.
- 2026-11-01 - Rotation re-verification: all five cited URLs re-fetched and live, both docs pages carrying the same seventeen-model supported list across Claude API, Bedrock, Google Cloud, and Foundry, the strict-tool-use page unchanged (computer and browser toolsets still rejecting strict: true, the PHI caching caveat intact), the launch blog and Willison post holding, and the token table still 286 for Opus 5 and 5.5 and 675 for Opus 4.7 with auto; nothing else changed.
- 2026-11-08 - Rotation re-verification: all five cited URLs re-fetched and live, the structured-outputs page still carrying the supported list with Haiku 5.5 the newest addition, the strict-tool-use page unchanged, the launch blog and Willison post holding, and the tool-use token table still reading 286 for Opus 5 and 5.5 and 675 for Opus 4.7 with auto; nothing else changed.
- 2026-11-15 - Rotation re-verification: all five cited URLs re-fetched and live, and the supported-model list grew from seventeen to nineteen with the fable-5-2 and mythos-5-2 point releases joining (the first movement since Haiku 5.5 on 2026-10-08); the docs' platform metadata now lists Claude Platform on AWS and splits Google Cloud into Anthropic-managed and Google-managed entries; the schema subset, complexity limits, enum-capitalization caveat, and the tool-use token table (286 for Opus 5 and 5.5, 675 for Opus 4.7, auto) all unchanged.
- 2026-12-09 - Rotation re-verification: all five cited URLs re-fetched and live, and the supported-model list dropped from nineteen to eighteen with the Mythos Preview tier gone from the page (its name and model-overview link both absent from the raw page read, the remaining names and slugs matching the 2026-11-15 composition, seventeen by overview link plus Sonnet 4.5 by text); the tool-use token table still reading 286 for Opus 5 and 5.5 and 675 for Opus 4.7 with auto.
- 2026-12-14 - Rotation re-verification: all five cited URLs re-fetched and live, the structured-outputs page read through its markdown endpoint with the supported-model list unchanged at eighteen (the table's seventeen slugs matching the 2026-12-09 composition, Sonnet 4.5 still text-only, no Mythos Preview tier), the tool-use overview's token table still reading 286 for Opus 5 and 5.5 and 675 for Opus 4.7 with auto, and the launch blog and Willison post holding; nothing else changed.
- 2026-12-20 - Rotation re-verification: all five cited URLs re-fetched and live, and the docs' supported-model metadata re-added the Mythos Preview slug (claude-mythos-preview), taking the markdown endpoint's list from seventeen slugs back to eighteen (nineteen models counting the still text-only Sonnet 4.5 row) and reversing the 2026-12-09 drop, while the rendered page still carries no Mythos Preview tier; the schema limitations and complexity limits now live on a schema-rules sub-page the main page links, the limits re-read unchanged there (no recursion, no numeric or string-length constraints, minItems only 0 or 1, restricted regex features, additionalProperties false, 20 strict tools, 24 optional parameters, 16 union-typed parameters, the 180-second grammar timeout); the tool-use token table still reading 286 for Opus 5 and 5.5 and 675 for Opus 4.7 with auto; the launch blog and Willison post holding.
- 2026-12-26 - Rotation re-verification: all six cited URLs re-fetched and live, and the supported-model list moved from nineteen models to twenty-one (the Opus 5.6 and Sonnet 5.6 point releases joining the metadata, twenty slugs against eighteen, the first movement since the 5.2 point releases joined between the 2026-11-08 and 2026-11-15 reads), with the examples now leading with Opus 5.6 and the tool-use token table gaining Opus 5.6 and Sonnet 5.6 rows at 285 tokens beside the 286-for-Opus-5-and-5.5 and 675-for-Opus-4.7 figures holding; the schema-rules sub-page's limits re-read unchanged, the rendered page still carrying no Mythos Preview tier and still naming Sonnet 4.5 only by text, and the launch blog and Willison post holding.
- 2027-01-01 - Rotation re-verification, all six cited URLs re-fetched and live, with one change the current docs forced: the schema-rules sub-page replaced its published complexity numbers with a single explicit limit of 256 strict tools per request plus undocumented internal compiled-schema size limits (the 400 "Schema is too complex for compilation" error) and the same 180-second compilation timeout, so the Cautions' 20-tools, 24-optional, and 16-union figures are corrected as no longer documented, while the JSON-schema subset itself re-read unchanged (no recursion, minItems only 0 or 1, additionalProperties false, regex without backreferences); the supported-model list unchanged at twenty-one models (the same twenty slugs, the rendered page still carrying no Mythos Preview tier and Sonnet 4.5 still text-only), the examples still leading with Opus 5.6, and the tool-use token table still reading 285 for the 5.6 rows, 286 for Opus 5 and 5.5, and 675 for Opus 4.7 with auto; the launch blog and Willison post holding.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the SDK helper enumeration and the pre-feature workaround history; the facts and the references that still ground claims are unchanged.

## See also

- [OpenAI Structured Outputs](../openai-structured-outputs/index.md) - the older vendor implementation this is measured against
- [Claude Code](../../harnesses/claude-code/index.md) - Anthropic's own harness, whose tool loop is the prime beneficiary of strict tool use
- [Model Context Protocol](../../protocols/mcp/index.md) - the tool ecosystem whose calls get schema guarantees
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where this sits under the harness layer

## References

- https://platform.claude.com/docs/en/build-with-claude/structured-outputs - primary docs: output_config.format, token costs, and failure modes
- https://platform.claude.com/docs/en/build-with-claude/structured-outputs/schema-rules - the JSON Schema subset (no recursion, minItems 0 or 1, additionalProperties false, restricted regex) and the complexity limits as read 2027-01-01: one explicit limit of 256 strict tools per request, undocumented compiled-schema size limits, and the 180-second compilation timeout
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use - strict tool use: grammar-constrained sampling guarantees and the PHI caching caveat
- https://claude.com/blog/structured-outputs-on-the-claude-developer-platform - launch timeline: beta Nov 2025, Haiku Dec 2025, GA Feb 2026 with more complex schemas
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview - tool_use round trip, tool_choice forcing, and the per-model tool-use system prompt token table (286 to 675 input tokens per request, as of 2026-12-20)
- https://simonwillison.net/2025/Nov/15/llm-anthropic-022/ - independent tooling support added within a day of the beta, and the tool-call workaround it replaced on older models
