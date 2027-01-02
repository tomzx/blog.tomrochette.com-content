---
title: AGENTS.md
created: 2026-08-24
updated: 2027-01-02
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

A project commits an AGENTS.md file at its repository root to tell coding agents how to work in that repository, and nested files scope the instructions to subdirectories.
It is a convention rather than a product: nothing to install, and any agent that reads Markdown can follow it.
It emerged from a cross-vendor collaboration, and OpenAI donated it to the Linux Foundation's Agentic AI Foundation, which stewards the format as an open standard under MIT.

## Status

**Active.**
The reference repository stays pushed 2026-09-10 (GitHub API, as of 2026-12-29).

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
- 2027-01-02 - Reduced the Status section to the activity verdict and the last-activity date per the owner Status ruling, omitting the issue and release lines as inapplicable to the convention's website repository and removing the adoption figures, the adopter roster, and the Claude Code support narrative, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the content-field examples, the precedence mechanics, the launch date, and the dated star figure.

## See also

- [Model Context Protocol](../mcp/index.md) - the other convention agents consume, for tools rather than instructions
- [Codex](../../harnesses/codex/index.md) - the harness that popularized the format
- [Claude Code](../../harnesses/claude-code/index.md) - the former major holdout, native support shipped 2026-09-18
- [OpenCode](../../harnesses/opencode/index.md) - reads both AGENTS.md and CLAUDE.md

## References

- https://agents.md - official site: format, nested scoping, adopter list, AAIF stewardship
- https://github.com/agentsmd/agents.md - MIT reference repository, pushed 2026-09-10 (GitHub API, as of 2026-12-29)
- https://aaif.io/news/linux-foundation-announces-formation-of-aaif - OpenAI donation of AGENTS.md to the AAIF
- https://arxiv.org/abs/2602.11988 - empirical evaluation: no general success-rate gain, over 20% added inference cost
- https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals - counter-evidence: 100% versus 53% with a compressed docs index
- https://code.claude.com/docs/en/changelog - Claude Code changelog: the 2.1.277 (2026-09-18) AGENTS.md support entry and the 2.1.281 (2026-09-23) platform extension, grounding the See-also holdout line
