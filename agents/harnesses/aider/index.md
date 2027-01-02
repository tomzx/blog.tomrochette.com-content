---
title: aider
created: 2026-08-22
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, coding-agents, harnesses, pair-programming, open-source]
readability: 3
audience_notes: >
  Engineers who want cheap, controlled edits against their own API keys rather than an autonomous agent.
  Assumes you know git well enough to read a diff and revert a commit.

---

aider is AI pair programming in your terminal: a Python, Apache-2.0, bring-your-own-key tool by Paul Gauthier (Aider-AI) that predates the agentic coding wave.

**aider's refusal to become an autonomous agent is a feature: it is the cheapest precise-edit tool in the field, and its stale public leaderboard is still more trustworthy than any vendor's own benchmark claims.**

## What it is

Aider is a terminal pair-programming tool: you add files to the chat, it edits them, and every change lands as an automatic git commit you can diff and undo.
A repo map gives the model a view of the whole codebase without loading it, and it works with nearly any LLM through your own API keys, including local models.
Free and open source under Apache-2.0, made by Paul Gauthier (Aider-AI).

## Status

**Dormant.**
No commits on the default branch since May 22, 2026 (GitHub API, as of 2026-12-28).
Last tagged release v0.86.0, August 2025.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Aider-AI/aider&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Aider-AI/aider&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Aider-AI/aider&type=date&legend=top-left" />
</picture>

## Strengths

- Deterministic and git-first: every edit is a commit, every commit is reviewable, nothing happens outside the files you added.
- Cheap: you bring the key, pick the model, and watch the metered cost per task.
- The leaderboard, even stale, is an independent yardstick the whole industry used for two years.
- Runs against local models when labs are unreachable or disallowed.

## Cautions

- It is not agentic: no autonomous explore-plan-implement loop, no MCP support, and you must curate context yourself; every agentic-tool thread eventually names those gaps out loud.
- The leaderboard's age now matters; use it for relative history, not current model choice.
- Install it isolated (pipx or the installer) or its Python dependencies will fight your project's.
- Community energy has moved to the harness generation; expect fewer of the workflow innovations to arrive here first.
- **Maintenance is the risk now**: no commits on the default branch after May 22, 2026, and no tagged release since v0.86.0 (August 2025), as of 2026-11-20, so budget for dependency drift and no fixes.

## Pricing

Free, open source, sponsor-funded; all model costs are whatever your providers charge.
No subscription exists to buy.

## Compared to

- [OpenCode](../opencode/index.md): agentic, MIT, still BYOK; choose it when the task is long and exploratory.
- [Crush](../crush/index.md): agentic with LSP context; the terminal-aesthetics pick.
- [Claude Code](../claude-code/index.md): the subscription platform; costs more per edit than aider by an order of magnitude on light tasks.

## Bottom line

Recommended for precise, reviewable edits on your own keys, and as the low-cost baseline every fancier tool should justify itself against.
I still open it when I want the diff to be the entire story.
Not for long autonomous tasks, hands-off refactors, or teams that need an actively maintained tool.

## Changes

- 2026-08-22 - Created in the Harnesses category seed.
- 2026-08-22 - Removed the type field per a section-wide owner rules change.
- 2026-08-23 - Downgraded status to development stalled on GitHub API evidence and added a maintenance-risk caution.
- 2026-08-26 - Replaced a mis-cited HN reference with the Wasting Inferences with Aider thread and aligned the header verification date.
- 2026-10-07 - Added the Aider-AI/aider star history chart to the Status section.
- 2026-10-24 - Rotation re-verification, re-fetching every cited reference (all live) and confirming the stalled status unchanged: no default-branch commits since 2026-05-22 and v0.86.0 still the newest tag.
- 2026-10-29 - Rotation re-verification, re-fetching every cited reference (all live) and confirming the stalled status unchanged: no default-branch commits since 2026-05-22 and v0.86.0 still the newest tag.
- 2026-11-04 - Rotation re-verification, re-fetching every cited reference (all live), and corrected the leaderboard freshness claim: its newest results are the DeepSeek v3.2 entries dated October 3, 2025, not August 2025; the stalled status is unchanged (no default-branch commits since 2026-05-22, v0.86.0 still the newest tag).
- 2026-11-11 - Rotation re-verification, re-fetching every cited reference (all live) and confirming the stalled status unchanged: no default-branch commits since 2026-05-22, v0.86.0 still the newest tag, and the leaderboard's newest results still the October 3, 2025 DeepSeek v3.2 entries.
- 2026-11-15 - Corrected the leaderboard reference annotation, which still said results were dated August 2025 after the 2026-11-04 prose correction; re-fetched the leaderboard page, whose newest results remain the October 3, 2025 DeepSeek v3.2 entries.
- 2026-11-20 - Rotation re-verification, re-fetching every cited reference (all live) and confirming the stalled status unchanged: no default-branch commits after 2026-05-22 (the commits API with a since query returns only the three same-day May 22 commits), v0.86.0 still the newest tag, the leaderboard's newest results still the October 3, 2025 DeepSeek v3.2 entries, and the site's "works best with" copy still naming the Claude 3.7 Sonnet-era roster.
- 2026-12-01 - Rotation re-verification, re-fetching every cited reference (all live): v0.86.0 remains the newest release with no push since 2026-05-22.
- 2026-12-09 - Rotation re-verification, re-fetching every cited reference (all live): every Reference annotation's figures and claims re-read unchanged (the leaderboard's newest DeepSeek v3.2 entries still dated October 3, 2025, Apache-2.0 still the license, the default branch still on the 2026-05-22 push per the work list's batched GitHub pass).
- 2026-12-13 - Rotation re-verification, re-fetching every cited reference (all live): the leaderboard's newest results still the DeepSeek v3.2 entries dated October 3, 2025, and the repository's default branch still unpushed after 2026-05-22 (GitHub API), against the leaderboard page and the GitHub API.
- 2026-12-19 - Rotation re-verification, re-fetching every cited reference (all live): the leaderboard's newest results still the DeepSeek v3.2 entries dated October 3, 2025, the site's "works best with" copy still naming the Claude 3.7 Sonnet-era roster, and the repository still stalled with no default-branch commits after 2026-05-22 and v0.86.0 still the newest release, against the leaderboard page and the GitHub API.
- 2026-12-25 - Rotation re-verification, re-fetching every cited reference (all live): the leaderboard's newest results still the DeepSeek v3.2 entries dated October 3, 2025, and the repository still stalled with no default-branch commits after 2026-05-22 and v0.86.0 still the newest release, against the leaderboard page and the GitHub API.
- 2026-12-28 - Rotation re-verification, re-fetching every cited reference (all live): the repository still unpushed since 2026-05-22 and not archived (GitHub API), the leaderboards page still led by the DeepSeek v3.2 entries, and the launch and critical threads re-read through their pages, against the fetched pages and the GitHub API.
- 2027-01-02 - Reduced the Status section to the activity verdict and the stalled-activity and last-release facts per the owner's Status ruling, removing the star, fork, and leaderboard staleness prose, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the feature list and the pipeline detail; the facts and the references that still ground claims are unchanged.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - aider as the surviving pre-agentic tool in the harness layer
- [my-ai-workflow](../../../my-ai-workflow/index.md) - practitioner rotations that keep a cheap tool in the mix
- [ai-tools-i-have-used](../../../ai-tools-i-have-used/index.md) - the longer history of tools of this generation
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - why commit-per-edit workflows age well

## References

- https://aider.chat/ - features and model breadth
- https://github.com/Aider-AI/aider - license and repository, re-checked 2026-12-28 (default branch still unpushed after 2026-05-22)
- https://aider.chat/docs/leaderboards/ - the polyglot benchmark, newest results the DeepSeek v3.2 entries dated October 3, 2025 (re-fetched 2026-12-28, still led by the DeepSeek v3.2 entries)
- https://news.ycombinator.com/item?id=39995725 - launch-era discussion of strengths and failure modes
- https://news.ycombinator.com/item?id=43672712 - critical thread on aider's wasted inference spend against agentic rivals
