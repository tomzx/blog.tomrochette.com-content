---
title: Delta
created: 2026-10-04
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, surfaces, agentic-development-environments, version-control, code-review, multiplayer, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers whose review workflow is straining under agent-generated diffs, who want to know what Zed Industries' Delta actually replaces and what it costs in trust.
  Assumes you know what a pull request, a worktree, and a CRDT are.
---

Delta is Zed Industries' multiplayer environment for coding with agents, in public beta since 2026-09-16, where the unit of work is a thread (a conversation bundled with its own worktree copy) and pull requests are replaced by review inside the thread.

**Delta is the first serious attempt to make the conversation that produced the code the reviewable artifact itself, and its bet is credible precisely because its maker runs its own development on it, but the same design moves your code and your agent transcripts onto Zed's servers, which is a trade many teams will refuse.**

## What it is

A desktop app (macOS, Linux, Windows), a web client, a mobile browser view, and, since late October 2026, a beta CLI whose Claude Code plugin shares a session's conversation and unfinished changes as a thread a teammate can join from either side, built by Zed Industries on DeltaDB, the version-control layer the company announced on 2026-06-11.
DeltaDB records every operation between commits as a delta with a stable identity, keeps conversation messages and the edits they produced side by side, and stores conflict-free replicated worktrees, so a commit remains the checkpoint you push while the work between checkpoints becomes addressable history.
Your repository stays a normal Git repository: commits, branches, and remotes work as before, and teammates who never open Delta see a normal Git clone.
Threads run in parallel, each with its own Delta worktree, are revertible to any earlier point (conversation and files rewind together), and are shareable, so a reviewer joins the thread, sees the same worktrees, and can ask the same agent why a decision was made.
Zed disabled pull requests on Delta's own repository at launch and reports building it entirely inside Delta, 33 people landing 570 changes to main as of the beta announcement.

## Status

**Active.**
In public beta since September 16, 2026; the blog's latest post on record is the December 8, 2026 Pull Requests: The Good Parts.
No releases; DeltaDB itself has no public release.

## Strengths

- **The thread is a durable artifact, not a log: conversation and edits are recorded together, revert together, and can be handed to a reviewer with the original agent's context attached.**
- Review happens where the work happened: review subthreads get isolated copies of the parent worktrees, so reviewers can explore and fix without disturbing the source thread.
- The Git exit is preserved: a repository used through Delta remains a normal Git repository, so adoption is per-thread rather than all-or-nothing.
- Every surface is covered, desktop, web, mobile browser, and cloud runners, which no other agentic environment in this category ships at beta quality.

## Cautions

- **Your repository contents and your agent conversations are stored on Zed's servers (Cloudflare R2, Durable Objects, KV, and D1), account deletion is email-only, and the docs themselves state that Delete Locally does not remove server copies, exactly the combination the beta thread's privacy commenters flagged.**
- Untracked files Git does not ignore are imported into DeltaDB too, so the upload surface is wider than the commits you would have pushed.
- No merge gating or CI enforcement: the thread's sharpest technical criticism is that landing stays a skill the agent executes rather than a check the remote enforces, and the announcement defers CI-style verification to the roadmap; the December 8 post (Pull Requests: The Good Parts) shows the team merging once automated checks pass with agents on conflict resolution and CI babysitting, which is practiced process, still not a gate the remote enforces.
- Closed client and closed DeltaDB: you cannot audit either, and the harness coupling (their editor, their agent runner) was the second-most common objection in the thread.
- The replace-GitHub framing outruns the product: Git storage in DeltaDB and content-based builds are future work, and a reviewer who wants a distilled summary rather than a colleague's 100-turn transcript will not find one here.

## Pricing

Free during the public beta, with paid plans promised for individuals and teams and a stated permanent free version.
The published ladder shares accounts and credits with Zed: Personal at $0/month (bring your own keys or external agents) and Pro at $10/month ($5 of tokens included, Zed-hosted models, usage-based beyond), as of 2026-10-16.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-04 | Personal, Pro | Baseline observed at beta: Personal $0/month (BYOK or external agents), Pro $10/month with $5 of tokens included, accounts and credits shared with Zed; free during beta with paid plans promised. | [delta.dev/pricing](https://delta.dev/pricing) |

## Compared to

- [Zed](../zed/index.md): the editor that coexists with it; Delta is the collaboration layer beside the editor, sold on the same account, so the choice is not editor versus environment but whether the thread layer earns its server-side storage.
- [OpenChamber](../openchamber/index.md): the open, local-first session cockpit; OpenChamber keeps code and conversations on your machine under MIT, Delta trades that ownership for multiplayer review and hosted history.
- [Cursor](../cursor/index.md): the platform rival that kept pull requests; Cursor's cloud agents land as PRs into your existing forge, Delta asks the team to move review itself into threads.

## Bottom line

**Recommended for small teams whose review bottleneck is missing context, working on code they are willing to place on Zed's servers during a beta.**
Not for proprietary or regulated code with strict egress rules, and not for anyone who needs merge gating enforced by the remote today.
The disagreeable claim I will defend: the durable idea here is not replacing GitHub, it is making a thread revertible, because conversation-plus-edits-as-one-history is the first review primitive that matches how agents actually work, and the GitHub-replacement rhetoric only raises the odds competitors ship the revertible part without the lock-in.

## Changes

- 2026-10-04 - Created from the entrant scan after the 2026-09-16 public beta cleared the bar (DeltaDB thread at 529 points, beta thread at 154 with 102 comments, six sources fetched including the vendor's own data-storage doc conceding the deletion caveats).
- 2026-10-09 - Recorded the blog cadence through the first week of October: Escaping the tyranny of worktrees (October 6), The Diff: September 2026 with more provider options and orchestrating threads with threads (October 7), and Please Stop Sending Me Google Docs (October 8); pricing re-verified unchanged.
- 2026-10-16 - Recorded the DeltaDB engineering deep-dive post (October 15, Conrad Irwin, on the CRDT design, the fragment index, and structural sharing, no release announced, leaving the open-source question open); pricing re-verified unchanged.
- 2026-10-25 - Rotation re-verification, all nine cited URLs re-fetched live: the beta announcement, both DeltaDB posts, the core-concepts and data-storage docs, the beta thread (still 154 points, 102 comments), and the pricing ladder (Personal $0, Pro $10 with $5 of tokens) all stand, and the blog index still ends at the October 15 post.
- 2026-11-04 - Rotation re-verification, all nine cited URLs re-fetched live, plus the blog index: recorded Claude Code is now multiplayer (October 27, the Delta CLI beta whose Claude Code plugin shares a session's conversation and unfinished changes as a thread joinable from either the app or the terminal, with docs sections for the plugin) and the second DeltaDB deep-dive (October 29, Antonio Scandurra, Rust and Cloudflare Durable Objects causal graph); the pricing ladder (Personal $0, Pro $10 with $5 of tokens) and the beta thread (154 points, 102 comments) stand.
- 2026-11-13 - Rotation re-verification, all cited URLs re-fetched live, plus the five new posts: recorded the November run of the blog (The Diff: October 2026 on November 5, Building a thread UI on hard mode on November 9, Conductor conversation imports on November 10, Cloud Runners shipped on November 11 as Zed-hosted E2B sandboxes with .agents/setup, your own keys, and up to six runners free on Zed plans, and Claude Agent in Delta on November 12 as the first external agent through an ACP v2 adapter over the Claude Agent SDK with subscription sign-in, local-only for now); the pricing ladder (Personal $0, Pro $10 with $5 of tokens) and the beta thread (154 points) stand, and DeltaDB still has no public release.
- 2026-11-17 - Rotation re-verification, all eleven cited URLs re-fetched live: the product site, the pricing ladder (Personal $0, Pro $10 with $5 of tokens), the blog index (still ending at the November 12 Claude Agent post), the core-concepts and data-storage docs (email-only deletion and the Delete Locally caveat intact), both DeltaDB deep-dives, the Cloud Runners and Claude Agent posts, and the beta thread (154 points, 102 comments) all stand; DeltaDB still has no public release, and the Conductor import post's framing now reads Conductor is winding down.
- 2026-11-22 - Rotation re-verification, all cited URLs re-fetched live: the product site, the pricing ladder (Personal $0, Pro $10 with $5 of tokens), the core-concepts and data-storage docs, the beta thread (154 points), and the blog's older posts all stand; recorded Remote control that actually works (November 17, Personal Runners: turns on your own machines through the runner menu beside This Machine and Cloud, or `delta runner serve` for servers and VMs without a desktop session), the first self-hosted runner option beside the Zed-hosted cloud; DeltaDB still has no public release.
- 2026-12-07 - Rotation re-verification, all cited URLs re-fetched live: the product site, the pricing ladder (Personal $0, Pro $10 with $5 of tokens), the core-concepts and data-storage docs re-read (email-only deletion and the Delete Locally caveat intact, the docs navigation now listing Agent Blame, a Claude Code Plugin guide, and Claude Agent), and the beta thread (154 points) standing; recorded Introducing Agent Blame (December 3, jump from a line of code to the conversation that wrote it) and The Diff: November 2026 (December 4, threads on Claude Agent) as the blog's newest posts, both cited.
- 2026-12-11 - Rotation re-verification, all cited URLs re-fetched live: the pricing ladder (Personal $0, Pro $10 with $5 of tokens) re-read unchanged on the pricing page, the core-concepts and data-storage docs, both DeltaDB deep-dives, and the beta thread (154 points) standing, and DeltaDB still with no public release; recorded Pull Requests: The Good Parts (December 8, Richard Feldman, the team's own review-and-merge flow with agent-resolved conflicts and automated checks before an in-thread merge) as the blog's newest post, cited, with the merge-gating caution extended to note the post describes practiced process, not a remote-enforced gate.
- 2026-12-17 - Rotation re-verification, all cited URLs re-fetched live: the pricing ladder (Personal $0, Pro $10 with $5 of tokens) re-read unchanged, the core-concepts and data-storage docs re-read with the email-only deletion and Delete Locally caveats intact, the blog index still ending at the December 8 Pull Requests: The Good Parts post, and the beta thread still reading 154 points; DeltaDB still has no public release.
- 2026-12-22 - Rotation re-verification, every cited URL re-fetched live: the pricing ladder re-read unchanged (Personal $0, Pro $10 with $5 of tokens included), the blog index still headed by the December 8 Pull Requests post, and the homepage still pitching the agents' code forge from the creators of Zed.
- 2026-12-28 - Rotation re-verification, every cited URL re-fetched live: the pricing ladder re-read unchanged (Personal $0, Pro $10 with $5 of tokens included), the blog index still headed by the December 8 Pull Requests: The Good Parts post, the homepage still pitching the agents' code forge from the creators of Zed, the core-concepts and data-storage docs re-read with the email-only deletion and Delete Locally caveats intact, and the beta thread still reading 154 points.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Zed](../zed/index.md) - the editor from the same vendor, whose plans and credits Delta shares
- [OpenChamber](../openchamber/index.md) - the open-source, local-first answer to the same parallel-sessions problem
- [Cursor](../cursor/index.md) - the platform rival that kept the pull-request workflow Delta removes
- [Rolling Out the Unread Review](../../../rolling-out-the-unread-review/index.md) - what a review process change like this has to survive organizationally

## References

- https://delta.dev/ - the product site: threads pitch, surfaces, early-adopter quotes
- https://zed.dev/blog/delta-public-beta - the 2026-09-16 public beta announcement: PRs disabled on its own repo, 33 people and 570 changes, free during beta, replace-GitHub framing
- https://zed.dev/blog/introducing-deltadb - the 2026-06-11 DeltaDB announcement: deltas with stable identities, message-and-edit pairing, CRDT worktrees
- https://delta.dev/docs/concepts/core-concepts - threads, projects, and Delta worktrees, and the Git-compatibility guarantee
- https://delta.dev/docs/privacy-and-security/data-storage - what is stored server-side, the Cloudflare backend, email-only deletion, and what Delete Locally does not remove
- https://delta.dev/pricing - Personal $0 and Pro $10/month, accounts and credits shared with Zed, re-verified 2026-12-28
- https://delta.dev/blog - the blog index, grounding the post dates and the latest post on record (the December 8, 2026 Pull Requests: The Good Parts post), re-fetched 2026-12-11
- https://delta.dev/blog/pull-requests-the-good-parts - the December 8, 2026 post: the team's review-and-merge flow without a pull request, agent-resolved conflicts, automated checks before an in-thread merge, fetched 2026-12-11
- https://delta.dev/blog/cloud-runners - the November 11, 2026 post: thread-level Cloud choice on Zed-hosted Linux sandboxes built on E2B, three sizes, .agents/setup before the first turn, your own keys, up to six runners, included free on every Zed plan except Student while Delta-specific plans are developed, fetched 2026-11-13
- https://delta.dev/blog/future-of-version-control - the October 15, 2026 DeltaDB deep-dive: the diamond-types-based CRDT scheme, the fragment index, structural sharing, Git interop, and per-character authorship, with no release announced
- https://news.ycombinator.com/item?id=49727245 - the beta thread (154 points, 102 comments as of 2026-10-04): the merge-gating, privacy-upload, and why-not-a-PR criticisms, plus positive beta-user reports
