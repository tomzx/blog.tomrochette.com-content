---
title: Memex
created: 2026-09-20
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, session-analytics, search, open-source]
readability: 3
audience_notes: >
  Engineers with months of accumulated coding-agent sessions who want terminal search with semantic matching and one action to resume the original session.
  Assumes you run at least one CLI coding agent and know what a session transcript is.
---

Memex is an MIT-licensed Rust CLI and TUI that indexes the session transcripts your coding agents already wrote on disk, searches them with BM25 or optional local embeddings, and resumes a selected session in the harness that produced it.

**Search quality plus resume is the combination this category lacked: agentsview archives and counts cost, ctx retrieves for agents, and Memex answers the human question, where did I already do this, then drops you back into the original session.**

## What it is

A Rust CLI (brew, AUR, Nix, or cargo-binstall) that auto-discovers supported sources and indexes them locally, with a TUI browser, a local web UI, native macOS and Qt apps, and an MCP server so agents can search transcripts as a tool.
Its engine support table covers nineteen harnesses, including Claude Code, Codex, Cursor, OpenCode, Pi, GitHub Copilot CLI, Grok, Hermes, Kimi Code, and KiloCode CLI, each graded separately for history, token usage, resume, saved memories, and experimental import into another tool.
Indexing redacts secrets at index time and on egress (v0.32.0): built-in credential formats (provider keys and tokens, AWS keys, private key blocks, JWTs, bearer headers, connection-string passwords) have only their values replaced with a `[redacted:<kind>]` marker, and source transcripts are never rewritten.
Sessions can be assigned to projects and tagged, and the assignments carry everywhere sessions are grouped or filtered (CLI, MCP, TUI, web UI), and a Rex module turns the TUI into a Rex-native session desk for browsing and resuming.
Search is BM25 by default with optional embeddings for semantic and hybrid queries, local by default, with an opt-in OpenAI-compatible remote path (v0.26.0) whose docs warn that remote embeddings send transcript text and memory documents to that API; saved Claude and Codex memories are searchable alongside transcripts, and federated search queries history on other machines over SSH.
Made by an independent developer, MIT-licensed, with no cloud service in the default path.

## Status

**Active.**
Pushed 2026-12-30, with 2 open issues and 2 open pull requests as of 2026-12-30.
Latest release v0.43.5, published 2026-12-25.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=nicosuave/memex&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=nicosuave/memex&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=nicosuave/memex&type=date&legend=top-left" />
</picture>

## Strengths

- Semantic and hybrid search is a genuinely distinct cell in this category: agentsview's FTS5 index and ctx's retrieval are keyword-driven, Memex embeds locally.
- Resume-in-place closes the loop the other tools leave open: finding the session and continuing it are one action in the TUI.
- The MCP server and search skill put the same index in front of agents, so the archive serves both readers of this section at once.
- Distribution is serious for its size: brew, AUR, Nix, cargo-binstall, and native desktop apps.

## Cautions

- Nineteen engines graded per capability means unevenness by construction: Cursor resume is CLI-only, Antigravity token counting is unsupported, and several engines have no resume at all.
- Embeddings and token tracking are off by default, so the semantic-search headline requires opt-in setup, and since v0.26.0 that setup can point at a remote OpenAI-compatible API that receives transcript text, not only at local models.
- The only community signal beyond 246 stars is an author-commented launch thread, so there is no independent verdict on reliability.
- Session transfers stay experimental, and the object-storage sync the roadmap announced shipped in v0.42.0 (remote search over a shared index self-hosted or on Cloudflare or Modal, depots hosted in containers or over S3), so a depot's remote path is now a shipped surface: check what a depot sees before pointing one at it.
- The browser-history sync in v0.36.0 reads ChatGPT and Claude.ai conversations out of a signed-in Chrome profile through a bundled extension, so the web conversations a browser holds join the local index once you turn it on; the setup asks which provider to sync.

## Pricing

Free and open source under MIT.
No paid tier is published; embeddings run locally by default, and the remote-embedding path is opt-in.

## Compared to

- [agentsview](../agentsview/index.md): the broader archive with 79 listed session sources and cost reporting; Memex covers fewer engines but adds semantic search and resume.
- [ctx](../ctx/index.md): the agent-facing retriever with blame attribution; Memex's MCP server overlaps, but its center of gravity is the human in the terminal, and since v0.36.0 `memex why` traces a commit or a line range to the recorded command, session, and prompt, so the two overlap on blame as well as search.
- [agents-observe](../agents-observe/index.md): the live dashboard while sessions run; Memex reads only what was already written.

## Bottom line

**Recommended for terminal-first engineers with months of multi-harness session history who want semantic recall and resume without a database service.**
Not for live observability (agents-observe), cost reporting at scale (agentsview), or provenance attribution (ctx).
My disagreeable claim: resume-in-place is the feature every archive tool in this category will copy within a year, because a found session you cannot re-enter is a dead letter.

## Changes

- 2026-09-20 - Created.
- 2026-09-27 - Re-verified: repository counts refreshed (228 to 231 stars), releases, engine table, and launch thread all unchanged.
- 2026-10-03 - Recorded the v0.25.0 release (2026-10-02), which added Hermes and KiloCode CLI engine support (fifteen to seventeen harnesses) alongside index-statistics and daemon fixes; the push date moved to 2026-10-02 with star and fork counts unchanged (239 stars, 33 forks).
- 2026-10-04 - Recorded the v0.26.0, v0.26.1, and v0.27.0 releases (all 2026-10-03: opt-in OpenAI-compatible remote embeddings plus the full fastembed catalog, Homebrew tap updates, conversation-search relevance improvements), qualified the local-embeddings claims in What it is, Cautions, and Pricing accordingly, and refreshed repository counts (241 stars, pushed 2026-10-04).
- 2026-10-05 - Recorded v0.27.1 (2026-10-04, released without notes); refreshed stars to 243 and the push date to 2026-10-05.
- 2026-10-07 - Added the nicosuave/memex star history chart to the Status section.
- 2026-10-13 - Recorded the v0.27.2 and v0.28.0 releases (2026-10-12): Homebrew as the update source for brew installs, remembered phrases prioritized and relevance ranking shared across the search interfaces, and OpenCode v1 session indexing when the v2 projection is empty; repository counts refreshed (251 to 259 stars, pushed 2026-10-13).
- 2026-10-16 - Recorded v0.29.0 (2026-10-14): the Kimi Code CLI engine (seventeen to eighteen harnesses), Homebrew core formula installs, multiple Claude profile support with deduplicated agent transcripts, and an Antigravity WAL-store read fix, with v0.29.1 following 2026-10-16; the engine count moved through What it is, the caution, the matrix cell, and the reading prose, and the pushed date moved to 2026-10-16.
- 2026-10-21 - Recorded v0.30.0 (2026-10-20, released without notes): the index refreshes before session reads, independent of the scan TTL; the pushed date moved to 2026-10-20 and forks refreshed 36 to 38.
- 2026-10-23 - Recorded v0.31.0 (2026-10-22, released without notes): the Goose session database joined the engine table as the nineteenth engine, with history, token usage, and resume graded yes.
- 2026-10-25 - Recorded v0.31.1 (2026-10-24, released without notes): a fix wave over resume, search, usage, and ingest (ten code-review findings, Hermes turn overlap and Kimi incremental retry drift, Qt search ranking, and a stray .DS_Store wedging segment collection); repository counts refreshed (forks 38 to 40) and the pushed date moved to 2026-10-24.
- 2026-10-28 - Volatile re-verification: no release after v0.31.1 with one unreleased fix merged 2026-10-28 (CPU embeddings kept off CoreML and read-triggered refreshes bounded); the pushed date moved to 2026-10-28.
- 2026-11-07 - Rotation re-verification with every cited URL re-fetched and live, plus the volatile pass: recorded v0.32.0 (2026-11-02, released without notes, contents taken from its commits: secret redaction at index time and on egress for built-in credential formats, child-session hits rolled up to the root conversation, most-specific query windows in snippets, injected context indexed as system text for Claude Code and Codex, Copilot user messages as context, unparseable transcripts isolated, Codex and pi fork reparsing) and v0.33.0 (2026-11-06, repeatable --session-id); What it is gained the redaction sentence and the projects-and-tags and Rex-module surfaces, the engine count corrected to nineteen in What it is and the caution (the 10-23 Goose addition had left them at eighteen); forks refreshed 40 to 43, open issues to 2, and the pushed date moved to 2026-11-06.
- 2026-11-12 - Volatile re-verification: recorded v0.33.1 (2026-11-09, Codex rollouts compressed to .jsonl.zst indexed) and v0.34.0 (2026-11-10, search ranking improved across machines, transcript copies, and wordy queries, fixed overhead removed from federation, indexing, and session lists, a desktop startup crash fixed, and opt-in dreaming consolidated from agent history), both released without notes and described by their commits; the pushed date moved to 2026-11-10 with forks and open issues unchanged.
- 2026-11-18 - Volatile re-verification: no release after v0.34.0 and no default-branch commit since the 2026-11-10 release day, the 2026-11-16 push landing on side branches; open issues refreshed 2 to 3 with forks unchanged at 43.
- 2026-11-22 - Volatile re-verification: recorded v0.34.1 (2026-11-21, released without notes: resume from deleted workspaces and TUI filters fixed), with two unreleased fixes merged 2026-11-22 (Claude project directories named the way Claude Code does, and daemon embedding tests stabilized with model downloads bounded); forks refreshed 43 to 44, open issues to 4, and the pushed date moved to 2026-11-22.
- 2026-12-01 - Handoff re-verification: recorded v0.35.0 (2026-11-29, no notes) and v0.36.0 (2026-11-30: browser-history sync of ChatGPT and Claude.ai conversations from a signed-in Chrome profile on macOS or Linux, `memex why` commit and line-range attribution to the recorded command, session, and prompt, and better lexical ranking), the ctx comparison updated for the blame overlap and the browser-history privacy angle added to Cautions; open issues 4 to 3, every cited URL re-fetched and live.
- 2026-12-03 - Recorded v0.37.0 (2026-12-03: `memex sql` local queries over the DuckDB index, trigram indexing for substring searches, multi-role search filters, and Claude Code subagent transcripts associated with their session's project); forks and open issues unchanged at 44 and 3, the pushed date moved to 2026-12-03.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched and live; no release or default-branch commit after v0.37.0 (2026-12-03), the README support table still nineteen engines and its remote-embeddings warning in place; open issues 3 to 4, forks unchanged at 44.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched and live; no release or default-branch commit after v0.37.0 (2026-12-03), the 2026-12-08 push landing off the default branch; the README support table still nineteen engines with goose the nineteenth row and its remote-embeddings warning in place; open issues 4 to 6, forks unchanged at 44.
- 2026-12-12 - Recorded v0.38.0 and v0.39.0 (both 2026-12-12, released without notes and described by their commits: join filters pushed down into the session catalog in `memex sql` queries, and federated SQL querying multiple Memex indexes over SSH); open issues 6 to 5, forks unchanged at 44, the pushed date moved to 2026-12-12.
- 2026-12-15 - Volatile re-verification: no release after v0.39.0 with two unreleased default-branch fixes landing 2026-12-14 (tool_result image blocks replaced with a placeholder instead of indexing base64, #311, and release-specific bottle checksums kept out of the Homebrew patch context, #313); forks 44 to 45, open issues 5 to 6, the pushed date moved to 2026-12-14.
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched and live; recorded v0.40.0 (2026-12-17, published 02:08 UTC, released without notes and described by its commits: the two fixes the 12-15 pass recorded unreleased shipped beside the human-prompt/task/injected-context distinction #314, segment compaction with concurrent appends preserved #316, and Antigravity ACP session discovery with profile paths and resume configured #315); the README support table re-counted at nineteen engines, goose still the nineteenth row, its remote-embeddings warning in place; the Compared-to line's agentsview figure swept from 60-plus formats to 75 supported-agent rows per the sibling-count ruling; the Show HN story unchanged at 2 points and one comment; open issues unchanged at 6, forks unchanged at 45, the pushed date moved to 2026-12-17.
- 2026-12-19 - Volatile re-verification: no release after v0.40.0 (read from the per_page=100 releases feed) with four unreleased default-branch fixes landing 2026-12-19 (package-managed installations respected with update checks disableable, #324, the TUI home activity chart hideable while keeping the timeframe filter, #323, Claude Code transcript retention explained with a warning when indexing short-lived history, #322, and hardened index recovery beside six publication protocols checked with TLC, #321); open issues unchanged at 6, forks unchanged at 45, the pushed date moved to 2026-12-19.
- 2026-12-20 - Recorded v0.41.0 (2026-12-19, published 15:51 UTC after the morning pass: the four unreleased fixes shipped beside OpenClaw SQLite session indexing and Kiro V2 and V3 transcript reads riding the existing OpenClaw and Kiro CLI support-table rows, and session directories configured for every local harness); the support table re-counted at nineteen engines, unchanged; open issues 6 to 3 on the repos endpoint (the issues-only search reading 2 beside one open pull request), forks unchanged at 45.
- 2026-12-22 - Recorded v0.41.1 (2026-12-21, published 06:58 UTC after the morning pass, release notes empty, carrying the read-only SQLite fix for sidecarless WAL databases, #328); the default branch carried no commit after it; open issues 3 to 4 on the repos endpoint with the issues-only search reading 2 beside two open pull requests, forks unchanged at 45, the pushed date moved to 2026-12-21.
- 2026-12-23 - Volatile re-verification: no release after v0.41.1 (read from the per_page=100 releases feed) with the unreleased wave growing through 2026-12-23 (stored records compressed with zstd and deleted ones reclaimed, #331, compressed indexes prepared for remote reads and mixed versions, #332, remote search over a shared index self-hosted or on Cloudflare or Modal, #334, excluded sessions kept out of sync, #336, depot search in fewer rounds keeping what was read, #337, the Modal depot run on a release-fitting image, #335, a depot hosted in a container or over S3 storage, #338, and test models and Mac build output kept out of checkouts, #339), the object-storage direction the Caution names as announced now landing unreleased; open issues unchanged at 4 on the repos endpoint (2 beside two open pull requests on the issues-only search), forks unchanged at 45, the pushed date moved to 2026-12-23.
- 2026-12-25 - Recorded v0.42.0 (2026-12-24, published 03:15 UTC after the morning pass, released without notes and described by its commits: the object-storage direction the Caution named as announced shipping whole, compressed indexes prepared for remote reads and mixed versions, remote search over a shared index self-hosted or on Cloudflare or Modal, depots hosted in containers or over S3, the Modal depot run on a release-fitting image, stored records compressed with zstd and deleted ones reclaimed, excluded sessions kept out of sync, and depot searches finished in fewer rounds keeping what was read, beside sandbox sync fixes and SSH search documented side by side with sync) and v0.43.0 (2026-12-24, published 23:40 UTC, again without notes: slow MCP search and hydration calls moved to background MCP tasks, the bundled-SQLite CVE fixed through rusqlite 0.44, rmcp 3.17, the README leading with sync and cross-machine search, directories without transcripts skipped instead of rescanned, and the build cache kept in memex-build linkable to an external drive); the support table re-counted at nineteen engines, unchanged, so no coverage cell moves; the Caution rewritten with the object-storage promise shipped and the remote-depot caveat named; open issues 4 to 3 on the repos endpoint (1 beside two open pull requests on the issues-only search), forks unchanged at 45, the pushed date moved to 2026-12-24.
- 2026-12-26 - Recorded v0.43.1 through v0.43.5 (all 2026-12-25, published 15:39 to 20:21 UTC after the morning pass, without notes and described by their commits: MCP task tests isolated from HOME with the release commit title fixed, #350, a path allowed in the MCP public URL, #351, the MCP approval page restyled to match Comradex, #352, the MCP owner key limited to approving apps with stuck requests timing out, #353, and Claude homes inside a subagents directory indexed, #354); the support table unchanged, so no coverage cell moves; open issues unchanged at 1 through the issues-only search with open pull requests 2 to 1 (the repos endpoint's 2 agreeing), forks unchanged at 45, the pushed date moved to 2026-12-25.
- 2026-12-28 - Volatile re-verification: no release after v0.43.5 with three commits landing unreleased on 2026-12-27 (local and remote Antigravity plugins added, the Homebrew formula matching the SQLite requirement, and the pinned TLC jar fetched from a versioned TLA+ extension); the support table re-counted at nineteen engines, unchanged with Antigravity already among them, so no coverage cell moves; open issues 1 to 2 through the issues-only search with open pull requests unchanged at 1 (the repos endpoint's 3 agreeing), forks unchanged at 45, the pushed date moved to 2026-12-27.
- 2026-12-29 - Volatile re-verification: no release after v0.43.5 with the unreleased wave extending through 2026-12-29 (the memex daemon enabled on Windows through Task Scheduler, #358, landing after the 12-27 Antigravity-plugin trio); the support table re-counted at nineteen engines, unchanged, so no coverage cell moves; open issues 2 to 1 through the issues-only search with open pull requests 1 to 3 (the repos endpoint's 4 agreeing), forks 45 to 47, the pushed date moved to 2026-12-29.
- 2026-12-30 - Volatile re-verification: no release after v0.43.5 with the unreleased wave extending through 2026-12-30 (the TUI restoring the terminal with panic diagnostics, terminal codes kept out of transcript previews and session labels, Windows key releases no longer triggering actions twice, #363 through #365, and accent-folded search mapped back to the original text, #357); the support table unchanged at nineteen engines; open issues 1 to 2 through the issues-only search with open pull requests 3 to 2 (the repos endpoint's 4 agreeing), forks unchanged at 47, the pushed date moved to 2026-12-30.
- 2027-01-01 - The Compared-to agentsview figure moved from 75 supported-agent rows to the current 79 listed session sources (owed by the 2026-12-30 recount sweep).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [agentsview](../agentsview/index.md) - the retrospective archive with the broadest engine coverage
- [ctx](../ctx/index.md) - the agent-facing retrieval and blame-attribution sibling
- [agents-observe](../agents-observe/index.md) - the live half of the category
- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/nicosuave/memex - repository, description, engine support table, surfaces (re-fetched 2026-12-09)
- https://api.github.com/repos/nicosuave/memex - the repository, MIT license, 2 open issues and 2 open pull requests as of 2026-12-30
- https://raw.githubusercontent.com/nicosuave/memex/main/README.md - features, engine matrix, install, MCP server, herdr plugin, and the remote-embeddings warning that transcript text and memory documents are sent to the configured API (re-fetched 2026-12-09)
- https://github.com/nicosuave/memex/releases - the release feed behind the last-release fact, newest v0.43.5 (2026-12-25)
- https://github.com/nicosuave/memex/commit/fea94b8756b9cd96cd13b26d4f42cf4640c8e736 - the secret-redaction commit behind the v0.32.0 redaction facts (index-time and egress redaction, source transcripts never rewritten) (fetched 2026-11-07)
- https://raw.githubusercontent.com/nicosuave/memex/main/docs/projects.md - project assignments, tags, and where they apply (fetched 2026-11-07)
- https://raw.githubusercontent.com/nicosuave/memex/main/docs/rex.md - the Rex module and its install path (fetched 2026-11-07)
- https://raw.githubusercontent.com/nicosuave/memex/main/docs/installation.md - brew, AUR, Nix, and cargo install paths (re-fetched 2026-12-09)
- https://hn.algolia.com/api/v1/items/49754771 - the 2-point Show HN of 2026-09-18, cited as the thin-footprint signal (re-fetched 2026-12-09)
- https://api.github.com/repos/nicosuave/memex/releases/tags/v0.36.0 - the v0.36.0 release notes (browser-history sync, `memex why`, ranking), fetched 2026-12-01
