---
title: Unreal Agent
created: 2026-09-25
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, harness, coding-agent, go, async, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers choosing a coding-agent harness who care about token cost and steering latency.
  Assumes you know what KV cache, Terminal-Bench, and a tool-call loop are.
---

Unreal Agent is an async-first coding-agent harness whose tool calls run in the background, so the model never spends tokens managing waits, polls, or heartbeats.

## What it is

A Go harness from Unreal Labs, shipped as three surfaces: a Go library you embed in your own service, a runner executable comparable to `claude -p` or `codex exec`, and a benchmark runner compatible with Harbor.
The architecture is a coordinator around an append-only, forkable session store, tool translators that validate calls into serializable operations, and an actor-style operations manager that executes those operations in the background.
The context builder returns the assembled model input together with a record of everything it omitted, truncated, or compacted.
Unreal Labs says it was founded by engineers from CERN, Meta, Snap, Bloomberg, and DeepMind, and is backed by Sequoia and First Round.

## Status

Active and five weeks old.
The repo was created 2026-09-21, the launch thread landed 2026-09-22 at 247 points as of 2026-12-12 (122 comments as of 2026-09-25), and the repo stood at 2,187 stars and 125 forks with its default branch last committed 2026-10-06 (the repository-level pushed date last moved to 2026-12-21 on side branches, GitHub, as of 2026-12-25).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=unreallabsai/unreal-agent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=unreallabsai/unreal-agent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=unreallabsai/unreal-agent&type=date&legend=top-left" />
</picture>

Four releases are published: v0.1.0 and v0.1.1 on launch day, v0.2.0 on 2026-09-23, and v0.3.1 on 2026-10-06, which moved distribution to GoReleaser with a Homebrew tap and updated the README's runner and TUI documentation (the tag list holds a fifth entry, v0.3.0, tagged the same October 6 as v0.3.1 and never given a release).
That traction at day three was exo-class: exo entered this index at 1,919 stars on a 169-point thread.

## Strengths

- **The async tool-call model is the whole product, and it is coherent.** Every issued tool call immediately appends an in-progress event and keeps executing while the conversation continues, which is what lets a user steer mid-setup and lets the agent pack more tool work between model turns.
- **The vendor's cost claim is unusually specific.** Its Harbor-linked runs report Terminal-Bench 4.0 at 57.9 percent with 1.73M input tokens per trial against Pi's 55.0 percent at 2.83M, with similar spreads on SWE-Atlas and DeepSWE 1.1, all on GPT-6 Astra xhigh.
- **Durability is designed in, not bolted on.** Versioned serializable session records, forkable sessions, crash-recovery inboxes, and atomic tool-call status recording are stated invariants in the README.
- **It cites its own critics' frame.** The announcement opens by citing the HarnessTax study, which is the same harness-swap evidence this section uses to argue harness design matters.

## Cautions

- **The benchmarks are vendor-run.** The launch thread's sharpest comment notes the headline chart compares Unreal Agent on Astra xhigh against Codex leaderboard runs on Astra max, so the 40-percent-savings headline is not like-for-like.
- **Three days of history.** No community footprint beyond the launch thread, a single org's commits, and a benchmark suite the vendor selected.
- **The extension story is deliberately absent.** The tool registry owns a fixed set of Bash, ViewImage, and skill-use definitions, with no subagents, no workflows, and no MCP mentioned anywhere in the README.
- **Security is explicitly pushed outside the harness.** The blog argues sandbox and environment constraints beat hooks and approval gates, which moves isolation work onto your infrastructure.
- **The name collides with Epic's Unreal Engine**, a trademark point raised on the launch thread and unanswered so far.

## Pricing

Does not apply: the harness is MIT-licensed and there is no hosted tier or paid plan.
Unreal Labs invites engineering contact by email rather than selling the harness, so there is no price history table.

## Compared to

[Pi](../pi/index.md) is the comparator in Unreal Agent's own benchmarks and the opposite bet: a minimal, extensible single-binary harness where Unreal Agent is a library with a fixed internal architecture.
[Codex](../codex/index.md) is the incumbent baseline the savings claims are measured against, and OpenAI's own harness is separately ramping native async tool calling.
[Fx](../fx/index.md) shares the embed-first thesis (a dependency, not an environment) but couples it to a sponsor gateway, while Unreal Agent's adapter is provider-agnostic and nothing about its thesis requires a specific vendor.

## Bottom line

I would pilot Unreal Agent where token cost and steering latency dominate and the workload looks like its Harbor runs, and I would not adopt it yet anywhere that needs an extension ecosystem, IDE integration, scheduled cloud runs, or a release-tagged dependency with community proof.
The plain summary is that its one claim, async tool calls cut harness token overhead, is exactly the kind of claim HarnessTax says is worth testing, and its own linked runs are the test, run by the vendor.

## Changes

- 2026-09-25 - Created.
- 2026-09-29 - Refreshed repository counters (2,018 stars, 113 forks); v0.2.0 remains the latest release.
- 2026-10-07 - Added the unreallabsai/unreal-agent star history chart to the Status section.
- 2026-10-07 - Recorded the v0.3.1 release (October 6), which moved distribution to GoReleaser with a Homebrew tap and refreshed the runner and TUI documentation, and refreshed repository counters.
- 2026-10-20 - Rotation re-verification: corrected the release count (four releases over five tags; v0.3.0 was tagged without a release) and refreshed the push date.
- 2026-10-28 - Rotation re-verification, re-fetching every cited reference (all live): refreshed the push date to 2026-10-23.
- 2026-11-04 - Rotation re-verification, re-fetching every cited reference (all live), and corrected the liveness reading against the default branch per the pushed-date ruling: the default branch has been quiet since 2026-10-06, the repository-level pushed date of 2026-11-01 having moved on side branches; the release set (v0.3.1 still newest) and the launch-thread figures re-confirmed unchanged.
- 2026-11-13 - Rotation re-verification, re-fetching every cited reference (all live): the vendor blog, company site, the cited HarnessTax study, and the launch thread (247 points as of 2026-11-13) all re-confirmed unchanged, with the default branch quiet since 2026-10-06 and v0.3.1 still the newest release.
- 2026-11-19 - Rotation re-verification, re-fetching every cited reference (all live): the vendor blog, company site, the cited HarnessTax study, and the launch thread re-confirmed unchanged, with the default branch quiet since 2026-10-06 and v0.3.1 still the newest release.
- 2026-11-29 - Rotation re-verification, re-fetching every cited reference (all live): the vendor blog, company site, the cited HarnessTax study, and the launch thread (247 points as of 2026-11-29) re-confirmed unchanged, with the default branch quiet since 2026-10-06, v0.3.1 still the newest release, and the repository-level pushed date at 2026-11-01 on side branches.
- 2026-12-08 - Refreshed the repository-level pushed date to 2026-12-07 (side branches; the default branch's last commit is still October 6, 2026), with v0.3.1 still the newest release.
- 2026-12-12 - Rotation re-verification, re-fetching every cited reference (all live): the vendor blog's Harbor-linked figures (57.9 percent at 1.73M input tokens on Terminal-Bench 4.0), the company backing line, the cited HarnessTax study, and the launch thread (247 points as of 2026-12-12) all re-confirmed, with the default branch quiet since 2026-10-06, four releases over five tags with v0.3.1 still the newest, and the repository-level pushed date still 2026-12-07 on side branches, against the GitHub API.
- 2026-12-19 - Rotation re-verification, re-fetching every cited reference (all live): the vendor blog's Harbor-linked figures (57.9 percent at 1.73M input tokens on Terminal-Bench 4.0 against Pi's 55.0 at 2.83M, on GPT-6 Astra xhigh), the company backing line, the cited HarnessTax study, and the launch thread (still 247 points) all re-confirmed, with the default branch quiet since 2026-10-06, four releases over five tags with v0.3.1 still the newest, and the repository-level pushed date still 2026-12-07 on side branches, against the GitHub API.

- 2026-12-25 - Rotation re-verification, re-fetching every cited reference (all live): the vendor blog's Harbor-linked figures (57.9 percent at 1.73M input tokens on Terminal-Bench 4.0 against Pi's 55.0 at 2.83M, on GPT-6 Astra xhigh), the company backing line, and the launch thread (still 247 points) re-confirmed, with the default branch quiet since 2026-10-06, v0.3.1 still the newest release, and the repository-level pushed date moved to 2026-12-21 on side branches, against the GitHub API and the fetched pages.
- 2026-12-29 - Rotation re-verification, re-fetching every cited reference (all live): the vendor blog's Harbor-linked figures (57.9 percent at 1.73M input tokens on Terminal-Bench 4.0 against Pi's 55.0 at 2.83M, on GPT-6 Astra xhigh), the company backing line, and the launch thread (still 247 points) re-confirmed, with the default branch quiet since 2026-10-06, v0.3.1 still the newest release, and the repository-level pushed date still 2026-12-21 on side branches, against the GitHub API and the fetched pages.

## See also

- [Pi](../pi/index.md) - the comparator harness in the vendor's benchmarks and the opposite minimalism bet
- [HarnessTax](../../evaluation-review/harnesstax/index.md) - the harness-swap study the announcement cites for its framing
- [Fx](../fx/index.md) - the other embed-first harness in the category
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - where this note's capability cells live
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the tracker this note joins

## References

- https://github.com/unreallabsai/unreal-agent - the repo, MIT license, releases, and star and fork counts as of 2026-10-20
- https://unreallabs.ai/blog/unreal-agent/ - the architecture, async tool-call model, Harbor-linked benchmark tables, and company backing
- https://news.ycombinator.com/item?id=49805748 - the launch thread (242 points and 122 comments as of 2026-09-25, re-read at 247 points as of 2026-11-13) and the baseline-mismatch critique
- https://unreallabs.ai/ - the company positioning and the Sequoia and First Round backing line
- https://arena.ai/blog/coding-agents-harness-tax - the HarnessTax study the announcement cites as its framing reference
