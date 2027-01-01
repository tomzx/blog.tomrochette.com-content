---
title: Archcore
created: 2026-10-21
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, context-engineering, decision-records, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who want a project's specs, decisions, and rules enforced on coding agents across several harnesses,
  without adopting a whole method's vocabulary.
  Assumes you know what a decision record and a review gate are.
---

Archcore is the archcore-ai org's Apache-2.0 Go CLI plus per-agent TypeScript plugins that keep a project's specs, plans, decisions, and rules as typed Markdown files under `.archcore/` in Git, and drive coding agents through plan, document, and review commands that read and enforce them.

**Its distinctive move is the two-sided review verdict: `/archcore:review` compares the branch against the documents and returns `code-wrong` when the code broke a standing document, or `spec-wrong` when the document is the one out of date, so the tool names the guilty side instead of handing a human a pile of findings.**

## What it is

An install script plus `archcore init` that adds the CLI and connects the agents you choose through MCP and hooks: plugins for Claude Code, Codex CLI, and GitHub Copilot CLI, native support for Gemini CLI, OpenCode, Roo Code, and Cline, and one extra setup step for Cursor.
The workflow is four skills: `/archcore:init` reads the repository and proposes the first documents (or imports existing CLAUDE.md, AGENTS.md, and rule files), `/archcore:plan` writes the spec, examples, and tasks a change needs, `/archcore:document` turns one sentence into a linked, typed decision or rule, and `/archcore:review` checks the branch against all of it before merge.
The package sizes itself to the change: a small fix gets no documents, a settled choice gets a decision record, a migration gets a plan, a multi-capability initiative gets a PRD and one spec per capability.
Documents carry their type in the filename (`rate-limiting.spec.md`, `token-bucket-in-redis.adr.md`), link to related documents, and version with the code, and the project's own `.archcore/` tree is the published example.

## Status

Active and young: 71 stars and 13 forks since creation on 2026-04-05, pushed_at 2026-12-31 with main last committing 2026-12-31 (the v0.20.1 cut), Apache-2.0, with v0.20.1 (2026-12-31) the newest (/archcore:plan reading its document types from the MCP tools when the session has no shell, a prd or journey staying draft unless you said the team agreed on it, an agreed user path without a covering spec recorded as a journey, an rfc created only for a choice you named as open, and the managed instruction block in AGENTS.md and CLAUDE.md now v6), on top of v0.20.0 (2026-12-31) (the plugin shipping three commands, /archcore:init, /archcore:plan, and /archcore:review, with a plain sentence between plan and review enough to record the document and /archcore:document removed), on top of v0.19.2 (2026-12-31) (a finished plan closing in the task that finishes it, without a question), on top of v0.19.1 (2026-12-30) (the general rules listed after the hints of all changed files, and the Codex hook tests outwaiting a loaded machine) and v0.19.0 (2026-12-30) (the plugin-lightening and measured-defects branches merged, the branch review ordered to read the actualize checks it names), on top of v0.18.1 (2026-12-29) (release binaries attested with a security policy published (#57), and deleting a release tag under the tag ruleset documented (#58)), on top of v0.18.0 (2026-12-28) (correcting the documents an ordered change makes wrong, without asking), on top of v0.17.3 (2026-12-27) (ARCHCORE_NO_AUTO_UPDATE turning unattended update off, the opt-out named in the install guide and the RFC), on top of v0.17.1 (2026-12-24) (the Codex and OpenCode plugins updated when the host answers late, saying so when it does not answer), on top of v0.17.0 (2026-12-23): the Codex hook approval and persistence reworked (the Codex hooks kept in the user's hooks file so one approval survives plugin updates, the approval asked after an install even while approved plugin hooks still run, Codex asked whether it runs the Archcore hooks with the skipped ones reported, and Codex asked before its config), closeout drafts accepted through one strikable list and checked after a named closeout, drafts governing changed code checked on every branch review, a file's documents shown once per conversation and after shell edits on Claude Code, and finished plans reported whatever their status and listed first at session start, on top of v0.16.3 (2026-12-13) (safer upgrades and more reliable setup: OpenCode JSONC comments, existing Codex TOML entries, and customized Claude rules preserved across upgrades with owner-only backup permissions and malformed linked configs left untouched, a timed-out install listing which commands still need to run beside a warning when Codex hooks may be inactive, `/archcore:init refresh` checking existing local specs before proposing new ones and asking before deleting a completed import plan, search preparing document bodies and relations only for the requested page, and host updates registering Cursor's post-tool-use bare-mutation check and a Gemini CLI pre-tool-use hook install), on top of v0.16.2 (2026-12-12): an Agent Plugins v1.0.0 package exported for awesome-copilot with the exported tree tagged, on top of v0.16.1 (2026-12-11): duplicate_text passages counted as maximal shared word stretches per document in one linear pass with the larger side winning (the spec defining the passage the same way), log.follow and the rename limit pinned in path evidence, and the review field audit closed out with its open work preserved, on top of v0.16.0 (2026-12-09): the spec-surface contract hardened end to end (the MCP tools echo only a valid spec surface and say what a warning ignored, the advisory checks mask code once and read spaced delta lists, test-mod fails on every validate warning except the claude.ai bin/ notice, and the capability sizing contract retires the creates field, umbrella package, and count summary) beside journal checks keeping list identity across nested code, the CLI argument resolved to an absolute path before changing directory, PATH-only binaries resolved, journeys offered for unfinished plans, and the corpus generator failing on an error reply, on top of v0.15.13 (2026-12-04): `search_documents` and `get_document` marked alwaysLoad for Claude Code with the next ranked rows named as candidates in full-mode search, and the single-row body floor and 4096-byte ceiling kept when fitting full-mode candidates (v0.15.12 the same day: the plugin tells CLIs older than v0.10.2 to run `archcore update` first and keeps the installer as the fallback, since those CLIs cannot self-update after the repository move), on top of v0.15.11 (2026-12-03): `archcore check` turned into a merge gate that exits 1 when the current branch added a blocking finding (a citation of a path that does not resolve, a line anchor, an absolute path from someone's machine, or a draft plan whose tasks are all done), with the JSON gaining `new`, `new_totals`, and `base`, the base branch chosen automatically, every finding counting as new in a repository with no remote, and plugin 0.15.10 and older told to update alongside the CLI, on top of v0.15.10 (2026-11-30): a Falsification section in prd with an advisory label check, the plugin's falsification contract, missing dispute edge check, and evidence quote dedup, Falsification placeholders required in the prd template, and the Falsification ADR accepted, extending the train past v0.15.5 with v0.15.6 (2026-11-17: the session store resolved from the nearest initialized .archcore/ above the session folder, and only init_project creating a store), v0.15.7 (the new `archcore check` command, with review's mechanical claims routed through it), v0.15.8 (proof-tracked plans, where a checked task carries a pinned proof and session start shows plan progress), and v0.15.9 (the plugin stating the proof-tracked task form where plan writes a plan and review judges one), on top of a six-release train that ran v0.15.0 through v0.15.5 on November 2 to 7 (v0.15.0 made global sources a read policy written through their project and gave every MCP tool and hook an explicit per-call project target, v0.15.1 removes hung plans in one batch on every review, v0.15.2 planned the Antigravity, Pi, Hermes, OpenClaw, and JetBrains host integrations and fixed OpenCode 2.x plugin-update authorization, v0.15.3 moved the CLI to Go 1.26.10 with Charm v2 and validates a post-tool-use write in the project the server served, v0.15.4 hardened the CLI's write paths and synced the Copilot and Codex agent copies with the list_relations wording, and v0.15.5 fixed the document-search path limit, rejecting a negative limit under search_documents for_path and stating that for_path ignores limit), following the v0.14.x line that landed the OpenCode plugin package and the spec body-cap fix, as of 2026-12-31 (GitHub API).
The CLI is written in Go, per the project's own v0.15.3 release notes, README Go 1.26+ badge, and dev-branch source tree (362 Go files); the default main branch carries the TypeScript plugins and docs, which is what its earlier language stats alone showed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=archcore-ai/archcore&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=archcore-ai/archcore&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=archcore-ai/archcore&type=date&legend=top-left" />
</picture>

**The independent footprint is empty: a Hacker News search returns no thread about it (the query only matches unrelated ARM chipset posts), so adoption rests on its own site, docs, and Discord/Telegram channels, and the bilingual English and Russian docs say the early community is regional.**
It entered this category's scan as the skills worker's 2026-10-20 cross-category flag.

## Strengths

- The review verdict names the side that is wrong, which is the decision every other convergence mechanism in this category leaves to a human.
- Ceremony sizing is built into the packaging logic, not chosen by the user, the same answer BMad and cc-sdd give but applied per document package.
- The context is plain typed Markdown in Git, readable without the tool, and any MCP-speaking agent can read and write it, so the artifacts outlive the harness choice.
- The import path (`/archcore:init import`) turns an existing CLAUDE.md or AGENTS.md setup into the document model instead of starting from zero.

## Cautions

- 71 stars, a pre-1.0 v0.15 line, and zero independent coverage mean nothing here is validated by anyone but its steward.
- The steward is a young company org (8 public repositories, site, docs, and community channels of its own) with no stated business model, so the free tool's durability is an open question.
- Review only checks what the documents cover; a branch touching undocumented behavior gets checked against decisions and rules alone, and the tool's answer is to offer recording, not to guarantee coverage.
- The four-skill flow assumes the human keeps recording decisions as they happen; nothing schedules the re-check of an accepted decision that later went stale.

## Pricing

Free and open source under Apache-2.0.
No paid tier is published anywhere in the repo, site, or docs, as of 2026-12-04 (the site's structured data offers the software at $0).

## Compared to

- [OpenSpec](../openspec/index.md): both keep living specs in the repo; OpenSpec versions change as delta proposals archived into a ledger, Archcore versions typed documents beside plans and decision records and checks the branch against them.
- [GitHub Spec Kit](../spec-kit/index.md): Spec Kit scaffolds per-change conventions for any agent, Archcore builds standing per-project context plus a review gate, so they compose more than they compete.
- [AGENTS.md](../../protocols/agents-md/index.md): the rules file is the convention Archcore imports and extends with typed, linked, review-enforced documents.

## Bottom line

**Recommended for multi-agent teams that want decisions and specs enforced at review time and that accept a young, unvalidated steward.**
Not for anyone who needs a proven adoption record, and not for solo prototype work where no document package would be produced at all.
The disagreeable claim I will defend: naming the guilty side (code-wrong or spec-wrong) is the convergence answer this category has been missing, because every other tool hands you findings and hopes you adjudicate, which is exactly where review fatigue eats the gate.

## Changes

- 2026-10-21 - Created from the skills worker's cross-category flag, resolving archcore-ai/archcore into this category as the typed-document context layer with the two-sided review verdict.

- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart light-source markup (the light source carried the dark-theme parameter; it now points at the default chart).
- 2026-10-27 - Recorded the v0.14.0 through v0.14.3 release train (all 2026-10-26): an OpenCode plugin package delivered from `archcore init` with OpenCode 2.x support, and the spec body-cap fix that stops verification and revisit sections from forcing a spec split.
- 2026-10-27 - Corrected the implementation language from Go to TypeScript, per the repository's own language stats (TypeScript and Shell, no Go); meaning otherwise unchanged.
- 2026-11-07 - Out-of-rotation re-verification triggered by the v0.15.3 release signal (every cited source re-fetched, all alive): corrected the implementation language back to Go, because the project's own v0.15.3 release moved the CLI to Go 1.26.10 with Charm v2, the README carries a Go 1.26+ badge, and the dev-branch source tree holds 328 Go files, while the default branch the 10-27 correction read carries only the plugins and docs; recorded the v0.15.0 through v0.15.3 release train (2026-11-02 to 06: global sources as a read policy with per-call project targets, hung-plan cleanup on review, plans for five new host integrations, and the Go 1.26.10 toolchain move).
- 2026-11-08 - Recorded the v0.15.4 and v0.15.5 releases (both 2026-11-07: hardened CLI write paths with the Copilot and Codex agent copies synced to the list_relations wording, and the search_documents for_path limit fix).
- 2026-11-15 - Rotation re-verification of every cited source (all alive): the release train stands at v0.15.5 with the repository pushed 2026-11-07, and the HN footprint still holds only unrelated ARM hits; meaning otherwise unchanged.
- 2026-11-21 - Recorded the v0.15.6 through v0.15.9 releases (2026-11-17 to 19: the session store resolved from the nearest initialized .archcore/ above the session folder, the new archcore check command routing review's mechanical claims through it, and proof-tracked plans whose checked tasks carry pinned proofs with plan progress on session start).
- 2026-12-02 - Recorded the v0.15.10 release (2026-11-30: a Falsification section in prd with an advisory label check, the plugin's falsification contract with a missing dispute edge check and evidence quote dedup, Falsification placeholders required in the prd template, and the Falsification ADR accepted) and refreshed the status date.
- 2026-12-04 - Rotation re-verification of every cited source (all alive): recorded the v0.15.11 release (2026-12-03: `archcore check` as a merge gate exiting 1 on a blocking finding the branch added, with `new`, `new_totals`, and `base` in its JSON, an automatic base branch, and plugin 0.15.10 and older updated alongside the CLI), the org still at 8 public repositories, the default branch still TypeScript and Shell, the four commands and the import path standing on the site and docs, and the HN footprint still holding only unrelated ARM hits.
- 2026-12-05 - Recorded the v0.15.12 and v0.15.13 releases (2026-12-04: the plugin tells CLIs older than v0.10.2 to run `archcore update` first and keeps the installer as the fallback for installs that cannot self-update after the repository move; `search_documents` and `get_document` marked alwaysLoad for Claude Code with the next ranked rows named as candidates in full-mode search, and the single-row body floor and 4096-byte ceiling kept when fitting full-mode candidates) and refreshed the status date.

- 2026-12-10 - Recorded the v0.16.0 release (2026-12-09): the spec-surface contract hardened across the MCP tools, the advisory checks, and the plugin's test-mod gate, beside journal, plan-journey, and corpus fixes.
- 2026-12-12 - Recorded the v0.16.1 and v0.16.2 releases (2026-12-11 and 12: duplicate_text passages counted as maximal shared word stretches in one linear pass and the review field audit closed out, then the Agent Plugins v1.0.0 package exported for awesome-copilot).

- 2026-12-14 - Recorded the v0.16.3 release (2026-12-13): safer upgrades preserving OpenCode JSONC, Codex TOML, and customized Claude rules with owner-only backups, timeouts naming the install commands still needed, /archcore:init refresh checking existing local specs, page-scoped search preparation, and the Cursor and Gemini CLI host updates.
- 2026-12-15 - Rotation re-verification of every cited source (all alive): the four commands re-confirmed on the README, the dev branch now carrying 362 Go files beside the Go 1.26+ badge, and v0.16.3 (2026-12-13) still the newest release with main last committing 2026-12-13; meaning otherwise unchanged.
- 2026-12-20 - Rotation re-verification of every cited source (all alive): the four commands and the import path re-confirmed on the README, the dev branch still carrying 362 Go files (counted from the git tree, untruncated), the site, docs, and how-to-use pages answering 200, the release train unchanged at v0.16.3 (2026-12-13) with main last committing 2026-12-13, and the HN footprint still holding only the unrelated ARM hit; meaning otherwise unchanged.
- 2026-12-25 - Recorded the v0.17.0 and v0.17.1 releases (2026-12-23 and 24: the Codex hook approval and persistence reworked with the hooks kept in the user's hooks file so one approval survives plugin updates, closeout drafts accepted through one strikable list and checked on branch reviews, a file's documents shown once per conversation and after shell edits, finished plans reported whatever their status and listed first at session start, and v0.17.1 updating the Codex and OpenCode plugins when the host answers late, saying so when it does not answer), and refreshed the status date (pushed 2026-12-24).
- 2026-12-27 - Volatile refresh: pushed_at 2026-12-26 from a side-branch push with main still last committing 2026-12-24 at the v0.17.1 release, no new release.
- 2026-12-28 - Recorded the v0.17.3 and v0.18.0 releases (2026-12-27 and 28: ARCHCORE_NO_AUTO_UPDATE turning unattended update off with the opt-out named in the install guide and the RFC, and correcting the documents an ordered change makes wrong without asking) and refreshed the status date (pushed_at 2026-12-28 with main last committing at the v0.18.0 cut).
- 2026-12-30 - Volatile refresh: pushed_at standing at 2026-12-29 with main last committing 2026-12-29 at the v0.18.1 cut; restored the v0.18.1 release record (2026-12-29: release binaries attested with a security policy published, #57, and deleting a release tag under the tag ruleset documented, #58), which the Status carried and the Changes chain had dropped.
- 2026-12-31 - Recorded the v0.19.0, v0.19.1, and v0.19.2 releases (2026-12-30 twice and 12-31: the plugin-lightening and measured-defects merges with the branch review ordered to read the actualize checks it names, the general rules listed after all changed files' hints with the Codex hook tests outwaiting a loaded machine, and a finished plan closing in the task that finishes it without a question) and refreshed the status date (pushed_at 2026-12-31 with main at the v0.19.2 cut).

- 2027-01-01 - Recorded the v0.20.0 and v0.20.1 releases (both 2026-12-31: v0.20.0 shipping three commands, /archcore:init, /archcore:plan, and /archcore:review, with a plain sentence between plan and review recording the document and /archcore:document removed, and v0.20.1 fixing plan without a shell, the draft and journey status rules, the rfc rule, and the managed instruction block at v6) and refreshed the status date (main at the v0.20.1 cut).

## See also

- [OpenSpec](../openspec/index.md) - the delta-ledger neighbor on the living-specs axis
- [GitHub Spec Kit](../spec-kit/index.md) - the scaffolding alternative it composes with
- [AGENTS.md](../../protocols/agents-md/index.md) - the convention its import path starts from
- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/archcore-ai/archcore - repository: counts, dates, license, the four-command README (71 stars as of 2026-10-21)
- https://raw.githubusercontent.com/archcore-ai/archcore/main/README.md - the plan/document/review workflow, the document tree, install surfaces, and the change-to-package table
- https://archcore.ai/ - the project site: positioning, install script, integrations list, and the code-wrong/spec-wrong framing
- https://docs.archcore.ai/guides/commands/ - the command reference: typed documents, plugin hosts, MCP access, CLI split
- https://archcore.ai/how-to-use/ - the MCP-plus-hooks connection model and the CLAUDE.md/AGENTS.md import path
- https://api.github.com/repos/archcore-ai/archcore/releases - the release train through v0.15.13 (2026-12-04), fetched 2026-12-05
- https://hn.algolia.com/api/v1/search?query=archcore&hitsPerPage=5 - the footprint check: no thread about the product, only unrelated ARM hits
- https://github.com/archcore-ai/archcore/releases/tag/v0.15.13 - the v0.15.13 release changelog, and v0.15.12 the same day, fetched 2026-12-05
