---
title: Foremerge
created: 2026-09-22
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, orchestration, parallel-agents, coordination, git-worktrees, open-source]
readability: 3
audience_notes: >
  Engineers running several coding agents in parallel worktrees on one repository who have hit changes that merged cleanly and still broke the design.
  Assumes you know git worktrees and what an MCP server is.
---

Foremerge is an Apache-2.0 coordination protocol for coding agents, built above Git: agents publish what they are about to change before they change it, and a deterministic detector flags collisions between plans that Git merges without complaint.

**Worktree isolation solved file collisions and left plan collisions untouched, and Foremerge is the first tool in this category to attack exactly that residue: two agents, two clean worktrees, zero textual conflicts, one stranded extension point.**

## What it is

A single Rust binary with three adapters over one SQLite store that lives in the repository's git common directory, which linked worktrees share automatically: a CLI with `--json` output, an authenticated loopback JSON API, and an MCP server exposing eighteen tools (`publish_intent`, `claim_work`, `check_conflicts`, `publish_changeset`, `run_verification`, and more).
Agents declare intents with semantic scopes, `symbol:PaymentService=replace`, `api:POST /v1/charges`, `schema:invoices.total`, covering twelve scope kinds, because file paths miss API, schema, and cross-language collisions.
Detection is deterministic and explainable, never an LLM: the same inputs produce the same findings, each naming the rule that fired and suggesting a resolution.
Claims are leased and advisory; nothing locks, because a crashed agent must not stall the fleet.
Acceptance is gated on verification the tool runs itself against the exact Git fingerprint of the candidate, and agent-reported test results are recorded as provenance, not proof.
The author is Nick Woodhead, who built it as internal tooling at GPTree, a company that runs Claude Code, Codex, and Cursor on one repository at once, and open-sourced it in September 2026.

## Status

Active, young, and gaining traction fast.
As of 2026-12-14 the release line counts its first 1.0 stable, v1.0.0 (2026-12-14), past v0.7.0 (2026-11-12), per the GitHub releases feed.
The repository was created 2026-08-21 and shows 538 stars and 25 forks as of 2026-10-11, pushed 2026-11-13 (GitHub API, as of 2026-11-13).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=naw103/foremerge&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=naw103/foremerge&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=naw103/foremerge&type=date&legend=top-left" />
</picture>

Its Show HN on 2026-09-21 drew 45 points and 16 comments, modest by this category's standards but substantive, with real pushback answered in the thread.
v0.4.3 shipped 2026-09-18, v0.5.0 on 2026-09-23, and v0.7.0 became the latest published release on 2026-11-12, after v0.6.0 (2026-10-25) and v0.5.1 (2026-10-03), still pre-1.0 with public schemas that may change.
v0.5.1 is a ledger-compatible patch: it fixes `doctor` on Windows and for setups installed as `fmg`, and keeps `foremerge mcp` answering when the CLI binary is renamed.
The author reports it has been a critical part of GPTree's development flow since January, which makes it one of the few tools in this section dogfooded in production before it was a product.
No published benchmark results exist yet; the project says so itself rather than claiming them.

As of 2026-12-25 the repository reads pushed 2026-12-21 (repo-level) (GitHub API).

## Strengths

- **The problem is real and every worktree manager here has it**: worktrees isolate files, not plans, and the destructive-versus-additive, duplicate-work, and contract-drift failures all merge cleanly.
- Deterministic, explainable detection with no model in the path, so findings are reproducible and cheap.
- Worktree-native by construction: the store lives in the git common directory, so every worktree of the same repo shares one picture without a daemon.
- The limitations documentation is unusually rigorous for a pre-1.0 tool, down to refusing performance claims until benchmarks are published.
- Mixed fleets are the design center: the protocol carries nothing provider-specific, and every ChangeSet records which agent and model did what.

## Cautions

- Pre-1.0 MVP with public schemas that may still change, so adopt it as a protocol experiment, not infrastructure.
- Detection is heuristic: it can miss synonymous concepts and warn on work that was always compatible, and a false HIGH is worse than silence when severity decides what an agent stops for.
- Local-first means one machine; multi-machine shared mode does not exist and is explicitly out of scope today.
- Advisory-only means an agent can ignore a warning, and the project's own Q&A treats "what happens when an agent does" as an open question.
- One author, one production user (his own company), and no independent critical review yet.

## Pricing

Free and open source under Apache-2.0.
No paid tier, cloud, or hosted component exists; the runtime cost is your own agents.

## Compared to

- [Worktrunk](../worktrunk/index.md): automates the worktree lifecycle but knows nothing of what agents plan inside them; Foremerge complements it rather than competing, coordinating the plans that worktrees isolate.
- [dmux](../dmux/index.md): fans agents out into worktree panes with the same blind spot; pair it with Foremerge if you want the fan-out plus intent awareness.
- A shared task list: catches duplicate work if every agent reads it every time, and catches none of the destructive-versus-additive or contract-drift failures, which is precisely the gap Foremerge claims.

## Bottom line

**Recommended for engineers running three or more parallel agents on one repository who have already lost a clean merge to a design collision, and who can tolerate pre-1.0 schema churn.**
Not for multi-machine fleets, anyone needing a supported product, or teams that want locks instead of warnings.
My disagreeable claim: this is the missing layer the whole worktree-manager category assumed somebody else would build, and it is more likely to be absorbed into every orchestrator here than to stay a standalone install.

## Changes

- 2026-09-22 - Created from the same-day entrant resolution (45-point Show HN on 2026-09-21, 498 stars, six primary sources fetched this run).
- 2026-09-24 - Refreshed: 505 stars and 21 forks, and v0.5.0 confirmed as the latest published release (2026-09-23).
- 2026-10-03 - Recorded v0.5.1 (October 3, a ledger-compatible patch fixing `doctor` on Windows and renamed-binary MCP setups) as the new latest release, and refreshed star and fork counts.
- 2026-10-07 - Added the naw103/foremerge star history chart to the Status section.
- 2026-10-25 - Recorded v0.6.0 (2026-10-25) as the latest published release.
- 2026-11-01 - Rotation re-verification (every cited URL re-fetched live); v0.6.0 stands as the latest published release, with the push date refreshed to 2026-10-29.
- 2026-11-08 - Rotation re-verification (every cited URL re-fetched live, including the founding post and the 45-point Show HN thread); v0.6.0 stands as the latest published release with the push date refreshed to 2026-11-07, the README status banner still reading 0.6.0 pre-1.0, and the stale release list in References extended to v0.6.0.
- 2026-11-13 - Volatile refresh: Recorded v0.7.0 (2026-11-12) as the latest published release, the push date refreshed to 2026-11-13.
- 2026-11-19 - Rotation re-verification: every cited URL re-fetched live (repo, README, site, releases, the substack essay, the HN thread); no drift, the default branch still pushed 2026-11-13.
- 2026-11-29 - Re-verified in rotation: every cited URL re-fetched live; the repository pushed 2026-11-13 with v0.7.0 (2026-11-12) still the latest release, no factual drift.

- 2026-12-12 - Re-verified in rotation: every cited URL re-fetched live (the repo API behind the shared unauthenticated limit re-read through gh api); the repository pushed 2026-12-10 with v0.7.0 (2026-11-12) still the latest release, no factual drift.
- 2026-12-14 - Recorded the first 1.0 stable, v1.0.0 (2026-12-14).
- 2026-12-20 - Rotation re-verified: every cited URL re-fetched and live; the repository pushed 2026-12-14 with v1.0.0 (2026-12-14) still the latest release, no factual drift; the two run-on Changes bullets above split onto their own lines.
- 2026-12-25 - Volatile refresh: the push refreshed to 2026-12-21 (repo-level, GitHub API).
- 2026-12-30 - Rotation re-verified: every cited URL re-fetched and live (repo state through gh api: pushed 2026-12-21, repo-level, not archived); v1.0.0 (2026-12-14) still the latest release with the README banner reading 1.0.0 first-stable, no factual drift.

## See also

- [Worktrunk](../worktrunk/index.md) - the worktree lifecycle manager whose isolation Foremerge's coordination sits above
- [dmux](../dmux/index.md) - the terminal fan-out tool with the same plan-collision blind spot
- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this column joins
- [Managing Many Concurrent LLM Agent Sessions](../../../managing-many-llm-agent-sessions/index.md) - the supervision problem whose merge-time residue Foremerge attacks

## References

- https://github.com/naw103/foremerge - repository, Apache-2.0, 522 stars, Rust, created 2026-08-21 (GitHub API, as of 2026-10-04)
- https://raw.githubusercontent.com/naw103/foremerge/HEAD/README.md - protocol, scope vocabulary, status banner, and the deterministic no-LLM design
- https://foremerge.com - official site: MCP tools, the intent lifecycle, semantic scopes, and the "what it does not claim" section
- https://github.com/naw103/foremerge/releases - v0.4.3 (2026-09-18), v0.5.0 (2026-09-23), v0.5.1 (2026-10-03), v0.6.0 (2026-10-25), and v0.7.0 (2026-11-12) the latest (GitHub API, fetched 2026-10-03, re-fetched 2026-11-08, re-fetched 2026-11-13)
- https://naw103.substack.com/p/parallel-coding-agents-without-the - the founding post: the PaymentService failure, leased claims, verification gates, and limitations
- https://hn.algolia.com/api/v1/items/49789356 - the 45-point Show HN thread (2026-09-21) with the determinism pushback and the author's answers
