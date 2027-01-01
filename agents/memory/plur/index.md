---
title: PLUR
created: 2026-10-14
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, mcp, local-first, open-source]
readability: 3
audience_notes: >
  Engineers running more than one coding agent who want one shared memory behind all of them,
  profiled against the capture plugins and the file-rooted stores.
  Assumes you know what MCP, hooks, and BM25-style lexical search are.
---

PLUR is a local-first shared-memory engine for AI coding agents: one store of plain-text YAML "engrams" at ~/.plur/ that every wired harness on the machine reads and writes through an MCP server and per-harness adapter plugins.

**Its bet is that memory should be shared across tools and owned as files: learn a correction in Claude Code, get it injected in Codex the same evening, and edit or delete the record in a text editor, because "the model is rented; your memory is owned."**

## What it is

Open-source Apache-2.0 TypeScript packages from plur-ai (@plur-ai/core, @plur-ai/cli, @plur-ai/mcp on npm) that store each memory as a typed YAML assertion validated against a published JSON Schema, with activation decay, hierarchical scopes, do/don't polarity, associations, optional temporal validity windows, and append-only episode records for what happened when.
Adapters (hooks plus plugins, not just tools) auto-inject memory for Claude Code, Codex, Cursor, OpenCode, OpenClaw, Hermes, Antigravity CLI, and DeepSeek Harness, while other MCP clients such as Windsurf and Gemini CLI get tools only; a Python SDK (published on PyPI as plur-memory since v0.25.1, imports still plur_ai) bridges LangChain and scripts to the same store.
Recall is fully local hybrid search (BM25 plus BGE embeddings plus reciprocal rank fusion) with a BM25 fallback when the embedder is slow, and a `plur dashboard` command serves a read-only loopback viewer in English and Chinese.
Sync is git over your own remotes, with scope-filtered pushes (shared remotes never receive personal or private engrams), and a PLUR Enterprise tier for team scopes is referenced without published prices.

## Status

**Active and shipping, young, with self-published benchmarks and no independent coverage yet.**
304 stars as of 2026-10-19, 37 forks, created 2026-03-19, pushed 2026-12-28, latest release v0.26.0 (December 28) with zero commits past its tag, Apache-2.0, as of 2026-12-29 (GitHub API; stars and forks as of 2026-10-19).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=plur-ai/plur&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=plur-ai/plur&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=plur-ai/plur&type=date&legend=top-left" />
</picture>

@plur-ai/core moved from 0.23.0 (published 2026-10-30) to 0.24.0 (2026-11-30) and 0.24.1 (2026-12-03, npm in sync at 0.24.1 as of 2026-12-05; first publish 2026-03-22, npm registry); v0.23.0 ships an experimental provenance release: the history log is hash-chained (each event carries its own hash and its predecessor's, `plur verify` reports edits made outside PLUR, exit 0 clean and 1 broken with each break and fork named, 2 unreadable and never reported clean), and session manifests can be stored on Swarm through an opt-in gateway, with nothing leaving the machine unless you turn Swarm storage on and every manifest upload and check carrying the experimental notice; v0.22.0 (October 22) shipped the enterprise first-install path (`plur-enterprise init` in a new @plur-ai/plur-enterprise package: device sign-in, tool configuration, and a kept hello-memory proof through the installed MCP connection), and the project was listed in awesome-claude-code on 2026-10-13.
v0.23.1 (November 18 as a tag, published as a GitHub release and on npm on November 19, with @plur-ai/core in sync at 0.23.1): the source-review security fixes carry a security section in the changelog, and their rules and repair entries are registered in the spec's guarantees.
v0.24.0 (November 30, with @plur-ai/core in sync at 0.24.0): agents get the memories recall finds, so what an agent is given at the start of a prompt is recall's own ranking (the memory `plur recall` would surface), injection follows that ranking, feedback reorders recall, pins from other projects and spaces stay out, and `plur pin` manages pins, measured on a 14,000-memory test store.
v0.24.1 (December 3) makes PLUR a Claude Desktop extension with a one-file install, sign-in with the server URL, and the same pins in every harness: the default `injection_budget` is 4,000 tokens (it was 2,000), defined once in core (`DEFAULT_INJECTION_BUDGET`) so every harness injects with the configured budget and the hard-coded 2,000 and 3,000 budgets are gone, and DeepSeek Harness 0.2 and a new Hermes release join the supported hosts.
The default branch moved on after v0.24.0 (November 30 to December 3) and shipped as v0.24.1 (December 3): a legacy entry that stays never holds the new key after sign-in, the planted evals re-anchored, adapter parity work, the reranker scoring in micro-batches under a 1024-token cap (#2007, the out-of-memory fix), write scopes following core's shared scope-name rule, headless memory turned on by a workspace `.plur.yaml` or a pre-written folder map while undecided folders stay off, path-store registration from an agent reserved for the owner, and the pin-marker lock wait always ending.
v0.25.0 (December 8, npm in sync at 0.25.0) consolidates the package line into one `@plur-ai/plur` package (the old `@plur-ai/cli` and `@plur-ai/mcp` keep working in this release, and npm lets only one own the `plur` command), ships Extensions for plugging in your own workflows, hooks on every save and search, and a ten-times-smaller install, and makes `plur init` install the embedding library, so an install that skips it searches by keyword only; the release notes also tell shared-repository sync users that earlier versions sent session summaries (take yours out with `plur sync --remove-notes`), make unknown or value-less flags exit 1, and require `plur remote --url` to run in a terminal or carry the folder question's nonce.
v0.25.1 (December 13) is the restructure release: 130,741 lines of product source became 122,609 (about 8,000 fewer) with the largest files split up, the migrate command and the OpenCode 1.x adapter package are gone (OpenCode support stays: `plur init --opencode` now installs the memory plugin that ships with the CLI, and users of the separate @plur-ai/opencode package stay on 0.25.0), the Hermes plugin builds on plur-memory, and the Python SDK is on PyPI for the first time as plur-memory (npm keeps the plur-ai name; imports stay plur_ai); it also checks rating or pinning a team memory through a named store the way forgetting is checked (#2033), stops old project-level PLUR hooks being taken as a folder's standing answer, gives wrong MCP tool calls a shorter validation answer, and carries a known folders.yaml comment-loss case hand-edits can trigger (no setting lost, comment retention planned for 0.26).
Its headline benchmark claims (full LongMemEval-S recall at 97.6 percent with a reranker, and Haiku with PLUR beating Opus without it at roughly ten times less cost) are self-published, with the harness public at plur-ai/plur-bench, a pinned corpus, and reproduction explicitly invited, but I found no independent reproduction or coverage of the project as of 2026-10-14.
The README has since broadened in three directions worth knowing before adopting: the benchmark page now reports answer accuracy separately from retrieval (60.5 percent end to end with the reranker stack, 52.0 for dumping full context, 5.5 with no memory, LLM-judged, still self-run), every engram carries an actor stamp in `provenance.origin` so a shared store shows who wrote each record, and indexing tiers by store size (plain YAML under 5,000 engrams, embedded Postgres from 5,000, a Postgres server beyond), with the caveat that the Postgres tier holds no embeddings, so semantic recall there scores in memory.
The engram specification is at v2.1 (March 2026) and now defines optional temporal validity windows (`valid_from`, `valid_until`) for time-scoped queries and expiration, typed entity references, episodic emotional weight, usage hit/miss tracking, and append-only episode records beside the engrams.
The default branch resumed after v0.25.1 (68 commits past the tag as of 2026-12-26, merged from the development line after the December 23 pass read no commit past the tag): the 0.26.0 train is in flight with learn completeness feedback, strict mode, and zero-drift CLI/MCP parity (#2091) at its head, carried by pre-release audit fixes (recurrence, pack projection, and unsent-content handling, #2107), beside the /packs install and global-scope gate fixes (#2070, #2092), graph anonymisation (#2083), harness-audit and meta-tool answers bounded under the 64 KB limit (#2100, #2102), the changelog's removed-exports docs (#2080), and the PGLite index closed when a CLI command finishes (#2085); the train shipped as v0.26.0 on December 28 (the paragraph below records it).
v0.26.0 (December 28, published after the December 26 pass read the 0.26.0 train in flight, zero commits past the tag as of 2026-12-29) ships that batch as the lean core, extensions, and Engram Format v2.1 cut: four first-party extensions, multi-harness `plur audit`, isolated pack projections, and Engram v2.1 with verticals and epistemics; the upgrade renames five MCP tools to noun-first family names, the old names kept through 0.26 with a deprecation warning on stderr and removed in 0.27 (`plur_meta_engrams` to `plur_meta_list`, `plur_extract_meta` to `plur_meta_extract`, and `plur_validate_meta` to `plur_meta_validate` among them, #1893, #1895).

## Strengths

- One shared store across harnesses is the actual product, not a side effect: scope tags and per-engram scoping keep project knowledge from leaking into other projects.
- Memory is plain YAML against an open, versioned spec, so it diffs in git, survives the engine, and can be corrected by hand.
- The benchmark harness is published and reproducible with the corpus pinned and CI-checked, which is rare among memory vendors and better than a bare claims table.
- Auto-injection adapters for eight harnesses attack the actual failure mode of tools-only memory, which is the model not choosing to call the tool under context pressure.

## Cautions

- The marketing-forward claims rest on self-run numbers; "Haiku plus PLUR beats Opus" is a vendor benchmark until someone else runs plur-bench.
- 0.x versioning on a six-month-old store format means schema churn is likely, and the adapters write into editor configs that `plur init` owns.
- The Codex adapter needs a manual hook-trust step that fails silently (zero exit code, no warning) until done, a support trap the README itself documents.
- The Enterprise tier is referenced with no public price, so the team-store path is a sales conversation, not a plan page.

## Pricing

Free and open under Apache-2.0, with local search making zero API calls and costing nothing per query.
A PLUR Enterprise tier for team scopes and remote team stores is referenced with no public price found as of 2026-10-24; v0.22.0 shipped the tier's first-install command in its own package, and a pricing page on plur.ai still does not exist (404, re-checked 2026-12-03).

## Compared to

[claude-mem](../claude-mem/index.md) runs the same capture-and-reinject job on SQLite with a hundred times the adoption and deeper Claude Code integration; choose PLUR when one store must serve several harnesses rather than one plugin serving one deeply.
[Basic Memory](../basic-memory/index.md) is the other file-rooted memory, a markdown knowledge base the agent grows over MCP without auto-injection hooks; choose PLUR when capture should be automatic and recall tuned by feedback rather than curated by hand.
[Zep](../zep/index.md) is the opposite pole, a hosted multi-user engine with bi-temporal validity and provenance; choose Zep when memory must serve users server-side and survive audit, not when one developer owns the store.

## Bottom line

Recommended for a developer running several coding agents on one machine who wants one correctable, inspectable memory behind all of them.
Not for multi-user products needing server-side per-user isolation, and not for anyone who requires independently verified benchmark numbers before adopting a dependency.

## Changes
- 2026-10-14 - Created.
- 2026-10-24 - Rotation re-verification: every cited URL re-fetched live (repository API, README, the engram spec, the benchmark page, plur-bench, npm), and recorded v0.22.0 (October 22) shipping the enterprise first-install command in a new @plur-ai/plur-enterprise package and v0.22.1 (October 22) fixing stale sign-in cleanup; npm in sync at 0.22.1, pricing still unpublished.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup: the light-theme source carried the dark-theme parameter; it now points at the default chart.
- 2026-10-29 - Rotation re-verification: every cited URL re-fetched live (repository API and README, the engram spec, the benchmark page, plur-bench, npm), npm in sync at 0.22.1, pricing still unpublished, and recorded the spec's v2.1 temporal-validity windows and episode records, the benchmark page's separate answer-accuracy figure (60.5 percent with the reranker stack versus 52.0 full-context and 5.5 none), per-engram actor stamps in provenance.origin, and the size-tiered indexing backends; the push date refreshed to 2026-10-29.
- 2026-11-01 - Recorded v0.23.0 (October 30), the provenance release: a hash-chained history log with `plur verify` naming each break and fork made outside PLUR (unreadable never reported clean), checkpoints and session manifests, and opt-in experimental Swarm manifest storage with nothing leaving the machine unless enabled; npm re-verified at 0.23.0, and the feature matrix's PLUR audit cell moved to the hash-chained log.
- 2026-11-08 - The November 8 pushed_at movement resolved to side branches again, with the default branch still quiet since the v0.23.0 train; no facts changed.
- 2026-11-11 - Volatile re-verification: the 2026-11-09 pushed_at movement resolved to further side branches with the default branch still quiet since the v0.23.0 train; no facts changed.
- 2026-11-15 - Volatile re-verification: the 2026-11-14 pushed_at movement resolved to further side branches with the default branch still quiet since the v0.23.0 train; no facts changed.
- 2026-11-19 - Recorded v0.23.1 (November 18): the source-review security fixes, shipped as a tag without a GitHub release and without an npm publish yet (all three public packages still at 0.23.0), with a security section in the changelog and the fixes' rules and repair entries registered in the spec's guarantees; the push date refreshed to 2026-11-18.
- 2026-11-20 - The v0.23.1 publication gap closed after the prior record: the tag now has its GitHub release object (published November 19) and npm carried the publish with @plur-ai/core in sync at 0.23.1.
- 2026-11-25 - Volatile re-verification: the pushed_at movement resolved to side branches with the default branch showing no commit since the November 18 publish; v0.23.1 stays the latest release, and the push date refreshed to 2026-11-24.
- 2026-11-29 - Volatile re-verification: the pushed_at movement to 2026-11-28 resolved to side branches with the default branch showing no commit since the November 18 publish; v0.23.1 stays the latest release, and the push date refreshed.
- 2026-12-01 - Recorded v0.24.0 (November 30, npm in sync at 0.24.0): agents get the memories recall finds, with injection following recall's ranking, feedback reordering recall, pins from other projects and spaces kept out, and `plur pin` managing pins; the pending November 30 default-branch batch (legacy scope entries after sign-in, re-anchored evals, adapter parity) noted; repaired the Status lead, which still read 0.23.0 as current; the push date refreshed to 2026-11-30.
- 2026-12-03 - Volatile re-verification: no release after v0.24.0 (a 0.24.1 changelog is drafted on the default branch); recorded the pending December 2-to-3 default-branch batch (the reranker micro-batching under a 1024-token cap, shared scope names for write scopes, headless memory through a workspace `.plur.yaml` or folder map with undecided folders off, owner-only path-store registration, and the pin-marker lock wait always ending); the pricing page at plur.ai still answers 404; the push date refreshed to 2026-12-03.
- 2026-12-05 - Recorded v0.24.1 (December 3): PLUR as a Claude Desktop extension, one `injection_budget` default of 4,000 tokens (was 2,000) shared by every harness, DeepSeek Harness 0.2, and a new Hermes release, with the December 2-to-3 default-branch batch shipping as the release; the push date refreshed to 2026-12-04.
- 2026-12-07 - Volatile re-verification: the releases endpoint still reads v0.24.1 (December 3) as the latest release and the compare API shows no commit after its tag, so the pushed_at movement to 2026-12-07 is side branches; the push date refreshed.
- 2026-12-09 - Recorded v0.25.0 (December 8, npm in sync at 0.25.0): the package line consolidated into one `@plur-ai/plur` package, Extensions for plug-in workflows, hooks on every save and search, a ten-times-smaller install, and `plur init` installing the embedding library (keyword-only search until it runs), with the shared-repository disclosure that earlier versions sent session summaries; the push date refreshed to 2026-12-08.
- 2026-12-11 - Volatile re-verification: no release object after v0.25.0; recorded the pending December 11 release-branch merges (release/0.25.1 with the retired migrate package's manifest and test configs moving with the package and the evals files kept until the change ships, merged through the proofs and evals branches with a backmerge of main after the 0.25.0 release); the push date refreshed to 2026-12-11.
- 2026-12-13 - Volatile re-verification: no release object after v0.25.0; the release train moved, the v0.25.1 release commit landing on main December 13 with no tag or release object yet (the release/0.25.1 train the 2026-12-11 bullet recorded shipped its commit), and the install smoke now also runs from its temp folder by its resolved path, expects no semantic-search hint after an upgrade from 0.25.0 or later, and runs from the latest published version as release.sh does; the push date refreshed to 2026-12-13.
- 2026-12-14 - Recorded v0.25.1 (December 13), the restructure release (130,741 lines of product source becoming 122,609) removing the migrate command and the OpenCode 1.x adapter package (OpenCode support stays through the CLI-shipped memory plugin), the Hermes plugin rebuilt on plur-memory, and the Python SDK on PyPI for the first time as plur-memory, with named-store checks on rating and pinning, project hooks no longer taken as a folder's standing answer, and the folders.yaml comment-loss caveat; the 2026-12-13 no-release-object state resolved; the push date refreshed to 2026-12-14.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched live (the repository, README, the engram spec, the benchmark page, plur-bench, npm, and the awesome-claude-code listing); no release after v0.25.1 with @plur-ai/core in sync at 0.25.1 and the default branch quiet since the release; the benchmark page re-read with the 97.6 percent recall headline unchanged and plur.ai/pricing still answering 404; the push date re-read at 2026-12-13.
- 2026-12-18 - Volatile re-verification: no release after v0.25.1; the pushed_at movement to 2026-12-17 sits outside the default branch (no commit past the v0.25.1 tag); no facts changed.
- 2026-12-20 - Volatile re-verification: no release after v0.25.1; the pushed_at movement to 2026-12-19 sits outside the default branch (its newest commit stays the December 13 merge of #2058); no facts changed.
- 2026-12-22 - Volatile re-verification: no release after v0.25.1 and no commit past the tag (the pushed_at movement to 2026-12-21 sits outside the default branch, whose newest commit stays the December 13 merge of #2058); no facts changed.
- 2026-12-23 - Volatile re-verification: no release after v0.25.1 and no commit past the tag (the pushed_at movement to 2026-12-23 sits outside the default branch, whose newest commit stays the December 13 merge of #2058); no facts changed.
- 2026-12-26 - Volatile re-verification: no release after v0.25.1; recorded the 0.26.0 train reaching the default branch (68 commits past the tag, merged from the development line after the December 23 pass read no commit past it: learn completeness feedback, strict mode, and zero-drift CLI/MCP parity #2091 with its pre-release audit fixes #2107, the /packs install and global-scope gate fixes #2070 and #2092, graph anonymisation #2083, audit and meta-tool answers bounded under 64 KB #2100 and #2102, and the PGLite index closed on CLI exit #2085); the push date refreshed to 2026-12-24.
- 2026-12-29 - Volatile re-verification: recorded v0.26.0 (December 28, published after the December 26 pass read the 0.26.0 train in flight, the lead moved, zero commits past the tag): the lean core, four first-party extensions, multi-harness `plur audit`, isolated pack projections, and Engram Format v2.1, with five MCP tools renamed to noun-first family names under deprecation aliases through 0.26 (#1893, #1895); the push date refreshed to 2026-12-28.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched live (the repository, README, the engram spec, the benchmark page, plur-bench, npm, the awesome-claude-code listing); no release after v0.26.0 with zero commits past the tag (the pushed_at movement to 2026-12-31 sits outside the default branch), npm in sync at 0.26.0 (2026-12-28), and plur.ai/pricing still answering 404.

## See also

- [claude-mem](../claude-mem/index.md) - the adoption leader of the same capture-and-reinject kind, SQLite where PLUR is YAML
- [Basic Memory](../basic-memory/index.md) - the file-rooted MCP knowledge graph that shares PLUR's ownership thesis without its auto-injection
- [Engrim](../engrim/index.md) - the other local-first cross-CLI store, provenance-first on one SQLite file
- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the shared-feature comparison PLUR now sits in
- [Context Management Patterns](../../context-management-patterns/index.md) - the broader context techniques memory injection competes with

## References

- https://github.com/plur-ai/plur - the repository: Apache-2.0 license, adapter matrix, 304 stars as of 2026-10-14
- https://raw.githubusercontent.com/plur-ai/plur/main/README.md - architecture, the harness support table, engram model, and sync semantics
- https://plur.ai/spec.html - the engram spec: typed assertions, activation model, scopes, and the published JSON Schema
- https://plur.ai/benchmark.html - the benchmark methodology behind the recall and cost claims
- https://github.com/plur-ai/plur-bench - the reproducible benchmark harness with the pinned corpus
- https://registry.npmjs.org/@plur-ai/core - publish history: 0.22.1 on 2026-10-22, first publish 2026-03-22
- https://github.com/hesreallyhim/awesome-claude-code - the listing that surfaced this note (PLUR added 2026-10-13)
- https://github.com/plur-ai/plur/releases/tag/v0.24.0 - the v0.24.0 release notes (published 2026-11-30)
