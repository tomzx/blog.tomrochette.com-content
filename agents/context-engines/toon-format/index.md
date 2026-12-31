---
title: TOON
created: 2026-10-07
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, context-engines, serialization, token-optimization, specification]
readability: 3
audience_notes: >
  Engineers stuffing structured data into LLM prompts and paying per token of JSON punctuation.
  Assumes you know JSON and YAML well enough to compare encodings.
---

TOON (Token-Oriented Object Notation) is an MIT-licensed, spec-backed encoding of the JSON data model that replaces braces and repeated keys with indentation and CSV-style table rows, cutting the token cost of structured data handed to LLMs while staying lossless and human-readable.

**TOON is the packing convention for the structured slice of the context window: it changes nothing about which data enters the window, only how many tokens the same data costs, and its millions of npm downloads a month make it the most-adopted encoding standard this category holds.**

## What it is

A format specification (version 4.4, 2026-10-08) maintained in its own repository by Johann Schopplich, with the TypeScript reference implementation at `@toon-format/toon` and community ports across languages (25,494 stars, pushed 2026-10-09, as of 2026-10-13).
The design combines YAML's indentation for nested objects with CSV-style tabular rows for arrays of uniform objects: each array declares its length and field list once, then one row per item, with a single active delimiter (comma, tab, or pipe) and strings quoted only when required.
The sweet spot is uniform data, the same fields across many items, where it approaches CSV compactness while keeping structure explicit; the spec itself concedes that deeply nested or non-uniform data can be cheaper as plain JSON.
The intended use is a translation layer: keep JSON in code, encode to TOON at the prompt boundary, decode back from the model's output.

## Status

Active and widely adopted: created 2025-10-22, 25,494 stars, spec at v4.4, 13,390,851 npm downloads in the trailing month to 2026-12-30, one zero day in the window.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=toon-format/toon&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=toon-format/toon&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=toon-format/toon&type=date&legend=top-left" />
</picture>

The launch discussion reached 178 points and 58 comments on Hacker News in October 2025, where the standing objections were set: YAML already exists, and models fine-tuned on JSON might lose accuracy on a format absent from their training data.
A third-party test comparing TOON against JSON and CSV on tabular data came out of that thread, and the spec continues to revise (4.1 to 4.4 across 2026), so the format is stable-but-moving by its own description.

## Strengths

- The token savings on uniform arrays are mechanical and measurable, and the format stays lossless, so it drops into an existing JSON pipeline as a prompt-boundary codec.
- Explicit array lengths and per-row field elision make structure easy for models to validate, which is the argument against just using CSV.
- A specification with conformance requirements and multiple independent implementations, not a single library's output format.
- Adoption at the millions-of-downloads-a-month level means tooling and precedent exist when something goes wrong.

## Cautions

- Accuracy effects are unresolved: TOON is not in most models' training distributions, and the strongest community objection since launch is that JSON-heavy fine-tuning may make models measurably worse at reading it on long contexts.
- The win inverts on nested or non-uniform data, so blind encoding can cost tokens rather than save them.
- A young spec (first release late 2025, three revisions in 2026) that carries churn risk for anything storing TOON long-term.
- Round-tripping adds a decode step and a failure mode at exactly the boundary where you are trying to save money.

## Pricing

Free and open standard under MIT; there is no paid tier, so pricing does not apply.

## Compared to

- [rtk](../rtk/index.md): the compressor for unstructured tool output; TOON is the compressor for structured data you serialize yourself, and the two do not overlap.
- [Repomix](../repomix/index.md): packs a whole repository into one file; TOON packs one JSON document into fewer tokens, and both are offline and deterministic.
- [MCP](../../protocols/mcp/index.md): the transport that moves the data; TOON is independent of how the data arrives and can encode an MCP tool's payload at the prompt boundary.

## Bottom line

**Recommended for any pipeline that embeds large uniform JSON (tables, lists, logs of records) into prompts, measuring tokens before and after on your own model and data, since the format's own docs treat the benchmark case as narrow.**
Not for deeply nested or heterogeneous payloads, and not yet for contexts where an unproven accuracy effect on your model is unacceptable.

## Changes

- 2026-10-07 - Created.
- 2026-10-09 - Recorded the specification moving to v4.4 (published 2026-10-08) and refreshed the volatile numbers (25,478 stars, 1,658,827 weekly npm downloads, window 2026-10-01 to 2026-10-07).
- 2026-10-19 - Corrected the SPEC.md reference annotation to the v4.4 version the note already records; full re-verification, every cited URL re-fetched and intact.
- 2026-10-25 - Replaced the weekly npm-window adoption claim with the trailing-month figure (6,723,407 to 2026-10-22) per the trailing-month ruling on npm weekly windows; the stars figure keeps its 2026-10-13 as-of date.
- 2026-10-31 - Full rotation re-verification: every cited URL re-fetched and intact; the spec still at v4.4 and the trailing-month npm figure refreshed (7,808,677 to 2026-10-29); the stars figure keeps its 2026-10-13 as-of date.
- 2026-11-08 - Full rotation re-verification: every cited URL re-fetched and intact (repository, spec, npm downloads, and the launch thread); the spec still at v4.4, the trailing-month npm figure refreshed (9,756,384 to 2026-11-08), and the 2026-11-01 main activity resolved as CI-workflow chores with no spec or implementation change; the stars figure keeps its 2026-10-13 as-of date.
- 2026-11-15 - Full rotation re-verification: every cited URL re-fetched and intact (repository, spec, npm downloads, and the launch thread); the spec still at v4.4, the trailing-month npm figure refreshed (10,704,601 to 2026-11-15, four zero days), and the 2026-11-11 main activity resolved as editor-config chores with no spec or implementation change; the stars figure keeps its 2026-10-13 as-of date.
- 2026-11-20 - Full rotation re-verification: every cited URL re-fetched and intact (repository, spec, npm downloads, and the launch thread); the spec still at v4.4, the trailing-month npm figure refreshed (11,301,241 to 2026-11-20, three zero days), and the stars figure keeps its 2026-10-13 as-of date.
- 2026-11-29 - Full rotation re-verification: every cited URL re-fetched and intact (repository, spec, npm downloads, and the launch thread); the spec still at v4.4, the main activity since the last check resolved as docs plus one validation fix rejecting an indentSize below 1 (#372) with no spec change, the trailing-month npm figure refreshed (11,414,733 to 2026-11-29, one zero day), and the stars figure keeps its 2026-10-13 as-of date.
- 2026-12-10 - Full rotation re-verification: every cited URL re-fetched and intact (repository, spec, npm downloads, and the launch thread); the spec still at v4.4, the main activity since the last check resolved as CI-workflow and formatting chores (a pnpm setup bump and the Oxfmt reformat sweeping the Vue files) with no spec or implementation change, the trailing-month npm figure refreshed (11,824,507 to 2026-12-10, two zero days), and the stars figure keeps its 2026-10-13 as-of date.
- 2026-12-13 - Full rotation re-verification: every cited URL re-fetched and intact (repository, spec, npm downloads, and the launch thread); the spec still at v4.4 dated 2026-10-08, no main-branch commit since the 2026-12-10 check, and the trailing-month npm figure refreshed (12,337,444 to 2026-12-12, no zero day); the stars figure keeps its 2026-10-13 as-of date.
- 2026-12-16 - The 2026-12-14 push resolved as a docs chore (the Wrangler config moved to wrangler.jsonc), non-material with no spec or implementation change; the trailing-month npm figure refreshed (12,247,863 summed 2026-11-16 to 2026-12-16, two zero days, recorded beside the 12,337,444 read for 2026-11-13 to 2026-12-12 as the registry's revised count); the stars figure keeps its 2026-10-13 as-of date.
- 2026-12-20 - Full rotation re-verification: every cited URL re-fetched and intact (repository, spec, npm downloads, and the launch thread); the spec still at v4.4, no main-branch commit since the 2026-12-14 push, and the trailing-month npm figure refreshed (12,833,422 summed 2026-11-20 to 2026-12-20, one zero day, the running day reading zero until aggregation); the stars figure keeps its 2026-10-13 as-of date.
- 2026-12-27 - Full rotation re-verification: every cited URL re-fetched and intact (repository, spec, npm downloads, and the launch thread); the spec still at v4.4 dated 2026-10-08, the 2026-12-26 push resolved as a favicon-size chore (a 48px size added, no spec or implementation change), and the trailing-month npm figure refreshed (13,028,379 summed 2026-11-27 to 2026-12-27, one zero day, the running day, recorded beside the 13,152,809 read for the prior window); the stars figure keeps its 2026-10-13 as-of date.
- 2026-12-31 - Full rotation re-verification: every cited URL re-fetched and intact (repository, spec, npm downloads, and the launch thread); the spec still at v4.4 dated 2026-10-08, the 2026-12-28 push resolved as docs and social chores (the weather example's token estimates updated to the current CLI output and the social comparison images rendered from code) with no spec or implementation change, and the trailing-month npm figure refreshed (13,390,851 summed 2026-11-30 to 2026-12-30, one zero day, beside the 13,190,633 read for the prior window); the stars figure keeps its 2026-10-13 as-of date.

## See also

- [rtk](../rtk/index.md) - the unstructured-output counterpart in the same token-bill fight
- [Repomix](../repomix/index.md) - the other deterministic packer in this category
- [Context Engines Feature Matrix](../context-engines-feature-matrix/index.md) - the category comparison this note joins
- [llms.txt](../../protocols/llms-txt/index.md) - the other convention that optimizes what models read, from the sites side

## References

- https://github.com/toon-format/toon - repository, MIT license, README design rationale, and the benchmark framing (fetched 200, 2026-10-07)
- https://api.github.com/repos/toon-format/toon - stars, created date, and push date for the as-of status (fetched 200, 2026-10-07)
- https://raw.githubusercontent.com/toon-format/spec/HEAD/SPEC.md - the v4.4 specification: syntax, canonical number formatting, delimiter scoping, strict-mode validation, and conformance requirements (fetched 200, 2026-10-19)
- https://api.npmjs.org/downloads/range/2026-11-29:2026-12-29/@toon-format/toon - 13,190,633 downloads summed for 2026-11-29 to 2026-12-29, one zero day in the window (fetched 2026-12-29)
- https://api.npmjs.org/downloads/range/2026-11-30:2026-12-30/@toon-format/toon - 13,390,851 downloads summed for 2026-11-30 to 2026-12-30, one zero day in the window (fetched 2026-12-31)
- https://api.npmjs.org/downloads/range/2026-11-27:2026-12-27/@toon-format/toon - 13,028,379 downloads summed for 2026-11-27 to 2026-12-27, one zero day in the window (fetched 2026-12-27)
- https://api.npmjs.org/downloads/range/2026-11-13:2026-12-12/@toon-format/toon - 12,337,444 downloads summed for 2026-11-13 to 2026-12-12, no zero day in the window (fetched 2026-12-13)
- https://api.npmjs.org/downloads/range/2026-11-16:2026-12-16/@toon-format/toon - 12,247,863 downloads summed for 2026-11-16 to 2026-12-16, two zero days in the window (fetched 2026-12-16)
- https://api.npmjs.org/downloads/range/2026-11-20:2026-12-20/@toon-format/toon - 12,833,422 downloads summed for 2026-11-20 to 2026-12-20, one zero day in the window (fetched 2026-12-20)
- https://hn.algolia.com/api/v1/items/45715632 - the 178-point launch thread with the YAML and training-data-accuracy objections (fetched 200, 2026-10-07)
