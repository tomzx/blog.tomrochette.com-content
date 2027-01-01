---
title: memU
created: 2026-10-06
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, file-based, skills]
readability: 3
audience_notes: >
  Engineers who use several agent CLIs (ChatGPT, Claude Code, Cursor, OpenClaw) and want one
  personal memory and skill library that follows them across all of them.
  Assumes you know what a session log and an agent skill are.
---

memU is an Apache-2.0 personal memory layer that stores knowledge as a wiki of markdown files the agent itself distills from session history, shared across sessions, agents, and devices.

**Its bet is that memory quality comes from making the agent do the curating: a scheduled task hands the agent its own session log, and the agent decides what becomes a page, a skill, or nothing.**

## What it is

A lightweight system from NevaMind with a core of about 500 lines, installable through the memu-cli Python package (PyPI 0.10.0).
Each supported host gets an adapter binary that binds two seams: record (a scheduled bridging task slices new session logs into self-contained jobs) and inject (a standing instruction in the host's instruction file tells the agent to retrieve before answering).
The judgment stays inside the agent: it reads related existing pages, then chooses to do nothing, patch a page, or create one, and the service only stores, embeds, and retrieves the markdown.
Automatic skill extraction turns useful history into named markdown skills with workflows, branches, and pitfalls, which any connected agent can retrieve later.
The README's support matrix covers ChatGPT (Work mode), Claude Code, Codex, Cursor, OpenClaw, Hermes Agent, WorkBuddy, and pi across macOS, Windows, and Linux; Codex has its own `memu-codex` adapter (2026-10-27) that mines `~/.codex/sessions/**/*.jsonl` and patches `~/.codex/AGENTS.md`, and the earlier Cola adapter and the generic `memu-agent` JSONL-dialect detector were removed upstream (November 16, with an "Upgrading from Cola or generic" section left in the README; the Cola adapter returned in v3.0.0-beta.0, December 9, while the generic detector stays removed; the README itself has not changed since November 16 (its host matrix still reads without Cola and the upgrade section still instructs uninstalling `memu-cola`), so the return lives in the release notes and the adapter binaries, not in the README matrix).
Deployment is a free hosted service (API key from memu.so, cross-device) or a self-hosted mode (private, single-device, your own embedding key).

## Status

**Quietly large: 14.5k stars, while its discussion footprint is nearly empty.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=NevaMind-AI/memU&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=NevaMind-AI/memU&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=NevaMind-AI/memU&type=date&legend=top-left" />
</picture>

14,546 stars with the repository pushed 2026-12-31, created 2025-07-29, as of 2026-11-29 (GitHub API, push date re-checked 2027-01-01).
The Hacker News record is two threads: an 11-point Show HN in January 2026 (4 comments) and a 4-point story in July 2026 (0 comments), so the 14.5k stars rest on trend cycles and word of mouth, not public scrutiny.
Development is active, with the README's host matrix and skill-extraction flow revised against current releases.
The same stars-ahead-of-discussion pattern this section has flagged on Supermemory, Cabinet, and Graphify.
Two retrieval fixes landed on 2026-10-28 pending release: memory hits are returned self-contained, and host memory queries are capped at five hits.
A further pending commit (2026-10-29) lets retrieval configure backend-specific score cutoffs.
Pending work since the last verification (2026-10-30 through 11-04): an OpenRouter API-base fix for SDK embeddings (2026-10-30), a Codex adapter upgrade (2026-11-03) that adds CLI installation and hook removal to the dedicated memu-codex path, and a Claude adapter commit (2026-11-04) adding CLI-managed memory hooks.
The pending work extended (November 5): memory query quality and retrieval diagnostics improved, the HTTPS proxy compatibility fallback restored with the ambient proxy chosen by endpoint scheme, and SQLite hydration preserving scope fields.
The pending work extended again (November 9 and 10): an asynchronous memory hooks installer for pi, memory query quality and retrieval diagnostics work, a contribution task catalog added to the community docs, a SQLite fix isolating columns across scope models, and nameless recall files rejected before their commits are acknowledged.
The pending work extended (November 13): Hermes Agent memory plugin hooks with an installer, recall metadata preserved when frontmatter ends in dashes, and a retrieval-skill ownership check before direct removal.
The pending work extended (November 14): local memory commits made atomic under concurrent writers.
The pending work extended (November 16): Codex retrievals write one JSON trace per retrieval, host retrieval artifacts are cleaned using installation ownership, and the Cola and generic host adapters were removed from the README's matrix.
The license file moved from LICENSE to LICENSE.txt, which the GitHub detector stopped recognizing (it now reads NOASSERTION) while the text stays the standard Apache-2.0 the README still declares.
The pending work extended (November 20 to 24, unreleased; v1.5.1 from March stays the latest tag): empty memory mirrors removed, legacy Claude macOS schedules inspected and removed, clearing memory now requiring explicit acknowledgement, URL matching sped up for batch resource commits, empty SDK embedding requests skipped, and CI routed to environment runners with merge checks.

The pending work extended (November 26 to 27, v1.5.1 still the latest tag): shared settings migrate to TOML, query extraction becomes opt-in across hosts, unhashable block types are ignored in pi, Cursor, and WorkBuddy, patched certifi, filelock, and virtualenv versions are pinned, and process trees left by query extraction are cleaned up.

The release train moved on December 9: v3.0.0-beta.0 (published 2026-12-09, flagged stable by GitHub, so the releases/latest endpoint now answers it) is the first release object since v1.5.1 (March) and the July v2.0.0-beta.0 prerelease: cloud-backed memory behind the existing CLI, the Cola host adapter back beside the matrix slot the November 16 pending commit removed it from, and the breaking one-event-name-per-action-and-outcome change with inline retrieve delivery (#621).

The releases endpoint moved again on December 25: memu-cli-v0.10.0 and memu-cli-v0.11.0b4 (a prerelease) became the newest release objects, both created December 25 with backdated PyPI publication dates in their bodies (v0.10.0 naming August 5, v0.11.0b4 naming December 21), and the v3.0.0-beta.0 release object is gone from the endpoint (the tag remains, and releases/latest now answers memu-cli-v0.10.0): v0.10.0 fixes the silent event-drop reporting with distinct event names per action and outcome, and v0.11.0b4 highlights automatic memory across seven agents (Codex, Claude Code, Cursor, OpenClaw, Hermes, WorkBuddy, and pi); PyPI's latest is still 0.10.0 as of 2026-12-26.
The pending work extended past it (December 9 to 10, unreleased): stale resource submissions prevented (#867), the embedding alias included in the default EmbeddingProfilesConfig (#870), a lightweight memory index with structured extraction rules (#862), and the Cursor, OpenClaw, and WorkBuddy adapters migrated to lifecycle hooks (#876 to #880). The pending work extended again (December 11 to 14, unreleased): batched embeddings honoring response indices (#871), Hermes retrieval moved onto the pre_llm_call hook with legacy pi instructions cleaned, a shared read mirror separated from per-run staging workspaces (#881), agentic memory lines starting with issue numbers or hashtags indexed (#889), and scheduled bridging retired on pi and hermes (#892). The pending work extended once more (December 15 to 16, unreleased): track-aware transcript dehydration for memory and skill tracks (#886), budgeted transcript windowing with coalesced session boundaries (#887), dynamic batching and streaming micro-commit (#888), compaction summaries skipped during memorization (#879), and the memorize CLI reusing the database selected by memorize prepare (#906). The pending work extended once more (December 16 to 18, unreleased, 20 commits past the tag): the SQLite store rejecting question marks in plain database paths (#908), dynamic batching with a streaming micro-commit on hosts (#888), embedding API key environment variable names resolved (#874), session cursors isolated per run with manual hook-output commits blocked, and the memorization, manual-commit, and batch-recovery docs (#940).

The pending work extended once more (December 21, 21 commits past the tag): recall files matched by exact name on commit (#973). The pending work extended again (December 26 and 28, unreleased): pi local-recall failures caused by timestamps prevented (#982), the VitePress docs site built in CI and published to gh-pages with memu.pro linked from both navigation menus (#991, #990), and hosts able to configure and inspect endpoints before init (#995); 125 commits sit past the memu-cli-v0.10.0 tag as of 2026-12-28.
memu-cli-v0.11.0 (December 30) is the final 0.11.0 release object, published after the December 29 pass read the train at memu-cli-v0.11.0b4, and PyPI's latest moved to 0.11.0 with it (re-verified 2026-12-30): the body's What's Changed unifies Hermes OS scheduling with self-session skipping (#619), skips OS-scheduled bridging sessions in Cursor (#622), gives the install report a verbatim welcome template (#600), and remediates dependency vulnerabilities (#634); 3 commits sit past the new tag (December 30: the 0.11.0 release-notes and upgrade-steps docs #1004, the PyPI draft staging fix #1005, and piped memu payloads read as UTF-8 #980).

## Strengths

- **The agent does the distilling, so there is no extraction pipeline of yours to run or pay for**: the service stores, embeds, and retrieves, and the judgment is your chosen model's.
- The wiki is plain markdown, so the memory is readable, greppable, and editable by any tool including you.
- Skill extraction is the standout: repeated workflows become named, embedded, retrievable markdown skills that every connected agent shares.
- Broad host coverage for a young project, including ChatGPT and Claude Code on the same memory.

## Cautions

- **The free, unlimited hosted tier is the more capable path, which is an inverted pitch**: self-hosting is single-device and requires your own embedding key, so the multi-device experience currently exists only on infrastructure you do not control.
- Free-unlimited hosted tiers are a beta positioning, and nothing published says what they become when the beta ends.
- Retrieval support is uneven per the README's own matrix (OpenClaw retrieve marked unverified, some host and model combinations flagged with failures).
- The agent both writes and reads the wiki, so memory quality tracks the distilling model, and there is no benchmark or independent evaluation of either.
- Third-party scrutiny is nearly absent: two thin HN threads, no independent writeups found.

## Pricing

Free: the hosted service is free and unlimited as of 2026-10-11 (the product site's install surface carries a "100% free" badge), and the self-hosted mode is Apache-2.0 under your own embedding account.
No paid tier is published.

## Compared to

- [File-based agent memory](../file-based-agent-memory/index.md): the convention memU automates; use the convention when you want memory in the repo, memU when you want it across agents and machines.
- [claude-mem](../claude-mem/index.md): session-compression memory bound to coding-agent hooks; memU is cross-agent, wiki-style, and skill-producing instead of observation-compressing.
- [Memoryfields](../memoryfields/index.md): both bet on markdown as the canonical store; Memoryfields is a portable format spec with minimal tooling, memU is a working service with the embedding and retrieval built.

## Bottom line

**Recommended for people who live in two or more agent CLIs and want one self-maintaining memory and skill library.**
Not for teams needing multi-user memory APIs, contractual hosting terms, or any independent evidence about memory quality.

## Changes

- 2026-10-06 - Created from the 2026-10-06 entrant scan, with seven fetched sources and the thin-discussion footprint recorded as the critical signal.
- 2026-10-07 - Added the NevaMind-AI/memU star history chart to the Status section.
- 2026-10-07 - Membership grew to seventeen (GBrain, Hindsight, and OpenViking joined), moving memU's star rank from seventh to tenth; refreshed stars to 14,511.
- 2026-10-07 - Reworded the pre-existing "wiki-shaped" compound to "wiki-style" in the claude-mem comparison to keep the banned-terms rule.
- 2026-10-08 - Membership grew to twenty (LongMemory, Memvid, and Screenpipe joined), moving memU's star rank from tenth to twelfth; refreshed stars to 14,516.
- 2026-10-09 - Membership grew to twenty-two (agentmemory and EverOS joined), moving memU's star rank from twelfth to thirteenth; refreshed stars to 14,518.
- 2026-10-11 - Corrected the star rank to twelfth of twenty-three: the rank counts each member's own repository, so Zep's Graphiti engine (the earlier count included it) and the file convention carry no product-repo rank; refreshed stars to 14,525 and re-verified the free hosted tier via the product site (memu.so itself failed to fetch twice this run).
- 2026-10-11 - Membership grew to twenty-six (TencentDB Agent Memory, Memanto, and MemMachine joined), moving memU's star rank from twelfth of the twenty-three to thirteenth of the twenty-six; the rank counts each member's own repository, so Zep's Graphiti engine and the file convention carry no product-repo rank.
- 2026-10-11 - Emulo joined as the twenty-seventh member, moving the rank denominator only (Emulo's 294 stars rank below memU).
- 2026-10-16 - Corrected the rank denominator to twenty-eight after PLUR's 2026-10-14 admission (PLUR's 304 stars rank below memU, so the position holds), and refreshed stars to 14,546.
- 2026-10-18 - Dropped the positional star rank entirely: the denominator went stale again at the category's thirty-two members (OKF Agent Memory and Operator Memory joined 2026-10-17), and the five prior rank-correction rounds showed the claim costs more maintenance than its one line of value; the substance (14.5k stars, near-empty discussion footprint) is unchanged.
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched live (repository, README, product site, install skill, hosted key surface, PyPI, both HN threads); no release after memu-cli 0.10.0 and both threads unchanged, and the README's host matrix grew Cola and pi adapters plus a generic `memu-agent` JSONL-dialect detector, recorded in What it is; the push date refreshed to 2026-10-26.
- 2026-10-27 - Recorded the dedicated Codex adapter: a `memu-codex` binary (commit #753, 2026-10-27) that mines `~/.codex/sessions/**/*.jsonl` and patches `~/.codex/AGENTS.md`, with prompt retrieval and background memorization integrated.
- 2026-10-28 - Recorded the pending-release retrieval fixes (2026-10-28): memory hits returned self-contained and host memory queries capped at five hits; the push date refreshed to 2026-10-28.
- 2026-10-30 - Recorded the further pending retrieval commit (2026-10-29): backend-specific score cutoffs.
- 2026-11-03 - Recorded the pending work since the last verification (2026-10-30 through 11-03): the OpenRouter API-base fix for SDK embeddings and the Codex adapter upgrade adding CLI installation and hook removal to the dedicated memu-codex path; the push date refreshed to 2026-11-03.
- 2026-11-04 - Recorded the pending Claude adapter commit (November 4) adding CLI-managed memory hooks; the push date refreshed to 2026-11-04.
- 2026-11-08 - Recorded the pending November 5 work (memory query quality and retrieval diagnostics, the HTTPS proxy fallback restored with endpoint-scheme proxy selection, SQLite hydration preserving scope fields) and the license file's rename to LICENSE.txt, which the GitHub detector stopped recognizing while the text stays standard Apache-2.0; the push date refreshed to 2026-11-05.
- 2026-11-11 - Recorded the pending November 9-10 work (an asynchronous memory hooks installer for pi, a contribution task catalog in the community docs, the SQLite scope-column isolation fix, and nameless recall files rejected before acknowledgment); the push date refreshed to 2026-11-10.
- 2026-11-13 - Volatile re-verification: the pending November 13 work recorded (Hermes Agent memory plugin hooks with an installer, the frontmatter-dash recall metadata fix, the retrieval-skill ownership check); the push date refreshed to 2026-11-13.
- 2026-11-14 - Recorded the pending November 14 work (local memory commits made atomic under concurrency); the push date refreshed to 2026-11-14.
- 2026-11-16 - The host matrix shrank: the Cola adapter and the generic `memu-agent` JSONL-dialect detector were removed upstream (November 16 commits, pending release, with an upgrade path left in the README), so What it is now lists ChatGPT, Claude Code, Codex, Cursor, OpenClaw, Hermes, WorkBuddy, and pi; the pending Codex JSON retrieval trace and the installation-ownership artifact cleanup recorded, and the push date refreshed to 2026-11-16.
- 2026-11-19 - Volatile re-verification: the pending November 18-to-19 fixes recorded (unhashable Claude block types ignored, Doubao multimodal embedding responses parsed, non-finite embeddings skipped in cosine search, and the retry spool bounded); the push date refreshed to 2026-11-19.
- 2026-11-25 - Rotation re-verification: every cited URL re-fetched live with no dead source, and the pending November 20-to-24 fixes recorded (empty memory mirrors removed, legacy Claude macOS schedules inspected and removed, an explicit acknowledgement required to clear memory, empty SDK embedding requests skipped); no release after v1.5.1, and the push date refreshed to 2026-11-24.
- 2026-11-27 - Rotation re-verified, every cited URL re-fetched and live; recorded the pending November 26-to-27 batch (shared settings migrated to TOML, query extraction opt-in, patched dependency versions, query-extraction process trees cleaned up); v1.5.1 stays the latest tag.
- 2026-11-29 - Volatile re-verification: the pushed_at movement to 2026-11-29 resolved to side branches with the default branch unchanged since the recorded November 27 batch; no release after v1.5.1, and the push date refreshed.
- 2026-12-01 - Volatile re-verification: no release after v1.5.1; recorded the pending November 30-to-December 1 default-branch batch (recall delivered before generation without extra turns on Pi, the Windows bridging wrapper surviving agent stderr, the checks run on the checker runners); the push date refreshed to 2026-12-01.
- 2026-12-07 - Volatile re-verification: no release after v1.5.1 and no default-branch commit since the recorded December 1 batch (the pushed_at movement to 2026-12-07 is side branches); the push date refreshed.
- 2026-12-09 - Volatile re-verification: no release after v1.5.1; recorded the pending December 7-to-9 default-branch batch (incomplete JSONL transcript records deferred, non-Markdown files ignored in recall commits, Codex user records with non-string content text kept, and bilingual docs-site retrieval guides); the push date refreshed to 2026-12-09.
- 2026-12-10 - Recorded v3.0.0-beta.0 (December 9, the first release object past v1.5.1 and the July v2.0.0-beta.0 prerelease, flagged stable by GitHub: cloud-backed memory behind the existing CLI, the Cola host adapter back, and the breaking one-event-name-per-action-and-outcome change with inline retrieve delivery (#621)), which the 2026-12-09 pass had missed as a same-day release; recorded the pending December 9-to-10 batch (stale resource submissions prevented, the embedding alias in the default EmbeddingProfilesConfig, a lightweight memory index with structured extraction rules, and the Cursor, OpenClaw, and WorkBuddy adapters migrated to lifecycle hooks); the release notes added to References; the push date refreshed to 2026-12-10.
- 2026-12-11 - Volatile re-verification: no release after v3.0.0-beta.0; recorded the pending December 11 default-branch batch (batched embeddings honoring response indices, Hermes retrieval moved onto the pre_llm_call hook with legacy pi instructions cleaned, and a shared read mirror separated from per-run staging workspaces); the push date refreshed to 2026-12-11.
- 2026-12-14 - Volatile re-verification: no release after v3.0.0-beta.0; recorded the pending December 11-to-14 extension (agentic memory lines starting with issue numbers or hashtags indexed (#889) and scheduled bridging retired on pi and hermes (#892)), with the December 11 batch landed into the Status pending-work line where the 2026-12-11 bullet had left it bullet-only; the push date refreshed to 2026-12-14.
- 2026-12-15 - Volatile re-verification: no release after v3.0.0-beta.0; the pending batch extended (December 14-to-15: track-aware transcript dehydration for memory and skill tracks (#886), budgeted transcript windowing with coalesced session boundaries (#887), dynamic batching and streaming (#888), and compaction summaries skipped during memorization (#879)); the push date refreshed to 2026-12-15.
- 2026-12-16 - Volatile re-verification: no release after v3.0.0-beta.0; the pending batch extended (December 15-to-16: the memorize CLI reusing the database selected by memorize prepare, #906), with the December 14-to-15 batch landed into the Status pending-work line where the 2026-12-15 bullet had left it bullet-only; the push date refreshed to 2026-12-16.
- 2026-12-17 - Volatile re-verification: no release after v3.0.0-beta.0; the pending batch extended to 17 commits past the tag (December 16-to-17: the SQLite store rejecting question marks in plain database paths #908, and dynamic batching with a streaming micro-commit on hosts #888); the push date refreshed to 2026-12-17.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched live (the repository, the raw README, memu.pro and its install skill, the memu.so hosted key surface, PyPI at 0.10.0, both HN threads, and the v3.0.0-beta.0 release tag), with the README's commit history read first: no README change since November 16, so the Cola return recorded from the v3.0.0-beta.0 release notes does not appear in the README matrix and What it is says so; no release after v3.0.0-beta.0; the pending batch extended to 20 commits past the tag (December 17-to-18: embedding API key environment variable names resolved #874, session cursors isolated per run with manual hook-output commits blocked, and the memorization, manual-commit, and batch-recovery docs #940), landed into the Status pending-work line; the push date refreshed to 2026-12-18.
- 2026-12-22 - Volatile re-verification: no release after v3.0.0-beta.0; the pending batch extended to 21 commits past the tag (December 21: recall files matched by exact name on commit #973); the push date re-check refreshed to 2026-12-21.
- 2026-12-26 - Volatile re-verification: recorded the December 25 releases-endpoint move: memu-cli-v0.10.0 and memu-cli-v0.11.0b4 (prerelease) are the newest release objects, both created December 25 with backdated PyPI dates in their bodies (August 5 and December 21), while the v3.0.0-beta.0 release object is gone from the endpoint with its tag remaining and releases/latest now answering memu-cli-v0.10.0 (v0.10.0's silent event-drop reporting fix with distinct per-action event names; v0.11.0b4's automatic memory across Codex, Claude Code, Cursor, OpenClaw, Hermes, WorkBuddy, and pi); PyPI re-verified at 0.10.0 latest; the push date re-check refreshed to 2026-12-26.
- 2026-12-28 - Volatile re-verification: no release after memu-cli-v0.11.0b4 (PyPI memu-cli re-verified at 0.10.0); the pending work extended (December 26 and 28: the pi timestamp-recall fix #982, the VitePress docs CI with gh-pages publication and memu.pro links #991, #990, and hosts configuring and inspecting endpoints before init #995), 125 commits past the memu-cli-v0.10.0 tag; the push date re-check refreshed to 2026-12-28.
- 2026-12-29 - Volatile re-verification: no release after memu-cli-v0.11.0b4; the pending work extended to 129 commits past the memu-cli-v0.10.0 tag (December 29: the README linking directly to the host setup guides #1001); the push date re-check refreshed to 2026-12-29.
- 2026-12-30 - Volatile re-verification: recorded memu-cli-v0.11.0 (December 30, the final 0.11.0 object published after the December 29 pass read the train at memu-cli-v0.11.0b4, the lead moved) with PyPI's latest moving to 0.11.0: Hermes OS scheduling unified with self-session skipping (#619), Cursor bridging-session skips (#622), the install report's verbatim welcome template (#600), and dependency vulnerability remediation (#634); 3 commits sit past the new tag (the 0.11.0 release-notes docs #1004, the PyPI draft staging fix #1005, and piped payloads read as UTF-8 #980); the push date re-check refreshed to 2026-12-30.
- 2027-01-01 - Volatile re-verification: recorded memu-cli-v0.11.1b1 (December 30, published after the December 30 pass recorded the 0.11.0 final, a beta cut past the final); the batch past the memu-cli-v0.11.0 tag is 3 commits (December 30: the 0.11.0 release notes on the docs site, the memu-cli draft staged before its PyPI publish, and piped payloads read as UTF-8 #980), with PyPI's memu-cli still at 0.11.0; the push date refreshed to 2026-12-31.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention this automates and extends across devices
- [claude-mem](../claude-mem/index.md) - the single-harness session-memory alternative
- [Memoryfields](../memoryfields/index.md) - the portable-format sibling with the same markdown bet

## References

- https://github.com/NevaMind-AI/memU - repository, 14,525 stars, push record, license file (Apache-2.0 text), as of 2026-10-11 <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/NevaMind-AI/memU/main/README.md - the record/inject seams, skill-extraction flow, host support matrix with its own limitations, and the hosted-versus-self-host split
- https://memu.pro - product surface: agent-driven memory, cross-agent memory, skill extraction, readable markdown
- https://memu.pro/SKILL.md - the agent-facing install skill: memu-cli install path and the per-host adapter binaries
- https://memu.so - the hosted API-key surface (free, cross-device)
- https://pypi.org/pypi/memu-cli/json - memu-cli 0.10.0
- https://hn.algolia.com/api/v1/items/46511540 - the January 2026 Show HN (11 points, 4 comments), the launch record
- https://hn.algolia.com/api/v1/items/49070470 - the July 2026 story (4 points, 0 comments), the thin-discussion signal
- https://github.com/NevaMind-AI/memU/releases/tag/v3.0.0-beta.0 - the v3.0.0-beta.0 release notes (2026-12-09): cloud-backed memory behind the CLI, the Cola host adapter, and the breaking one-event-name change (#621)
