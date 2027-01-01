---
title: OpenAI Structured Outputs
created: 2026-08-24
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, structured-outputs, openai, json-schema]
readability: 3
audience_notes: >
  Engineers who call OpenAI models from code and need guaranteed JSON for tools or pipelines.
  Assumes familiarity with the Responses or Chat Completions API and basic JSON Schema.

---

OpenAI Structured Outputs is an API capability that guarantees model responses adhere to a JSON Schema you supply, enforced by constraining decoding rather than by prompting.

**It is the strongest output guarantee available from a major vendor: schema adherence is enforced at generation time, so the classic parse-validate-retry loop collapses into a single call for anything your schema can express.**

## What it is

**Two API surfaces expose the same constraint mechanism.**
You can pass `text.format` with `type: json_schema` and `strict: true` on the Responses API (or `response_format` on Chat Completions) to structure the model's reply, or you can set `strict: true` on function and tool definitions to guarantee tool-call arguments match their schemas.
The SDKs wrap both with typed parse helpers (Pydantic for Python, Zod for TypeScript, Sorbet `T::Struct` for the Ruby SDK), so `client.responses.parse()` returns a typed, parsed object directly.
The feature shipped in August 2024 with gpt-4o-2024-08-06 and later models; the older JSON mode (`json_object`) only guarantees valid JSON, not schema adherence, and the docs recommend Structured Outputs over it wherever possible.

## Status

**Active, and effectively the default way to get JSON out of OpenAI.**
It works across the Responses, Chat Completions, Assistants, Fine-tuning, and Batch APIs, and current guide examples target the gpt-6.3-astra family, which OpenAI now recommends as the starting point for new projects.
At DevDay on 2026-09-29 OpenAI also announced a Decisions API in limited preview: a bounded-question endpoint built on a GPT-6 Luna variant, reported at about 150 ms per decision, for classification, routing, and agent next-step selection, which is the vendor's answer to the System One wave this category tracks.
Independent tooling built on it (SDK parse helpers, LLM schema layers) has been standard in the ecosystem since late 2024.

## Strengths

- **Generation-time enforcement**: invalid tokens are masked, so schema violations become structurally impossible instead of merely unlikely.
- Safety refusals surface in a dedicated `refusal` field, making them programmatically detectable instead of a broken parse.
- First-party SDK parsing helpers mean Pydantic or Zod types flow end to end with no hand-written schema JSON.
- Function calling gets the same guarantee, so tool arguments and response bodies are covered by one mechanism.

## Cautions

- **Strict mode accepts only a subset of JSON Schema**: objects must set `additionalProperties: false`, and every key must be listed in `required`, so truly optional fields need nullable-union workarounds.
- The first request with a new schema pays preprocessing latency while OpenAI compiles it into a grammar (per OpenAI staff comments at launch).
- The same staff described the failure mode as rarer but worse: a confused model can loop emitting technically valid output until `max_tokens`, and you pay for every token of it.
- Output keys follow schema ordering, which surprises engineers who expect JSON's unordered keys.

## Pricing

**No separate line item for the feature.**
Requests bill at the chosen model's token rates; for example gpt-6-luna lists at $0.10/1M input and $0.50/1M output (standard tier, short context), figures unchanged since 2026-09-26, with the pricing page now splitting its columns into short and long context (long context $0.20/$0.75 on the standard tier, first seen 2026-12-26).
Batch API use cuts those rates by 50% for offline extraction jobs.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Model token rates | Baseline: no feature surcharge; requests bill at model rates (gpt-5.6-luna $0.20/$1.20 per 1M input/output, standard tier), Batch API at half price. | [OpenAI pricing docs](https://platform.openai.com/docs/pricing) |
| 2026-09-26 | Model token rates | Example model refreshed: gpt-5.6-luna is gone from the pricing page and gpt-6-luna now lists $0.10/$0.50 per 1M input/output (standard tier); no feature surcharge and the Batch discount are unchanged. | [OpenAI pricing docs](https://platform.openai.com/docs/pricing) |
| 2026-12-26 | Model token rates (gpt-6-luna) | The pricing page split its rate columns into short and long context: the short-context figures hold ($0.10/$0.50 standard, $0.20/$1.00 fast, $0.05/$0.25 batch) and long-context prices appeared beside them ($0.20/$0.75 standard, $0.40/$1.50 fast, $0.10/$0.375 batch); the introduction date is not established, so the row is dated to the first read. | [OpenAI pricing docs](https://developers.openai.com/api/docs/pricing) |

## Compared to

- Anthropic structured outputs: the same constrained-decoding idea, but only GA since February 2026 with a narrower schema subset; OpenAI's surface is older and more battle-tested.
- Instructor: a library that adds Pydantic validation and retries across many providers; on OpenAI it now layers business-rule validation on top of the native guarantee rather than replacing it.
- vLLM structured outputs: the equivalent guarantee for models you serve yourself, with xgrammar or guidance backends.

## Bottom line

**Recommended as the default for any OpenAI-backed pipeline that consumes JSON; I would not run schema-critical extraction through prompts plus hope in 2026.**
The disagreeable part: I think the schema subset restrictions are a feature rather than a limitation, because they force schemas a grammar can enforce cheaply, and most "optional field" pain is schema design debt.
Not for schemas that genuinely need numeric ranges, pervasive optional keys, or recursion, where client-side validation plus retries still wins.

## Changes

- 2026-08-24 - Created in the Hybrid execution category seed.
- 2026-09-07 - Updated the status note as the docs began leading their examples with gpt-5.6 plus gpt-6-astra.
- 2026-09-12 - Revised the examples claim again, with the docs now leading with gpt-6-astra.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-26 - The pricing example moved from gpt-5.6-luna, delisted from the pricing page, to gpt-6-luna at $0.10/$0.50 per 1M input/output (standard tier); the no-surcharge rule and the Batch discount are unchanged.
- 2026-10-06 - Recorded the DevDay 2026 Decisions API announcement (2026-09-29, limited preview, GPT-6 Luna variant, about 150 ms per decision), the vendor's entry into the bounded-decision space; pricing example re-verified unchanged on the pricing page.
- 2026-10-17 - Full re-verification: all six references re-fetched and live; noted the guide's new Ruby SDK Sorbet schema helper, canonicalized the Anthropic docs reference to platform.claude.com, and re-verified the gpt-6-luna pricing example unchanged at $0.10/$0.50 (Batch still half price).
- 2026-10-22 - Rotation re-verification: all six references re-fetched and live, the gpt-6-luna pricing example re-read unchanged at $0.10/$0.50 standard with Batch at half price; no claims changed.
- 2026-10-27 - Rotation re-verification: all six references re-fetched and live, the guide still leading with gpt-6-astra and carrying the Ruby Sorbet helper, the pricing example re-read unchanged at $0.10/$0.50 standard with Batch at half price; no claims changed.
- 2026-11-01 - Rotation re-verification: all six references re-fetched and live, the guide still leading with gpt-6-astra and carrying the Ruby Sorbet helper, the pricing page re-read with gpt-6-luna unchanged at $0.10/$0.50 standard and $0.05/$0.25 Batch, and the DevDay report and Willison post holding; no claims changed.
- 2026-11-11 - Rotation re-verification: all six references re-fetched and live, the guide still leading with gpt-6-astra and carrying the Ruby Sorbet helper, the pricing example re-read unchanged at $0.10/$0.50 standard and $0.05/$0.25 Batch, and the DevDay report and Willison post holding; the cookbook and pricing references canonicalized after their hosts moved (cookbook.openai.com now 301-redirects to developers.openai.com/cookbook, platform.openai.com/docs/pricing to developers.openai.com/api/docs/pricing, both landing on the same content).
- 2026-11-15 - Rotation re-verification: all six references re-fetched and live, the guide still leading with gpt-6-astra and carrying the Ruby Sorbet helper, the pricing page re-read with gpt-6-luna unchanged at $0.10/$0.50 standard (Batch at half price; the table now also carries Fast and Ultrafast tier rows for the same model), and the cookbook, DevDay report, and Willison post holding; no claims changed.
- 2026-12-09 - Rotation re-verification: all six references re-fetched and live, the guide still carrying gpt-6-astra (raw-page grep), the pricing page re-read with gpt-6-luna unchanged at $0.10/$0.50 standard and $0.05/$0.25 Batch (read from the page's embedded price arrays), and the DevDay report and Willison post holding; no claims changed.
- 2026-12-14 - Rotation re-verification: all six references re-fetched and live, the guide still leading with gpt-6-astra (raw-page grep, six hits), the pricing page re-read with gpt-6-luna unchanged at $0.10/$0.50 standard and $0.05/$0.25 Batch (the Fast tier row reading $0.20/$1.00), and the DevDay report and Willison post holding; no claims changed.
- 2026-12-20 - Rotation re-verification: all six references re-fetched and live, the guide still leading with gpt-6-astra (six hits), the pricing page re-read with gpt-6-luna unchanged at $0.10/$0.50 standard and $0.05/$0.25 Batch (the Fast tier row still $0.20/$1.00, read from the page's embedded price arrays), and the cookbook, DevDay report, and Willison post holding; no claims changed.
- 2026-12-26 - Rotation re-verification: all six references re-fetched and live, and the guide's lead example moved from gpt-6-astra to gpt-6.3-astra (the first lead change since 2026-09-12), while the pricing page split its columns into short and long context with the gpt-6-luna short figures unchanged at $0.10/$0.50 standard, $0.20/$1.00 fast, and $0.05/$0.25 batch (long context now $0.20/$0.75 standard, recorded in Price history); the cookbook, DevDay report, and Willison post holding.
- 2027-01-01 - Rotation re-verification: all six references re-fetched and live, the guide still leading with gpt-6.3-astra, the pricing page re-read with gpt-6-luna unchanged across all three tiers (standard $0.10/$0.50 short and $0.20/$0.75 long, fast $0.20/$1.00 and $0.40/$1.50, batch $0.05/$0.25 and $0.10/$0.375, read from the rendered tier tables), and the cookbook, DevDay report, and Willison post holding; no claims changed.

## See also

- [Anthropic structured outputs](../anthropic-structured-outputs/index.md) - the other major vendor's constrained-decoding take, and where it lags
- [Instructor](../instructor/index.md) - the library route when you need validation beyond what the schema subset expresses
- [Model Context Protocol](../../protocols/mcp/index.md) - the tool ecosystem whose calls this guarantee protects
- [LangChain](../../retrieval/langchain/index.md) - the framework layer that wraps this feature alongside its own output parsers
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where structured outputs sit under the harness layer

## References

- https://developers.openai.com/api/docs/guides/structured-outputs - primary guide: strict mode, text.format vs function calling, JSON mode comparison, model support (canonical after the platform.openai.com move; verified 200 on 2026-11-11, re-fetched 2026-12-20, still leading with gpt-6-astra; re-fetched 2026-12-26, now leading with gpt-6.3-astra; re-fetched 2027-01-01, still leading with gpt-6.3-astra)
- https://developers.openai.com/cookbook/examples/structured_outputs_intro - official cookbook: refusal handling and the Pydantic parse helper (canonical after the cookbook.openai.com move, 301 to this path, fetched 200 2026-11-11, re-fetched 2026-12-20)
- https://developers.openai.com/api/docs/pricing - per-model token rates, no structured-outputs surcharge, batch discounts (canonical after platform.openai.com/docs/pricing moved here by 301; fetched 200 2026-11-11, re-fetched 2026-12-20, gpt-6-luna example re-verified unchanged at $0.10/$0.50 with Batch at half price; re-read 2026-12-26 with the columns split into short and long context, the short figures unchanged; re-read 2027-01-01 from the rendered tier tables, all three tiers' figures unchanged)
- https://the-decoder.com/openai-expands-codex-and-its-api-at-devday-with-security-scans-a-decisions-api-and-ultrafast/ - the DevDay 2026 report grounding the Decisions API announcement line (fetched 2026-10-06, re-fetched 200 2026-11-11)
- https://simonwillison.net/2024/Aug/6/openai-structured-outputs/ - independent launch analysis with schema-subset limits and OpenAI staff quotes on latency and loop failures (fetched 200, 2026-11-11)
- https://platform.claude.com/docs/en/build-with-claude/structured-outputs - cross-vendor comparison point for mechanism and schema limits (canonical after the docs.claude.com move; fetched 200, 2026-11-11)
