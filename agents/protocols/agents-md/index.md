---
title: AGENTS.md
created: 2026-08-24
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, llm=glm-5.4, protocols, conventions, context-files]
readability: 3
audience_notes: >
  Engineers who maintain repositories that coding agents work in and are deciding how to instruct those agents.
  Assumes you have used at least one coding agent and know what a repo-level instruction file is.

---

AGENTS.md is an open convention for a Markdown file at the repository root that carries project-specific instructions for coding agents.

**It won the instruction-file format war in under a year, and that matters more than any single tool choice because the file outlives every agent that reads it.**

## What it is

Plain Markdown with no required fields: build and test commands, code style, PR conventions, anything you would tell a new teammate.
Nested AGENTS.md files scope instructions per package, the nearest file wins, and explicit chat prompts override everything.
It emerged from collaboration across OpenAI Codex, Amp, Jules, Cursor, and Factory, went public on 2025-08-20, and **OpenAI donated it to the Linux Foundation's Agentic AI Foundation on 2025-12-09, where it is stewarded as an open format**.
The reference repository (MIT, about 24.9k stars as of 2026-10-13) mostly holds the website; the format itself is the convention.

## Status

**Active and effectively the standard.**
The official site counts more than 60,000 open-source projects carrying an AGENTS.md as of 2026-10-25.
Adopters include Codex, Gemini CLI, Cursor, GitHub Copilot's coding agent, Amp, Jules (still on the official roster as of 2026-12-29, though Google's October 29, 2026 notice says Jules "will wind down on December 31, 2026", read-only "until the end of the year" since November 11, 2026), Factory, goose, opencode, Zed, Warp, VS Code, Devin, Junie, Windsurf, and Aider.
In this index, [Codex](../../harnesses/codex/index.md) treats it as first-class, [OpenCode](../../harnesses/opencode/index.md) reads it alongside CLAUDE.md, and [Crush](../../harnesses/crush/index.md) initializes projects with one.
The last big holdout fell on 2026-09-18: Claude Code 2.1.277 added native AGENTS.md support, reading the file in any project without a CLAUDE.md, implemented as a built-in "mod".
The first cut was limited to first-party sessions, a gap the community hit within a week, and 2.1.281 (2026-09-23) closed it: support now also works on Amazon Bedrock, Google Vertex AI, Microsoft Foundry, LLM gateways, and sessions with telemetry disabled.
The history matters: the support request only reached the HN front page in August 2026, was closed as completed on 2026-08-17 with only a community binary patch linked, and commenters quoted an Anthropic engineer promising easy AGENTS.md use, which arrived a month later in the changelog.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=agentsmd/agents.md&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=agentsmd/agents.md&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=agentsmd/agents.md&type=date&legend=top-left" />
</picture>

## Strengths

- **Zero tooling, zero lock-in: a text file any agent can parse, which is why adoption outran every rival format.**
- Nested scoping makes monorepos workable (OpenAI's own repository carries 88 of them).
- A vendor-neutral home in the AAIF, alongside MCP and goose.
- Effective for the right content: Vercel's evals hit a 100% pass rate on Next.js 16 tasks with a compressed docs index in AGENTS.md, versus 53% baseline.

## Cautions

- **The evidence that AGENTS.md files help is weaker than the hype.**
  An ETH Zurich study (arXiv 2602.11988) found context files did not generally improve task success rates while raising inference cost by over 20%: instructions were followed, but repository overviews were not helpful.
- A bad file is worse than none, since stale instructions actively mislead agents, and practitioners have reported agents committing repo secrets into the file.
- Fragmentation persists: CLAUDE.md, GEMINI.md, and tool-specific rules coexist, and read quality varies by agent.
- Every token of the file rides along on every request, so length is a recurring cost.

## Pricing

**Free, MIT-licensed convention with nothing to buy.**
The real cost is maintenance discipline plus the per-request token overhead.

## Compared to

- CLAUDE.md and GEMINI.md: **same mechanism, vendor-scoped; AGENTS.md is the portable version most tools now read**.
- Agent Skills: on-demand knowledge packages; Vercel's evals found passive AGENTS.md context beat skills for framework knowledge.
- README.md: written for humans; AGENTS.md carries the operational detail (exact commands, gotchas) agents need.

## Bottom line

**Recommended for every repository an agent touches: commit one this week and keep it short and factual.**
The disagreeable part: I suspect most AGENTS.md prose is wasted tokens, and the defensible version of the advice is commands and conventions yes, repository overviews no.

## Changes

- 2026-08-24 - Created in the Protocols category seed.
- 2026-08-26 - Fixed the our-note antecedent to name the July 2026 proxy study and the Claude Code note, indented the ETH Zurich continuation, and added the updated field.
- 2026-09-21 - Claude Code shipped native AGENTS.md support in 2.1.277 (2026-09-18), so the holdout record moved from "no native support" to shipped-as-of-this-date, with the changelog and announcement added as references.
- 2026-10-07 - Added the agentsmd/agents.md star history chart to the Status section.
- 2026-10-18 - Rotation re-verification: every cited URL re-fetched live with no dead sources, and the Claude Code record corrected, 2.1.281 (2026-09-23) extended AGENTS.md support to Bedrock, Vertex, Foundry, LLM gateways, and telemetry-disabled sessions, so the "not yet available on Bedrock, Vertex, or Foundry" state this note recorded no longer holds.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site still counts over 60,000 carrying projects and still lists OpenAI's repository at 88 nested files, the Claude Code changelog still records the 2.1.277 and 2.1.281 entries, and the built-in agents-md mod directory is unchanged.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site still counts over 60,000 carrying projects and still lists OpenAI's repository at 88 nested files and the full adopter roster, the repository stays pushed 2026-09-10, the Claude Code changelog still records the 2.1.277 and 2.1.281 entries, and the AAIF donation press URL now redirects to aaif.io/news/linux-foundation-announces-formation-of-aaif (reference updated to the canonical address).
- 2026-11-04 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site still counts over 60k carrying projects and the reference repository stays pushed 2026-09-10, while the AAIF donation page, the ETH Zurich study, the Vercel evals, the support request, the announcement post, the Claude Code changelog (2.1.277 and 2.1.281), and the built-in agents-md mod all re-confirmed unchanged.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site still counts over 60,000 carrying projects, the reference repository stays pushed 2026-09-10, the Claude Code changelog still records the 2.1.277 and 2.1.281 entries, the built-in agents-md mod directory is unchanged, and the support request stays closed.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site still counts over 60,000 carrying projects and still lists OpenAI's repository at 88 nested files, the reference repository stays pushed 2026-09-10, the support request stays closed, the built-in agents-md mod directory is unchanged (README, hooks, tests), the changelog still records the 2.1.277 and 2.1.281 entries with its newest release now 2.1.325 (2026-11-13), and the ETH Zurich study (still at v3) and the Vercel evals re-confirmed unchanged.
- 2026-11-17 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site reads over 60k carrying projects and still lists OpenAI's repository at 88 nested files, the reference repository stays pushed 2026-09-10, the support request stays closed, the built-in agents-md mod directory carries its README, hooks, and tests plus a new plugin-manifest entry, the changelog still records the 2.1.277 and 2.1.281 entries with its newest release now 2.1.326, and the ETH Zurich study (still at v3) and the Vercel evals re-confirmed unchanged.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site still counts over 60k carrying projects with the adopter roster and the 88 nested OpenAI files unchanged, the reference repository stays pushed 2026-09-10, the support request stays closed as completed (409 comments), the built-in agents-md mod directory is unchanged (`.claude-plugin`, README, hooks, tests), the changelog still records the 2.1.277 and 2.1.281 entries with its newest release now 2.1.330 (2026-11-20), and the AAIF donation page, the ETH Zurich study (still at v3), the Vercel evals, and the announcement quote re-confirmed unchanged.
- 2026-11-25 - Out-of-rotation re-verification on the Jules turndown: every cited URL re-fetched live with no dead sources; Jules stays on the official adopter roster (re-fetched 2026-11-25) but is now dated in the Status adopter sentence, since Google's October 29, 2026 notice says Jules "will wind down on December 31, 2026", read-only "until the end of the year" after the November 11, 2026 cutoff for sessions, and the notice was added to References.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site still counts over 60k carrying projects with Jules still on the adopter roster (the roster date moved to 2026-12-09 in Status) and the turndown dates standing (read-only since November 11), the reference repository stays pushed 2026-09-10, the support request stays closed, and the changelog still records 2.1.277 and 2.1.281, the 2.1.277 entry now carrying an amended tail pointing at "Project instructions" in /config (the References quote updated)
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site still counts over 60k carrying projects with Jules still on the adopter roster (the roster date moved to 2026-12-12 in Status), the reference repository stays pushed 2026-09-10, the support request stays closed as completed, the built-in agents-md mod directory is unchanged (.claude-plugin, README, hooks, tests), and the changelog still records the 2.1.277 and 2.1.281 entries with its newest release now 2.1.346 (2026-12-12 read)
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the reference repository stays pushed 2026-09-10 (GitHub API, re-read 2026-12-16), and the official site, the Claude Code changelog and built-in mod directory, the support request, the ETH Zurich study, the Vercel evals, the AAIF donation page, and the Jules turndown notice all answered live
- 2026-12-19 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site still counts over 60k carrying projects with Jules still on the adopter roster and OpenAI's repository still listed at 88 nested files (all re-read 2026-12-19), the reference repository stays pushed 2026-09-10 (GitHub API, re-read 2026-12-19), the changelog still records the 2.1.277 and 2.1.281 entries with its newest release now 2.1.353 (2026-12-19 read), and the support request, the built-in mod directory, the ETH Zurich study, the Vercel evals, the AAIF donation page, the announcement quote, and the Jules turndown notice all answered live
- 2026-12-25 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site still counts over 60k carrying projects with Jules still on the adopter roster and OpenAI's repository still listed at 88 nested files (all re-read 2026-12-25, six days before the Jules wind-down date), the reference repository stays pushed 2026-09-10 (GitHub API, re-read 2026-12-25), the changelog still records the 2.1.277 and 2.1.281 entries with its newest release now 2.1.358 (2026-12-25 read), and the support request, the built-in mod directory, the ETH Zurich study, the Vercel evals, the AAIF donation page, the announcement quote, and the Jules turndown notice all answered live
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the official site still counts over 60k carrying projects with Jules still on the adopter roster and OpenAI's repository still listed at 88 nested files (all re-read 2026-12-29, two days before the Jules wind-down date), the reference repository stays pushed 2026-09-10 (GitHub API, re-read 2026-12-29), the changelog still records the 2.1.277 and 2.1.281 entries with its newest release still 2.1.358 (2026-12-29 read), and the support request, the built-in mod directory, the ETH Zurich study, the Vercel evals, the AAIF donation page, the announcement quote, and the Jules turndown notice all answered live

## See also

- [Model Context Protocol](../mcp/index.md) - the other convention agents consume, for tools rather than instructions
- [Codex](../../harnesses/codex/index.md) - the harness that popularized the format
- [Claude Code](../../harnesses/claude-code/index.md) - the former major holdout, native support shipped 2026-09-18
- [OpenCode](../../harnesses/opencode/index.md) - reads both AGENTS.md and CLAUDE.md

## References

- https://agents.md - official site: format, nested scoping, adopter list, AAIF stewardship
- https://github.com/agentsmd/agents.md - MIT repository, stars as of 2026-10-10
- https://aaif.io/news/linux-foundation-announces-formation-of-aaif - OpenAI donation, 60,000+ project adoption (the original aaif.io/press/... address redirects here)
- https://arxiv.org/abs/2602.11988 - empirical evaluation: no general success-rate gain, over 20% added inference cost
- https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals - counter-evidence: 100% versus 53% with a compressed docs index
- https://github.com/anthropics/claude-code/issues/6235 - Claude Code support request, front-page traction in August 2026, closed 2026-08-17 as completed via a community patch
- https://code.claude.com/docs/en/changelog - Claude Code changelog: 2.1.277 (2026-09-18) "Added AGENTS.md support: in a project with no CLAUDE.md, Claude Code reads AGENTS.md instead; change it under “Project instructions” in /config" and 2.1.281 (2026-09-23) "Changed AGENTS.md support to also work on Amazon Bedrock, Google Vertex AI, Microsoft Foundry, LLM gateways, and sessions with telemetry disabled" (re-fetched 2026-12-29, its newest release still 2.1.358)
- https://simonwillison.net/2026/Sep/18/thariq-shihipar/ - the announcement quote: support built on Claude Code mods
- https://github.com/anthropics/claude-code/tree/main/mods/agents-md - the built-in agents-md mod in the Claude Code repository
- https://jules.google/docs/changelog/2026-10-29 - Jules Turndown, Google's October 29, 2026 notice: sessions until November 11, 2026, read-only until the end of the year, and Jules "will wind down on December 31, 2026" (fetched 2026-11-25, re-fetched 2026-12-09 with the dates standing, re-fetched 2026-12-29)
