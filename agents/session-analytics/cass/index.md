---
title: cass
created: 2026-12-05
updated: 2026-12-27
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, session-analytics, session-search, coding-agents, terminal, open-source]
readability: 3
audience_notes: >
  Engineers whose coding-agent sessions are spread across many harnesses and who want one search box over all of them, callable by their next agent session as well as by hand.
  Assumes you know that each coding agent stores its sessions in its own format under your home directory.
---

cass (coding agent session search) is a free Rust TUI and CLI that indexes the local session history of more than 30 coding agents into one searchable timeline.

**It is the category's widest cross-agent search and the one built to be called by agents as well as people; its license is MIT only for most of the world, because a rider grants OpenAI and Anthropic no rights at all, and the README that documents it runs to 4,412 lines.**

## What it is

cass normalizes the stores of more than 30 agents (Codex, Claude Code, Gemini CLI, Cline, OpenCode, Amp, Cursor, ChatGPT, Aider, the Pi variants, GitHub Copilot in chat and CLI form, OpenClaw, and more) into one archive with a common schema, then indexes it for search-as-you-type.
It runs as a TUI for people and, for agents, as a CLI in robot or JSON mode, where the README's recipe says never to run bare `cass` because it opens the TUI.
Search has three modes, lexical, semantic, and hybrid, with hybrid the product default; semantic inference runs a pure-Rust MiniLM model from local weights once that model is installed, and an OpenAI-compatible external service is an explicit opt-in that sends selected archive text.
It ships as a single binary through an install script, a Homebrew tap, or Scoop, and Jeffrey Emanuel holds the copyright under an MIT license with a rider.

## Status

**Shipping again after a month: created 2025-11-21, at v0.12.0 on 2026-12-07, with main's newest commit on 2026-12-25.**
1,324 stars (the dated baseline), 163 forks, and 25 open issues re-read 2026-12-27 through the issues-only search with the repos endpoint reading 26 beside one open pull request, with main's fixes after v0.12.0 landing unreleased on 2026-12-08 through 12-15 (native revision analytics recounts batched to bound the upgrade index stalls, semantic vectors reused across a migrated index with bounded checkpoint admission, canonical parent proof reads bounded during semantic backfill, a truncated Codex layout copy treated as already indexed, upgrade sources recovered with transient failure loops bounded, copied-home backfill scans limited to the Pi connector, and Claude isolated in copied-home local sources with backdated Pi sessions rescanned, Codex rollouts reconciled after compression with physical message order preserved and compressed rollouts bound to the parsed snapshot, an OpenCode 1.x store made indexable by pinning its format anchor so sequence-less stores index, and a FrankenOS UCR-32 transcript-normalization export filed, through 2026-12-14, then continued through 2026-12-15 (YAML block-scalar credentials redacted across ingestion and exports, peer payloads kept out of client diagnostics, Codex custom and structured tool outputs retained in transcripts, a bounded stdin consumer with replayable checks, caller-owned agent histories normalized, opt-in Codex SQLite history recovery, and interrupted Codex replay and its compression publication completed, beside a docs audit that mapped 47 outcomes and prioritized repairs, then continued through 2026-12-16 (credential redaction hardened into one shared redacted projection with canonical rows repaired from it, Claude sources revisited when redaction is turned back on, a bad secret-scan policy refused before Pages touches files, credentials kept out of search, packs, Pages, and the site, the v23 to v24 archive upgrade documented with both schema markers and a newer archive refused in place instead of rebuilt, raw-mirror paused-capture bytes reported from status, health, and doctor, and the connector scan's threads given a 16 MiB stack so opt-in Codex SQLite recovery cannot overflow)), then through 2026-12-23 (Craft Agents sessions indexed #571 and DeepSeek Harness sessions indexed #569 as new connectors unreleased, the MiniMax Code connector work recorded in the beads ledger, stored messages brought up to the redaction policy, `cass pack` reporting credentials search has already masked, one session's semantic vectors refreshed without every vector in RAM, `CASS_PARALLEL_SEARCH` controlling the vector search, unchanged vectors kept after an edit, ordinary text kept in unreadable JSON, and index, health, watch, and raw-mirror fixes), then through 2026-12-25 (the no-op content audit filed with its 0.12 upgrade result recorded, one search-index catch-up no longer counted as a failed background run, the rebuild-only auto-refresh bug filed and claimed, the raw-mirror and masking follow-up beads closed, the T3 Code bead closed per the maintainer's #575 decision, and the Bonsai durable-stores, export-path-entropy, and Alma and Maka connector beads claimed), then through 2026-12-27 (MiniMax Code v2 sessions indexed as a new connector unreleased, #591, a run that finds nothing new no longer re-reading the whole archive, a loaded worker's time limits bounded in tests, and the withheld semantic tier's rebuild named in the fix, #623), and 9 contributors counting anonymous commit authors as of 2026-12-08: the owner's account at 6,913 commits, an author named Cass Agent at 865, six unlinked identities of one other author at 100 together, and the github-actions bot at 23, so two GitHub accounts and seven anonymous entries stand behind the figure.
v0.11.0 keeps search answering while a lexical rebuild runs, stops `cass timeline` running out of memory, redacts credentials in exports by default, and makes `cass index --watch` store and publish new work it used to strand; it also moves the archive schema from v22 to v23 on first open.
v0.12.0 (2026-12-07) searches Cyrillic, Greek, Arabic, Hebrew, and accented words as whole words, indexes OpenCode 2.4, ZCode, and nested OMP and Pi sub-agent sessions, gathers semantic and hybrid evidence into `cass pack`, and rebuilds API token usage for Amp, Gemini, Qwen, and other agents whose usage is read from assistant turns; it moves the archive schema from v23 to v24 on first open and asks for one `cass index --full`, because the lexical index now keeps Unicode words and the new fingerprint rejects the older ASCII-only postings, and the release notes state that the strict whole-file UBS scan is still red and that no full index of an actual archive was run on Windows, as of 2026-12-07.
The crates.io crate under the name `coding-agent-search` stopped at 0.7.0 on 2026-08-25, so the script and the tap are the current install paths.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Dicklesworthstone/coding_agent_session_search&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Dicklesworthstone/coding_agent_session_search&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Dicklesworthstone/coding_agent_session_search&type=date&legend=top-left" />
</picture>

Its Show HN of 2025-12-03, "Coding Agent Session Search (Cass)", reached 3 points and one comment, in which a reader asked the author how his code quality and agent work had changed after giving agents the tool.
The thread holds that question and no answer, so the benefit claim rests on the author's own account.
The one Hacker News search I ran surfaced that thread and a neighboring project's thread, and no independent review of cass.

## Strengths

- One index over the fragmented stores (JSONL, SQLite, markdown logs) of more than 30 agents, which is the breadth this category keeps scoring.
- Robot and JSON modes come with a documented recipe (capabilities, scoped read-only retrieval, per-agent source exclusion), so the searcher can be the next session rather than you.
- The engine answers in under 60 ms by the README's account, with edge n-gram prefix matching and tokenization that understands snake_case, hyphens, and code symbols.
- Local by default: nothing phones home, and semantic search runs on a local model.

## Cautions

- The license rider names OpenAI, Anthropic, their affiliates, and anyone acting for them as restricted parties and grants them no rights; GitHub cannot classify the result (NOASSERTION), and a field-of-use restriction is not open source by the OSI definition.
- The sub-60 ms figure is the engine's query time; the README puts a one-shot `cass search --robot` at roughly a second of archive open and integrity preflight on a 10 GB archive.
- The README runs to 4,412 lines, and the agent recipe carries timeouts, `maintenance-required` responses, and warnings against bare `cass`, which is operational weight no sibling here imposes.
- Schema moves arrive with releases (v22 to v23 in v0.11.0), and the crate on crates.io lags GitHub by four minor versions.
- A raw-fidelity export contains credentials by the README's own warning; the default export redacts them since v0.11.0.
- Footprint is thin for its stars: one 3-point self-submitted story, 34 open issues, and no review I could find.

## Pricing

Free, with no paid tier; the license is MIT except for the rider's restricted parties, who receive no license.

## Compared to

- [ctx](../ctx/index.md): the session search with built-in blame attribution; cass indexes more agents and adds robot mode, but maps no line or commit back to a session.
- [Memex](../memex/index.md): the search TUI with resume-in-place and an MCP server; cass searches the same kind of history without re-entering a session.
- [agentsview](../agentsview/index.md): the indexer with a web UI across 75 listed session sources; cass is the terminal-first search tool where agentsview is the report tool.

## Bottom line

**Recommended for an engineer with years of sessions spread over many agents who wants one search box over all of them and a next session that can query it.**
Not for anyone at OpenAI or Anthropic, or acting for them, whom the license rider excludes, nor for anyone who wants a short manual.

## Changes

- 2026-12-05 - Created from the surfaces pass and the cross-category walk's routing of the 1shiharat/awesome-agent-clients list, admitted at 1,324 stars above the zero-coverage band on a 3-point self-submitted Show HN; the OpenAI/Anthropic license rider, the stale crates.io crate, the external-embedding opt-in, and the v0.11.0 schema move recorded; eleven fetched sources.
- 2026-12-07 - Recorded v0.12.0 (2026-12-07: Unicode whole-word search, OpenCode 2.4, ZCode, and nested OMP and Pi sub-agent sessions indexed, `cass pack` gathering semantic and hybrid evidence, API token usage rebuilt for agents read from assistant turns, the archive schema v23 to v24 with a mandatory `cass index --full`, and the release's own open items, the red UBS scan and the untested full Windows index); forks 156 to 157, open issues 34 to 30, the pushed date moved to 2026-12-07.
- 2026-12-08 - Settled the contributor count against the contributors API with anonymous authors counted: 9 entries, two of them GitHub accounts (the owner and the actions bot) and seven anonymous (a Cass Agent author at 865 commits and six unlinked identities of one other author at 100), so the figure counts commit-author identities, not people; three fixes landed unreleased on 2026-12-08 after v0.12.0, and the pushed date moved to 2026-12-08.
- 2026-12-09 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-09 (upgrade sources recovered with transient failure loops bounded, copied-home backfill scans limited to the Pi connector, and Claude isolated in copied-home local sources with backdated Pi sessions rescanned); open issues 30 to 40, the pushed date moved to 2026-12-09.
- 2026-12-11 - Volatile re-verification: no release after v0.12.0 with one perf commit landing 2026-12-10 (native revision analytics recounts batched, bounding the upgrade index stalls); forks 157 to 159, open issues unchanged at 40, the pushed date moved to 2026-12-10.
- 2026-12-14 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-14 (Codex rollouts reconciled after compression with physical message order preserved, an OpenCode 1.x store made indexable by pinning its format anchor, and a FrankenOS UCR-32 transcript-normalization export filed); forks 159 to 160, open issues 40 to 48, the pushed date moved to 2026-12-14.
- 2026-12-15 - Rotation re-verification (the first since creation): every cited URL re-fetched and live, with the unauthenticated api.github.com 403 on the issues-only search line retried through the authenticated API and the count standing at 48; no release after v0.12.0 with the unreleased wave growing through 2026-12-15 (YAML block-scalar credentials redacted across ingestion and exports, peer payloads kept out of client diagnostics, Codex custom and structured tool outputs retained, a bounded stdin consumer with replayable checks, caller-owned agent histories normalized, opt-in Codex SQLite history recovery, and Codex compression publication and interrupted replay completed, beside a docs audit that mapped 47 outcomes and prioritized repairs); the README re-read with its provider list and robot recipe in place, grown to 4,360 lines (the 4,291 figure swept from the bold line and the Caution); the contributor count re-verified at 9 entries with anonymous authors counted, the owner the only User-type account beside the actions bot; forks 160 to 161, open issues unchanged at 48, the pushed date moved to 2026-12-15.
- 2026-12-16 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-16 (credential redaction hardened into one shared redacted projection with canonical rows repaired from it, Claude sources revisited when redaction is turned back on, a bad secret-scan policy refused before Pages touches files, credentials kept out of search, packs, Pages, and the site, the v23 to v24 archive upgrade documented with both schema markers and a newer archive refused in place instead of rebuilt, raw-mirror paused-capture bytes reported from status, health, and doctor, and the connector scan's threads given a 16 MiB stack so opt-in Codex SQLite recovery cannot overflow); the README re-read at 4,412 lines; forks 161 to 160, open issues 48 to 42 with the repos endpoint and the issues-only search endpoint agreeing, the pushed date moved to 2026-12-16.
- 2026-12-17 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-17 (root human prompts distinguished from synthetic and child messages for OpenCode, chunked streaming with stable record IDs and provider transitions in the transcript importer, bounded canonical analytics replay, indexer writer-census reuse for incomplete-tail recovery, sqlite3 .recover imported inside one native transaction, doctor refusing foreign, empty, or irreversible journals before any restore, canonical stability verified across WAL churn and non-canonical writes, backfill memory and measurement bounds, and archive message parents proven before extracted fields publish); the README re-read at 4,456 lines; forks 160 to 161, open issues 42 to 29, the pushed date moved to 2026-12-17.
- 2026-12-18 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-18 (a copied OMP session kept off the original project's history, doctor checking every undo target before changing a sibling, and source reconciliation previewed without writing the archive); open issues 29 to 30 through the issues-only search, forks unchanged at 161, the pushed date moved to 2026-12-18.

- 2026-12-22 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-22 (a single session's vectors refreshed without holding every vector in RAM, cass's own metadata kept out of a website export, masked text shown as stored, a truncated live session stored once, interrupted index runs recovered and a publish stopped between renames kept safe, renamed Pi and OMP session folders stored once, empty Pi and OMP sessions accepted, resumed Claude Code sessions indexed without a flag, and compressed Codex rollouts reconciled); open issues 30 to 26 through the issues-only search with the repos endpoint agreeing at 26, forks 161 to 163, the pushed date moved to 2026-12-22.
- 2026-12-23 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-23 (Craft Agents sessions indexed #571 and DeepSeek Harness sessions indexed #569 as new connectors unreleased, the MiniMax Code connector work recorded in the beads ledger, stored messages brought up to the redaction policy, `cass pack` reporting credentials search has already masked, one session's semantic vectors refreshed without every vector in RAM, `CASS_PARALLEL_SEARCH` controlling the vector search, unchanged vectors kept after an edit, ordinary text kept in unreadable JSON, and index, health, watch, and raw-mirror fixes); open issues 26 to 25 through the issues-only search with the repos endpoint agreeing beside no open pull requests, forks unchanged at 163, the pushed date moved to 2026-12-23.
- 2026-12-25 - Volatile re-verification: no release after v0.12.0 with the unreleased wave extending through 2026-12-25 (the no-op content audit filed with its 0.12 upgrade result recorded, the search-index catch-up fix, the rebuild-only auto-refresh bug filed and claimed, the raw-mirror and masking follow-up beads closed, and the Bonsai, export-path-entropy, and Alma and Maka connector beads claimed); open issues 25 to 24 through the issues-only search with the repos endpoint agreeing beside no open pull requests, forks 163 to 162, the pushed date moved to 2026-12-25.
- 2026-12-26 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-26 (a refused session's prefix naming its tool rather than always Codex, redaction accepting the marks older builds stored while keeping prose after a credential, #622, a unit test's checkpoint deadline failing that test instead of the whole run, one search-index catch-up no longer counted as a failed background run, the rebuild-only auto-refresh bug's test states completed, the T3 Code bead closed per the maintainer's #575 decision, and the Bonsai durable-stores bead claimed); open issues 24 to 25 through the issues-only search with the repos endpoint reading 26 beside one open pull request, forks 162 to 163, the pushed date moved to 2026-12-26.
- 2026-12-27 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-27 (MiniMax Code v2 sessions indexed as a new connector, #591, a run that finds nothing new no longer re-reading the whole archive, a loaded worker's time limits bounded in tests, and the withheld semantic tier's rebuild named in the fix, #623); the README re-read at 4,560 lines with its provider list now naming 38 connectors including MiniMax Code; open issues unchanged at 25 through the issues-only search with the repos endpoint reading 26 beside one open pull request, forks unchanged at 163, the pushed date moved to 2026-12-27.

## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [ctx](../ctx/index.md) - the session search with the blame attribution cass lacks
- [Memex](../memex/index.md) - the search TUI that re-enters the session it finds
- [agentsview](../agentsview/index.md) - the web-UI indexer over the same fragmented stores

## References

- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search - 1,324 stars, 156 forks, license NOASSERTION, created 2025-11-21, pushed 2026-12-05, as of 2026-12-05
- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search/readme - the provider list, the install paths, the robot-mode recipe, the search modes, the local and external embedding options, the export modes, and the one-shot overhead note, re-fetched 2026-12-16 (4,412 lines at the raw mirror)
- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search/license - the MIT text with the OpenAI/Anthropic rider, Copyright (c) 2026 Jeffrey Emanuel <!-- preflight-license: unknown -->
- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search/releases/latest - v0.11.0, published 2026-11-05, and its schema and redaction notes
- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search/contents/Cargo.toml - the crate name coding-agent-search at version 0.11.0
- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search/commits - main's newest commit dated 2026-12-15
- https://api.github.com/search/issues?q=repo:Dicklesworthstone/coding_agent_session_search+type:issue+state:open - 26 open issues as of 2026-12-22 (30 as of 2026-12-18), read through the authenticated API
- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search/contributors?per_page=100&anon=1 - 9 entries with anonymous authors counted, 2 without them, read 2026-12-08: the owner's 6,913 commits, Cass Agent 865, six unlinked identities at 100 together, and the actions bot at 23; re-verified 2026-12-15 unchanged at 9 entries
- https://api.github.com/repos/Dicklesworthstone/homebrew-tap - the Homebrew tap the README's install line uses, pushed 2026-12-05
- https://crates.io/api/v1/crates/coding-agent-search - 0.7.0 as the newest of 15 versions, last updated 2026-08-25, 589 downloads
- https://hn.algolia.com/api/v1/items/46130481 - the self-submitted Show HN of 2025-12-03, 3 points, and the one comment asking what changed
