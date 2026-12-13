---
title: Plannotator
created: 2026-08-30
updated: 2026-12-13
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, evaluation, code-review, human-in-the-loop, open-source]
readability: 3
audience_notes: >
  Engineers who review coding-agent plans and diffs and want their feedback to reach the agent as structured input rather than retyped prose.
  Assumes you know what plan mode and a diff are.
---

Plannotator is a free, open-source, local browser-based review surface that intercepts coding-agent plan proposals and code diffs so you can annotate them visually and send structured feedback straight back into the live agent session.

**Plannotator closes the cheapest loop in agent work, the one between what you see wrong in a plan and what the agent receives, and its marketing outpaced its README exactly once, on the encryption claim, which the README itself corrects.**

## What it is

A TypeScript installer that wires into ten harnesses, Claude Code, Codex, Copilot CLI, Gemini CLI, OpenCode, Kiro CLI, Droid, Amp, DeepSeek Harness, and Pi, using hooks where they exist (Claude Code's ExitPlanMode hook opens any proposed plan in the browser), plugins, and slash commands elsewhere.
Three surfaces: plan review with inline comments and deletion marks, code review of uncommitted changes or any GitHub and GitLab PR URL with side-by-side diffs and staging, and annotation of markdown, folders, URLs, and rendered HTML artifacts.
Approve lets the agent proceed; deny sends annotations back as the agent's next instruction, no copy-paste, and plan revisions are diffed against each other.
Local-first with no telemetry, an optional TUI, a VS Code extension, and supply-chain hygiene (SLSA provenance, SBOMs, Grype gating).
Dual Apache-2.0 or MIT, written almost entirely by one developer (1,166 of 1,447 commits as of 2026-10-10) with 151 total commit contributors as of 2026-10-10 and only 11 with five or more, with the hosted team product, called Workspaces in the README and Plannotator Spaces on its site, on a public waitlist with prices published 2026-11-23.

## Status

Fast and growing: 9,398 stars, 707 forks, 141 open issues and PRs as of 2026-10-13, created 2025-12-28, pushed 2026-12-13 (the default branch's latest commits 2026-12-13: the Inbox react face moved into the message head's top row with its strip and tray opening below it, PRs 4955 and 4956, a tree-view refresh-rows guard from an outside contributor, PR 4931, and the tray skills spec's All-reactions click waiting for the face's strip to settle, after the 12-12 batch: the hidden plan command renamed to plannotator space with space.* events, reply-to-comment and search inside a space, and stricter answers, PR 4903, and Board offering a new thread on any card with threads, disabled with its reason when no session is live, PRs 4892, after 2026-12-11: the @plannotator/core 0.25.43 and @plannotator/ui 0.71.4 bump, PR 4907, a cross-block-highlight merge landed and then reverted, PRs 4906 and 4909, scoped-sheet CSS fixes keeping an escaped colon from parsing as a pseudo-element and page layout rules off UI portals, PR 4908, and flaky-under-load test fixes, PR 4905, after 2026-12-09: file read-ahead that never waits for the question, PR 4784, and phone table fills that fall back when a colour cannot be read, PR 4788, then 2026-12-07: several agents stacked in New message's To on one line with sessions named first, PR 4680, full diff context kept when changed text looks like a hunk, PR 4683, an outside contribution, and format-patch signatures excluded from review line counts, PR 4679, outside, with the v0.29.23 through v0.29.26 releases (2026-12-07 and 12-08: sessions listed by name first with same-named sessions in different folders read apart, a run of commits reviewable as one diff with Ask AI on a separate provider beside the session, Antigravity CLI conversations listed before their first message, and Bro mode editable text on by default), and then the v0.29.29 release (2026-12-11: local code review offering the repository's own skills, shared plan links opening faster, viewed marks kept in large reviews, Windows updates retrying when the old file is busy, and a comment on code keeping its highlight while colours load) and the v0.29.27 and v0.29.28 releases (2026-12-09 and 12-10: tables reading well on a phone, a branch or worktree picked in the review box, faster file stepping with less memory, hovers landing at once, and the full permissions setting covering more agents; then an agent sending a plan for you to start, replies no longer sitting at Sending forever, a don't-ask-again choice on answered question cards, finished threads moving to a Done pile, and approving a file an agent sends you) behind the v0.29.19 through v0.29.21 releases: a Work and decisions pane beside each thread, one coordinator chat running threads across projects, agents renaming a thread and its subject, and an Inbox that keeps running when an agent stops unexpectedly, after 2026-12-05: the iPhone @ list taking accented and non-Latin names, PR 4558, an Inbox connect rewrite that re-adds an entry only when its program is gone, PR 4491, an outside contribution, and a Guided Review jump made before a card mounts no longer unfolding it, PR 4551, after 2026-12-04: the v0.29.18 release merge, PR 4509, the Inbox checklist offered to every agent, PR 4522, a coordinator that stops or restarts an agent it started, PRs 4504, 4499, and 4531, two Inboxes linked on one computer over loopback, PR 4520, Inbox list views switched in one click, PR 4529, an Appearance settings page, PR 4519, Mistral Vibe as a launch agent, PR 4106, and @plannotator/core 0.25.41 with @plannotator/ui 0.71.2, PR 4533, after 2026-12-03: the v0.29.17 release and a hardened project .env loader (remote mode only from the process environment, a size-limited linear parse, a local-only port) with U+FEFF preserved in Git-quoted filenames, PRs 4450 and 4451, after 2026-12-02: the v0.29.16 release merge, after 2026-12-01: the v0.29.10 release merge, PR 4340, a cloud agent-door hardening fix, PR 4324, and a fix for fake Claude reads replying, PR 4338, after 2026-11-29: a Claude Code tool-run hook fix and a draft-discard replay flake fix, after 11-25 through 11-27 moving with quoted-phrase Inbox search, Code review's one-time offer switched off in the Inbox, and host-diagram safety notes, after 11-23 and 11-24 with file-comment attachments kept, reviews opening any branch, inbox bare-reference and skill-trigger fixes, mobile writing work, and the Spaces pricing page), with v0.29.18 released 2026-12-04 (thread links from agents opening on your other devices, an Inbox thread in its own browser tab, a project icon or animated icon per project, Update now and OpenCode's plan review working on Windows, and Mistral Vibe sessions started from New message) after v0.29.17 released 2026-12-03 (diagrams moving like a canvas, a file's own tab drawing moved and renamed code, and a repository hidden on request no longer read from GitHub) after v0.29.16 (2026-12-02, marking a pull request reviewed on the Reviews page, a Docket of pull requests with its own filter, and approving, merging, or closing several pull requests at once) after v0.29.11, v0.29.12, and v0.29.15 (2026-12-01 and 2026-12-02) after v0.29.10 released 2026-12-01 (a package-bump release moving the guide viewer to @plannotator/core 0.25.39 and @plannotator/ui 0.71.0) after v0.29.9 released 2026-12-01 (annotating and reviewing behind Claude Code's Team and Enterprise guard, and a canvas in every Inbox thread shared with your agent) after v0.29.8 released 2026-11-29 (`/plannotator-inbox off` turning the Inbox off for one session, the Inbox's new agents startable in T3 Code, an ended OpenCode session resumable from your saved answer, and semantic diffs finishing about three times sooner on big reviews; 32 pull requests, 2 from outside contributors) after v0.29.7 released 2026-11-28 (an Inbox for code review only through `plannotator inbox --review`, reviews remembering your place on the phone, Decision mode working on threads from your other computer, and Inbox Send keeping your words instead of spinning) and v0.29.6 released 2026-11-27 (quoted-phrase search, Code review keeping your comments when its agent has quit, OpenCode keeping its own plan per session, and Windows code navigation with PowerShell 7 updates) after v0.29.5 released 2026-11-26 (reply drafts saved on threads from another linked computer, voice dictation into an Other answer or a review comment, one Reviews settings page shared by code review and the Inbox, and Decision mode on by default with answers held as drafts until Send; 44 pull requests, 13 from ten outside contributors) after v0.29.4 released 2026-11-25 (an agent on another linked computer tagged into a thread, list filtering by part of a thread's title, typed Inbox words never lost, a reply reaching only the agent the reply box names, and Ship taking a pull request to merged) after v0.29.3 released 2026-11-23 (combine threads across two linked computers, files attached to a comment on a picture, video, or HTML page, Forgejo and Gitea pull requests reviewed with `plannotator review`, image previews in the Inbox's guided reviews, and take-back returning only your own words; 39 pull requests) after v0.29.2 released 2026-11-22 (an Inbox release: an agent's command run with one press from a run card while secrets stay in the operating system's keychain and the agent gets only the secret's name, an Agents view, search across linked computers, Re-ask all, code review file filters, and your own colour theme; 107 pull requests) after v0.29.1 released 2026-11-19 (Inbox agents started in Rex tabs, a Filter-menu search, threads started from a pull request page, the `/picture-it` skill, and the Inbox turning on only when you run it; 56 pull requests) after v0.29.0 released 2026-11-18 (the default branch moving that day with the semantic-diffs merge and the arrow-parsing header fixes; a redesigned two-pane code review window with a faster file tree, image diffs, and a minimap; semantic diffs drawing moved, renamed, and reformatted code as what it is in eleven languages; review comments that talk the change through with your agent through the Inbox) after v0.28.67 (2026-11-17, drag threads to Priority, Archive, or Quiet or onto another thread to combine them, thread mentions, Linear hover cards) and v0.28.66 (2026-11-16, multi-select archive and snooze, thread combining, filter and search by tag) after v0.28.65 released 2026-11-15 (replies your agent has not received yet can be taken back, Tailscale sessions opening only for your own account, thread tags shared across linked machines, T3 Code threads joining the Inbox with no setup) at the head of a nine-release wave (v0.28.53 through v0.28.61, 2026-11-08 to 2026-11-10) that includes v0.28.52 (2026-11-08, the release that lets the Inbox start Claude Code and Pi sessions, on this computer or a linked one, on by default) after v0.28.51 (2026-11-06), v0.28.50 (2026-11-05), v0.28.49 (2026-11-04), and v0.28.43 through v0.28.48 (2026-11-01 to 2026-11-03), which followed v0.28.42 (2026-10-31) and v0.28.36 through v0.28.40 (2026-10-28 to 2026-10-30).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=backnotprop/plannotator&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=backnotprop/plannotator&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=backnotprop/plannotator&type=date&legend=top-left" />
</picture>

**The 0.27.x line gave way to 0.28.x on 2026-10-05 (five releases that day alone), which says pre-1.0 churn, and the growth came through social channels rather than press; its Show HN thread drew 5 points.**
The author now ships a terminal sibling, Herdr Annotate under the plannotator GitHub org (659 stars as of 2026-10-13), which applies the same annotate-and-send-feedback loop to terminal text.

## Strengths

- The broadest harness coverage of any review surface, ten agents through one installer.
- The feedback loop actually closes: annotations become the agent's next instruction in the live session.
- Supply-chain discipline rare for an indie tool: SLSA attestations, SBOMs, vulnerability gating.
- Plan-revision diffing makes agent iteration legible.

## Cautions

- The Show HN post claimed sharing is end-to-end encrypted; the README admits small markdown shares compress into an unencrypted URL fragment anyone with the link can read.
- Single-maintainer bus factor with high version churn, and partial integrations (Droid lacks plan interception, Codex hooks are experimental).
- The installer reaches into many host configs, npm, and third-party services; use `--minimal` if that concerns you.
- The hosted Workspaces direction (Spaces on the site) carries a different privacy model than the local app, and although its prices went public on 2026-11-23, every plan still says join the waitlist and the pricing page is not yet linked from the site.

## Pricing

The core app is free and open source under Apache-2.0 or MIT, stated to remain free.
Spaces, the hosted team layer the README still calls Workspaces, is priced per team with no fee per person and agents and guests free, as of 2026-11-24: Free ($0, up to 3 members and 3 guests, 10 GB of uploaded files), Team 5 ($29 a month or $319 a year), Team 10 ($59 a month or $649 a year), and Team Unlimited ($119 a month or $1,309 a year), with paying yearly worth one month free (8 percent off), refunds only on request within 14 days of a charge, and nothing locked or deleted when a team stops paying.
Access is still waitlist-only, the pricing page published 2026-11-23 is not yet linked from the site, the README steers team sharing there by moving asynchronous link sharing toward deprecated support, and OSS contributors are promised lifetime access.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-08-30 | Plannotator core | Baseline: free and open source under Apache-2.0 or MIT, stated to remain free; the hosted Workspaces tier unpriced (public waitlist from 2026-09-12). | [README](https://github.com/backnotprop/plannotator) |
| 2026-11-23 | Spaces (the hosted team layer, Workspaces in the README) | First public prices, per team with agents and guests free: Free $0 (up to 3 members, 3 guests, 10 GB of uploaded files), Team 5 $29/mo or $319/yr, Team 10 $59/mo or $649/yr, Team Unlimited $119/mo or $1,309/yr, yearly one month free (8 percent off); access still waitlist-only. | [plannotator.ai/workspaces/pricing](https://plannotator.ai/workspaces/pricing/) |

## Compared to

- GitHub PR review: asynchronous, post-push, permanent record; Plannotator covers the pre-push loop where corrections reach a live agent in seconds, though it can review PR URLs too.
- Orchestration app review (Conductor, [Superset](../../orchestration/superset/index.md)): those review within a session lifecycle they manage; Plannotator is deliberately harness-agnostic and plugs into whatever you already run.
- Terminal diff review: faster for a 50-line diff; Plannotator pays off on long plans, multi-file diffs, and team annotation, with its own TUI for the middle ground.

## Bottom line

**Recommended for engineers who review agent plans seriously and want their annotations to steer the running session instead of living in a text editor.**
Not for minimal-install purists, and not yet for teams whose review process requires the hosted Spaces tier, which is priced but still admits teams by waitlist cohort.

## Changes

- 2026-08-30 - Created in the Evaluation category, recording the nine-harness review surface and an unencrypted-small-share discrepancy.
- 2026-08-30 - Corrected the contributor figure to 135 commit contributors with 859 commits from the founder.
- 2026-09-12 - Recorded Workspaces entering a public waitlist.
- 2026-09-13 - Added Herdr Annotate, the author's terminal annotation sibling under the plannotator org.
- 2026-09-16 - Recorded the v0.27.15 release and refreshed repository, contributor, and Herdr Annotate counts.
- 2026-09-18 - Recorded the v0.27.16 release and refreshed repository, contributor, and Herdr Annotate counts.
- 2026-09-25 - Recorded the v0.27.20 release and refreshed repository, contributor, and Herdr Annotate counts.
- 2026-09-29 - Recorded the v0.27.22 release (2026-09-29) and refreshed repository, contributor, and Herdr Annotate counts.
- 2026-10-06 - Recorded the 0.28.x line (v0.28.0 through v0.28.4, all 2026-10-05) and refreshed repository, contributor, and Herdr Annotate counts.
- 2026-10-07 - Added the backnotprop/plannotator star history chart to the Status section.
- 2026-10-07 - Recorded the v0.28.5 and v0.28.6 releases (both 2026-10-06) and refreshed repository and Herdr Annotate counts.
- 2026-10-08 - Recorded the v0.28.7 and v0.28.8 releases (both 2026-10-07) and refreshed repository and Herdr Annotate counts.
- 2026-10-10 - Recorded the v0.28.9 and v0.28.10 releases (2026-10-09 and 2026-10-10) and refreshed repository, commit, and Herdr Annotate counts.
- 2026-10-11 - Recorded the v0.28.11 and v0.28.12 releases (2026-10-10 and 2026-10-11) and refreshed repository and Herdr Annotate counts.
- 2026-10-13 - Recorded the v0.28.13 through v0.28.17 releases (2026-10-11 to 2026-10-12) and refreshed repository and Herdr Annotate counts.
- 2026-10-13 - Recorded the v0.28.18 and v0.28.19 releases (both 2026-10-13) and refreshed repository counts.
- 2026-10-16 - Recorded the v0.28.20 through v0.28.22 releases (2026-10-14 to 2026-10-16) and refreshed the activity line.
- 2026-10-17 - Recorded the v0.28.23 release (2026-10-17).
- 2026-10-21 - Recorded the v0.28.24 release (2026-10-20) and refreshed the activity line.
- 2026-10-23 - Recorded the v0.28.25 (2026-10-21), v0.28.26 (2026-10-22), and v0.28.27 (2026-10-23) releases and refreshed the activity line.
- 2026-10-25 - Recorded the v0.28.29 (2026-10-23) and v0.28.30 (2026-10-24) releases and refreshed the activity line.
- 2026-10-26 - Recorded the v0.28.31 release (2026-10-26) and refreshed the activity line.
- 2026-10-27 - Recorded the v0.28.32 release (2026-10-27) and refreshed the activity line.
- 2026-10-28 - Recorded the v0.28.33 (2026-10-27) and v0.28.34 and v0.28.35 (both 2026-10-28) releases and refreshed the activity line.
- 2026-10-30 - Recorded the v0.28.36 (2026-10-28) and v0.28.37 and v0.28.38 (both 2026-10-29) releases and refreshed the activity line.
- 2026-11-01 - Recorded the v0.28.39 and v0.28.40 releases (both 2026-10-30) and the v0.28.42 release (2026-10-31, no 0.28.41 published) and refreshed the activity line.
- 2026-11-05 - Recorded the v0.28.43 through v0.28.49 releases (2026-11-01 to 2026-11-04, seven in four days) and refreshed the activity line.
- 2026-11-08 - Recorded the v0.28.52 release (2026-11-08, the Inbox can start Claude Code and Pi sessions, on this computer or a linked one, on by default) and refreshed the activity line.
- 2026-11-11 - Recorded the v0.28.53 through v0.28.61 release wave (2026-11-08 to 2026-11-10) and refreshed the activity line.
- 2026-11-13 - Recorded the v0.28.62 release (2026-11-12) and refreshed the activity line.
- 2026-11-14 - Recorded the v0.28.64 release (2026-11-13, after v0.28.63's pairing of Grok Bot and other cloud agents) and refreshed the activity line (the default branch moved 2026-11-14 with the Inbox PR bulk-close feature, a sidebar-tags fix, and an outside inbox thread-id fix, PR 3261).
- 2026-11-15 - Recorded the v0.28.65 release (2026-11-15, reply take-back before delivery, Tailscale sessions locked to your own account, thread tags shared across linked machines, T3 Code threads in the Inbox with no setup) and refreshed the activity line (the default branch moved 2026-11-15 with linked-machine file-read guards and inbox viewer and tag fixes).
- 2026-11-18 - Recorded the v0.28.66 (2026-11-16, multi-select archive and snooze, thread combining, tag filters) and v0.28.67 (2026-11-17, drag-to-prioritize and thread combination, thread mentions, Linear hover cards) releases and then the v0.29.0 release (2026-11-18, the redesigned two-pane code review window, semantic diffs in eleven languages, and review comments that talk the change through with the agent through the Inbox), and refreshed the activity line.
- 2026-11-20 - Recorded the v0.29.1 release (2026-11-20, a maintenance release whose notes publish no highlights) and refreshed the activity line (the default branch's latest commit 2026-11-20).
- 2026-11-21 - Refreshed the activity line: pushed date moved to 2026-11-21 with the inbox mark-all-read and reply-target-chip merges; v0.29.1 still the newest release.
- 2026-11-22 - Refreshed the activity line: pushed date moved to 2026-11-22 with inbox search over linked threads, the inbox reply-origin feature, WebKit and Safari math-label rendering fixes in diagrams, review staged-mark and guide split-view fixes, and a version bump to 0.29.2 whose release is not yet published; v0.29.1 still the newest release.
- 2026-11-24 - Recorded the v0.29.2 (2026-11-22, an Inbox release with one-press command run cards that keep secrets in the operating system's keychain, an Agents view, search across linked computers, and code review file filters) and v0.29.3 (2026-11-23, thread combining across linked computers, files on picture comments, Forgejo and Gitea review, image previews in guided reviews) releases, corrected the v0.29.1 line (published 2026-11-19, not 2026-11-20, and its notes do publish highlights: Inbox agents in Rex tabs, the `/picture-it` skill, and the Inbox turning on only when run), and refreshed the activity line (the default branch's latest commit 2026-11-24).
- 2026-11-24 - Recorded the first public prices for the hosted team product on the Spaces pricing page published 2026-11-23 (per team: Free, Team 5 $29 a month, Team 10 $59, Team Unlimited $119, yearly one month free), opened the Price history table, and rewrote Pricing; every plan remains waitlist-only and the page is unlinked from the site.
- 2026-11-24 - Rotation re-verification: every cited URL re-fetched and live; corrected the harness count from nine to ten (DeepSeek Harness joined through the `@plannotator/dsh` plugin, committed 2026-10-25 and merged 2026-10-28, the README's per-agent table now lists it while the docs' agent pages still cover nine), and recorded the Spaces branding of the hosted tier.
- 2026-11-27 - Recorded the v0.29.4 (2026-11-25, an agent on another linked computer tagged into a thread, Ship taking a pull request to merged) and v0.29.5 (2026-11-26, reply drafts saved on another computer's threads, voice dictation into Other answers and review comments, one Reviews settings page, Decision mode on by default; 44 pull requests, 13 from ten outside contributors) releases and refreshed the activity line (the default branch's latest commit 2026-11-27).
- 2026-11-29 - Recorded the v0.29.6 through v0.29.8 releases (2026-11-27 to 11-29: quoted-phrase search and agent-quit comment retention; the code-review-only Inbox; per-session `/plannotator-inbox off`, T3 Code inbox agents, and OpenCode session resume) and refreshed the activity line: the default branch moved 2026-11-29 with a Claude Code tool-run hook fix and a draft-discard replay flake fix.
- 2026-12-01 - Recorded the v0.29.9 and v0.29.10 releases (both 2026-12-01: annotating and reviewing behind Claude Code's Team and Enterprise guard with a canvas in every Inbox thread, then the core 0.25.39 and ui 0.71.0 package bumps) and refreshed the activity line: pushed moved to 2026-12-01 with the release merge (PR 4340), cloud agent-door hardening (PR 4324), and the fake-Claude reply fix (PR 4338).
- 2026-12-03 - Recorded the v0.29.11 through v0.29.17 releases (2026-12-01 to 2026-12-03: Reviews-page review marking, the Docket of pull requests, bulk approve, merge, and close, diagrams moving like a canvas, a file's own tab for moved and renamed code, and repository hiding) and refreshed the activity line: pushed moved to 2026-12-03.
- 2026-12-05 - Recorded the v0.29.18 release (2026-12-04: thread links from agents opening on other devices, an Inbox thread in its own browser tab, project icons, Update now and OpenCode plan review on Windows, Mistral Vibe sessions) and refreshed the activity line: pushed moved to 2026-12-05 with the 12-04 coordinator, loopback-link, checklist, and list-view merges and the 12-05 Inbox connect rewrite.
- 2026-12-07 - Recorded the v0.29.19 through v0.29.22 releases (2026-12-05 to 2026-12-07: a Work and decisions pane beside each thread, Coordinator chats running threads across projects, agents renaming a thread and its subject, Git LFS pictures in code review, an Inbox that keeps running when an agent stops unexpectedly, and a failed turn retried in place) and refreshed the activity line: pushed moved to 2026-12-07 with the 12-07 To-field, diff-context, and line-count merges; rotation re-verification: every other cited URL re-fetched and live, while the Spaces pricing page answered 403 (S3 AccessDenied through CloudFront) to curl, the headless Chromium shell, and a second fetcher, so the 2026-11-24 prices stand.
- 2026-12-09 - Recorded the v0.29.23 through v0.29.26 releases (2026-12-07 and 12-08: sessions listed by name first, a run of commits reviewable as one diff with Ask AI on a separate provider, Antigravity CLI conversations listed before their first message, and Bro mode editable text on by default) and refreshed the activity line: pushed moved to 2026-12-09 with the file read-ahead (PR 4784) and phone-table (PR 4788) merges.

- 2026-12-11 - Recorded the v0.29.27 and v0.29.28 releases (2026-12-09 and 12-10) and refreshed the activity line to the 12-11 batch (the core 0.25.43 and ui 0.71.4 bump, the reverted cross-block-highlight merge, scoped-sheet CSS fixes).
- 2026-12-12 - Recorded the v0.29.29 release (2026-12-11: local code review offers the repository's own skills, shared plan links open faster, viewed marks kept, Windows update retries) and refreshed the activity line: pushed moved to 2026-12-12 with the plannotator space command (the renamed plan command, PR 4903) and the Board new-thread merges (PR 4892).
- 2026-12-13 - Refreshed the activity line: pushed moved to 2026-12-13 with the Inbox react-face merges (PRs 4955 and 4956), the outside tree-view refresh-rows guard (PR 4931), and the tray skills spec's strip-settle wait; v0.29.29 still the newest release.

## See also

- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [Superset](../../orchestration/superset/index.md) - review inside the orchestration layer
- [OpenCodeReview](../../code-review/open-code-review/index.md) - the machine-reviewed counterpart
- [Claude Code hooks](../../executions/claude-code-hooks/index.md) - the hook mechanism Plannotator builds on

## References

- https://github.com/backnotprop/plannotator - repository, supported agents, mechanics, license, counts as of 2026-10-13
- https://raw.githubusercontent.com/backnotprop/plannotator/HEAD/README.md - the privacy boundaries, including the unencrypted small-share caveat
- https://plannotator.ai/ - product pitch and Workspaces framing
- https://docs.plannotator.ai/open-source/start/installation - platforms and per-agent setup
- https://github.com/backnotprop/plannotator/releases - release cadence evidence, with each release's own highlight list (v0.29.1 through v0.29.3 re-fetched 2026-11-24)
- https://plannotator.ai/workspaces/pricing/ - the Spaces pricing page published 2026-11-23: the four per-team plans, the yearly switch, the refund window, and the waitlist buttons (fetched 2026-11-24; 403 to every fetcher on 2026-12-05 and 2026-12-07, so the prices stand at that read)
- https://news.ycombinator.com/item?id=48495970 - the Show HN thread with the encryption-claim discrepancy
- https://github.com/plannotator/herdr-annotate - the terminal sibling project, 659 stars as of 2026-10-13
