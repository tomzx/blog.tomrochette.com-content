---
title: open-codebase-index
created: 2026-10-05
updated: 2026-12-17
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, retrieval, code-retrieval, rag, embeddings, mcp, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who want agent-grade semantic code search they host themselves, wired into an existing harness through MCP or a plugin.
  Assumes familiarity with embeddings, BM25, and MCP.
---

open-codebase-index is an MIT-licensed local semantic code index (TypeScript plus a Rust native module) that serves embeddings, BM25 keyword search, symbol lookup, and call-graph tools to OpenCode, Claude Code, Codex, Pi, Jcode, and any MCP client, with branch-aware incremental indexing stored in SQLite.

**It is the self-hosted counterexample to the shipped-tool retreat from semantic search: while Cursor's docs stopped documenting an embeddings index and Continue deprecated its index provider, this tool keeps the index on your machine and hands the agent about twenty retrieval tools over MCP.**

## What it is

Install is `npm install open-codebase-index` (or `-g` for the `ocbi` CLI), then an OpenCode plugin entry, a Codex or Claude Code marketplace plugin, or an MCP registration for Jcode, Cursor, Windsurf, and other clients; a Pi extension and a bundled `codebase-search` skill cover Pi and omp.
The pipeline is git-aware file discovery, tree-sitter parsing and chunking (TypeScript, Python, Rust, Go, Java, C#, Ruby, and more, with text fallback), embedding generation with content-hash reuse (Ollama, OpenAI, Google, or any OpenAI-compatible endpoint), and a SQLite plus usearch plus BM25 store.
The tool surface is 20 portable tools (`codebase_context`, `codebase_search`, `implementation_lookup`, `call_graph`, `call_graph_path`, `pr_impact`, `architecture_context`, `code_communities`, four `repository_history_*` tools, and neighbors) plus 3 knowledge-base tools, so 23 tools on MCP clients, Pi, and omp and 24 on the OpenCode plugin (one OpenCode-native tool more), with 5 MCP prompts on MCP clients (docs re-read 2026-11-25).
The docs carry a host-surface matrix spelling out which client gets which tools, the kind of integration documentation most tools in this slot never write.

## Status

**Active and shipping constantly, with almost no community footprint.**
221 stars and 38 forks as of 2026-10-13, pushed 2026-12-17 with the default branch's latest commit the enrolled-source-fallback test coverage merge, #604, with 5 open issues (GitHub API, as of 2026-12-17), while npm still serves 0.41.0 (re-fetched 2026-12-17).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Helweg/open-codebase-index&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Helweg/open-codebase-index&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Helweg/open-codebase-index&type=date&legend=top-left" />
</picture>

npm shows 43 versions since 2026-07-30, latest 0.41.0 published 2026-12-10 (following 0.40.2 of 2026-11-25, the release train resuming past 0.39.0 of 2026-11-16 via 0.40.0 and 0.40.1), and 5,499 downloads in the trailing month to 2026-12-15 (read 2026-12-17 from the point endpoint, up about 6 percent against the 5,208 reading to 2026-12-13; the explicit range window to 2026-12-16 reads 5,162 with its final day still at zero at fetch time and open to npm's upward backfill), after the 5,208 reading (read 2026-12-14 and re-read unchanged 2026-12-15 from the range window 2026-11-14:2026-12-13 with the point endpoint agreeing, no zero days in the window, roughly flat against the 5,205 reading to 2026-12-12, which was read 2026-12-13 from its range window with no zero days, up about 4 percent against the 5,012 reading to 2026-12-09, which was read 2026-12-11 from the point endpoint, roughly flat against the 4,945 reading to 2026-12-08, which was read 2026-12-10 and itself roughly flat against the 4,980 reading to 2026-12-06, which was read 2026-12-08 and roughly flat against the 4,932 reading to 2026-12-03, which was read 2026-12-05, with the next day already in the range and read at zero, so the completed days carry the total; the 4,928 reading to 2026-12-01 was read 2026-12-03 with its final day counted at 151 and still open to backfill; the 4,840 reading to 2026-11-29 was re-read 2026-12-01 with its final day backfilled at 108, after a 2026-11-29 fetch of 4,881 with that day still at zero), so the 5,012 reading sat roughly flat against the 4,945 one and down about 11 percent against the 5,413 reading to 2026-11-24 (its fetch day counted at zero; that window has since backfilled to 5,539 with no zero days), which sat roughly flat against the 5,489 reading to 2026-11-22 (its fetch day in progress and counted at zero, no zero days among the completed days), the 5,536 reading to 2026-11-21 (two zero days), the 5,474 reading to 2026-11-18 (three zero days), the 5,160 reading to 2026-11-17, the 5,055 reading to 2026-11-13, the 4,736 reading to 2026-11-12 that backfilled to 4,972 two days later per npm's upward-backfill behavior, and prior readings of 5,118 to 2026-11-07, 5,480 to 2026-11-02, 5,569 to 2026-10-30, 5,365 to 2026-10-27, 5,662 to 2026-10-22, 6,785 to 2026-10-18, and 7,613 to 2026-10-12, so the trend reads flat-to-slightly-up at the lower level in this note's tracking, roughly 2,400 installs a month below its October peak.
A search for its name on Hacker News returned zero hits as of 2026-10-11, so like graft and Knowhere in this section, adoption is quiet and distribution runs from README to install, not from launches.

## Strengths

- **The evidence-pack design (bounded `codebase_context` and `codebase_peek` before full-source `codebase_search`) matches how harnesses spend context, which grep-only loops pay for on every broad question.**
- Genuinely host-neutral: one MCP core across Codex, Claude Code, Cursor, Windsurf, and OpenCode, instead of one fork per harness.
- The call-graph tools (`call_graph`, `call_graph_path`, `pr_impact`) go past retrieval into blast-radius questions no embeddings index answers.
- Branch-aware incremental indexing with content-hash reuse keeps the index current where agents edit, the freshness failure mode that demoted tool-built indexes.

## Cautions

- **Zero independent discussion (no HN thread, no third-party benchmark found as of 2026-10-05) means the only quality evidence is the repo's own `benchmarks/` directory.**
- Releases landing inside single days (0.36.x, 0.37.x, 0.38.x) are churn, and the package has already renamed once; per the 2026-12-14 announcement (PR #596), 0.41.0 was the final release published under both names, so subsequent releases ship only as `open-codebase-index` while pinned legacy installs stay installable with no npm redirect, a sunset the install base its download counts measure has to absorb.
- The embedding choice is yours and it matters: local Ollama means GPU or patient CPU time, cloud providers mean your code leaves the machine, which undercuts the local-index pitch.
- The workspace note's thesis cuts here too: an always-current grep loop needs no index at all, so the tool has to earn its keep on concept queries and graph questions specifically.

## Pricing

Free and open source under MIT.
The only costs are your embedding bill (cloud API tokens or local compute) and the disk for the SQLite index.

## Compared to

- Shipped tool indexes (the [semantic code search](../semantic-code-search/index.md) pattern): zero setup, but Cursor's docs no longer document stored embeddings and Continue deprecated its provider, so that capability is retreating from tools.
- Graph-ranked repo maps (aider): deterministic and always current, no embeddings, but no concept-level matching.
- [Tree-sitter code chunking](../tree-sitter-chunking/index.md): the parsing layer this tool builds on; used directly, it is the DIY version of the same parser.

## Bottom line

**Recommended for OpenCode, Pi, or MCP-client users who want semantic search without trusting a vendor index, and who will pin a version and read the tools matrix first.**
Not for anyone needing proven retrieval quality, because nothing independent validates it yet.
My disagreeable claim: a five-thousand-installs-a-month npm package with zero discussion is a better adoption signal than a trending repository, because installs mean someone wired it into their agent and kept it.

## Changes

- 2026-10-05 - Created in the daily refresh's retrieval entrant scan.
- 2026-10-07 - Added the Helweg/open-codebase-index star history chart to the Status section.
- 2026-10-07 - Recorded npm release 0.35.3 (published 2026-10-06, 28 versions total) and refreshed the repository numbers to 216 stars as of 2026-10-07; downloads and the zero-HN-footprint claim unchanged.
- 2026-10-08 - Recorded the npm train moving to 0.36.0 (2026-10-07) and 0.36.1 (2026-10-08), 30 versions total, and refreshed the repository numbers to 217 stars pushed 2026-10-08; downloads and the zero-HN-footprint claim unchanged.
- 2026-10-09 - Recorded the npm train moving to 0.36.2 (2026-10-08) and 0.36.3 (2026-10-09), 32 versions total, refreshed downloads to 6,807 for the month of 2026-09-08 to 2026-10-07, and the repository numbers to 216 stars pushed 2026-10-09; the zero-HN-footprint claim unchanged.
- 2026-10-13 - Refreshed the repository numbers (221 stars, pushed 2026-10-13), the npm figures (7,613 downloads for the month to 2026-10-12, the train paused at 0.36.3), and corrected the version count to 32 against the registry, where the Status line had drifted to 33.
- 2026-10-20 - Recorded the npm train resuming at 0.37.0 (2026-10-19, 33 versions total, the first release after the ten-day 0.36.3 pause) and refreshed the repository activity (pushed 2026-10-20) and monthly downloads (6,785, window to 2026-10-18).
- 2026-10-22 - Recorded the npm train at 0.37.1 (2026-10-20) and 0.37.2 (2026-10-21, 35 versions total) and refreshed the repository activity (pushed 2026-10-22); monthly downloads unchanged.
- 2026-10-24 - Recorded the npm train moving to 0.38.0 (2026-10-23, 36 versions total), refreshed the repository activity (pushed 2026-10-23), and recorded the trailing-month download trend falling again (7,613 to 2026-10-12, 6,785 to 2026-10-18, now 5,662 to 2026-10-22), with the Cautions churn line and the Bottom-line install figure aligned.
- 2026-10-26 - Recorded the npm train reaching 0.38.1 (2026-10-25, 37 versions total) and refreshed the repository activity (pushed 2026-10-26); trailing-month downloads unchanged.
- 2026-10-27 - Recorded the npm train reaching 0.38.2 (2026-10-26, 38 versions total) and the trailing-month install trend falling again (5,662 to 2026-10-22, now 5,365 to 2026-10-27, ten zero days inside the window), a third consecutive decline, with the Bottom-line install figure aligned; the repository push date is unchanged at 2026-10-26.
- 2026-10-31 - Refreshed the repository activity (pushed 2026-10-30) and re-read the trailing-month installs at 5,569 to 2026-10-30 (nine zero days), roughly flat against the prior 5,365 reading, pausing the three-decline string; PyPI/npm latest remains 0.38.2.
- 2026-11-01 - Refreshed the repository activity (pushed 2026-10-31); the npm train remains paused at 0.38.2.
- 2026-11-03 - Refreshed the repository activity (pushed 2026-11-02) and re-read the trailing-month installs at 5,480 to 2026-11-02 (eight zero days), again roughly flat against the prior 5,569 reading; the npm train remains paused at 0.38.2.
- 2026-11-07 - Refreshed the repository activity (pushed 2026-11-04 at the repository level, a side-branch push, with the default branch's latest commit dated 2026-11-01 per the digest ruling) and re-read the trailing-month installs at 5,118 to 2026-11-07 (seven zero days), roughly flat against the prior 5,480 reading; the npm train remains paused at 0.38.2.
- 2026-11-12 - Refreshed the repository activity (pushed 2026-11-10 with the default branch's latest commit dated the same day) and re-read the trailing-month installs at 4,736 to 2026-11-12 (six zero days), a decline against the prior 5,118 reading that ends the roughly-flat band, with the Bottom-line install figure aligned; the npm train remains paused at 0.38.2.
- 2026-11-14 - Refreshed the repository activity (a side-branch push on 2026-11-13 with the default branch's latest commit still 2026-11-10 per the digest ruling) and re-read the trailing-month installs at 5,055 to 2026-11-13, with the prior 4,736-to-11-12 reading backfilled to 4,972 two days later, so the brief decline reading resolves roughly flat against 5,118; the Bottom-line install figure aligned, and the npm train remains paused at 0.38.2.
- 2026-11-17 - Recorded the npm train resuming at 0.39.0 (2026-11-16, 39 versions total, the first release since the 0.38.2 pause), refreshed the repository activity (pushed 2026-11-17 with the default branch's latest commit the 0.39.0 release preparation), and re-read the trailing-month installs at 5,160 to 2026-11-17 (four zero days), roughly flat against the prior 5,055 reading.
- 2026-11-19 - Recorded the npm train moving on to 0.40.0 and 0.40.1 (0.40.1 published 2026-11-19, 41 versions total), refreshed the repository activity (pushed 2026-11-19 with the default branch's latest commit the 0.40.1 release chore), and re-read the trailing-month installs at 5,474 to 2026-11-18 (three zero days), roughly flat against the prior readings; corrected the peak-gap figure from about 1,000 to roughly 2,000 installs a month below the 7,613 October peak, where the flat-band wording had drifted stale.
- 2026-11-21 - Refreshed the repository activity (pushed 2026-11-20 with the default branch's latest commit the startup and incremental-refresh performance PR #500) and re-read the trailing-month installs at 5,536 to 2026-11-21 (two zero days), roughly flat against the prior readings; npm 0.40.1 remains latest across 41 versions.
- 2026-11-22 - Refreshed the repository activity (pushed 2026-11-22 with the default branch's latest commit the watcher startup catch-up and config classification PR #503) and re-read the trailing-month installs at 5,489 to 2026-11-22 (the in-progress fetch day counted at zero, no zero days among the completed days), roughly flat against the 5,536 reading to 2026-11-21; npm 0.40.1 remains latest across 41 versions.
- 2026-11-25 - Rotation re-verification re-fetched every cited URL live (the repository API, README, tools doc, npm registry, download range, and the zero-hit Algolia query) and recorded the tool surface growing from 16 to 20 portable tools, so 23 tools on MCP clients, Pi, and omp and 24 on the OpenCode plugin, with `architecture_context`, `code_communities`, and the four `repository_history_*` tools added to the What-it-is list the Cautions churn line's stale now-0.38.x wording dropped, and the install line aligned to the README's Codex and Claude Code marketplace plugins; refreshed the repository activity (pushed 2026-11-24 with the default branch's latest commit the six-dependency bump PR #509, 3 open issues) and re-read the trailing-month installs at 5,413 to 2026-11-24 (the final day still reading zero at fetch time), roughly flat; npm 0.40.1 remains latest across 41 versions.
- 2026-11-29 - Recorded npm 0.40.2 (2026-11-25, 42 versions) and re-read the trailing-month installs at 4,881 to 2026-11-29 (the final day still reading zero at fetch time), down about 12 percent against the prior window's 5,413 reading, which backfilled to 5,539 with its zero day filled, so the trend turns down after a flat month; recorded the docs PR #529 adding an architecture decision record for retaining MIT, the license itself unchanged; refreshed the repository activity (pushed 2026-11-29 with the default branch's latest commit that docs PR #529, dated 2026-11-27).
- 2026-12-01 - Re-counted the tool surface from the tools doc (still 20 portable, 3 knowledge-base, 5 prompts, 24 on the OpenCode plugin), refreshed the repository activity (pushed 2026-12-01, head #549) and re-read the trailing-month installs at 4,840 to 2026-11-29 with its final day backfilled; npm still at 0.40.2.
- 2026-12-03 - Refreshed the repository activity (pushed 2026-12-03, head #561) and re-read the trailing-month installs at 4,928 to 2026-12-01 with the final day counted at 151 and still open to backfill, roughly flat against the 4,840 reading to 2026-11-29 and down about 11 percent against the 5,413 reading to 2026-11-24; npm still at 0.40.2.
- 2026-12-05 - Refreshed the repository activity (pushed 2026-12-04, head #564, an SDK runtime dependency isolation fix) and re-read the trailing-month installs at 4,932 to 2026-12-03, flat against the 4,928 reading to 2026-12-01; npm still at 0.40.2.
- 2026-12-08 - Refreshed the repository activity (pushed 2026-12-07, head #580, a scoped re-embed strategy published with the branch catalog) and re-read the trailing-month installs at 4,980 to 2026-12-06, roughly flat against the 4,932 reading to 2026-12-03; the latest release is still v0.40.2.
- 2026-12-10 - Refreshed the repository activity (pushed 2026-12-10 with the default branch's latest commit the 0.41.0 release chore, #591, while npm still serves 0.40.2 at fetch time, 2 open issues) and re-read the trailing-month installs at 4,945 to 2026-12-08, roughly flat against the 4,980 reading to 2026-12-06.
- 2026-12-11 - Recorded npm 0.41.0 (published 2026-12-10, 43 versions, the GitHub release chore having landed on the registry) and re-read the trailing-month installs at 5,012 to 2026-12-09, roughly flat against the 4,945 reading to 2026-12-08; the repository activity is unchanged from the 2026-12-10 pass (pushed 2026-12-10, head the 0.41.0 release chore #591, 2 open issues).

- 2026-12-13 - Refreshed the repository activity (pushed 2026-12-12 with the default branch's latest commit the docs integration-modes clarification, #595, 3 open issues), re-counted the npm train holding at 0.41.0 across 43 versions, and re-read the trailing-month installs at 5,205 to 2026-12-12 (read 2026-12-13 from the range window with the point endpoint agreeing, no zero days), up about 4 percent against the 5,012 reading to 2026-12-09, with the Bottom-line install wording standing as written.

- 2026-12-14 - Recorded the head moving to the docs announcement (#596) that 0.41.0 was the final release published under both npm names (subsequent releases, fixes included, ship only as `open-codebase-index`, pinned legacy installs stay installable with no npm redirect, and the installation doc gained a migration section), aligned the Cautions rename line, refreshed the repository activity (pushed 2026-12-14, 3 open issues unchanged), and re-read the trailing-month installs at 5,208 to 2026-12-13 (no zero days), roughly flat against the 5,205 reading; npm still at 0.41.0 across 43 versions.
- 2026-12-15 - Rotation re-verification re-fetched every cited URL live (the repository API, README, tools doc, npm registry, download range, and the zero-hit Algolia query all up, the tools matrix still reading 20 portable tools, 3 knowledge-base tools, 5 prompts, and 24 on the OpenCode plugin), refreshed the repository activity (pushed 2026-12-14 with the default branch's latest commit unchanged, #596, 2 open issues), re-counted the npm train holding at 0.41.0 across 43 versions, and re-read the trailing-month installs unchanged at 5,208 to 2026-12-13 (no zero days).
- 2026-12-17 - Refreshed the repository activity (pushed 2026-12-17 with the default branch's latest commit the enrolled-source-fallback test coverage merge, #604, 5 open issues), re-counted the npm train holding at 0.41.0 across 43 versions, and re-read the trailing-month installs at 5,499 to 2026-12-15 (point endpoint), up about 6 percent against the 5,208 reading to 2026-12-13, with the explicit range window to 2026-12-16 reading 5,162 and its final day still at zero at fetch time.

## See also

- [Semantic code search in coding tools](../semantic-code-search/index.md) - the shipped-capability pattern this tool lets you self-host
- [Tree-sitter code chunking](../tree-sitter-chunking/index.md) - the parsing layer it builds on
- [Aider](../../harnesses/aider/index.md) - the graph-ranked, no-embeddings counterexample
- [OpenCode](../../harnesses/opencode/index.md) - the harness with the deepest documented plugin integration here

## References

- https://github.com/Helweg/open-codebase-index - repository: 221 stars (as of 2026-10-13), 38 forks, MIT, created 2026-01-13, pushed 2026-12-17 with the default branch's latest commit dated 2026-12-17, the enrolled-source-fallback test coverage merge #604, 5 open issues (GitHub API, as of 2026-12-17)
- https://github.com/Helweg/open-codebase-index/commit/cd4ac31 - the final-dual-npm-release announcement (#596): the CHANGELOG upgrade note stating it is the last release to publish and support both `open-codebase-index` and `opencode-codebase-index`, subsequent releases shipping only as `open-codebase-index`, pinned legacy versions remaining installable with npm not redirecting or upgrading them, and the installation doc's migration section replacing the aliases-remain-supported wording (fetched 2026-12-14 through the GitHub API)
- https://raw.githubusercontent.com/Helweg/open-codebase-index/main/README.md - hosts, highlights, pipeline, embedding providers, legacy package aliases (re-fetched 2026-12-15; the host matrix rows, the ocbi CLI, and the Jcode MCP-client note re-read unchanged)
- https://raw.githubusercontent.com/Helweg/open-codebase-index/main/docs/tools.md - the host surface matrix: 20 portable tools, 3 knowledge-base tools, 5 MCP prompts, 24 tools on the OpenCode plugin (re-fetched 2026-12-15: still 20 portable tools, 3 knowledge-base tools, 5 prompts, 24 on the OpenCode plugin)
- https://registry.npmjs.org/open-codebase-index - latest 0.41.0 published 2026-12-10, 43 versions since 2026-07-30 (re-fetched 2026-12-15: still 0.41.0 across 43 versions; 0.40.2 was published 2026-11-25, 0.40.1 on 2026-11-19, 0.40.0 on 2026-11-17, and 0.39.0 on 2026-11-16)
- https://api.npmjs.org/downloads/range/2026-11-04:2026-12-03/open-codebase-index - 5,162 downloads to 2026-12-16 (fetched 2026-12-17 from the range window 2026-11-17:2026-12-16 with its final day still at zero at fetch time and open to backfill), after 5,208 downloads in the trailing month to 2026-12-13 (fetched 2026-12-14 and re-read unchanged 2026-12-15 from the range window 2026-11-14:2026-12-13 with no zero days, the point endpoint agreeing), against the 4,932 downloads across the cited window of completed days (fetched 2026-12-05 with 2026-12-04 already in the range and read at zero; the prior window, 2026-11-02:2026-12-01, read 4,928 with its final day counted at 151 and still open to backfill, fetched 2026-12-03; the 2026-10-30:2026-11-29 window read 4,881 with its final day at zero at fetch time, so the completed-day total carried that reading, and re-read 4,840 on 2026-12-01 with that day backfilled at 108; the prior window, 2026-10-25 to 2026-11-24, read 5,413 on 2026-11-25 with its fetch day at zero and now reads 5,539 with no zero days; the prior 5,489 reading covered 2026-10-23:2026-11-22 with its fetch day in progress and counted at zero, and npm's point endpoints can serve stale windows, so figures come from explicit range calls; the 4,736-to-11-12 range reading backfilled to 4,972 on 2026-11-14; the 2026-11-13:2026-12-12 window read 5,205 on 2026-12-13 with no zero days, the point endpoint's 5,205 agreeing)
- https://api.npmjs.org/downloads/point/last-month/open-codebase-index - 5,499 downloads in the trailing month to 2026-12-15 (fetched 2026-12-17), up about 6 percent against the 5,208 reading to 2026-12-13 (fetched 2026-12-14, re-read unchanged 2026-12-15, no zero days), which was roughly flat against the 5,205 reading to 2026-12-12 (fetched 2026-12-13, no zero days), which was up about 4 percent against the 5,012 reading to 2026-12-09 (fetched 2026-12-11), which was roughly flat against the 4,945 reading to 2026-12-08 (fetched 2026-12-10), the 4,980 reading to 2026-12-06 (fetched 2026-12-08), and the 4,932 reading to 2026-12-03
- https://hn.algolia.com/api/v1/search?query=%22open-codebase-index%22&tags=story - the zero-hit footprint scan (re-verified zero hits 2026-12-15)
