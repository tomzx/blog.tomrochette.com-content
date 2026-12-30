---
title: MemoSync
created: 2026-12-09
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, memory, metamemory, workbench, audit, open-source]
readability: 3
audience_notes: >
  Engineers who run Claude Code, Codex, Pi, or OpenCode and want to see and steer what the
  agent remembers instead of trusting the store, profiled against the capture plugins and
  the file conventions.
  Assumes you know what CLAUDE.md and a coding-agent session are.
---

MemoSync is SLEEPYBQ's MIT-licensed local desktop workbench that puts a coding agent's memory on screen: every memory change the agent proposes waits for your review before the next turn, you confirm the working set the agent starts with, the agent's replies cite the memories they use, and a separate post-turn audit reports what was followed and what was ignored.

**Its bet is that the missing layer in agent memory is metamemory, the developer's own monitoring and control of what the agent keeps and uses, so a memory write becomes a reviewed decision and every turn ends with a verdict on whether the memory actually shaped the work.**

## What it is

A local desktop app (Bun 1.3.5 or newer) with plugins for Claude Code, Codex, Pi, and OpenCode, from an independent developer, with no hosted tier and no account.
Memory is a set of short items, each carrying a scope (personal, project, or session), a version, and a history, and the same item shows up at four points in a turn.
Before a turn, MemoSync shows proposed changes in three groups (new candidates from the last exchange and what the agent actually did, transfers from other projects rewritten in general terms then adapted with all versions shown side by side, and fixes to stale, conflicting, or duplicated items), and nothing reaches the store until you accept, edit, rescope, or dismiss it.
You then confirm the Working Memory list for the turn (each row says how the agent intends to use it), replies cite the items they apply (`M-07`-style) with a Stop action that resumes the agent from the sentence where you interrupted after saving your correction, and a post-turn audit rates every selected item violated, shaped, not applicable, or no visible effect, naming whether the audit found it or the agent reported it, with an enforce-this-next-run switch for violated items.
The Memory Board holds the whole library as a graph or a board with per-scope columns, keeps a Markdown copy of memory files for other tools, and imports an existing `CLAUDE.md` as review candidates; an Automatic mode hands memory back to the agent for turns that do not need the supervision.
Releases ship through a verified in-app updater (checksum-checked, installed only after you confirm, nothing automatic) since v0.47.0.

## Status

**Young, independent, and invisible outside its own listings.**
450 stars as of 2026-12-09 (GitHub API), created 2026-09-05, pushed 2026-12-30, MIT, with releases at v0.45.0 (November 14), v0.46.0 (November 22), v0.47.0 (November 25), v0.48.0 (December 12), v0.49.0 (December 18), v0.50.0 (December 22), and v0.50.1 and v0.50.2 (both December 30).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=SLEEPYBQ/MemoSync&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=SLEEPYBQ/MemoSync&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=SLEEPYBQ/MemoSync&type=date&legend=top-left" />
</picture>

An exact-phrase Hacker News search returns no thread as of 2026-12-09, and I found no independent writeup, so the stars in three months rest on curated-list placements (five awesome-list badges on the README, including the Awesome-Agent-Memory list that surfaced this note) and the project's arXiv paper, "MemoSync: Co-Managing Developer-Agent Metamemory Across Contexts" (2611.24165), which formalizes the review-and-audit loop the app implements.
v0.48.0 (December 12) adds the mobile companion preview: remote access is opt-in in Settings → Sharing & access with QR-code pairing and a revocable per-device token, the phone and host talk over the shared LAN's plain HTTP by design (for trusted networks only), and an approved phone browses the live project list and transcripts, sends and queues messages, stops running turns, and reviews pending approvals and memory cards; the release also adds Antigravity as an engine (run through your own account with the Antigravity CLI 1.5.27 or newer, custom API endpoints not supported), makes closed-choice questions such as execution approvals and Antigravity's interactive prompts accept only one of the provided options on desktop and mobile with an out-of-list reply rejected without settling the prompt, marks a chat parked on a memory review card as waiting for you, and gives the mobile project list All / Needs you / Unread filter tabs with live counts.

v0.50.0 (December 22, published after the December 19 pass read the train at v0.49.0) signs both macOS builds with a Developer ID certificate and Apple's notarization service (stapled tickets in the DMG and the ZIP), and carries mobile-companion fixes: the iOS app launches on recent simulators through the scene lifecycle, AskUserQuestion approval rows show the question text, and wide windows show the project list beside the chat. Six commits sit past the tag.
v0.50.1 and v0.50.2 (both December 30, published after the December 28 rotation read the train at v0.50.0, the lead moved) follow: v0.50.1 is the Apple silicon Codex cut (Approve for me in the native Codex composer survives a page reload that recreates the unsent draft, the first memory check uses the selected engine's launch settings, and the Apple silicon DMG and ZIP carry the signed and notarized app), and v0.50.2 improves Codex model discovery and refresh (the bundled Codex executable found in ChatGPT.app or Codex.app in either Applications folder, account models re-read when the Codex configuration or sign-in file changes, and the composer using the picker's model when preparing and sending); zero commits sit past the tag.

## Strengths

- **The review gate is the actual product**: no memory write lands unreviewed, which is the governed-memory answer to the capture-everything plugins and the first one in this category built as a UI rather than a pipeline.
- The post-turn audit closes the loop capture plugins leave open: verdicts name where the memory was used, catch violations the agent never cited, and can force a violated item into the next turn's working set.
- Cross-project transfer is honest about its mechanism: the rule is rewritten in general terms, adapted to the new project, and all three versions are shown side by side before adoption.
- The supervised loop and the audit are the two halves of one design, with citations explicitly labeled as what the agent says it used rather than proof.

## Cautions

- **The audit is a model judgment and the README says so**: a wrong verdict is still a verdict, and the post-turn pass reads the whole exchange with your model's bill.
- Five engines only (Claude Code, Codex, Pi, OpenCode, and now Antigravity), so the rest of the harness landscape gets nothing, and the verified end-to-end path is the app's own.
- The supervised loop is a per-turn attention cost, which is why Automatic mode exists; the default experience asks decisions of you that capture plugins never do.
- Bus factor of one, first release September 2026, 0.x versioning, and no independent coverage or evaluation of any kind as of 2026-12-09.

## Pricing

Pricing does not apply: the workbench is free and MIT, fully local, with no hosted tier or paid plan found on the site as of 2026-12-09.

## Compared to

- [claude-mem](../claude-mem/index.md): the automation-first capture plugin that compresses and reinjects without asking; choose claude-mem when memory should run itself, MemoSync when every write should be a decision you made.
- [File-based agent memory](../file-based-agent-memory/index.md): the convention MemoSync imports (`CLAUDE.md` becomes review candidates) and mirrors (memory files stay readable by other tools); files remain the zero-tool default MemoSync wraps with a review surface.
- [Operator Memory](../operator-memory/index.md): the other workbench-style member, but over living documentation instead of memory items; both put the agent's writes in front of a human, MemoSync audits whether they were followed.

## Bottom line

**Recommended for Claude Code, Codex, Pi, or OpenCode users who do not trust agent-managed memory unreviewed and will pay a per-turn attention cost for the audit trail.**
Not for anyone who wants memory invisible (Automatic mode or the capture plugins serve better), for hosts outside the four, or for teams needing multi-user memory.

## Changes

- 2026-12-09 - Created from the 2026-12-09 Awesome-Agent-Memory entrant scan, with the review-gate-plus-post-turn-audit loop recorded as the differentiator and the missing independent footprint recorded as the critical angle.
- 2026-12-12 - Volatile re-verification: no release after v0.47.0 and the default branch stays quiet since November 30 (the pushed_at movement to 2026-12-12 sits outside the default branch); the push date refreshed.
- 2026-12-13 - Recorded v0.48.0 (December 12, the mobile companion preview with opt-in QR-paired remote control, plain-HTTP LAN transport, and a revocable per-device token, the Antigravity engine through the Antigravity CLI 1.5.27 or newer, closed-choice questions accepting only one provided option with out-of-list replies rejected without settling, the waiting-for-you marker on memory-review-parked chats, and the mobile project list's All / Needs you / Unread filter tabs with live counts); the Cautions engine count moved from four to five.
- 2026-12-19 - Recorded v0.49.0 (December 18, published after the December 17 verification read the train at v0.48.0, the lead moved): Devin Local and OMP as opt-in ACP chat engines in Settings → Providers, installed CLIs detected without signing in or sending prompts, model discovery reading the account's model options from a bounded ACP session, the new-chat picker searching large model catalogs, ACP session recovery preferring `session/resume` with replayed history isolated from `session/load`, and tool approvals and OMP's write-approval prompt scoped to live one-shot requests; no commit sits past the tag; the push date refreshed to 2026-12-19.
- 2026-12-15 - Volatile re-verification: no release after v0.48.0 and the default branch quiet since the December 12 release (the pushed_at movement to 2026-12-14 is the release merge); the push date refreshed to 2026-12-14.
- 2026-12-17 - Rotation re-verification (the first full pass since creation): every cited URL re-fetched live (the repository, the raw README, the product site, the arXiv abstract, the HN footprint scan, and the releases API citation re-verified through authenticated gh api where the anonymous fetch answered 403); no release after v0.48.0 and the default branch quiet since the December 12 release merge (the pushed_at movement to 2026-12-14 is the release merge, re-checked 2026-12-17); the site and README re-read standing (the site hero still names Claude Code, Codex, Pi, and OpenCode without the Antigravity engine v0.48.0 added, so the note's five-engine count comes from the release and README, not the site).
- 2026-12-22 - Recorded v0.50.0 (December 22, published after the December 19 pass read the train at v0.49.0, the lead moved): Developer ID signing and Apple notarization on both macOS builds (stapled tickets in the DMG and the ZIP), the iOS app launching on recent simulators through the scene lifecycle, AskUserQuestion approval rows showing the question text, and wide windows showing the project list beside the chat; 6 commits sit past the tag; the push date refreshed to 2026-12-22.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live (the releases endpoint re-read through authenticated gh api with v0.50.0 still newest and no commit after 2026-12-22), no facts changed.
- 2026-12-30 - Volatile re-verification: recorded v0.50.1 and v0.50.2 (both December 30, published after the December 28 pass read the train at v0.50.0, the lead moved): the Apple silicon Codex cut with Approve-for-me surviving a draft-recreating reload and the selected engine's launch settings used for the first memory check (v0.50.1), and Codex model discovery and refresh with the bundled executable found in ChatGPT.app or Codex.app and account models re-read on configuration changes (v0.50.2); zero commits past the tag; the push date refreshed to 2026-12-30.

## See also

- [claude-mem](../claude-mem/index.md) - the automation-first capture plugin MemoSync's review gate answers
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention MemoSync imports and mirrors
- [Operator Memory](../operator-memory/index.md) - the other workbench-style memory member, over documentation instead of memory items
- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/SLEEPYBQ/MemoSync - repository, MIT, 450 stars, created 2026-09-05, pushed 2026-11-30 (GitHub API, as of 2026-12-09), with the README's four-step metamemory loop, scopes, Memory Board, CLAUDE.md import, and Automatic mode
- https://memosync.cc/ - the product site: positioning and the see-decide-check description (fetched 2026-12-09)
- https://arxiv.org/abs/2611.24165 - the paper "MemoSync: Co-Managing Developer-Agent Metamemory Across Contexts", the formalization behind the loop
- https://api.github.com/repos/SLEEPYBQ/MemoSync/releases - the release train v0.45.0 through v0.47.0, v0.47.0 carrying the checksum-verified in-app updater
- https://hn.algolia.com/api/v1/search?query=%22memosync%22&tags=story - the footprint scan finding no thread (2026-12-09), the missing-coverage record
