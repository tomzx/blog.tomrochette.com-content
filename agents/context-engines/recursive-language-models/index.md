---
title: Recursive Language Models
created: 2026-12-29
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, context-engineering, inference-time-compute, long-context]
readability: 3
audience_notes: >
  Engineers paying per-token to feed long contexts to models, deciding whether recursive inference beats stuffing or compressing the window.
  Assumes you know what a context window, tool calling, and a sandboxed REPL are.
---

Recursive Language Models (RLMs) are an inference paradigm in which a language model handles an arbitrarily long prompt by keeping it outside the window, examining it programmatically in a REPL, and recursively calling itself over the snippets it chooses to read.

## What it is

A call to `rlm.completion(prompt, model)` replaces a plain completion call: the prompt becomes a variable in a REPL environment the model queries with Python code, and sub-model calls are functions that code invokes, so the model itself decides how to decompose and what to read.

It is MIT-licensed Python (`pip install rlms`) from Alex Zhang and Omar Khattab at MIT CSAIL, with Tim Kraska on the paper, running any API-based or local model as the root and sub-calls.

The REPL is pluggable: LocalREPL and IPythonREPL run in the host process, DockerREPL and ModalREPL sandbox it, and the repository ships a training environment on Prime Intellect's prime-rl so teams can post-train RLM behavior (release v0.1.4, 2026-12-06, added experimental speculative-PTC support).

The idea was proposed in an October 2025 blog post and expanded into a NeurIPS 2026 paper (arXiv 2512.24601).

## Status

Active but early, and quiet for the last three weeks: the repository was created 2025-12-20, holds 5,849 stars as of 2026-12-29, was last pushed 2026-12-06 with v0.1.4 the newest release, and its docs are self-described work in progress.

The paper reports RLMs processing inputs up to two orders of magnitude beyond the model's context window and beating vanilla frontier long-context calls at comparable cost, by a median across four long-context benchmarks of 26 percent against compaction, 130 percent against CodeAct with sub-calls, and 13 percent against Claude Code when rooted on GPT-5.

**Every number in that row is the authors' own, and the reception record is Hacker News debate (135 points on the October 2025 idea thread, 161 points on the January 2026 library thread) rather than third-party replication or production adoption.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=alexzhang13/rlm&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=alexzhang13/rlm&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=alexzhang13/rlm&type=date&legend=top-left" />
</picture>

## Strengths

- Contexts that dwarf the window become readable at all, with the paper reporting two orders of magnitude beyond the native limit.
- No fixed decomposition: the model writes the reading strategy as code per query, which is the flexibility fixed sub-agent pipelines lack.
- Works behind one call with any provider or local model, and a training environment ships for teams that want to train the recursion instead of prompting for it.

## Cautions

- Recursion multiplies calls, so a single query can stack many sub-calls; the cost case leans on a cheap small model doing most of the reading.
- The default LocalREPL runs model-written code in your host process through Python exec, so the sandbox choice (Docker, Modal) is a security decision, not a convenience.
- The evidence base is one research group's benchmarks on four tasks; nothing independent has replicated it, and the docs are unfinished.
- Models were not trained to recurse, and the authors themselves frame trained RLMs as where the paradigm pays fully, so prompted behavior on untested task types is uncertain.

## Pricing

Does not apply: MIT-licensed open source with no tiers, and the bill is your own model spend across the recursive sub-calls.

## Compared to

LLMLingua compresses a long prompt before one call, cheaper and simpler when the prompt only needs pruning, while an RLM keeps the whole input reachable and pays per sub-call.

Frontier long-context models price the whole window at once and stay the simplest path, and they are exactly the baseline the paper argues against on quality per cost.

Harness-level sub-agent delegation hands context to a child under fixed rules; an RLM hands that decision to the model itself as code.

## Bottom line

Recommended for research and benchmark work on tasks whose context far exceeds the window (corpora, log dumps, long documents) with a cheap sub-model doing the reading.
Not for latency-sensitive production paths, and not for teams that need third-party-replicated numbers before adopting an inference strategy.

## Changes

- 2026-12-29 - Created.
- 2026-12-30 - Added this Changes section, missing at creation, and re-verified every cited URL in the rotation (all intact; the repository still pushed 2026-12-06 with v0.1.4 the newest release and PyPI at 0.1.4).

## See also

- [LLMLingua](../llmlingua/index.md) - the compress-before-inference alternative the recursion trades against, peer-reviewed where RLM is not.
- [Headroom](../headroom/index.md) - compresses tool outputs at the same inference boundary from the harness side.
- [qmd](../qmd/index.md) - local retrieval that reads only matched chunks, the deterministic answer to the same too-much-context problem.
- [TOON](../toon-format/index.md) - cuts the token cost of structured data at the prompt boundary rather than rethinking the call.

## References

- https://github.com/alexzhang13/rlm - repository, README mechanism, REPL backends, install surface, and MIT license (fetched 2026-12-29)
- https://arxiv.org/abs/2512.24601 - the NeurIPS 2026 paper: the two-orders-of-magnitude finding and the GPT-5 comparison medians (fetched 2026-12-29)
- https://alexzhang13.github.io/blog/2025/rlm/ - the October 2025 proposal post and its early results framing (fetched 2026-12-29)
- https://alexzhang13.github.io/rlm/ - the work-in-progress documentation: REPL environments and client usage (fetched 2026-12-29)
- https://hn.algolia.com/api/v1/items/45596059 - the October 2025 idea thread at 135 points (fetched 2026-12-29)
- https://hn.algolia.com/api/v1/items/46475395 - the January 2026 library thread at 161 points (fetched 2026-12-29)
- https://api.github.com/repos/alexzhang13/rlm/releases/tags/v0.1.4 - the newest release object: speculative PTC support, 2026-12-06 (fetched 2026-12-29)
- https://api.github.com/repos/alexzhang13/rlm - stars, fork count, created and pushed dates as of 2026-12-29 (fetched 2026-12-29)
- https://pypi.org/pypi/rlms/json - the published package: 0.1.4, "Recursive Language Models." (fetched 2026-12-29)
