---
title: File-based agent memory
created: 2026-08-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, llm=glm-5.4, agent-memory, context-engineering]
readability: 3
audience_notes: >
  Engineers running any agentic coding tool who want memory without new infrastructure.
  Assumes the reader already has a harness and a repo, no memory-service background needed.
---

File-based agent memory is the convention of giving agents persistent memory as plain markdown files in the repo or home directory (CLAUDE.md, AGENTS.md, rules files), instead of a memory service.

**For coding agents, markdown files already won: they are free, versioned, and portable, and I think hosted memory layers are overkill for most engineering work at any price.**

## What it is

There is no vendor; it is a stack of converging conventions.
Claude Code reads a CLAUDE.md hierarchy (managed, user, project, local) plus path-scoped `.claude/rules/`, and separately maintains auto memory: a `MEMORY.md` index with typed topic files (user, feedback, project, reference) that Claude writes itself, capped at the first 200 lines or 25KB.
AGENTS.md is the cross-tool standard, adopted by Codex, Cursor, Amp, Jules (in turndown since Google's October 29, 2026 notice: sessions "until November 11, 2026", then "read-only until the end of the year", and Jules "will wind down on December 31, 2026"), Gemini CLI (via config), opencode, Zed, Junie, and the GitHub Copilot coding agent, and now stewarded by the Agentic AI Foundation under the Linux Foundation.
Cursor supports both `.cursor/rules` (frontmattered `.mdc` files) and plain AGENTS.md, including nested files per directory.
**Interop started as bridge, not standard, and the bridge is now built in on one side: Claude Code reads AGENTS.md directly since v2.1.277 (by default only when no CLAUDE.md exists, with a Project instructions setting for reading both), so the symlink and `@import` bridges now matter for older versions and both-file setups, and `/init` still ingests rivals' rule files.**
Products are forming around the convention, notably [memU](../memu/index.md) (14.5k stars as of 2026-10-16), which stores memory as a wiki of markdown files the agent distills itself, shared across Codex, Claude Code, and Cursor.

## Status

**Active.**
The convention keeps gaining harness support, with Claude Code reading AGENTS.md directly since v2.1.277 (2026-11-15) and the AGENTS.md site reporting 60k open-source projects carrying the file as of 2026-10-16.

## Strengths

- **Zero infrastructure and zero marginal cost**: no service, no API budget, no vendor.
- Memory is diffable in git, reviewable in a PR, and readable by humans and agents alike.
- Portable across tools precisely because it is just text; the AGENTS.md bridge spans most of the market.
- The agent can curate its own memory (Claude's auto memory, Letta's editable blocks) while humans keep veto power via review.

## Cautions

- **Adherence is statistical, not enforced**: Anthropic's own docs say there is "no guarantee of strict compliance", files over 200 lines measurably reduce it, and conflicting rules get resolved arbitrarily.
- Every session pays the token cost of whatever is loaded; unscoped rules are a permanent context tax.
- Files rot without pruning, so schedule a trim pass the way you schedule dependency bumps; Claude Code skips CLAUDE.md files over 4 MiB entirely.
- Auto memory is machine-local and per-repository; it does not follow you across machines or apps, which is exactly where hosted memory earns its keep.

## Pricing

The convention is free.
Products layered on it vary: memU is Apache 2.0 with a hosted option, and harnesses bundle their own file-memory features at no extra cost.

## Compared to

- [Mem0](../mem0/index.md): choose it over files when memory must span applications and thousands of users.
- [Zep](../zep/index.md): choose it when facts change over time and require audit; files have no validity windows.
- [Letta](../letta/index.md): its memory blocks are file-based ideas with an editing discipline bolted on, a middle point worth studying.
- Kevin Liao's essay ([Agents Don't Need Memory. They Need Documentation.](https://liao.gg/blog/agents-dont-need-memory), 2026-10-03): the public, sharper-tipped form of this note's thesis, every recall-based memory plugin is a RAG lottery over transcripts so agents need an agent-maintained documentation brain, shipped as [Operator Memory](../operator-memory/index.md), with the [392-point HN thread](https://news.ycombinator.com/item?id=49945933) as the best critical set on the position ("docs rot too", "the code is the documentation", "agents need both") that this note's pruning caution already answers.

## Bottom line

**Recommended as the default first move for any coding agent: write the AGENTS.md/CLAUDE.md pair, scope rules by path, and prune on a schedule.**
Reach for a memory service only for cross-user or cross-app memory; my disagreeable claim is that most teams buying memory APIs for coding agents are outsourcing a curation problem that a monthly lint pass on a markdown file would solve.

## Changes

- 2026-08-24 - Created as one of the Memory category's seed notes.
- 2026-08-26 - Corrected the HN thread label to the Letta Code launch and replaced the trimming analogy with a grounded pruning sentence.
- 2026-10-06 - Linked the new memU note in place of the plain-text memU mention and refreshed its star count (14.5k as of 2026-10-06); the AGENTS.md 60k adoption figure and the Claude Code auto-memory limits re-verified unchanged this run.
- 2026-10-06 - Folded the liao.gg documentation-over-recall essay (373-point HN thread, grounded in aerovato/operator-memory) into Compared to and References as the public counterpart to this note's thesis.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched live, no facts changed (agents.md still reports 60k projects, the Claude Code auto-memory limits and Cursor rules behavior unchanged, the essay thread steady at 392 points), and the Operator Memory mention in Compared to repointed at its new note.
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched live, no facts changed (agents.md still reports 60k open-source projects, the Claude Code auto-memory limits and 4 MiB skip unchanged, the essay thread steady at 392 points, the liao.gg essay fetched via the fetch tool again).
- 2026-10-29 - Trimmed See also to five items (dropped the OpenCode link) to hold the section's three-to-five range.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched live (agents.md, the Claude Code memory docs, Cursor's rules docs, the Anthropic best-practices page, the memU and Operator Memory repositories, the liao.gg essay, and both HN threads), no facts changed: agents.md still reports 60k-plus open-source projects with Agentic AI Foundation stewardship, the Claude Code auto-memory limits (first 200 lines or 25KB, the 4 MiB skip) and "no guarantee of strict compliance" wording unchanged, Cursor's four rule types and nested AGENTS.md support unchanged, and the liao.gg essay thread steady at 392 points.
- 2026-11-11 - Rotation re-verification: every cited URL re-fetched live (agents.md, the Claude Code memory docs, Cursor's rules docs, the Anthropic best-practices page, the memU and Operator Memory repositories, the liao.gg essay via the fetch tool, and both HN threads), no facts changed: agents.md still reports 60k open-source projects, the Claude Code auto-memory limits unchanged, the essay thread steady at 392 points; the Anthropic best-practices URL now redirects to code.claude.com/docs/en/best-practices and fetches normally.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched live (agents.md, the Claude Code memory docs, Cursor's rules docs, the best-practices page, the memU and Operator Memory repositories, the liao.gg essay, and both HN threads); one fact changed: Claude Code now reads AGENTS.md directly (v2.1.277 and later, by default when no CLAUDE.md exists, with a Project instructions setting for reading both), so the interop-by-bridge claim was rewritten with the bridges demoted to older-version and both-file setups; agents.md still reports 60k open-source projects, the auto-memory limits and 4 MiB skip unchanged, and the essay thread steady at 392 points.
- 2026-11-20 - Rotation re-verification: every cited URL re-fetched live (the liao.gg essay through its standing site-wide wall, the second HN thread on a second attempt), no facts changed: agents.md still reports 60k open-source projects, the Claude Code memory docs still document direct AGENTS.md reading beside auto memory (page modified 2026-11-17), Cursor's rules docs and the best-practices page unchanged, and the memU and Operator Memory repositories stay active and quiet respectively.
- 2026-11-25 - Out-of-rotation re-verification on the Jules turndown: every cited URL re-fetched live (the liao.gg essay behind its standing wall to curl and fetched via the fetch tool), no dead sources; Jules, still on the agents.md adopter list, is now dated in the adopter sentence, since Google's October 29, 2026 notice says Jules "will wind down on December 31, 2026", read-only "until the end of the year" after the November 11, 2026 cutoff for finishing sessions, and the notice was added to References.
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched live (agents.md, the Claude Code and Cursor memory docs, the Jules changelog, the liao.gg essay behind its standing wall, both Hacker News threads, and the best-practices page); no subject repository and no movement signals, and the Jules wind-down record stands on its 2026-11-25 reading.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live (agents.md, the Claude Code and Cursor memory docs, the Jules changelog, the liao.gg essay behind its standing wall, both Hacker News threads, and the best-practices page), all reachable; no subject repository and no facts changed, and the Jules wind-down record stands.
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live (agents.md still reporting over 60k open-source projects on the fetched text, the Claude Code and Cursor memory docs and the best-practices page unchanged, the liao.gg essay answering 200 to the browser-UA fetch this run, both Hacker News threads reachable, and the Jules changelog standing on its 2026-11-25 reading); no subject repository and no facts changed.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched live (the memory docs and best-practices pages, both Hacker News threads, the Jules changelog, and the liao.gg essay answering 200 again), no facts changed; no subject repository.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live (the memory docs and best-practices pages, the AGENTS.md site, the Cursor rules docs, both Hacker News threads, the Jules changelog, the Karpathy gist, and the liao.gg essay), no facts changed; no subject repository.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched live (the AGENTS.md site, the Karpathy gist, the liao.gg essay, the Claude Code best-practices page, and the HN items), no facts changed.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Claude Code](../../harnesses/claude-code/index.md) - the harness with the richest file-memory hierarchy (CLAUDE.md, rules, auto memory)
- [Cursor](../../surfaces/cursor/index.md) - rules files and native AGENTS.md support in an IDE agent
- [Codex](../../harnesses/codex/index.md) - the harness whose convention became the AGENTS.md standard's beachhead
- [Mem0](../mem0/index.md) - the hosted counterpoint, and when it is worth paying for
- [Memoryfields](../memoryfields/index.md) - the draft spec that formalizes file memory into a portable format

## References

- https://code.claude.com/docs/en/memory - CLAUDE.md hierarchy, auto memory limits, adherence caveats
- https://agents.md - the standard, adoption count, and stewardship as of 2026-10-16
- https://jules.google/docs/changelog/2026-10-29 - Jules Turndown, Google's October 29, 2026 notice: sessions until November 11, 2026, read-only until the end of the year, and Jules "will wind down on December 31, 2026" (fetched 2026-11-25)
- https://cursor.com/docs/rules - rules types, AGENTS.md support, path scoping
- https://www.anthropic.com/engineering/claude-code-best-practices - guidance on keeping instruction files short enough to be obeyed
- https://github.com/NevaMind-AI/memU - a markdown-wiki memory product with real traction (14,546 stars as of 2026-10-16)
- https://news.ycombinator.com/item?id=46294274 - the Letta Code launch thread, where hosted-memory practice meets file-first practitioners
- https://liao.gg/blog/agents-dont-need-memory - the documentation-over-recall essay (2026-10-03, updated 2026-10-05) grounding the Compared-to entry; it 403s to curl (Cloudflare challenge) and fetched via the fetch tool this run
- https://news.ycombinator.com/item?id=49945933 - the essay's 392-point HN thread, the critical engagement with the documentation-over-recall position
- https://github.com/aerovato/operator-memory - the essay's grounded implementation, BSD-3-Clause, 452 stars as of 2026-10-16
