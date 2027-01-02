---
title: cass
created: 2026-12-05
updated: 2027-01-02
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

**Active.**
Pushed 2026-12-30 with fixes landing unreleased on main, as of 2026-12-30.
23 open issues and no open pull requests as of 2026-12-30, the latest issue #627.
Latest release v0.12.0, published 2026-12-07.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Dicklesworthstone/coding_agent_session_search&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Dicklesworthstone/coding_agent_session_search&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Dicklesworthstone/coding_agent_session_search&type=date&legend=top-left" />
</picture>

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
- [agentsview](../agentsview/index.md): the indexer with a web UI across 79 listed session sources; cass is the terminal-first search tool where agentsview is the report tool.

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
- 2026-12-28 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-28 (an Antigravity transcript exporting its messages, #624, merged with the bead recording it, the changelog describing the running-program scan fix, #600, and the beads tracking the query per stored message on every append, the Windows semantic refusal, and the signal-pipe abort, beside the embedding deadline and coverage tests); open issues unchanged at 25 through the issues-only search with the repos endpoint reading 26 beside one open pull request, forks unchanged at 163, the pushed date moved to 2026-12-28.
- 2026-12-29 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-29 (the beads ledger filing the Vibe unified store behind GitHub issue #627 and the old vector files' leak); open issues 25 to 27 through the issues-only search with open pull requests unchanged at 1 (the repos endpoint's 28 agreeing), forks unchanged at 163, the pushed date moved to 2026-12-29.
- 2026-12-30 - Volatile re-verification: no release after v0.12.0 with the unreleased wave growing through 2026-12-30 (Alma, Apache Maka, Windsurf Cascade, and Bonsai sessions indexed as new connectors, #572, #570, and #549, landing after the beads the 12-29 bullet recorded); the README re-read at 4,565 lines with its provider list now naming 42 connectors including the four new ones; open issues 27 to 23 through the issues-only search with open pull requests 1 to 0 (the repos endpoint's 23 agreeing), forks unchanged at 163, the pushed date moved to 2026-12-30.
- 2027-01-01 - The Compared-to agentsview figure moved from 75 to the current 79 listed session sources (owed by the 2026-12-30 recount sweep).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [ctx](../ctx/index.md) - the session search with the blame attribution cass lacks
- [Memex](../memex/index.md) - the search TUI that re-enters the session it finds
- [agentsview](../agentsview/index.md) - the web-UI indexer over the same fragmented stores

## References

- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search - license NOASSERTION, created 2025-11-21, pushed 2026-12-30 (re-read 2026-12-30)
- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search/readme - the provider list, the install paths, the robot-mode recipe, the search modes, the local and external embedding options, the export modes, and the one-shot overhead note, re-fetched 2026-12-16 (4,412 lines at the raw mirror)
- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search/license - the MIT text with the OpenAI/Anthropic rider, Copyright (c) 2026 Jeffrey Emanuel <!-- preflight-license: unknown -->
- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search/releases/latest - v0.12.0, published 2026-12-07, above v0.11.0 (2026-11-05) with its schema and redaction notes
- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search/contents/Cargo.toml - the crate name coding-agent-search
- https://api.github.com/repos/Dicklesworthstone/coding_agent_session_search/commits - main's newest commit dated 2026-12-30
- https://api.github.com/search/issues?q=repo:Dicklesworthstone/coding_agent_session_search+type:issue+state:open - 23 open issues as of 2026-12-30
- https://api.github.com/repos/Dicklesworthstone/homebrew-tap - the Homebrew tap the README's install line uses, pushed 2026-12-05
- https://crates.io/api/v1/crates/coding-agent-search - 0.7.0 as the newest crate version, last updated 2026-08-25
- https://hn.algolia.com/api/v1/items/46130481 - the self-submitted Show HN of 2025-12-03, 3 points, and the one comment asking what changed
