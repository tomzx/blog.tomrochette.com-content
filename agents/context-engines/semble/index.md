---
title: Semble
created: 2026-08-30
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, code-search, context-engines, local-first, developer-tools, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers deciding whether agents should retrieve code by search instead of grep-and-read,
  and what a static-embedding index can and cannot promise. Assumes familiarity with BM25,
  embeddings, and MCP.
---

Semble is a MIT-licensed local code search tool built for coding agents: it chunks a repository along syntax boundaries, indexes it with static Model2Vec embeddings plus the learned sparse Shimmer model (BM25 until v0.9.0), and answers natural-language queries with only the relevant snippets.

**Semble's bet is that a code-specialized index small enough to run in under a second on any CPU can replace the most expensive thing an agent does, which is grep-failing its way through full-file reads.**

## What it is

**One Python tool, four delivery surfaces, zero setup.**
`semble install` detects installed agents (Claude Code, Codex, OpenCode, Pi, and others) and wires any combination of an MCP server, CLI usage instructions in AGENTS.md or CLAUDE.md, a dedicated `semble-search` sub-agent, or (since 2026-10-24) a `semble` skill with a one-line pointer replacing the full instructions; `semble uninstall` reverses it.
The engine splits files into tree-sitter chunks, scores queries with static blink-code-16M-int8 embeddings and the learned sparse Shimmer model (which replaced BM25 in v0.9.0, 2026-12-05; the embedding model itself switched from potion-code-16M-v2 in v0.7.4, 2026-11-25), fuses the rankings with reciprocal rank fusion, then reranks with code-aware signals retuned for Shimmer; everything runs on CPU with no API keys or external services.
It ships as a CLI (`semble search`, `find-related`, a docs/config/all content switch), a two-tool MCP server (`search`, `find_related`; stdio, with an opt-in HTTP transport since v0.7.1), and a Python library, with gitignore-aware filtering, local path or git-URL inputs, and cached indexes invalidated on file change.
It is built by MinishLab, the two-person team (Stephan and Thomas, per the launch post) behind the Model2Vec static-embedding project.

## Status

**Young, active, and unusually well received for a search tool.**
6,212 stars as of 2026-10-17 and 303 forks as of 2026-12-29 since the repo appeared on 2026-04-06, pushed 2026-12-29, with v0.9.2, released 2026-12-15 (the vicinity index bumped to 0.5.0 and orjson replaced with pydantic, #351, and rg matches sorted so the grep baselines run deterministic, #350), main three commits above the tag, the extensionless-script indexing by its shebang (#353, recorded 2026-12-18), the language and path filters enforced in search and find_related (#356, merged 2026-12-28), and the MCP server returning the current code after the CLI updates the index (#360, merged 2026-12-29; compare re-checked 2026-12-29), following v0.9.1, released 2026-12-12 (the MCP tool-error, model-load-timeout, parent-ignore-file, and search-wording fixes, #344, the GitHub Copilot CLI detected via the copilot binary and ~/.copilot, #338, and agent instructions and sub-agents matched to the installed MCP setup, #345), following v0.9.0, released 2026-12-05 (BM25 replaced by the learned sparse Shimmer model with a reranker retuned for it, #341, which the pull request says lifts NDCG@10 from 0.850 to 0.856 while cutting index time from 155 to 121 ms, and the change emitting literal Unicode in the CLI and MCP JSON output, #340, which the pull request says can save context tokens for agents that consume raw snippets directly), following v0.8.0 on 2026-11-28 (the search root honoring `.git/info/exclude`), v0.7.4 on 2026-11-25 (the embedding model switched to blink-code-16m with int8 quantization), v0.7.3 on 2026-11-08 (a fallback to in-process chunking when the worker pool fails), v0.7.2 on 2026-11-03 (a patch making the generated skill description valid YAML), and v0.7.1 on 2026-10-29 (the `semble` skill option shipping in a release, an opt-in HTTP transport joining stdio on the MCP server, and a clearer Hub model-download error) (GitHub API and release notes, stars as of 2026-10-17, forks as of 2026-12-08).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=MinishLab/semble&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=MinishLab/semble&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=MinishLab/semble&type=date&legend=top-left" />
</picture>

128,550 PyPI downloads in the trailing month (PyPIstats, re-fetched 2026-12-29; the prior readings were 138,362 on 2026-12-25, 137,571 on 2026-12-20, 139,752 on 2026-12-18, 128,384 on 2026-12-15, 122,249 on 2026-12-12, 125,101 on 2026-12-08, 123,084 on 2026-12-05, 124,907 on 2026-11-29, 113,859 on 2026-11-21 and 105,728 on 2026-11-16, which had itself arrived as a jump from 97,003 held from 2026-11-05 through 2026-11-11, the endpoint's freeze-then-jump pattern).
The launch Show HN (May 17, 2026) drew 445 points and 151 comments, on top of two quiet warm-up Show HN threads on April 26 and May 3 (7 and 8 points, no comments); a third-party VS Code extension appeared in August, which is the usual early-ecosystem signal.

## Strengths

- **The speed numbers, if they replicate, change the deployment model**: about 500 ms to index an average repo and about 1 ms per query on CPU means per-session on-demand indexing, with no standing service and no stale-index failure mode.
- The retrieval stack is a real hybrid design, static embeddings for meaning plus a learned sparse model for identifiers (Shimmer since v0.9.0, BM25 before it), not one trick, and the pipeline and benchmark tables are published.
- Token-efficiency framing is measurable at the margins that matter: the benchmark reports 96.3 percent recall at 2k retrieved tokens (98.5 percent at 4k) where ripgrep-plus-read reaches 58.3 percent only at 32k, with 382 expected tokens per query against 46,578 across 1,251 queries (as of 2026-12-08).
- Grounded, self-measured savings: `semble savings` records actual calls and estimated avoided tokens per machine, so a team can audit the claim on its own traffic instead of trusting the vendor.

## Cautions

- **Every published number is self-run, and the founders say so**: in the launch thread they state they do not claim end-to-end agent improvements because they have not measured them, so the 99-percent token reduction is a retrieval-layer figure, not a work-quality one.
- The benchmark bar is modest: parity is claimed against CodeRankEmbed, a 137M-parameter model, and the static-embedding design caps how much semantic depth is available at any price.
- The "fewer tokens than grep" baseline has been challenged on its own terms: grep spends zero tokens, the cost is the agent's read strategy afterward, and commenters asked whether the comparison is 100k-to-2k or 1k-to-20, a question the benchmark answers only in aggregate.
- Two maintainers, an eight-month-old project, and a pre-1.0 (0.9.x) API are the usual early-adoption risks.

## Pricing

**Free and MIT-licensed; there is nothing to buy.**
No cloud tier or paid plan exists as of 2026-12-08, so the cost model is entirely the compute you already have and the model tokens the snippets displace.

## Compared to

- [Repomix](../repomix/index.md): the inclusion-first alternative, one deterministic file for the whole repo; Repomix wins for small repos and one-shot questions, Semble wins once the pack would eat the window.
- [Graphify](../graphify/index.md): the structure-first alternative, a deterministic AST knowledge graph with citations; choose Graphify for how-the-codebase-connects questions, Semble for where-is-the-code-that-does-X.
- [qmd](../qmd/index.md): the same hybrid dense-plus-sparse-plus-rerank architecture (BM25 there, Shimmer here since v0.9.0), aimed at personal notes and docs rather than codebases; the two are complements, one per corpus.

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
- 2026-12-08 - Full rotation re-verification: recorded release v0.9.0 (2026-12-05: BM25 replaced by the learned sparse Shimmer model with a reranker retuned for it, #341, and the literal-Unicode output change, #340, shipped the same day the previous bullet logged it as unreleased; main even with the tag), updating the definition, the What it is engine line, the Strengths retrieval claim, and the qmd comparison from BM25 to Shimmer; refreshed the benchmark figures to the rewritten benchmarks README (96.3 percent recall at 2k tokens and 382 expected tokens per query against 46,578 for ripgrep-plus-read, across 1,251 queries) from the earlier 97-at-2k and 85-at-100k reading; corrected the warm-up threads to April 26 and May 3, since one sat in May; refreshed the trailing-month PyPI figure (125,101), the fork count (298), and the pre-1.0 version label (0.9.x); the no-paid-plan claim is unchanged.
- 2026-12-12 - Recorded release v0.9.1 (2026-12-12: the MCP tool-error, model-load-timeout, parent-ignore-file, and search-wording fixes #344, the GitHub Copilot CLI detected via the copilot binary and ~/.copilot #338, and agent instructions and sub-agents matched to the installed MCP setup #345), main even with the tag (compare checked 2026-12-12); pushed refreshed to 2026-12-12 and the trailing-month PyPI figure refreshed (122,249, was 125,101).
- 2026-12-15 - Full rotation re-verification plus release recording: recorded release v0.9.2 (2026-12-15: the vicinity index bumped to 0.5.0 and orjson replaced with pydantic, #351, and rg matches sorted so the grep baselines run deterministic, #350), main even with the tag (compare checked 2026-12-15); every cited URL re-fetched through the day's liveness batch with its api.github.com 403 lines read through the authenticated commits feed, releases feed, and compare endpoint, the release-tag objects and pull bodies standing from their earlier reads; the trailing-month PyPI figure and the fork count refreshed (128,384 and 299, pushed 2026-12-15); no price change.
- 2026-12-18 - Recorded main's unreleased 2026-12-18 commit above v0.9.2 (extensionless scripts indexed by their shebang, #353), v0.9.2 still the latest release (releases feed re-checked); the trailing-month PyPI figure and the fork count refreshed (139,752 and 301, pushed 2026-12-18); no price change.
- 2026-12-20 - The pushed date refreshed (2026-12-20, the movement reading as non-default-branch activity) and the trailing-month PyPI figure refreshed (137,571 on 2026-12-20 beside the 139,752 read on 2026-12-18); no release since v0.9.2 and main still one commit above the tag (#353).
- 2026-12-25 - Full rotation re-verification: every cited URL re-fetched and intact (the repository and README, the release-tag objects from v0.7.1 through v0.9.0 standing from their earlier reads with the releases feed re-checked to v0.9.2, the #340 and #341 pull bodies, the 445-point launch thread, the PyPI package page at 0.9.2, PyPIstats, the Hugging Face model pages, and the benchmarks README with its methodology); no release since v0.9.2 and main still one commit above the tag (the #353 shebang-indexing feature, commits feed re-checked); refreshed the trailing-month PyPI figure (138,362) and the fork count (302); the no-paid-plan claim unchanged.
- 2026-12-29 - Recorded main's unreleased 2026-12-28 and 12-29 commits (the language and path filters enforced in search and find_related, #356, and the MCP server returning the current code after the CLI updates the index, #360), three commits above the v0.9.2 tag at the compare re-check (was one); no release since v0.9.2 (releases feed re-checked); pushed refreshed to 2026-12-29 and the fork count refreshed (303); the trailing-month PyPI figure refreshed (128,550, beside the 138,362 read on 2026-12-25).

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where the context-engine layer sits in the four-layer map
- [Semantic code search](../../retrieval/semantic-code-search/index.md) - the pattern note this tool instantiates
- [Tree-sitter chunking](../../retrieval/tree-sitter-chunking/index.md) - the parsing layer under Semble's chunker
- [rtk](../rtk/index.md) - the neighboring token-reduction bet, filtering output instead of selecting input

## References

- https://github.com/MinishLab/semble - repo, README (architecture, installer with the MCP, instructions, sub-agent, and skill options, CLI, MCP, savings counter), forks and activity as of 2026-12-25, stars kept at the 2026-10-17 baseline
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.8.0 - the v0.8.0 release notes: the search root honoring `.git/info/exclude` (re-fetched 2026-12-08)
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.9.0 - the v0.9.0 release notes: the literal-Unicode output change (#340) and BM25 replaced by Shimmer (#341), published 2026-12-05 (fetched 2026-12-08)
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.9.1 - the v0.9.1 release notes: #344, #338, and #345, published 2026-12-12 08:05 UTC (fetched 2026-12-12)
- https://api.github.com/repos/MinishLab/semble/pulls/341 - the pull request replacing BM25 with Shimmer and retuning the reranker, with its benchmark table (NDCG@10 0.850 to 0.856, index 155 to 121 ms), merged 2026-12-05 (fetched 2026-12-08)
- https://api.github.com/repos/MinishLab/semble/pulls/340 - the change emitting literal Unicode in the CLI and MCP JSON output, merged to main 2026-12-04 and shipped in v0.9.0 (re-fetched 2026-12-08)
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.7.4 - the v0.7.4 release notes: the embedding model switched to blink-code-16m with int8 quantization (re-fetched 2026-12-08)
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.7.3 - the v0.7.3 release notes: the in-process chunking fallback when the worker pool fails (re-fetched 2026-12-08)
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.7.2 - the v0.7.2 release notes: the generated skill description made valid YAML (re-fetched 2026-12-08)
- https://api.github.com/repos/MinishLab/semble/releases/tags/v0.7.1 - the v0.7.1 release notes: the skill option, the opt-in MCP HTTP transport, and the Hub-download error fix (re-fetched 2026-12-08)
- https://news.ycombinator.com/item?id=48169874 - the 445-point launch thread, including the founders' no-agent-level-claim statement and the baseline criticisms (re-verified via the Algolia search API 2026-12-08)
- https://hn.algolia.com/api/v1/search?query=semble&tags=story&hitsPerPage=10 - the launch thread's 445 points and 151 comments beside the two warm-up Show HN threads (April 26 and May 3, 2026, 7 and 8 points) and the August 2026 VS Code extension post (fetched 2026-12-08)
- https://pypi.org/project/semble/ - the package page at version 0.9.2 (re-fetched 2026-12-15)
- https://pypistats.org/api/packages/semble/recent - 138,362 downloads in the trailing month as of 2026-12-25 (137,571 on 2026-12-20, 139,752 on 2026-12-18, 128,384 on 2026-12-15, 122,249 on 2026-12-12, 125,101 on 2026-12-08, 123,084 on 2026-12-05, 124,907 on 2026-11-29, 113,859 on 2026-11-21, 105,728 on 2026-11-16, 97,003 held from 2026-11-05 through 2026-11-11 before that)
- https://huggingface.co/minishlab/blink-code-16m - the embedding model the index runs on since v0.7.4, replacing potion-code-16M-v2 (re-fetched 200, 2026-12-08; the README now names its int8 quantization, https://huggingface.co/minishlab/blink-code-16M-int8, fetched 200 the same day)
- https://huggingface.co/minishlab/shimmer - the learned sparse model Shimmer that replaced BM25 in v0.9.0 (fetched 200, 2026-12-08)
- https://github.com/MinishLab/semble/blob/main/benchmarks/README.md - benchmark methodology and tables (re-fetched 2026-12-15): 0.856 NDCG@10 against CodeRankEmbed's 0.839, the 1,251-query recall-at-token-budget table, and 382 expected tokens per query against 46,578 for ripgrep-plus-read
- https://api.github.com/repos/MinishLab/semble/releases - the release feed read 2026-12-15: v0.9.2 published 2026-12-15 carrying #350 and #351, following v0.9.1 of 2026-12-12
- https://api.github.com/repos/MinishLab/semble/commits?since=2026-12-14T00:00:00Z - the commits around v0.9.2 and the unreleased #353 shebang-indexing feature above it (fetched 2026-12-18)
