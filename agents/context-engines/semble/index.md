---
title: Semble
created: 2026-08-30
updated: 2026-12-05
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, code-search, context-engines, local-first, developer-tools]
readability: 3
audience_notes: >
  Engineers deciding whether agents should retrieve code by search instead of grep-and-read,
  and what a static-embedding index can and cannot promise. Assumes familiarity with BM25,
  embeddings, and MCP.
---

Semble is a MIT-licensed local code search tool built for coding agents: it chunks a repository along syntax boundaries, indexes it with static Model2Vec embeddings plus BM25, and answers natural-language queries with only the relevant snippets.

**Semble's bet is that a code-specialized index small enough to run in under a second on any CPU can replace the most expensive thing an agent does, which is grep-failing its way through full-file reads.**

## What it is

**One Python tool, four delivery surfaces, zero setup.**
`semble install` detects installed agents (Claude Code, Codex, OpenCode, Pi, and others) and wires any combination of an MCP server, CLI usage instructions in AGENTS.md or CLAUDE.md, a dedicated `semble-search` sub-agent, or (since 2026-10-24) a `semble` skill with a one-line pointer replacing the full instructions; `semble uninstall` reverses it.
The engine splits files into tree-sitter chunks, scores queries with static blink-code-16m embeddings and BM25 in parallel (the embedding model switched from potion-code-16M-v2 in v0.7.4, 2026-11-25), fuses the rankings with reciprocal rank fusion, then reranks with code-aware signals; everything runs on CPU with no API keys or external services.
It ships as a CLI (`semble search`, `find-related`, a docs/config/all content switch), a two-tool MCP server (`search`, `find_related`; stdio, with an opt-in HTTP transport since v0.7.1), and a Python library, with gitignore-aware filtering, local path or git-URL inputs, and cached indexes invalidated on file change.
It is built by MinishLab, the two-person team (Stephan and Thomas, per the launch post) behind the Model2Vec static-embedding project.

## Status

**Young, active, and unusually well received for a search tool.**
6,212 stars as of 2026-10-17 and 296 forks as of 2026-12-05 since the repo appeared on 2026-04-06, pushed 2026-12-04 (an unreleased change emitting literal Unicode in the CLI and MCP JSON output, #340, which the pull request says can save context tokens for agents that consume raw snippets directly), with v0.8.0, released 2026-11-28 (the search root now honoring `.git/info/exclude`), still the latest release, following v0.7.4 on 2026-11-25 (the embedding model switched to blink-code-16m with int8 quantization), v0.7.3 on 2026-11-08 (a fallback to in-process chunking when the worker pool fails), v0.7.2 on 2026-11-03 (a patch making the generated skill description valid YAML), and v0.7.1 on 2026-10-29 (the `semble` skill option shipping in a release, an opt-in HTTP transport joining stdio on the MCP server, and a clearer Hub model-download error) (GitHub API and release notes, stars as of 2026-10-17, forks as of 2026-12-05).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=MinishLab/semble&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=MinishLab/semble&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=MinishLab/semble&type=date&legend=top-left" />
</picture>

123,084 PyPI downloads in the trailing month (PyPIstats, re-fetched 2026-12-05; the prior readings were 124,907 on 2026-11-29, 113,859 on 2026-11-21 and 105,728 on 2026-11-16, which had itself arrived as a jump from 97,003 held from 2026-11-05 through 2026-11-11, the endpoint's freeze-then-jump pattern).
The launch Show HN (May 17, 2026) drew 445 points and 151 comments, on top of two quiet warm-up threads in April; a third-party VS Code extension appeared in August, which is the usual early-ecosystem signal.

## Strengths

- **The speed numbers, if they replicate, change the deployment model**: about 500 ms to index an average repo and about 1 ms per query on CPU means per-session on-demand indexing, with no standing service and no stale-index failure mode.
- The retrieval stack is a real hybrid design, static embeddings for meaning plus BM25 for identifiers, not one trick, and the pipeline and ablations are published.
- Token-efficiency framing is measurable at the margins that matter: the benchmark reports 97 percent recall at 2k retrieved tokens where grep-plus-read needs a 100k window for 85 percent.
- Grounded, self-measured savings: `semble savings` records actual calls and estimated avoided tokens per machine, so a team can audit the claim on its own traffic instead of trusting the vendor.

## Cautions

- **Every published number is self-run, and the founders say so**: in the launch thread they state they do not claim end-to-end agent improvements because they have not measured them, so the 99-percent token reduction is a retrieval-layer figure, not a work-quality one.
- The benchmark bar is modest: parity is claimed against CodeRankEmbed, a 137M-parameter model, and the static-embedding design caps how much semantic depth is available at any price.
- The "fewer tokens than grep" baseline has been challenged on its own terms: grep spends zero tokens, the cost is the agent's read strategy afterward, and commenters asked whether the comparison is 100k-to-2k or 1k-to-20, a question the benchmark answers only in aggregate.
- Two maintainers, an eight-month-old project, and a pre-1.0 (0.8.x) API are the usual early-adoption risks.

## Pricing

**Free and MIT-licensed; there is nothing to buy.**
No cloud tier or paid plan exists as of 2026-09-20, so the cost model is entirely the compute you already have and the model tokens the snippets displace.

## Compared to

- [Repomix](../repomix/index.md): the inclusion-first alternative, one deterministic file for the whole repo; Repomix wins for small repos and one-shot questions, Semble wins once the pack would eat the window.
- [Graphify](../graphify/index.md): the structure-first alternative, a deterministic AST knowledge graph with citations; choose Graphify for how-the-codebase-connects questions, Semble for where-is-the-code-that-does-X.
- [qmd](../qmd/index.md): the same hybrid static-embedding plus BM25 plus rerank architecture, aimed at personal notes and docs rather than codebases; the two are complements, one per corpus.

## Bottom line

**Recommended for agent users on repos big enough that grep-plus-read burns real tokens, who want a local, key-free index and will measure savings with `semble savings` rather than take the benchmark on faith.**
Not for small repos where a Repomix pack or plain grep is already enough, and not for anyone needing vendor support or an agent-level quality guarantee, because neither exists yet.

## Changes

- 2026-08-30 - Created in the Context engines category from that day's entrant scan, citing six fetched sources.
- 2026-09-18 - Refreshed the GitHub numbers (6,105 stars, 268 forks, pushed 2026-09-18); the PyPIstats download check was rate-limited, so the trailing-month figure keeps its 2026-09-13 date; the no-paid-plan claim re-verified against the README.
- 2026-09-20 - Refreshed the GitHub numbers (6,112 stars, 269 forks) and replaced the rate-limited PyPI figure with a live trailing-month reading (82,697 as of 2026-09-20); v0.6.0 and the no-paid-plan claim unchanged.
- 2026-09-25 - Refreshed the GitHub numbers (6,140 stars) and the trailing-month PyPI figure (80,496 as of 2026-09-25, a slight dip from the prior reading); v0.6.0 and the no-paid-plan claim unchanged.
- 2026-09-27 - Refreshed the GitHub numbers (6,145 stars, 271 forks); the trailing-month PyPI figure held at 85,062, and v0.6.0 and the no-paid-plan claim are unchanged.
- 2026-09-29 - Recorded release v0.6.1 (2026-09-25) and refreshed the GitHub numbers (6,157 stars); the trailing-month PyPI figure re-read at the same 85,062, and the no-paid-plan claim is unchanged.
- 2026-10-06 - Recorded release v0.6.2 (2026-10-05) and refreshed the numbers (6,183 stars, 273 forks, pushed 2026-10-06, 97,003 trailing-month PyPI downloads); the no-paid-plan claim is unchanged.
- 2026-10-07 - Added the MinishLab/semble star history chart to the Status section.
- 2026-10-17 - Recorded release v0.7.0 (2026-10-16: BM25 postings stored as numpy arrays, faster warm queries, parallelized chunking and batched embeddings, an MCP SDK 2.x upgrade, and a new `semble file-types` command), pushed 2026-10-16; the no-paid-plan claim unchanged.
- 2026-10-25 - Full rotation re-verification: every cited URL re-fetched and intact; recorded the fourth delivery surface (a `semble` skill installer option added 2026-10-24) and corrected the pre-1.0 API version reference; no-paid-plan and all benchmark claims unchanged.
- 2026-10-30 - Recorded release v0.7.1 (2026-10-29: the `semble` skill installer option shipping in a release, an opt-in HTTP transport joining stdio on the MCP server, and a clearer model-download error) and refreshed the GitHub numbers (283 forks, pushed 2026-10-29); the no-paid-plan claim unchanged.
- 2026-11-05 - Recorded release v0.7.2 (2026-11-03: the generated skill description fixed to be valid YAML) and refreshed the GitHub numbers (286 forks, pushed 2026-11-03); the PyPI trailing-month figure held at 97,003 and the no-paid-plan claim is unchanged.
- 2026-11-11 - Full rotation re-verification: every cited URL re-fetched and intact (the README's four installer surfaces and benchmark framing, the v0.7.1 and v0.7.2 release notes, the 445-point launch thread, the PyPI package page, the PyPIstats trailing-month figure held at 97,003, the Hugging Face model page, and the benchmarks README with its NDCG@10 methodology); recorded release v0.7.3 (2026-11-08: a fallback to in-process chunking when the worker pool fails) and refreshed the GitHub numbers (289 forks, pushed 2026-11-08); the no-paid-plan claim is unchanged.
- 2026-11-16 - Full rotation re-verification: every cited URL re-fetched and intact (the repository and README, the v0.7.1 through v0.7.3 release tags, the 445-point launch thread, the PyPI package page, PyPIstats, the Hugging Face model page, and the benchmarks README with its NDCG@10 methodology); no release since v0.7.3 and no push since 2026-11-08; refreshed the trailing-month PyPI figure (105,728, was 97,003 held from 2026-11-05 through 2026-11-11 before arriving as a jump) and the fork count (291); the no-paid-plan claim is unchanged.
- 2026-11-21 - Full rotation re-verification: every cited URL re-fetched and intact (the repository and README, the v0.7.1 through v0.7.3 release tags, the 445-point launch thread, the PyPI package page, PyPIstats, the Hugging Face model page, and the benchmarks README with its NDCG@10 methodology); no release since v0.7.3 and no push since 2026-11-08; refreshed the trailing-month PyPI figure (113,859) and the fork count (295); the no-paid-plan claim is unchanged.
- 2026-11-29 - Recorded release v0.7.4 (2026-11-25: the embedding model switched to blink-code-16m with int8 quantization) and release v0.8.0 (2026-11-28: the search root now honors `.git/info/exclude`), updating the What it is section's embedding-model name to match; refreshed the trailing-month PyPI figure (124,907) and the fork count (296, pushed 2026-11-28); the no-paid-plan claim is unchanged.
- 2026-12-05 - Recorded main's unreleased 2026-12-04 change emitting literal Unicode in the CLI and MCP JSON output (#340), which the pull request says can save context tokens for agents that consume raw snippets directly, with v0.8.0 still the latest release; the trailing-month PyPI figure refreshed (123,084).

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where the context-engine layer sits in the four-layer map
- [Semantic code search](../../retrieval/semantic-code-search/index.md) - the pattern note this tool instantiates
- [Tree-sitter chunking](../../retrieval/tree-sitter-chunking/index.md) - the parsing layer under Semble's chunker
- [rtk](../rtk/index.md) - the neighboring token-reduction bet, filtering output instead of selecting input

## References

- https://github.com/MinishLab/semble - repo, README (architecture, installer with the MCP, instructions, sub-agent, and skill options, CLI, MCP, savings counter), stars and activity as of 2026-12-05
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.8.0 - the v0.8.0 release notes: the search root honoring `.git/info/exclude` (fetched 2026-11-29)
- https://api.github.com/repos/MinishLab/semble/pulls/340 - the unreleased change emitting literal Unicode in the CLI and MCP JSON output, merged to main 2026-12-04 (fetched 2026-12-05)
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.7.4 - the v0.7.4 release notes: the embedding model switched to blink-code-16m with int8 quantization (fetched 2026-11-29)
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.7.3 - the v0.7.3 release notes: the in-process chunking fallback when the worker pool fails (fetched 2026-11-11)
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.7.2 - the v0.7.2 release notes: the generated skill description made valid YAML (fetched 2026-11-05)
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.7.1 - the v0.7.1 release notes: the skill option, the opt-in MCP HTTP transport, and the Hub-download error fix (fetched 2026-10-30)
- https://news.ycombinator.com/item?id=48169874 - the 445-point launch thread, including the founders' no-agent-level-claim statement and the baseline criticisms (verified via the Algolia items API)
- https://pypi.org/project/semble/ - the package surface, version 0.6.2 (fetched 2026-10-06)
- https://pypistats.org/api/packages/semble/recent - 123,084 downloads in the trailing month as of 2026-12-05 (124,907 on 2026-11-29, 113,859 on 2026-11-21, 105,728 on 2026-11-16, 97,003 held from 2026-11-05 through 2026-11-11 before that)
- https://huggingface.co/minishlab/blink-code-16m - the embedding model the index runs on since v0.7.4, replacing potion-code-16M-v2 (fetched 200, 2026-11-29)
- https://github.com/MinishLab/semble/blob/main/benchmarks/README.md - benchmark methodology, NDCG@10, and the token-efficiency setup
