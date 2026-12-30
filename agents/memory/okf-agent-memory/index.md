---
title: OKF Agent Memory
created: 2026-10-17
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, agent-memory, okf, git-native, go, mcp]
readability: 3
audience_notes: >
  Engineers who want agent memory as a versioned knowledge corpus in their git repository,
  built on a published open format rather than a vendor's store.
  Assumes you know what AGENTS.md and MCP are.
---

OKF Agent Memory is an MIT-licensed, zero-dependency Go implementation of Google's Open Knowledge Format (OKF) that turns a git-tracked knowledge/ bundle into agent memory, with sub-300-microsecond in-memory BM25 search, progressive disclosure through index files, and a built-in stdio MCP server; since v0.9.0 (2026-11-21) it conforms through OKF v0.3, with v0.2 bundles still supported.

**Its bet is that memory should be a structured corpus in your repository on a published spec, split into a 400-token push layer of rules the agent always sees and a pull layer of OKF knowledge objects it queries on demand.**

## What it is

A single Go binary and library from the okf-memory org, installable through brew, that pairs two layers: a push layer capping AGENTS.md at 400 tokens of behavioral codex written in the project's own Agent Action Grammar (an RFC'd ASCII micro-syntax), and a pull layer holding OKF knowledge bundles (new bundles default to `okf_version: "0.3"` since v0.9.0, and v0.2 bundles keep working through compatibility fallbacks) that consume zero baseline tokens.
The OKF objects carry typed metadata the spec defines: sources for provenance, trust tiers separating human-verified from agent-generated entries, and lifecycle fields like status and stale_after.
Tools surface over a stdio MCP server (okf_search, okf_show, okf_create, okf_validate) plus the CLI and Go library, so Claude Code, Codex, and Cursor can query the bundle without any embedding API or external database.
It implements, rather than defines, the format: the normative spec lives in GoogleCloudPlatform's knowledge-catalog repository, which makes this note the category's first member built on someone else's published standard.

## Status

**Active and growing, admitted this run when its standing re-review trigger fired on both arms.**
814 stars with the repository pushed 2026-11-14 (a README badge removal), created 2026-09-05, MIT, as of 2026-10-29 (GitHub API), with v0.7.0 released 2026-10-20 adding OpenSSF-style bundle quality scorecards (a deterministic 0-100 score with letter grades over epistemic maintenance, human stewardship, and conformance integrity) and pre-pull quality gating (`okf pull --min-score` with atomic filesystem rollback); v0.6.2 (2026-10-19) before it fixed hub-sync index bookkeeping collisions and per-bundle IDF distortion in layered BM25 search; v0.7.1 (2026-10-27) after it resolving show/search scope disagreement with a nearest-first bare-ID fallback (concepts in user or system memory bundles now open from any scope), preserving unknown metadata keys in sources items, and fixing a double-joined relative bundle root in `okf mcp`; v0.7.2 (2026-10-28) hardening the pull path after a responsible disclosure by Nick Hodulik: remote-derived destination paths in `okf hub pull`, `okf hub sync`, `okf pull`, `okf restore`, and `okf vendor remove` now reject traversal, absolute, hidden-dotfile, and symlink-escaping paths before any write, registry installs extract into a staging directory with atomic rollback, and a symlinked working directory no longer makes legitimate bundle writes read as traversal escapes; and v0.8.0 (2026-11-05) adding declarative bundle scope isolation (a `scopes` list in the root `knowledge/index.md` frontmatter restricts which of the project, vendor, user, and system memory layers are active, with disabled scopes skipped in `--scope all` searches and explicit queries against them refused fail-closed), two-stage concurrent write protection (a cross-process bundle write lock plus an optimistic SHA-256 concurrency check that rejects stale overwrites with `ErrConcurrentModification`), automatic SSoT tool symlinks in `okf bootstrap` (CLAUDE.md, .cursorrules, .windsurfrules, and copilot-instructions.md pointing at AGENTS.md), distinct conflict-fork paths so three or more devices syncing the same concept no longer overwrite each other's conflict copies, and a breaking removal of the legacy `bundle` alias for `--scope` (use `--scope project`); and v0.9.0 (2026-11-21) upgrading the tool to full OKF v0.3 conformance with breaking trust-tier semantics (only current verifications, `verified.at >= generated.at`, now qualify for active trust tiers, older ones staying as audit history) and unified file-relative path resolution for v0.3 bundles (new bundles from `okf init` and `okf bootstrap` default to `okf_version: "0.3"`, v0.2 bundles keep working through fallbacks), plus programmatic write protection (`x-okf-memory-protected: true` with `governance: hold` downgrade protection), time-range change queries (`okf changes --since` and MCP `okf_changes`), closure of the `stale_after` write lifecycle gap across CLI and MCP, and optional git-freshness and code-drift signals (`--with-git-freshness`, `--drift-git`); v0.9.1 (2026-11-29) is a conformance and bugfix patch resolving two OKF v0.3 link-handling regressions from v0.9.0: CommonMark angle-bracket link destinations (a link whose target is written inside angle brackets, with spaced paths and optional titles) are parsed instead of flagged broken by `okf validate --strict`, and links resolving outside the bundle root (`../../docs/a.md`) classify as external per OKF v0.3 §6, counted as outbound references with no conformance error while local reads outside the root stay refused; and v0.9.2 (2026-12-10) is a maintenance patch aligning the Homebrew formula, embedded agent skill assets, reference example bundles, and user-facing documentation with OKF v0.3, with routine Go dependency updates; the repository pushed 2026-12-10 (the release commit), and the upstream Google spec still reads Version 0.2 with the README's OKF v0.2 badge unchanged (spec re-checked 2026-12-11), so the v0.3 conformance currently runs on the project's own epic-okf-v03 suite ahead of the published spec.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=okf-memory/okf-agent-memory&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=okf-memory/okf-agent-memory&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=okf-memory/okf-agent-memory&type=date&legend=top-left" />
</picture>

The project was rejected three times (the 66-point launch thread at 146 stars in September 2026, then re-rejections at 527 and 757 stars with no second implementation or independent coverage), and the trigger set on it named exactly the two things that happened since: a second OKF implementation now exists (fellowgeek/mcp-memory, a 70-point Show HN, folded here as ecosystem evidence), and the 392-point documentation-over-recall thread cites this repository by name three times as the OKF approach's implementation.
Stars moved 146 to 527 to 757 to 814 across five weeks, so the growth the earlier rejections called flat has resumed.
The launch thread's engagement is measurable but shallow per comment (81 points, 32 comments), and the sharpest questions in it, why benchmark latency instead of recall and whether this differs from markdown files plus ripgrep, went unanswered.

## Strengths

- **The only member in this category built on a vendor-published open format**, which makes the memory files portable to any other OKF reader instead of to this tool's own importer.
- Zero-dependency single binary: sub-300-microsecond BM25 over the bundle, sub-4-millisecond cold starts under 15 MB of RSS, no Python or Node runtime, no vector database, no embedding bill.
- Git-native audit by construction: every memory is a diffable markdown file with sources and code_refs, reviewable in a PR like code.
- Trust tiers give human-written knowledge precedence over agent-generated drafts, the first member to encode that distinction in the format layer rather than in prompt discipline.

## Cautions

- **Every performance claim is latency-side and self-published**: sub-300-microsecond search says nothing about retrieval quality, and the thread's direct question about recall benchmarks drew no answer, so there is zero evidence the bundle surfaces the right knowledge.
- The ripgrep-equivalence objection stands unanswered: an agent that reads markdown and greps it, plus an index it maintains, reproduces much of this design with no new tool, so the delta over [File-based agent memory](../file-based-agent-memory/index.md) is the format and the tooling, not the capability.
- Adherence is the open risk the thread named: a third-party store competes with harness-native memory features (Codex's Astra, Claude Code's auto memory) that the model may prefer, and nothing published measures which one the agent actually uses.
- Young org (created 2026-09-05) with the OKF ecosystem still nascent: the sibling implementations (mcp-memory, dormant since 2026-08-30 at 218 stars; Kage, 3-to-4-point threads; knaisoma/data-olympus, 31 stars as of 2026-12-09, a governance-grade OKF-compatible knowledge-base format with a single-writer MCP server and CLI in pre-release) show the format has traction and no second healthy implementation, and the first delivery-side adoption is authoring tooling, not memory (scaccogatto/okf-skills, 417 stars as of 2026-10-17, the OKF toolkit that authors, validates, and visualizes bundles as Claude Code skills).
- The first engine-side adoption landed 2026-11-20 from outside this category: Hindsight's Observation Tree (v1.2.2) exports a bank's observations as an Open Knowledge Format bundle of markdown files, making Vectorize's memory engine an OKF producer rather than a rival store.

## Pricing

Free and open: MIT, no hosted tier, no paid component of any kind.

## Compared to

- [Memoryfields](../memoryfields/index.md): both make portable files the truth; Memoryfields is a bespoke draft spec with minimal tooling, OKF Agent Memory implements Google's published spec with working search and MCP tooling.
- [File-based agent memory](../file-based-agent-memory/index.md): the convention this formalizes; the push layer is an AGENTS.md discipline with a token cap, the pull layer is what the convention lacks.
- [Memanto](../memanto/index.md): a running memory manager whose export emits OKF markdown, so Memanto estates gain a migration edge into this bundle format rather than a rival architecture.

## Bottom line

**Recommended for teams that want memory audited like code in git, on a published format, with no infrastructure bill, and who accept unproven retrieval quality as the price.**
Not for cross-user or cross-app memory (one repo bundle, no multi-user API), and not for anyone who needs benchmark evidence before adopting a memory tool.

## Changes

- 2026-10-17 - Created when the standing re-review trigger fired on both arms (independent citations in the 392-point documentation-over-recall thread, and a second OKF implementation in fellowgeek/mcp-memory), with ten fetched sources, the unanswered recall-question and ripgrep-equivalence objections recorded as the critical angles, and mcp-memory plus Kage folded in as ecosystem evidence below the admission bar.
- 2026-10-17 - Added the scaccogatto/okf-skills toolkit to the ecosystem caution and references as the OKF format's first delivery-side adoption, routed here from the skills category's entrant scan.
- 2026-10-24 - Recorded v0.7.0 (October 20): bundle quality scorecards (a deterministic 0-100 score with letter grades over epistemic maintenance, human stewardship, and conformance integrity) and pre-pull quality gating via `--min-score` with atomic rollback.
- 2026-10-28 - Recorded v0.7.1 (October 27): nearest-first bare-ID fallback across scopes in okf show and okf_show (concepts in user or system bundles now openable), round-trip preservation of unknown metadata keys in sources items, and the relative bundle root fix in okf mcp; the push date refreshed to 2026-10-27.
- 2026-10-29 - Recorded v0.7.2 (October 28): the pull-path security hardening from Nick Hodulik's responsible disclosure (remote-derived paths rejected for traversal, absolute, hidden-dotfile, and symlink escapes; staged atomic registry installs; the symlinked-CWD false positive fixed); the push date refreshed to 2026-10-28.
- 2026-11-04 - Rotation re-verification: every cited URL re-fetched live (repository API and README, the docs site, the upstream OKF spec, the Agent Action Grammar RFC, the releases API, the launch and documentation-over-recall threads, the second implementation's API and its Show HN thread, and the okf-skills toolkit), no facts changed; v0.7.2 remains the latest release and the repository stays quiet since its 2026-10-29 push.
- 2026-11-07 - Recorded v0.8.0 (November 5): declarative bundle scope isolation via a `scopes` frontmatter list with fail-closed refusal of disabled scopes, two-stage concurrent write protection (cross-process bundle lock plus optimistic-concurrency stale-overwrite rejection), automatic SSoT tool symlinks in bootstrap, distinct conflict-fork paths for multi-writer hub sync, and the breaking removal of the `--scope bundle` alias; the push date refreshed to 2026-11-05.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched live (the repository API and README, the docs site, the upstream OKF spec, the Agent Action Grammar RFC, the releases API, all three threads, the second implementation, and the okf-skills toolkit), no facts changed (pushed 2026-11-05, v0.8.0 still the latest release, the launch thread at 81 points and the documentation-over-recall thread at 392, mcp-memory still dormant at its 2026-08-30 push).
- 2026-11-15 - Volatile re-verification: the 2026-11-14 pushed_at movement resolved to a README badge removal with the release train quiet since v0.8.0; no facts changed, and the push date refreshed to 2026-11-14.
- 2026-11-20 - Added Hindsight's Observation Tree (v1.2.2, 2026-11-19) to the ecosystem caution as the format's first engine-side adoption: Vectorize's Hindsight memory engine now exports a bank's observations as an OKF bundle of markdown files; sighted through the Hindsight volatile pass, sourced from its v1.2.2 release notes.
- 2026-11-22 - Rotation re-verification with every cited URL re-fetched live (repository API and README, the docs site, the upstream OKF spec, the Agent Action Grammar RFC, the releases endpoint, both HN threads, the second implementation, and the okf-skills toolkit), then recorded v0.9.0 (November 21): full OKF v0.3 conformance with breaking trust-tier semantics (only current verifications qualify for active trust tiers) and file-relative path resolution for v0.3 bundles, programmatic write protection, time-range change queries, the `stale_after` lifecycle gap closed, and optional git-freshness and code-drift signals; the version fact moved through the intro, What-it-is, and Status (the upstream spec and the README badge still read v0.2, the v0.3 conformance running on the project's own suite), and the push date refreshed to 2026-11-21.
- 2026-11-29 - Recorded v0.9.1 (November 29): the CommonMark angle-bracket link and OKF v0.3 §6 external-path conformance fixes for the two regressions v0.9.0 introduced, with the Go dependency bumps; the push date refreshed to 2026-11-29; the upstream spec re-read at Version 0.2.
- 2026-12-09 - The OKF-implementation family grew a third member: knaisoma/data-olympus (31 stars as of 2026-12-09, pre-release), a governance-grade OKF-compatible knowledge-base format with a single-writer MCP server and CLI, folded into the ecosystem caution as evidence beside mcp-memory and Kage per the standing fold-in ruling.
- 2026-12-11 - Recorded v0.9.2 (December 10): the maintenance patch aligning the Homebrew formula, embedded agent skill assets, reference example bundles, and user-facing documentation with OKF v0.3, with routine Go dependency updates; the upstream spec re-read still at Version 0.2; the push date refreshed to 2026-12-10.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched live (the api.github.com releases endpoint answered 403 on the anonymous check and re-read through authenticated gh api, the keyless rate limit), no facts changed (v0.9.2 still the newest release object and the repository pushed 2026-12-10, both re-read through authenticated gh api).
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched live (the repository, its raw README and AGENT_ACTION_GRAMMAR_RFC, the releases endpoint answering anonymously this time, the ecosystem repositories, okf-memory.dev, and the chart endpoints, with the upstream spec re-read at the GoogleCloudPlatform knowledge-catalog), no facts changed (v0.9.2 still the newest release object with the repository pushed 2026-12-10, and the upstream spec still Version 0.2).
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched live (the repository and releases state re-read through authenticated gh api where the anonymous fetches answered 403, the raw README and Agent Action Grammar RFC, the docs site, the ecosystem repositories, and the chart endpoints, with the upstream spec re-read at the GoogleCloudPlatform knowledge-catalog), no facts changed (v0.9.2 still the newest release object with the repository pushed 2026-12-10, and the upstream spec still Version 0.2).
- 2026-12-30 - Rotation re-verification: every cited URL re-fetched live (the repository and releases state unchanged with v0.9.2 the newest object and the push date still 2026-12-10, the raw README re-read still fronting OKF v0.3, the docs site and ecosystem repositories intact, the upstream spec re-read at the GoogleCloudPlatform knowledge-catalog), no facts changed.

## See also

- [Memoryfields](../memoryfields/index.md) - the bespoke-spec sibling facing the same format-versus-tooling trade
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention whose limits this design names and formalizes
- [Memanto](../memanto/index.md) - the member whose OKF markdown export makes this bundle format a migration target
- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the shared-feature comparison this note joins

## References

- https://github.com/okf-memory/okf-agent-memory - repository, 814 stars, MIT, activity (GitHub API, as of 2026-10-17)
- https://raw.githubusercontent.com/okf-memory/okf-agent-memory/main/README.md - the DMAA two-layer architecture, AAG, highlights, and claims
- https://okf-memory.dev - the project docs site and landing page
- https://raw.githubusercontent.com/GoogleCloudPlatform/knowledge-catalog/main/okf/SPEC.md - the upstream Google OKF v0.2 specification this project implements
- https://raw.githubusercontent.com/okf-memory/okf-agent-memory/main/docs/spec/AGENT_ACTION_GRAMMAR_RFC.md - the Agent Action Grammar RFC behind the 400-token push layer
- https://api.github.com/repos/okf-memory/okf-agent-memory/releases/latest - v0.6.1 (2026-10-12), the latest tagged release
- https://news.ycombinator.com/item?id=49581240 - the launch thread (81 points, 32 comments, 2026-09-05) with the unanswered recall-benchmark and ripgrep-equivalence objections
- https://news.ycombinator.com/item?id=49945933 - the 392-point documentation-over-recall thread whose comments cite this repository three times, the independent coverage that fired the trigger
- https://api.github.com/repos/fellowgeek/mcp-memory - the second OKF implementation (218 stars, MIT, pushed 2026-08-30), the trigger's other arm, folded here as ecosystem evidence
- https://hn.algolia.com/api/v1/items/49286073 - the second implementation's own 70-point Show HN thread, the OKF family's other data point
- https://github.com/scaccogatto/okf-skills - the first delivery-side OKF adoption (417 stars, MIT, pushed 2026-10-13), routed here from the skills category's entrant scan
