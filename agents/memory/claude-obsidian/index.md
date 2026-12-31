---
title: claude-obsidian
created: 2026-10-28
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, pkm, obsidian, knowledge-graph, open-source]
readability: 3
audience_notes: >
  Engineers and researchers who live in Obsidian and want an agent that files, links,
  and answers from their own reading, profiled against the wiki-memory members whose
  content comes from agent history instead.
  Assumes you know what Claude Code plugins and markdown frontmatter are.
---

claude-obsidian is Agrici Daniel's MIT Claude Code plugin that turns a folder of captured sources into a self-organizing Obsidian-vault knowledge graph: 15 skills and 3 read-only agents read, link, file, lint, and answer from plain markdown notes with per-claim provenance.

**Its bet is the Karpathy LLM-wiki pattern at personal-KM scale: the agent maintains a wiki you can read in Obsidian, and the hard part is not writing notes but changing them safely, so every write is one fingerprinted transaction.**

## What it is

A plugin installed from the Claude Code marketplace (Python 3.11+ required, Obsidian for the visual side), also runnable in Codex, OpenCode, Gemini, ZCode, Cursor, and Windsurf as a set of Agent Skills via a setup script.
Sources go into `inbox/`, where each is kept as an untouched content-addressed copy before anything is summarized; `wiki-ingest` drafts linked pages with the source hash it expects each target to have.
`wiki-query` answers from the vault read-only with citations, `save` keeps an answer as a note only when you ask, `wiki-lint` finds dead links, orphan pages, and gaps, and `wiki-retrieve` is local BM25 with optional reranking that requires your explicit consent.
Three agents (wiki-ingest, wiki-lint, verifier) are read-only; only one place, the transaction core, ever writes: it records a SHA-256 fingerprint of every note it will touch, merges drafts into one plan, applies it as a single transaction with a journal for rollback, and stops with a conflict if your own edit changed a fingerprint mid-plan.
`wiki-mode` files new notes as Generic (default), LYT, PARA, or Zettelkasten, and never moves existing ones; an existing vault can be adopted in place.
Everything stays local: no cloud database, no telemetry, and web research or anything leaving the machine is a separate consent-gated step.

## Status

**Very large for a plugin, with a star rise that outruns any public record.**
15,909 stars and 1,578 forks on a repository created 2026-04-07 and pushed 2026-12-24 on side branches (v3.1.1 released 2026-12-17 from the default branch, quiet since), MIT, stars as of 2026-10-28 (GitHub API, push date re-checked 2026-12-26).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=AgriciDaniel/claude-obsidian&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=AgriciDaniel/claude-obsidian&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=AgriciDaniel/claude-obsidian&type=date&legend=top-left" />
</picture>

The newest published release is v3.1.1 (2026-12-17), a patch release for one lint performance fix: lint no longer slows quadratically on one very long line of repeated list or quote markers (parsing is now linear with results unchanged), privately reported with a reproducer and a suggested fix by Siwen Jin, Jiahao Zeng, Yanwei Sun, and Zifeng Kang of BUPT.
v3.1.0 (December 3) makes the vault harder to break and safer to share with AI: saves survive crashes and synced folders (WSL2, SMB, iCloud) with stale locks cleaned up safely and long-running vaults prunable instead of slowing down, note text is kept out of the model's instructions, hidden control characters are stripped, private network addresses are blocked for capture, and the ingest and lint workers can no longer run shell commands.
It also brings Google Antigravity and ZCode into the setup script, has Gemini CLI share `~/.agents/skills/` with Codex, teaches BM25 search Arabic with links resolving across composed and decomposed Unicode file names (the search index rebuilds once on upgrade, schema 2 to 3), fixes Python 3.9 imports, and runs CI on Linux, macOS, and Windows; every fix prepared for 3.0.2 is included, so there is no 3.0.2.
v3.0.1 (2026-10-21) restored the plugin name `claude-obsidian` after the same-day v3.0.0 had renamed it `agricidaniel-obsidian`, with the marketplace rename map migrating installs back; v2.2.0 shipped 2026-09-10.
The README's own badges celebrate a GitHub-trending-repository-of-the-day placement, and the install surface links a paid marketing community, so the distribution story is trending pages and social channels.
I found no Hacker News thread of its own and no independent writeup through 2026-10-28 searches, so 15.9k stars in six months ran entirely on the Obsidian PKM audience, the category's stars-ahead-of-discussion pattern at its largest ratio.

## Strengths

- **Provenance is the design, not a feature**: every important claim in a note links the source that supports it, and untouched originals stay in the vault so summaries can always be checked.
- **The transaction core is the most careful write path in this category**: fingerprints, one plan, one apply, journal rollback, and a conflict stop when the user edited a note mid-plan.
- Filing modes (Generic, LYT, PARA, Zettelkasten) meet people where they already file, and adoption of an existing vault happens in place.
- The read-only-agents-plus-one-writer split is a simple, auditable safety model for agent writes to your own files.

## Cautions

- **Zero independent coverage**: no HN thread, no third-party writeup found as of 2026-10-28, so the 15.9k stars carry no public scrutiny of how the vault actually behaves at scale.
- The plugin kind is a constraint: there is no server or API to wire into products, the surface is skills in a host, and the full experience assumes Claude Code.
- PDF and EPUB capture records metadata, hash, and size only, with no built-in text extraction yet, and OCR needs an external tool.
- Native Windows can inspect but not write (WSL required for vault writes), and the vault lock coordinates only cooperating local writers, so other devices and external editors need their own backups.

## Pricing

Pricing does not apply: free and MIT with no hosted tier of any kind.
The costs are your Claude Code (or other host's) tokens for reading, filing, and answering.

## Compared to

- [Basic Memory](../basic-memory/index.md): the MCP knowledge base whose graph grows from agent conversations; claude-obsidian grows from sources you capture, and answers read the vault instead of calling a server.
- [memU](../memu/index.md): the agent-curated wiki distilled from session history; claude-obsidian files your reading, not the agent's experience, and adds the transactional write path.
- [Operator Memory](../operator-memory/index.md): the harness-maintained documentation brain for project work; claude-obsidian is the personal-library counterpart, with Obsidian itself as the browser.

## Bottom line

**Recommended for researchers, writers, and builders who live in Obsidian, want an agent librarian over their own reading with citations back to sources, and accept a plugin rather than a service.**
Not for product memory (no API to call), for agent-experience memory (it files sources, not sessions), or for Windows-native workflows before the WSL requirement lifts.

## Changes

- 2026-10-28 - Created from the cross-category handoff resolution, with six fetched sources and the zero-coverage-at-15.9k-stars-plus-plugin-kind combination recorded as the critical angle.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched live (repository API, README, CHANGELOG, install guide, releases API, the Karpathy gist, and the HN Algolia footprint scan), no facts changed: v3.0.1 (2026-10-21) is still the latest release, the repository is still quiet since its 2026-10-25 push, and the footprint scan still finds no Hacker News thread of the plugin's own as of 2026-11-01.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched live (repository API, README, CHANGELOG, install guide, releases API, the Karpathy gist, and the HN Algolia footprint scan), no facts changed: v3.0.1 (2026-10-21) is still the latest release and the repository is still quiet since its 2026-10-25 push; the footprint scan now returns two loose matches (Basic Memory's March 2025 Show HN and a March 2026 tax-filing post whose URL slug carries the phrase), neither a thread about the plugin, so the no-thread-of-its-own record stands.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched live (repository API, README, CHANGELOG, install guide, releases API, the Karpathy gist, and the HN Algolia footprint scan), no facts changed: v3.1.1 (2026-12-17) still the newest release, the repository still quiet outside that push, and the footprint scan still finding only the two loose matches (Basic Memory's Show HN and the tax-filing post), neither a thread of the plugin's own.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched live (repository API, README, CHANGELOG, install guide, releases API, the Karpathy gist, and the HN Algolia footprint scan), no facts changed: v3.0.1 (2026-10-21) is still the latest release, the repository is still quiet since its 2026-10-25 push, and the footprint scan still returns the same two loose matches with no thread of the plugin's own.
- 2026-11-20 - Rotation re-verification: every cited URL re-fetched live (all seven reachable, no dead sources), no facts changed: v3.0.1 remains the latest release, the repository quiet since its 2026-10-25 push, and the footprint scan unchanged.
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched live (repository API, README, CHANGELOG, install guide, releases API, the Karpathy gist, and the HN Algolia footprint scan), no facts changed: v3.0.1 remains the latest release, the repository quiet since its 2026-10-25 push.
- 2026-12-05 - Recorded v3.1.0 (December 3): crash-safe saves over synced folders, note text kept out of model instructions with shell commands blocked in the ingest and lint workers, Google Antigravity and ZCode in the setup script, Arabic BM25 with a one-time index rebuild, and the Python 3.9 import fix, folding in the fixes prepared for 3.0.2; the Status lead moved from v3.0.1 and the push date refreshed to 2026-12-03.
- 2026-12-07 - Volatile re-verification: no release after v3.1.0; the six default-branch commits after the tag are the contributor-credit merge (#222) of changes the release already included; the push date refreshed to 2026-12-06.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched live (the repository, raw README, CHANGELOG, and install guide, the Karpathy gist, the HN Algolia search, the chart endpoints), the releases endpoint re-read through authenticated gh api where the anonymous fetch answered 403 (the keyless rate limit), no facts changed (still pushed 2026-12-06 with v3.1.0 still the newest release object).
- 2026-12-14 - Volatile re-verification: no release after v3.1.0; the pushed_at movement to 2026-12-13 sits outside the default branch, whose newest commits are still the recorded December 3 contributor-credit merge; no facts changed.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched live (the repository and releases API endpoints, the raw README, CHANGELOG, and install guide, and the HN name search), no facts changed (the repository still pushed 2026-12-13 on side branches with the default branch quiet since the December 3 release, v3.1.0 still the newest tag); the push-date re-check refreshed to 2026-12-16.
- 2026-12-18 - Recorded v3.1.1 (December 17, published after the December 16 rotation read named v3.1.0 the newest tag): a patch release for one lint performance fix, lint no longer slowing quadratically on one very long line of repeated list or quote markers (parsing now linear with results unchanged), privately reported with a reproducer and a suggested fix by Siwen Jin, Jiahao Zeng, Yanwei Sun, and Zifeng Kang of BUPT; no commit sits past the tag; the default-branch-dormancy sentence in Status reworded and the push date refreshed to 2026-12-17.
- 2026-12-22 - Volatile re-verification: no release after v3.1.1 and no commit past the tag (the pushed_at movement to 2026-12-20 sits outside the default branch, quiet since the December 17 release); no facts changed.
- 2026-12-23 - Volatile re-verification: no release after v3.1.1 and no commit past the tag (the pushed_at movement to 2026-12-23 sits outside the default branch, quiet since the December 17 release); the Status lead moved from the stale v3.1.0 to v3.1.1 with the release paragraph landed beside it (the 2026-12-18 record had left the lead and the paragraph unlanded); the push date refreshed to 2026-12-23.
- 2026-12-26 - Volatile re-verification: no release after v3.1.1 and no commit past the tag (the pushed_at movement to 2026-12-24 sits outside the default branch, quiet since the December 17 release); no facts changed.

- 2026-12-31 - Rotation re-verification: every cited URL re-fetched live (the repository, raw README, CHANGELOG, the install guide, and the HN search), no facts changed (no release after v3.1.1, the default branch quiet since the v3.1.1 release commit); the push date re-check refreshed to 2026-12-24.

## See also

- [Basic Memory](../basic-memory/index.md) - the MCP knowledge-graph sibling whose content comes from conversations
- [memU](../memu/index.md) - the agent-curated wiki whose content comes from session history
- [Operator Memory](../operator-memory/index.md) - the documentation-as-memory brain for project work
- [File-based agent memory](../file-based-agent-memory/index.md) - the plain-markdown conventions this layer builds on
- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/AgriciDaniel/claude-obsidian - repository, MIT, 15,909 stars, 1,578 forks, created 2026-04-07, pushed 2026-10-25, as of 2026-10-28 (GitHub API)
- https://raw.githubusercontent.com/AgriciDaniel/claude-obsidian/main/README.md - the skills and agents, the transaction model, filing modes, the capture and support matrices, and install paths
- https://raw.githubusercontent.com/AgriciDaniel/claude-obsidian/main/CHANGELOG.md - the v3.0.0 to v3.0.1 plugin-name rename and restore (2026-10-21) and the release record
- https://raw.githubusercontent.com/AgriciDaniel/claude-obsidian/main/docs/install-guide.md - the two-part structure (product package plus user-owned vault), requirements, and the WSL rule
- https://api.github.com/repos/AgriciDaniel/claude-obsidian/releases - the release record (v3.0.1, v3.0.0, v2.2.0), verified through the GitHub API
- https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f - the LLM-wiki pattern the project names as its basis
- https://hn.algolia.com/api/v1/search?query=%22claude-obsidian%22&tags=story - the footprint scan finding no thread of its own (2026-10-28), the missing-coverage record
