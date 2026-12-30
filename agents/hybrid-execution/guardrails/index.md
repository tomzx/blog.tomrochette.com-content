---
title: Guardrails
created: 2026-10-13
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, structured-outputs, validation, guardrails, python]
readability: 3
audience_notes: >
  Engineers composing validation around LLM calls who need risk checks (PII, injection, toxicity) as much as schema conformance, and want to know who stands behind the framework they would import.
  Assumes you know Pydantic and what a validate-and-reask loop is.
---

Guardrails is an Apache-2.0 Python framework from Guardrails AI that wraps LLM calls in Input and Output Guards composed from installable validators, and generates schema-typed data through a validate-and-fix loop, the validator-hub member of this category's validate-and-retry family.

**Its distinct kind is the hub: 65 installable validators spanning PII, jailbreak and prompt-injection detection, toxicity, provenance, SQL, and format checks, each with its own on-fail action, which no other member of this category ships, and its 2026 is a study in platform risk, because the company joined Harvey in September after cutting off its hosted inference in August, and ended the year with the repository archived and its domain lapsed.**

## What it is

A `pip install guardrails-ai` framework, created 2023-01-29, whose two functions are risk guarding and structured generation: a `Guard` composes validators with per-validator `OnFailAction`s (exception, fix, reask, filter), and `Guard.for_pydantic(...)` turns a Pydantic class into a typed call served either by function calling or by a schema-in-prompt fallback.
It reaches other providers through a LiteLLM integration that remains a core dependency of the package (OpenAI, Anthropic, Azure, Gemini, Bedrock, and custom wrappers for anything else), though the documentation that listed the provider count was retired in November 2026 and the README no longer names the integration, so the breadth claim now rests on the codebase rather than a published page; a Flask-based Guardrails Server exposes composed guards over REST and an OpenAI-compatible path for callers who want the checks outside their process.
The validators are separate PyPI packages under the `guardrails-ai-*` name, installed directly since the July 2026 migration (the old `guardrails hub install` CLI and the hosted remote-inferencing service were retired with an August 25, 2026 cutoff).
It is made by Guardrails AI, the San Francisco company founded by Shreya Rajpal and Zayd Simjee, which Harvey announced it was acquiring on 2026-09-09.

## Status

Archived: GitHub flags the repository read-only as of the 2026-12-30 read, pushed 2026-12-29 with the default branch's newest commit still the August hub-retirement merge (06d0ff2, 2026-08-26), release v0.11.0 (2026-08-14) the latest on a train that ran v0.9.x through v0.11.0 across 2026, and 77,062 PyPI downloads of the core package in the last month as of 2026-12-30 (up from the 74,228 of 2026-12-28, itself down from the 77,130 of 2026-12-22, no release in between) (GitHub and PyPI APIs, as of 2026-12-30; the vendor's own claim of 250,000-plus monthly downloads counted the separate validator packages too).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=guardrails-ai/guardrails&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=guardrails-ai/guardrails&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=guardrails-ai/guardrails&type=date&legend=top-left" />
</picture>

The project's own sunset issue is the cautionary record: the hub-install pattern it promoted since 2024 was replaced by plain PyPI packages and the hosted inference service was cut off on 2026-08-25, a migration each downstream user had to perform.
The acquisition announcement (2026-09-09) moves co-founders and team into Harvey's product and engineering organization, with the framework's know-how pointed at Harvey's agent reliability work, and the shutdown then finished what the docs removal started: as of the 2026-12-30 re-fetch the whole guardrailsai.com domain is unresolvable (the hub, www, and docs hosts all NXDOMAIN; the docs had already left the web by the 2026-11-18 re-fetch, when www.guardrailsai.com/docs redirected to a 404 and docs.guardrailsai.com served a Snowglobe-and-blog marketing site), snowglobe.so had gone dark the same month, and the company's public footprint is now the archived GitHub repository, the PyPI packages, and the Snowglobe Connect SDK on PyPI, with the README the only published surface left and every vendor link inside it (docs badge, blog, hub pointers) dead with the domain.
The community footprint is thin for the framework's age: a 15-point 2024 TechCrunch story and a 2-point 2026 hub link on Hacker News, with no Show HN thread of its own that I could find, so adoption evidence is the PyPI and star record, not forum debate.

## Strengths

- **The validator catalog is the category's only packaged checking ecosystem: 65 validators (PII via Microsoft Presidio, jailbreak and prompt-injection detectors, toxicity, NLI provenance and hallucination checks, SQL, HTML, URL, and format rules) composed into guards with per-validator on-fail behavior (hub-enumerated as of 2026-10-13, the hub page gone with its domain on 2026-12-30, the validators surviving as plain `guardrails-ai-*` PyPI packages).**
- Many validators are deterministic or small-ML checks that run locally, so the common case adds no token bill beyond the reask loops you trigger.
- The OpenAI-compatible server mode puts the validation boundary in your infrastructure rather than your code, which neither Instructor nor BAML offers.
- LiteLLM keeps the guard layer's provider reach a code-level property (the package depends on it and ships an integration test), though the published provider list retired with the docs, so read the breadth as inherited plumbing rather than a documented surface.

## Cautions

- **The platform behind the framework changed three times in five months, each time by the vendor or its acquirer: hub install retired for plain pip packages and hosted inference cut off in August, the company acquired in September, and by the end of December the repository was archived and the guardrailsai.com domain lapsed, so the framework has no maintained home and adopting it is a fork decision.**
- The guarantee is post-hoc, the same class as Instructor: a confused model still gets paid for its failed attempts, and a validator cannot make an invalid token undrawn.
- Validator quality is self-curated, by the project's own framing (the hub applies inclusion rules only, without guarantees), so a PII or injection check is a starting point, not an audited control.
- The guarantee-mechanism spectrum in this category runs from decoding-time enforcement to no-generation architectures, and Guardrails sits at the loosest end of it.

## Pricing

Pricing does not apply: the framework and the validator packages are Apache-2.0 and free, the hosted remote-inferencing service was discontinued on 2026-08-25, and no listed prices exist for the company's remaining products (the pricing page 404s as of 2026-10-13; Harvey's commercial surface is its own products).

## Compared to

- [Instructor](../instructor/index.md): the same validate-and-reask class with a schema-first center; choose Instructor for typed extraction, Guardrails when the checks you need are risk validators someone already packaged.
- [Outlines](../outlines/index.md): the decoding-time counterpoint that makes invalid output impossible to emit, at the cost of running your own stack.
- NeMo Guardrails (NVIDIA): the conversational-systems neighbor, dialogue rails for chatbots rather than typed-output validation for code paths; the two projects' own joint post positions them as complementary.

## Bottom line

**Recommended for engineers whose binding requirement is risk validation (PII, injection, toxicity, provenance) around LLM calls on multiple providers, and who will read the post-acquisition maintenance signals before adopting.**
Not for decoding-time guarantees, and not as an audited safety control without your own evaluation of each validator.
The disagreeable claim I will defend: the validator-hub kind is the most durable layer of the validate-and-retry family, because risk checks are provider-independent and recomposed per product, yet it now belongs to a team building someone else's agent platform, and if Harvey's ownership stops the community flow, the successor that ages better is a plain Pydantic loop plus the specific validators you actually need.

## Changes

- 2026-10-13 - Created from the cross-category candidate resolution, admitted as the validate-and-retry family's validator-hub kind, with the July 2026 hub-to-PyPI migration, the August hosted-inference cutoff, and the September Harvey acquisition recorded as the governing cautions.
- 2026-10-18 - Rotation re-verification: every cited URL re-fetched and holding (hub, docs, LiteLLM guide, sunset issue 1560, the Harvey announcement, Snowglobe, the TechCrunch story, and the Algolia footprint with its 15-point and 2-point hits), the docs llms.txt pointer still 404s, PyPI holds 0.11.0 and 101,253 last-month downloads, the release train still tops out at v0.11.0 (2026-08-14), and no default-branch commit has landed since 2026-10-12.
- 2026-10-25 - Rotation re-verification, every cited URL re-fetched and holding (README, hub, docs, the LiteLLM guide, sunset issue 1560 still open, the Harvey announcement, Snowglobe now redirecting to guardrailsai.com/snowglobe, the TechCrunch story via the Algolia footprint at its 15 and 2 points), PyPI holding 0.11.0 and 101,253 last-month downloads, the release train still topping out at v0.11.0 (2026-08-14), the default branch's newest commit still the August hub-retirement merge, and the pushed date moved to 2026-10-25 on branch activity.
- 2026-10-30 - Volatile re-verification after the pushed-date move to 2026-10-29: the release train still tops out at v0.11.0 (2026-08-14) and no default-branch commit has landed since the August hub-retirement merge, so the push is branch activity; pushed date and as-of figures moved to 2026-10-29 and 2026-10-30.
- 2026-11-01 - Volatile re-verification after the pushed-date move to 2026-10-31: still branch activity, the default branch's newest commit remaining the August hub-retirement merge, with the release train still topping out at v0.11.0 (2026-08-14); pushed date and as-of figures moved to 2026-10-31 and 2026-11-01.
- 2026-11-05 - Volatile re-verification after the pushed-date move to 2026-11-05: still branch activity, the default branch's newest commit remaining the August hub-retirement merge (2026-08-26), with the release train still topping out at v0.11.0 (2026-08-14); pushed date and as-of figures moved to 2026-11-05.
- 2026-11-11 - Volatile re-verification after the pushed-date move to 2026-11-11: still branch activity, the default branch's newest commit remaining the August hub-retirement merge (2026-08-26), the release train still topping out at v0.11.0 (2026-08-14), and the core package's monthly PyPI figure re-read unchanged at 101,253; pushed date and as-of figures moved to 2026-11-11.
- 2026-11-18 - Rotation re-verification, every cited URL re-fetched: the repository still pushed 2026-10-05's merge on the default branch (2026-11-18 movement is branch activity) with v0.11.0 (2026-08-14) still the latest release, the hub, sunset issue 1560 (still open), the Harvey announcement, and Snowglobe all live, the Algolia footprint unchanged (the 15-point and 2-point hits), and the core package's monthly PyPI figure re-read at 118,908 (up from the 101,253 that had held, no release in between); the material finding is that the framework's documentation has been removed from the web entirely (www.guardrailsai.com/docs redirects to a 404, docs.guardrailsai.com now serves a Snowglobe-and-blog marketing site, the how-to-guides paths 404, and the README's Docs badge points at the dead URL), so the 100-plus-LiteLLM-provider claim, whose only published grounding was the retired docs page, is re-based on the codebase (litellm remains a core dependency with a shipped integration test) and the README no longer names it; pushed date and as-of figures moved to 2026-11-18.
- 2026-12-02 - Volatile re-verification after the pushed-date move to 2026-12-01: still branch activity with the default branch's newest commit the August hub-retirement merge, v0.11.0 still the latest release, and the core package's monthly PyPI figure re-read at 91,614 (down from 118,908, no release in between); the retired docs URL, still 404, marked as a kept dead source.
- 2026-12-09 - Volatile re-verification after the pushed-date move to 2026-12-08: still branch activity with the default branch's newest commit the August hub-retirement merge, v0.11.0 still the latest release, and the core package's monthly PyPI figure re-read at 79,227 (down from 91,614, no release in between); both preflight-flagged dead citations re-pointed, the acquisition announcement now grounded in Harvey's own blog post (the guardrailsai.com syndication, last read in full 2026-11-18, is dead, and its 2026-09-08 dating re-based to Harvey's 2026-09-09), and the Snowglobe citation moved to the Snowglobe Connect SDK on PyPI, the product surface that survives snowglobe.so going dark.

- 2026-12-14 - Rotation re-verification, every cited URL re-fetched and live: the repository's default branch head still the August hub-retirement merge (06d0ff2, 2026-08-26) with the 12-08 push branch activity and v0.11.0 (2026-08-14) still the latest release, the sunset issue 1560 still open, the hub and Harvey announcement live, the README re-read carrying its migration language and still without the LiteLLM name, and the core package's monthly PyPI figure re-read at 77,519 (down from 79,227, no release in between); pushed date and as-of figures moved to 2026-12-14.

- 2026-12-16 - Volatile re-verification after the pushed-date move to 2026-12-15: still branch activity with the default branch's newest commit the August hub-retirement merge, v0.11.0 (2026-08-14) still the latest release, and the core package's monthly PyPI figure re-read at 80,917 (up from 77,519, no release in between); pushed date and as-of figures moved to 2026-12-15 and 2026-12-16.
- 2026-12-22 - Rotation re-verification, every cited URL re-fetched and live (the retired docs URL still dead and kept): the repository unchanged (pushed 2026-12-15 with the default branch's newest commit still the August hub-retirement merge), v0.11.0 (2026-08-14) still the latest release, and the core package's monthly PyPI figure re-read at 77,130 (down from 80,917, no release in between).
- 2026-12-28 - Rotation re-verification, every cited URL re-fetched and live (the retired docs URL still dead and kept): the repository unchanged (pushed 2026-12-22 on branch activity with the default branch's newest commit still the August hub-retirement merge), v0.11.0 (2026-08-14) still the latest release, the hub page live with its validator enumeration re-confirmed but no page-stated total greppable on this read, so the 65-validator figure stays dated to its 2026-10-13 read, sunset issue 1560 still open, the Snowglobe Connect SDK still at 1.3.1, and the core package's monthly PyPI figure re-read at 74,228 (down from 77,130, no release in between).
- 2026-12-30 - Lifecycle record: GitHub now flags the repository archived (read 2026-12-30, pushed 2026-12-29 with the default branch's newest commit still the August hub-retirement merge and v0.11.0 (2026-08-14) still the latest release), and the whole guardrailsai.com domain is unresolvable (hub, www, and docs hosts all NXDOMAIN on the 2026-12-30 re-fetch), so the hub citation is retired (the 65-validator figure stays dated to its 2026-10-13 read) and the status moves from active-but-in-transition to archived with the maintenance question closed in the worst way; the core package's monthly PyPI figure re-read at 77,062 (up from 74,228, no release in between).

## See also

- [Instructor](../instructor/index.md) - the library member of the same validate-and-reask class, schema-first where Guardrails is risk-first
- [BAML](../baml/index.md) - the language-shaped repair parser, the other non-decoding guarantee in the family
- [Outlines](../outlines/index.md) - the decoding-time guarantee that removes the failure post-hoc validation only catches
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/guardrails-ai/guardrails - repository: Apache-2.0, created 2023-01-29, 7,524 stars at the 2026-12-28 read (baseline, never refreshed), now archived with pushed 2026-12-29 and the default branch's newest commit still the August hub-retirement merge 06d0ff2 (2026-08-26) (GitHub API, as of 2026-12-30)
- https://raw.githubusercontent.com/guardrails-ai/guardrails/main/README.md - the two functions, Guard and OnFailAction composition, the for_pydantic generation path, the Guardrails Server, and the July 2026 migration notice (re-fetched 2026-12-30; the README no longer names the LiteLLM integration and its vendor links, docs badge, blog, and hub pointers included, all dead with the domain)
- https://guardrailsai.com/hub - the Guardrails Hub: 65 validators with risk categories and infrastructure requirements (fetched 2026-10-13; re-fetched 200 on 2026-11-18; re-fetched 2026-12-28 with the validator enumeration live; the whole guardrailsai.com domain unresolvable, NXDOMAIN on apex, www, and docs hosts, on the 2026-12-30 re-fetch, so this citation is retired and the 65-validator figure stays dated to its first read) <!-- preflight-allow: https://guardrailsai.com/hub -->
- https://www.guardrailsai.com/docs - formerly the documentation introduction; as of the 2026-11-18 re-fetch it redirected to a 404 and docs.guardrailsai.com served a Snowglobe-and-blog marketing site, the framework's documentation having been removed from the web (the dead-source record for the docs citations this note retired; still 404 on 2026-12-02; the whole guardrailsai.com domain, apex and subdomains, unresolvable on the 2026-12-30 re-fetch) <!-- preflight-allow: https://www.guardrailsai.com/docs -->
- https://raw.githubusercontent.com/guardrails-ai/guardrails/main/pyproject.toml - the LiteLLM breadth's surviving grounding: `litellm>=1.82.5,<2.0.0` as a core dependency (fetched 2026-11-18), with the integration test at tests/integration_tests/test_litellm.py
- https://pypi.org/pypi/guardrails-ai/json - the published package, 0.11.0 (fetched 2026-10-13; re-fetched 2026-12-30, still 0.11.0)
- https://pypistats.org/api/packages/guardrails-ai/recent - 77,062 downloads of the core package in the last month (fetched 2026-12-30, up from the 74,228 read 2026-12-28, itself down from the 77,130 read 2026-12-22, no release in between)
- https://github.com/guardrails-ai/guardrails/releases - the 2026 release train, v0.9.x through v0.11.0 (2026-08-14 latest) (re-fetched via the releases API, 2026-12-30, unchanged)
- https://github.com/guardrails-ai/guardrails/issues/1560 - the project's own sunset notice: hub install retired, hosted remote inference cut off 2026-08-25, the critical source (re-fetched 2026-12-30, still open)
- https://www.harvey.ai/blog/guardrails-ai-joins-harvey - the acquisition announcement (2026-09-09): co-founders joining Harvey, the 250,000-plus monthly-download claim, investor list, Harvey's fourth acquisition of 2026 (fetched 2026-12-09; the original https://guardrailsai.com/blog/guardrails-ai-joins-harvey syndication, last read in full 2026-11-18, is dead and the citation moved here) <!-- preflight-allow: https://guardrailsai.com/blog/guardrails-ai-joins-harvey -->
- https://pypi.org/pypi/snowglobe/json - the Snowglobe Connect SDK, v1.3.1, authored by Guardrails AI: the public footprint that survives the snowglobe.so product domain, dead after its 2026-11-18 re-fetch (fetched 2026-12-09) <!-- preflight-allow: https://snowglobe.so -->
- https://hn.algolia.com/api/v1/search?query=%22guardrails-ai%22 - the thin-footprint record: no Show HN thread of its own found, a 2-point hub link (2026-07-31) the strongest direct hit (fetched 2026-10-13, re-fetched 2026-11-18 with the same 15-point and 2-point hits leading)
- https://techcrunch.com/2024/02/15/guardrails-ai-builds-hub-for-genai-model-mitigations/ - the 15-point 2024 press story behind the framework's largest forum footprint (fetched 2026-10-13 via the Algolia search API)
