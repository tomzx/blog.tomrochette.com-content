---
title: Recursive Language Models
created: 2026-12-29
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, context-engineering, inference-time-compute, long-context, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers paying per-token to feed long contexts to models, deciding whether recursive inference beats stuffing or compressing the window.
  Assumes you know what a context window, tool calling, and a sandboxed REPL are.
---

Recursive Language Models (RLMs) are an inference paradigm in which a language model handles an arbitrarily long prompt by keeping it outside the window, examining it programmatically in a REPL, and recursively calling itself over the snippets it chooses to read.

## What it is

A Python library that lets a language model answer from a prompt far longer than its context window: the prompt becomes a variable in a REPL the model queries with code, and the model recursively calls itself over the snippets it chooses to read.
It runs any API-based or local model as the root and sub-calls, with the REPL pluggable between in-process and sandboxed backends.
Free and open source under MIT, from Alex Zhang and Omar Khattab at MIT CSAIL.

## Status

**Active.**
Last pushed 2026-12-06, and quiet since (as of 2026-12-29).
Latest release v0.1.4, published 2026-12-06.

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
- 2027-01-02 - Reduced the Status section to the activity verdict and the last release per the owner Status ruling, removing the star figure and the paper-results and reception prose, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install command, the REPL backend enumeration, and the release and proposal history; the facts are unchanged and the blog-post reference grounding only the removed proposal sentence went with it.

## See also

- [LLMLingua](../llmlingua/index.md) - the compress-before-inference alternative the recursion trades against, peer-reviewed where RLM is not.
- [Headroom](../headroom/index.md) - compresses tool outputs at the same inference boundary from the harness side.
- [qmd](../qmd/index.md) - local retrieval that reads only matched chunks, the deterministic answer to the same too-much-context problem.
- [TOON](../toon-format/index.md) - cuts the token cost of structured data at the prompt boundary rather than rethinking the call.

## References

- https://github.com/alexzhang13/rlm - repository, README mechanism, REPL backends, install surface, and MIT license (fetched 2026-12-29)
- https://arxiv.org/abs/2512.24601 - the NeurIPS 2026 paper: the two-orders-of-magnitude finding (fetched 2026-12-29)
- https://alexzhang13.github.io/rlm/ - the work-in-progress documentation: REPL environments and client usage (fetched 2026-12-29)
- https://api.github.com/repos/alexzhang13/rlm/releases/tags/v0.1.4 - the newest release object: speculative PTC support, 2026-12-06 (fetched 2026-12-29)
- https://api.github.com/repos/alexzhang13/rlm - pushed date as of 2026-12-29 (fetched 2026-12-29)
- https://pypi.org/pypi/rlms/json - the published package: 0.1.4, "Recursive Language Models." (fetched 2026-12-29)
