---
title: Outlines
created: 2026-08-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.4, structured-outputs, constrained-decoding, open-source, llm=glm-5.3-flash, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers running open-weight models locally or behind their own serving stack who need guaranteed structured output.
  Assumes familiarity with token-level generation and one inference backend (transformers, vLLM, llama.cpp).

---

Outlines is an Apache-2.0 Python library that guarantees LLM outputs follow a type, JSON Schema, regex, or context-free grammar by masking logits during generation instead of validating afterward.

**It proved constrained decoding could be practical (the finite-state-machine-over-vocabulary idea dates to its 2023 paper), but the serving-engine fast lane has since been taken by XGrammar and llguidance, leaving Outlines the role of portable front-end and abstraction layer.**

## What it is

**You specify the output type, not a prompt discipline.**
A call like `model(prompt, output_type)` accepts a Python `Literal`, `int`, a Pydantic model, a regex, or an EBNF grammar, and Outlines compiles it into a logit mask that makes invalid tokens unsampleable.
It connects to transformers, llama.cpp, MLX-LM, vLLM (online and offline), SGLang, TGI, and Ollama, plus the OpenAI, Anthropic, and Gemini APIs, and its API reference now lists pluggable generation backends: outlines-core, llguidance, and xgrammar.
It began at Normal Computing (Brandon Willard and Remi Louf) and is maintained by .txt (dottxt), which sells the Dottxt API and commercially licensed libraries on top of the same research.

## Status

**Active.**
Pushed 2026-12-01 on branch activity.
Changes still landing, the latest #2106 (2026-11-25).
Latest release 1.3.3.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=dottxt-ai/outlines&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=dottxt-ai/outlines&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=dottxt-ai/outlines&type=date&legend=top-left" />
</picture>

## Strengths

- **One type-driven API across local, self-hosted, and hosted models**, which no single vendor feature matches.
- Coverage beyond JSON: regex and full CFGs handle SQL, code fragments, and recursive structures that vendor schema subsets reject.
- Compilation happens once per schema, so steady-state overhead is microseconds rather than retry round trips.
- The 2023 paper's indexing formulation is the foundation the entire constrained-decoding wave builds on, including the vendor implementations.

## Cautions

- **It is no longer the performance frontier**: XGrammar-2 shipped in May 2026 and powers defaults in vLLM, SGLang, and TensorRT-LLM, and vLLM deprecated the guided API Outlines rode in on.
- The benchmarks against it are vendor-run; treat the multiples as directional rather than gospel.
- Hard constraints fix structure, not truth: a schema-valid extraction can still be wrong, and constrained decoding has its own rare loop-until-`max_tokens` failure mode, as OpenAI staff described for their equivalent feature.
- The .txt commercial layer means the best-supported path is drifting toward the paid Dottxt API and enterprise libraries.

## Pricing

Apache-2.0 and free.
The adjacent money is .txt's: the Dottxt API (early access) and enterprise libraries sell the same guarantees without the self-hosting, as of 2026-09-02.

## Compared to

- XGrammar: the C++-core engine that vLLM, SGLang, and TensorRT-LLM default to; choose it (or llguidance) inside a serving engine when throughput matters.
- Instructor: validation and retries above any API; choose it when you cannot touch the serving stack or need semantic validation.
- Vendor structured outputs (OpenAI, Anthropic): the same guarantee as a platform feature; choose them when you are on those APIs anyway.

## Bottom line

**Recommended as the portability layer for type-constrained generation across mixed local and hosted models, and for anything regex- or grammar-based that vendor JSON subsets cannot express.**
The disagreeable part: I would not build a new high-throughput serving stack on Outlines' own engine in 2026; its durable value is the API and the original idea, and the engines have moved on.
Not for teams that only ever call OpenAI or Anthropic and never serve their own models.

## Changes

- 2026-08-24 - Created in the Hybrid execution category seed.
- 2026-10-07 - Added the dottxt-ai/outlines star history chart to the Status section.
- 2026-10-17 - Full re-verification: all seven references re-fetched and live; repository unchanged (last pushed 2026-09-21), the pluggable-backends claim (outlines-core, llguidance, xgrammar) re-confirmed in the backends feature doc, and the vLLM backend naming and guided_* removal re-confirmed in its current docs.
- 2026-10-24 - Full re-verification on rotation: all seven references re-fetched and live, repository unchanged (last pushed 2026-09-21), the backends feature doc re-confirmed naming outlines-core, llguidance, and xgrammar, and the vLLM docs re-confirmed naming xgrammar and guidance; nothing else changed.
- 2026-10-30 - Rotation re-verification: all seven references re-fetched and live, repository unchanged (last pushed 2026-09-21), and the vLLM docs re-confirmed unchanged (xgrammar and guidance the named backends, the guided_* removal note intact, Outlines mentioned only for Rust-style regex compatibility); nothing else changed.
- 2026-11-05 - Rotation re-verification: all seven references re-fetched and live (the vLLM docs URL now 302-redirects to its extensionless path, 200, with xgrammar and guidance still the named backends and the guided_* removal note intact), repository unchanged (last pushed 2026-09-21); nothing else changed.
- 2026-11-11 - Rotation re-verification: all seven references re-fetched and live (the vLLM docs URL now lands directly on its extensionless path, 200, with xgrammar and guidance still the named backends and the guided_* removal note intact, Outlines still named only for Rust-style regex compatibility), repository unchanged (last pushed 2026-09-21); nothing else changed.
- 2026-11-15 - Rotation re-verification: all seven references re-fetched and live (the repository still pushed 2026-09-21, the backends feature doc still naming outlines-core, llguidance, and xgrammar, the vLLM docs unchanged on its extensionless path, the XGrammar repository active with the May 2026 XGrammar-2 release record intact); nothing else changed.
- 2026-12-02 - Volatile re-verification after the pushed-date move to 2026-12-01: branch activity only, the default branch head still the 2026-11-25 README commit linking the live Tool-call Index (#2106) and 1.3.3 still the latest release.
- 2026-12-10 - Rotation re-verification: all seven references re-fetched and live, repository unchanged (pushed 2026-12-01, 1.3.3 still the latest release), the pluggable-backends claim re-confirmed on the docs' API reference at api_reference/backends/ (outlines_core, llguidance, and xgrammar), and the vLLM docs unchanged (xgrammar and guidance the named backends, the guided_* removal warning intact); nothing else changed.
- 2026-12-16 - Rotation re-verification: all seven references re-fetched and live, repository unchanged (pushed 2026-12-01, the main-branch head still the 2026-11-25 Tool-call Index link, #2106, and 1.3.3 still the latest release), the docs' backends API reference re-confirmed naming outlines_core, llguidance, and xgrammar, the vLLM docs re-confirmed (xgrammar and guidance the named backends, the guided_ removal note intact), and the XGrammar repository active (pushed 2026-12-11, v0.2.9 the latest release); nothing else changed.
- 2026-12-23 - Rotation re-verification: all seven references re-fetched and live, repository unchanged (pushed 2026-12-01, so the main-branch head stays the 2026-11-25 Tool-call Index link, #2106, and 1.3.3 still the latest release), the docs' backends API reference re-confirmed naming outlines_core, llguidance, and xgrammar, the vLLM docs re-confirmed (xgrammar and guidance the named backends, the guided_ removal note intact, Outlines still named only for Rust-style regex compatibility), and the XGrammar repository active (pushed 2026-12-17, v0.2.9 the latest release); nothing else changed.
- 2026-12-29 - Rotation re-verification: all seven references re-fetched and live, repository unchanged (pushed 2026-12-01, the main-branch head still the 2026-11-25 Tool-call Index link, #2106, and 1.3.3 still the latest release), the docs' backends API reference re-confirmed naming outlines_core, llguidance, and xgrammar, the vLLM docs re-confirmed (xgrammar and guidance the named backends, the guided_-field to structured_outputs migration mapping intact), and the XGrammar repository unchanged (pushed 2026-12-17, v0.2.9 the latest release); nothing else changed.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [OpenAI Structured Outputs](../openai-structured-outputs/index.md) - the vendor feature that industrialized the idea Outlines proved
- [Anthropic structured outputs](../anthropic-structured-outputs/index.md) - the same mechanism with a narrower schema subset
- [Instructor](../instructor/index.md) - the validate-and-retry alternative when decoding cannot be constrained

## References

- https://github.com/dottxt-ai/outlines - repo: license, output types, integrations, .txt stewardship, pushed 2026-12-01 with 1.3.3 the latest release (re-fetched 2026-12-29)
- https://dottxt-ai.github.io/outlines/latest/ - docs: features, the pluggable backends (outlines_core, llguidance, xgrammar), the Normal Computing origin, and the Dottxt API (re-fetched 2026-12-29)
- https://arxiv.org/abs/2307.09702 - the 2023 paper introducing the FSM-vocabulary index behind guided generation (fetched 200, 2026-10-17; re-fetched 2026-12-10)
- https://docs.vllm.ai/en/latest/features/structured_outputs.html - the vLLM backends (xgrammar, guidance) and the guided_* field removal in v0.12.0, grounding the Cautions no-longer-the-frontier line (re-fetched 2026-12-29)
- https://blog.mlc.ai/2024/11/22/achieving-efficient-flexible-portable-structured-generation-with-xgrammar - competitor benchmarks vs Outlines and engine integration history (fetched 200, 2026-10-17; re-fetched 2026-12-10)
- https://github.com/mlc-ai/xgrammar - the adoption timeline and the XGrammar-2 release in May 2026 (re-checked 2026-12-23, pushed 2026-12-17 with v0.2.9 the latest release)
- https://simonwillison.net/2024/Aug/6/openai-structured-outputs/ - independent context on constrained-output failure modes (looping until max_tokens) (fetched 200, 2026-10-17; re-fetched 2026-12-10)
