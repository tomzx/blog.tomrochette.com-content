---
title: Basic Memory
created: 2026-10-06
updated: 2026-12-22
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, mcp, knowledge-base, markdown]
readability: 3
audience_notes: >
  Engineers using Claude, Codex, or Cursor who want their agent's knowledge to persist as
  markdown files they can also open and edit themselves.
  Assumes you know what an MCP server is.
---

Basic Memory is an AGPL-3.0 local-first knowledge base for AI agents: a Python MCP server that reads and writes markdown notes on your disk, links them into a knowledge graph through observations and wikilinks, and layers semantic search on top, with an optional paid cloud.

**Its bet is that the files remain the source of truth and everything else, the graph, the search, the sync, is a view over them, so the human and the agent edit the same notes.**

## What it is

A Python MCP server from Basic Machines (PyPI basic-memory 1.0.0, Python 3.12+), usable from any MCP client: Claude, Codex, Cursor, ChatGPT, with a Hermes Agent memory-provider plugin in the repository's integrations directory.
Notes are Obsidian-compatible markdown with observations and wikilinks that compound into a knowledge graph.
Search is semantic with optional cross-encoder reranking for hybrid and vector results.
Every tool is tagged with behavior hints (read-only, destructive, idempotent) for progressive tool discovery, so agents pick the right tool without probing.
The cloud adds cross-device sync, browser and mobile access, and shared workspaces; the local server stays free and air-gapped.

## Status

**Active and mid-scale, with a thin public-discussion footprint.**
4,237 stars with the repository pushed 2026-12-22, created 2024-12-02, stars as of 2026-11-29 (GitHub API, push date re-checked 2026-12-22).

The default branch moved on after the November 26 addition (November 27 to 29, unreleased, v1.1.0 since December 6 the latest release with PyPI in sync at 1.1.0): a host-verified person can unlock a locked note, indexing resolves only the links a note write can affect, sync forgets an entity checksum when its index ends superseded and marks refused promotions as external changes, and search timeouts answer with a bounded 504 that records the vector scan plan.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=basicmachines-co/basic-memory&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=basicmachines-co/basic-memory&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=basicmachines-co/basic-memory&type=date&legend=top-left" />
</picture>

The default branch moved on again (December 4, since shipped by v1.1.0): the v1.1.0 changelog entry was added to the docs, the CLI stops installing and upgrading with `--prerelease=allow` and announces minor releases instead of auto-installing them, transient OpenAI embedding failures are classified as retryable 503s with a new `semantic_embedding_timeout` setting, and the embedding 503 hint points at `mode='text'`.
The default branch moved on after v1.0.0 (December 1 to 3, unreleased): the README replaced its ended beta price with the current Cloud plans, the ChatGPT plugin's top-level description was shortened and memory-start left out of its bundle, and the Claude Code plugin's `bm-setup` command was renamed `bm-claude-code-setup`.

The registry-lag record ended: PyPI moved to 0.24.1 on 2026-10-23, in sync with the repository's tagged releases, after two months pinned at 0.23.2.
**The 1.0 line shipped as v1.0.0 on 2026-10-29, with PyPI in sync**: the MCP server's tools are replaced one for one by bm_* tools (bm_read, bm_write, bm_edit, bm_move, bm_delete, bm_search, bm_find, bm_list, bm_context, bm_project, bm_project_delete, bm_schema) with changed arguments, shared parameter types, and typed error refusals, note and search tools require an explicit project in multi-project setups, and the line adds bm doctor, a read-only self-test that reports real-project problems with the fixing command, plus a memory-doctor skill that teaches an agent to run it; the release also refuses note creates and updates whose path leaves the project.
The Hacker News record is a 4-point Show HN in March 2025 (0 comments) and a 2-point third-party story in February 2026, so the 4.1k stars came through the MCP-ecosystem channels (registry listings, Discord) rather than public debate.
The post-1.0 fix train (2026-11-01 and 02) speeds the file-conflict check with two indexed columns (one query instead of a per-project scan on every write), stops a folder named like the project from colliding with its root note's permalink, refuses note moves onto paths equivalent to another note (case and Unicode twins), and conforms the Hermes Agent memory-provider plugin to Hermes v0.22's provider contract (inline capture on Hermes's worker thread, per-profile provider instances, and a new transcript note per session switch linked by a continues relation).
The November 4 fixes (pending release) start watching a newly added project right away and embed a caught-up project in the background instead of the watcher loop, rank Postgres prefix queries by the words typed with title scoring, stop recording a note's created_at after its updated_at, write CLI output as UTF-8 on Windows, and let the searching server own the similar-notes floor.
The November 5-to-7 train (pending release) is performance and fixes: note-resolve answers cached, vector search rows ranked in the database with search-byte counting, each path checked once per storage-event batch, the exact count dropped from search, hybrid legs run concurrently, non-numeric values dropped from numeric metadata filters, frontmatter btree indexes that reject long values removed, semantic search freshness reported to Cloud, local and cloud projects listed together when a project is unknown, and note formatting with format_on_save removed (breaking); PyPI stays at 1.0.0.
The November 11 train (pending release) restructures the MCP surface again: bm_schema and bm_project each split into one tool per operation and the `memory://ai_assistant_guide` resource dropped (all three breaking), bm_move now carries the destructive hint, bm_write's similar-notes probe made informational so a failed probe never fails the write, a memory-start skill added for a new user's first session, and the ChatGPT plugin rebuilt from checked-in configuration with permalink and search-boundary fixes beside it; PyPI stays at 1.0.0.
The November 12-to-13 train (still pending) keeps the fix cadence: cloud discovery connects shortened with fixed timeout messages, tool errors given structured content that fits the output schema, cloud-sync project names matched in any spelling, the Hermes integration running the bm and uv that PATH names and no longer orphaning a restarted bm mcp at shutdown, SessionStart hook environments compiled with a 45-second budget, the asyncpg import dropped from SQLite startup, and the ChatGPT upload built in portable format; PyPI stays at 1.0.0.
The November 14-to-15 pending train is API-side: each project's change journal is exposed at /v2/projects/{id}/changes, the directory tree carries file checksums, and scoped search's post-search reads run on one session with Server-Timing headers.
The pending train extended (November 15 to 16): folder deletes now journal every note they remove, note changes arriving through the storage layer are journaled too, the MCP tool stack stays out of the SessionStart brief, one-word Postgres text searches run through the indexed operand path, and each step of an accepted note write is timed in its own span; PyPI stays at 1.0.0.
The pending train continued (November 19 to 24, still unreleased on PyPI at 1.0.0): the Memory Master note is never overwritten by a skill, workspace-qualified projects route to their cloud workspace, ingestion-run notes take their source file's name, cached resolve answers from the earlier resolver are no longer served, queued note-file deletes are skipped when a note lives at the path again, hosts keep build_context inside the seed project, frontmatter is built from a mapping, and fastmcp moved to 4.2.0.

The train extended on November 26 (still unreleased, PyPI at 1.0.0): trusted notes can be served as MCP skills, and FastMCP moved to 4.2.6.

Latest release v1.1.0 (December 6, PyPI in sync at 1.1.0 as of 2026-12-07) shipped the tracked December 4 batch and added OpenClaw project reuse, `bm_schema` guidance that works without the bm CLI, a missing project refused with a recovery hint, first-note onboarding offered only for empty projects, the Hermes plugin conformed to Hermes v0.22's provider contract, read-cache hits served without raising, narration spans at debug level, n-gram builds without per-character scanning, file-path conflict checks through indexed columns, a note's created_at never recorded after its updated_at, UTF-8 CLI output on Windows, and CI running the full suites on all cores with a coverage floor. The default branch moved on after it (December 6 to 11, unreleased): every v1.1.0 breaking change listed under Breaking Changes in the docs, fastmcp 4.2.7 pinned in core and plugins, the December 7-to-8 batch (note.changed MCP events emitted after journal commits and carrying the signed-in person's user id once the read cache retires, Postgres migration indexes built concurrently with search_index and file-path-alias indexes, batch links resolved against one identity snapshot, and a Pi native-MCP setup guide), and the December 11 additions (a Basic Memory capability for Pydantic AI agents, `bm ci` synthesizing on Pydantic AI and collecting runs outside Actions, a note write failing fast when it waits too long on a lock, and memory-lifecycle skill docs using the note type's own status values), and the December 12-to-13 additions (a Basic Memory browser inside Pi for browsing and editing notes, Pi wiki links resolved from the source note with relative links and graph contracts aligned, Pi graph-node search results shown, prose between rules kept visible, server-parsed frontmatter used in local Pi installs, filtered Hermes recall supported, picoschema validation checking declared frontmatter types, MCP paths treated as relative when a project is supplied, extractor pipes closed before the worker-exit wait with the caller kept responsive during portal cleanup and document extraction workers run on Windows, empty pages distinguished in filtered note searches, note types carrying a slash accepted in schema diff, and schema definitions reserved for their target type, beside CI and test-suite speedups).

The pending train extended (December 14 to 15, unreleased): the four December 14 additions already recorded (embedding floors calibrated with the English reranker guarded for multilingual modes, strict wikilinks resolved in one bounded batch request, local note freshen repairs pinned, core note-tool round trips under test guards) beside the same day's write-path and observation work (note edits reusing unchanged observations with only changed note sections updated, unchanged vector manifest rows and PostgreSQL search chunks kept, Markdown parsing shared across note writes, matching full-text chunks skipped on transfer, frontmatter updates read back once with body bytes preserved, an emptied Wiki folder removed when one of its generated pages is deleted, a pinned server refusing a project selector it does not own, identical note creates acknowledged, cloud workspace billing usage shown in the CLI, materialization enqueue failures bounded to the accepted version, SQLite lock recovery pinned, Windows regression cases made portable, and Markdown observations restricted to list items), and the December 15 additions (observations listed by recorded and valid time with timelines documented, observations ranked by semantic or hybrid search, and the bm_observations skills doc teaching dated and ranked facts).

The pending train extended (December 16 to 21, unreleased, PyPI still at 1.1.0, 140 commits past the v1.1.0 tag): the December 16-to-17 additions already recorded (picoschema enforced on writes when a schema opts in #2390, the 1.0 bm_* tool contract exposed in OpenClaw #2382, and heading anchors resolved in bm_read and note wikilinks #2386, with the skills document-enrichment guidance and its opt-in eval #2389), the December 18 wave (multilingual hybrid hits ranked by local passage overlap #2399, staged Jev decisions opt-in for hybrid search #2408, recall benchmarks on fixed candidates #2407 and multilingual lexical recall #2396, a note's vector chunk writes serialized under an entity advisory lock #2404, NUL bytes stripped before Postgres text writes #2403, oversized wikilink targets kept from aborting relation persistence #2402, ordered-phrase retries on empty unspaced text searches #2397, insert_after_section inserting after the section body #2409, and the graph no longer eager-loaded on project-root listings #2401), and the December 21 additions (MCP path and directory aliases with natural-language since windows normalized #2416, and server instructions tightened with the non-assertion guidance moved to bm_observations #2415).

## Strengths

- **Plain markdown on your disk is the canonical store**, so exit is git and the human side already has a mature editor in Obsidian.
- The agent and the human write to the same files with sync keeping them in step, which most agent-memory products only pretend to offer.
- Semantic search with optional reranking is a step past the FTS-only local stores in this category.
- Behavior-tagged tools (read-only, destructive, idempotent) cut the wasted context of agents probing what tools do.

## Cautions

- **AGPL-3.0 is the only non-permissive local license in this category**: fine to use, restrictive if you embed the server in a product.
- **The beta's locked-for-life cloud rate was retired within a day of this note's creation, and the per-seat ladder that replaced it lasted five weeks before the workspace-credit restructure of November 8**, which is exactly the repricing the beta language invited, so treat early rates here as non-binding.
- PyPI lags the repository by weeks, so current fixes mean installing from source.
- The knowledge graph is only as good as the agent's linking discipline, the same statistical-adherence problem the file conventions have, with a graph view added.
- Public scrutiny is thin: two threads totaling 6 points, no independent reviews found.

## Pricing

Local server: free, AGPL-3.0, all data on your disk.
Cloud: $19/month per workspace (2 members, 1,900 usage credits included, 7-day trial), as of 2026-12-03.
Pro: $99/month (5 members, 9,900 credits, scoped API keys).
Business: $249/month (25 members, 24,900 credits, audit logs, granular permissions), with SSO and HIPAA BAA as paid add-ons.
Usage credits cost $0.01 each and pay for your model calls, the web app, and Basic Memory's agents; members cost nothing extra up to the plan's limit.
The per-seat Team and Business ladder is gone.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-06 | Cloud, Teams | Baseline: local free (AGPL-3.0), Cloud $15/mo beta locked ($12.50/mo yearly), 7-day trial, Teams same per-user price. | [basicmemory.com](https://basicmemory.com) |
| 2026-10-07 | Team, Business, Agent Infrastructure | The locked-for-life beta retired: Team $15/seat/mo (volume $13/seat at 10+, $12 at 20+), Business $30/seat/mo (SSO, audit, HIPAA hosting), Agent Infrastructure custom credits. | [basicmemory.com/pricing](https://basicmemory.com/pricing) |
| 2026-11-08 | Cloud, Pro, Business | The per-seat ladder replaced: Cloud $19/mo per workspace (2 members, 1,900 credits), Pro $99/mo (5 members, 9,900 credits, scoped API keys), Business $249/mo (25 members, 24,900 credits, audit logs, granular permissions), usage credits at $0.01 each, SSO and BAA now paid add-ons. | [basicmemory.com/pricing](https://basicmemory.com/pricing) |

## Compared to

- [Cabinet](../cabinet/index.md): both are markdown knowledge bases; Cabinet brings its own onboarded agent team and scheduler, Basic Memory is a server your existing agent talks to through MCP.
- [File-based agent memory](../file-based-agent-memory/index.md): the raw convention costs nothing and lives in the repo; Basic Memory adds the graph, semantic search, and cross-machine sync on top.
- [Memoryfields](../memoryfields/index.md): a portable format spec with minimal tooling, where Basic Memory is a working server; Memoryfields for transport between parties, Basic Memory for daily use on one disk.

## Bottom line

**Recommended for solo Claude or Codex users who want durable, Obsidian-editable agent memory without running a graph stack.**
Not for products embedding a memory engine (AGPL); teams get live shared workspaces with roles, though governance tooling (audit logs, granular permissions, and the SSO and BAA add-ons) starts at the $249 Business plan.

## Changes

- 2026-10-06 - Created from the 2026-10-06 entrant scan, with six fetched sources and the thin-discussion footprint plus the beta-pricing terms recorded as the critical angles.
- 2026-10-07 - Added the basicmachines-co/basic-memory star history chart to the Status section.
- 2026-10-07 - The cloud pricing restructured: the $15/mo locked-for-life beta retired in favor of Team $15/seat/mo with volume tiers, a new Business $30/seat/mo tier, and a custom credit-based Agent Infrastructure tier (Price history row); Teams moved from early to live with roles; the beta-repricing caution rewritten.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched live, no facts changed (the pricing page's schema.org data still lists Local $0, Team $15/seat, Business $30/seat; PyPI still 0.23.2 from 2026-08-25; the repository pushed 2026-10-16 as recorded).
- 2026-10-24 - Correction: the registry-lag record ended, PyPI moved to 0.24.1 on 2026-10-23 in sync with the repository's v0.24.1 tag, after two months pinned at 0.23.2.
- 2026-10-27 - Recorded the unreleased 1.0 line accumulating on main: the bm_* MCP tool replacement with typed refusals, explicit project arguments in multi-project setups, and the bm doctor self-test with its memory-doctor skill, published in the changelog's Unreleased section with a working migration guide and not yet in a release.
- 2026-10-30 - Recorded the v1.0.0 release (October 29, PyPI in sync): the bm_* tool line shipped as prepared, with shared parameter types and refusals for the bm_* tools and a fix refusing note writes whose path leaves the project.
- 2026-11-03 - Recorded the post-1.0 fix train (November 1 and 2): indexed file-conflict lookups, the folder-named-like-the-project permalink fix, note-move rejections on equivalent paths, and the Hermes plugin conformed to Hermes v0.22's provider contract (inline ordered capture, per-profile providers, session-switch notes); the PyPI figure in the opening moved to 1.0.0 and the push date refreshed to 2026-11-02.
- 2026-11-04 - Recorded the pending November 4 fixes: newly added projects watched immediately with caught-up projects embedded in the background, Postgres prefix queries ranked by the words typed, created_at no longer recorded after updated_at, UTF-8 CLI output on Windows, and the searching server owning the similar-notes floor; the push date refreshed to 2026-11-04.
- 2026-11-08 - Recorded the pricing restructure (November 8): the per-seat Team and Business ladder replaced by Cloud $19/mo per workspace (2 members, 1,900 credits), Pro $99/mo (5 members, 9,900 credits, scoped API keys), and Business $249/mo (25 members, 24,900 credits) with metered $0.01 credits and SSO/BAA as paid add-ons (Price history row); recorded the November 5-to-7 pending performance train with its breaking removal of note formatting and format_on_save, PyPI still at 1.0.0; the push date refreshed to 2026-11-07.
- 2026-11-11 - Recorded the pending November 11 MCP restructure (bm_schema and bm_project split into one tool per operation, the ai_assistant_guide resource dropped, bm_move marked destructive, bm_write's probe made informational, a memory-start skill, and ChatGPT plugin packaging fixes), PyPI still at 1.0.0; corrected the Bottom line's governance-starts-at figure to the $249 Business plan, which the November 8 restructure had left stale at the retired $30 seat; the push date refreshed to 2026-11-11.
- 2026-11-13 - Volatile re-verification: the pending November 12-to-13 train recorded (Hermes PATH and shutdown fixes, structured MCP tool errors, cloud-sync project-name case matching, the asyncpg startup-import removal, the portable-format ChatGPT upload, and the setup man page), PyPI still at 1.0.0, and the push date refreshed to 2026-11-13.
- 2026-11-15 - Volatile re-verification: the pending November 14-to-15 API train recorded (each project's change journal at /v2/projects/{id}/changes, file checksums in the directory tree, and scoped search's post-search reads on one session with Server-Timing), PyPI re-verified at 1.0.0, and the push date refreshed to 2026-11-15.
- 2026-11-16 - Recorded the pending train's extension (November 15-16): folder deletes journal every removed note, storage-arriving note changes are journaled, the SessionStart brief drops the MCP tool stack, one-word Postgres searches use the indexed operand path, and note-write steps get per-step timing spans; PyPI still at 1.0.0, and the push date refreshed to 2026-11-16.
- 2026-11-19 - Volatile re-verification: the pending train's November 17-to-18 commits recorded (a stored file can replace a projector note that never reached storage, X.ai.md resolves by its path instead of its sibling X.md, and the storage-rename journal test is content-neutral on Windows); PyPI re-verified at 1.0.0, and the push date refreshed to 2026-11-18.
- 2026-11-25 - Rotation re-verification: every cited URL re-fetched live with no dead source, and the pending November 19-to-24 fix train recorded (the Memory Master note never overwritten by a skill, workspace-qualified project routing, stale resolve answers retired, queued deletes skipped for living notes, fastmcp 4.2.0); PyPI re-verified at 1.0.0 with no release after v1.0.0, and the push date refreshed to 2026-11-24.
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched and live, and the pricing page re-read with no price change; recorded the pending November 26 addition (trusted notes served as MCP skills); PyPI re-verified at 1.0.0.
- 2026-11-29 - Volatile re-verification: no release after v1.0.0; recorded the pending November 27-to-29 default-branch batch (host-verified unlock of a locked note, link resolution scoped to a note write, the superseded-index and refused-promotion sync fixes, and the bounded 504 on search timeouts); the push date refreshed to 2026-11-29.
- 2026-12-01 - Volatile re-verification: no release after v1.0.0; recorded the pending December 1 default-branch fix (wiki projector pages rewritten only when their content changes); the push date refreshed to 2026-12-01.
- 2026-12-03 - Volatile re-verification: no release after v1.0.0; recorded the pending December 1-to-3 default-branch batch (the README replacing its ended beta price with the current Cloud plans, the ChatGPT plugin bundle changes, and the Claude Code plugin's `bm-claude-code-setup` rename); pricing re-read unchanged (Cloud $19/mo, Pro $99/mo, Business $249/mo per workspace, as of 2026-12-03); the push date refreshed to 2026-12-03.
- 2026-12-05 - Volatile re-verification: no release after v1.0.0 (PyPI at 1.0.0); recorded the pending December 4 default-branch batch (the v1.1.0 changelog entry, the CLI no longer installing or upgrading with `--prerelease=allow` and announcing minor releases instead of auto-installing them, transient embedding failures classified as retryable 503s with `semantic_embedding_timeout`); the push date refreshed to 2026-12-04.
- 2026-12-07 - Recorded v1.1.0 (December 6, PyPI in sync at 1.1.0): the tracked December 4 batch shipped with OpenClaw project reuse, `bm_schema` guidance without the bm CLI, the Hermes plugin on Hermes v0.22's provider contract, read-cache and conflict-check performance fixes, UTF-8 CLI output on Windows, and a CI coverage floor; recorded the four post-release commits (every v1.1.0 breaking change listed under Breaking Changes, fastmcp 4.2.7 pins); the push date refreshed to 2026-12-07.
- 2026-12-09 - Volatile re-verification: no release after v1.1.0 (PyPI in sync at 1.1.0); recorded the December 7-to-8 default-branch batch (`bm_write` gaining a `replace_frontmatter` opt-in, `note.changed` MCP events emitted after journal commits and carrying the signed-in person's user id once the read cache retires, Postgres migration indexes built concurrently with search_index and file-path-alias indexes, batch links resolved against one identity snapshot, and a Pi native-MCP setup guide); the push date refreshed to 2026-12-09.
- 2026-12-11 - Volatile re-verification: no release after v1.1.0 (PyPI in sync at 1.1.0); recorded the pending December 11 default-branch additions (a Basic Memory capability for Pydantic AI agents, `bm ci` synthesizing on Pydantic AI and collecting runs outside Actions, a note write failing fast when it waits too long on a lock, and memory-lifecycle skill docs using the note type's own status values); the push date refreshed to 2026-12-11.
- 2026-12-12 - Volatile re-verification: no release after v1.1.0 (PyPI in sync at 1.1.0); recorded the December 11-to-12 default-branch additions (a note save returning before its search refresh and graph publish, and project-qualified BasicMemory references resolving in integrations); the push date refreshed to 2026-12-12.
- 2026-12-13 - Volatile re-verification: no release after v1.1.0 (PyPI in sync at 1.1.0); recorded the December 12-to-13 default-branch additions (the Basic Memory browser inside Pi with source-note wiki links, relative links, and graph-node search results, prose between rules kept visible, server-parsed frontmatter in local Pi installs, filtered Hermes recall, picoschema frontmatter type checks, MCP paths relative under a project, extractor pipe and Windows worker fixes, empty-page distinction in filtered searches, slashed note types in schema diff, and schema definitions reserved for their target type, beside CI and test-suite speedups); the push date refreshed to 2026-12-13.
- 2026-12-14 - Volatile re-verification: no release after v1.1.0 (PyPI in sync at 1.1.0); recorded the December 14 default-branch additions (embedding floors calibrated with the English reranker guarded for multilingual modes, strict wikilinks resolved in one bounded batch request, local note freshen repairs pinned, and core note-tool round trips under test guards); the push date refreshed to 2026-12-14.
- 2026-12-15 - Volatile re-verification: no release after v1.1.0 (PyPI in sync at 1.1.0 as of 2026-12-15); the pending train extended with the December 14-to-15 batch (the four recorded December 14 additions beside the same day's write-path performance sweep and observation work, with observations listed by recorded and valid time, ranked by semantic or hybrid search, and the bm_observations skills doc teaching dated and ranked facts); the push date refreshed to 2026-12-15.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched live (the repository, the raw README, and the PyPI JSON endpoint), no facts changed (the repository still pushed 2026-12-15, v1.1.0 still the newest release with PyPI in sync at 1.1.0 as of 2026-12-16); the push-date re-check refreshed to 2026-12-16.
- 2026-12-17 - Volatile re-verification: no release after v1.1.0; the pending train extended to 127 commits past the tag (December 16-to-17: Picoschema enforced on writes when a schema opts in #2390, the 1.0 bm_* tool contract exposed in OpenClaw #2382, and heading anchors resolved in bm_read and note wikilinks #2386); the push date refreshed to 2026-12-17.
- 2026-12-18 - Volatile re-verification: no release after v1.1.0 (PyPI in sync at 1.1.0); the pending train extended to 128 commits past the tag (the December 17-to-18 addition: the skills document-enrichment guidance with an opt-in eval #2389); the push date refreshed to 2026-12-18.
- 2026-12-22 - Volatile re-verification: no release after v1.1.0; the pending train extended to 140 commits past the tag (December 18: multilingual hybrid hits ranked by local passage overlap #2399 with staged Jev decisions opt-in for hybrid search #2408, a note's vector chunk writes serialized under an entity advisory lock #2404, NUL bytes stripped before Postgres text writes #2403, oversized wikilink targets kept from aborting relation persistence #2402, ordered-phrase retries on empty unspaced text searches #2397, insert_after_section inserting after the section body #2409, and the graph no longer eager-loaded on project-root listings #2401; December 21: MCP path and directory aliases with natural-language since windows normalized #2416, and server instructions tightened with the non-assertion guidance moved to bm_observations #2415); the push date refreshed to 2026-12-22.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [Cabinet](../cabinet/index.md) - the markdown knowledge base with its own agent team
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention this productizes with a server
- [Memoryfields](../memoryfields/index.md) - the portable-format sibling

## References

- https://github.com/basicmachines-co/basic-memory - repository, 4,132 stars, activity, AGPL-3.0, as of 2026-10-11
- https://raw.githubusercontent.com/basicmachines-co/basic-memory/main/README.md - architecture, features, the cloud pricing banner, and the Teams announcement
- https://basicmemory.com - product site and cloud offering
- https://basicmemory.com/pricing - the Team, Business, and Agent Infrastructure ladder, re-verified unchanged 2026-10-11
- https://pypi.org/pypi/basic-memory/json - basic-memory 1.0.0 (2026-10-29), in sync with the tagged releases; the two-month lag at 0.23.2 ended with 0.24.1 on 2026-10-23
- https://hn.algolia.com/api/v1/items/43374258 - the March 2025 Show HN (4 points, 0 comments)
- https://hn.algolia.com/api/v1/items/47091810 - the February 2026 third-party story (2 points), the thin-discussion record
