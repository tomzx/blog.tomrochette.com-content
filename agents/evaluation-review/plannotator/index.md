---
title: Plannotator
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, evaluation, code-review, human-in-the-loop, open-source, llm=deepseek-v4.1-flash]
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

**Active.**
Pushed 2027-01-01, with the default branch's latest commits 2026-12-31 (the wide list's agent logos, PR 6772, and the coordinator-chat owner fix, PR 6769).
141 open issues and PRs as of 2026-10-13, with PRs still landing.
Latest release v0.29.64, published 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=backnotprop/plannotator&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=backnotprop/plannotator&type=date&theme=dark&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=backnotprop/plannotator&type=date&legend=top-left" />
</picture>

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
- 2026-12-14 - Recorded the v0.29.30 release (2026-12-14: Inbox panes run flush with a quieter thread foot, the Inbox follows Forgejo and Gitea pull requests, a model and thinking-level picker for Oh My Pi, large code reviews no longer stalling for seconds, and a message rail toggled from the thread's menu) and refreshed the activity line: pushed moved to 2026-12-14 with the Spaces-panel move into the main UI (PR 4997) and the thread-foot edge-line merge (PR 4983).
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and live, the Spaces pricing page answering 403 again with the site home still linking no pricing page and the README still naming the waitlist, so the 2026-11-24 prices stand; recorded the v0.29.31 and v0.29.32 releases (2026-12-14: the thread-foot control highlighting, live step lines for Inbox agents with Send all, the Accounts page, and key hints hidden by default) and the v0.29.33 release (2026-12-15: agents saving and following rules, question-card paste and skip, the Annotate agent terminal) and refreshed the activity line to the 12-15 merges (PRs 5249 through 5252).
- 2026-12-16 - Recorded the v0.29.34 and v0.29.35 releases (both 2026-12-16, the Ship command, agents settling what they can and asking you less, commands starting about five times faster, Bitbucket Cloud pull requests in Reviews, and the Tailscale address staying open on the Inbox's own computer) and refreshed the activity line: pushed moved to 2026-12-16 with the version bump to 0.29.36 whose release is not yet published.
- 2026-12-17 - Recorded the v0.29.36 and v0.29.37 releases (both published 2026-12-16: rules reaching only coordinating agents and the /ship command; then the pull-request icon in the Inbox list, faster long threads, GitHub-style plan drawing, and the Inbox port set once), ending the unpublished-bump reading, and refreshed the activity line: pushed moved to 2026-12-17.
- 2026-12-19 - Recorded the v0.29.38 through v0.29.47 releases (2026-12-17 through 12-19: question cards with skip and a mic in every field, files opening at the clicked line, swarm as a regular capability, send later, and artifacts gaining Key, Archived, and Trash) and refreshed the activity line: pushed moved to 2026-12-19 with the coordinator strip fixes; the Spaces pricing page stayed unreachable this run, so the 2026-11-24 prices stand.
- 2026-12-20 - Refreshed the activity line: pushed moved to 2026-12-20 with the restart-note and j-key scroll fixes (PR 5983) and the portal first-load budget fix (PR 5982); v0.29.47 still the newest release; the Spaces pricing page answered 403 again this run, so the 2026-11-24 prices stand.
- 2026-12-22 - Recorded the v0.29.49 through v0.29.51 releases (2026-12-21 and 12-22: the Inbox no longer freezing while it rereads threads, refresh answers at once, Expand all back in long threads, the session behind a thread visible with its reopening command copyable, and words written to a starting agent reaching it) and refreshed the activity line: pushed moved to 2026-12-22 with the upload-sweep-safe performance merge (PR 6137); the Spaces pricing page kept its standing 403 reading, so the 2026-11-24 prices stand.
- 2026-12-23 - Refreshed the activity line: pushed moved to 2026-12-23 with the board-card fixes (a failed give kept visible until the card's agent writes again, a card's agent keeping its word under a new session id, PRs 6245 through 6247) and recorded v0.29.52 (2026-12-22) as the newest release.
- 2026-12-25 - Refreshed the activity line: the default branch moved 2026-12-25 with the question-card-text fix (PR 6369), and the release train moved to v0.29.54 (2026-12-25, Priority, media-moment comments, in-thread search, and board-card giving) after v0.29.53 (2026-12-24).
- 2026-12-27 - Refreshed the activity line: the default branch moved 2026-12-27 with the Safari code-block scroll fixes and the 0.29.58 version bump (PRs 6549 through 6554), and the release train moved to v0.29.57 (2026-12-26, Send reaching Claude Code as your own words and Ask Antigravity in the side chat and reviews).
- 2026-12-28 - Refreshed the activity line: pushed moved to 2026-12-28 with the Conductor restart batch (PR 6586, a stopped Conductor agent taking the next reply after the Inbox restarted), and recorded v0.29.58 (2026-12-27, the Safari reading-place fix, replies surviving an unlink and relink, and long threads no longer freezing the Inbox) as the newest release; the Spaces pricing page answered 403 again this run, so the 2026-11-24 prices stand.
- 2026-12-29 - Refreshed the activity line: pushed moved to 2026-12-29 with the 12-29 batch (the Inbox menu-stays-inside fix, PR 6689, the live-file keeping its pin, PR 6687, browser-test reworks, and the version bump to 0.29.61), and recorded v0.29.60 (2026-12-28) as the newest release.
- 2026-12-30 - Refreshed the activity line: pushed moved to 2026-12-30 with the phone copy-link, Smart groups, and Linear card fixes (PRs 6711 through 6713), and recorded the v0.29.61 and v0.29.62 releases (both 2026-12-29) and v0.29.63 (2026-12-30) as the newest release; the Spaces pricing page was not re-read this run, so the 2026-11-24 prices stand.
- 2027-01-01 - Refreshed the activity line: pushed moved to 2027-01-01 with the default branch's 2026-12-31 merges (the wide list's agent logos moved to each card's right, PR 6772, and the coordinator-chat owner fix, PR 6769); v0.29.64 still the newest release.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star figures and the release-train narrative, keeping the star-history chart, and trimmed the References to match.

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
- https://github.com/backnotprop/plannotator/releases - the release line, each release's own highlight list
- https://plannotator.ai/workspaces/pricing/ - the Spaces pricing page published 2026-11-23: the four per-team plans, the yearly switch, the refund window, and the waitlist buttons (fetched 2026-11-24; 403 to every fetcher on 2026-12-05, 12-07, 12-15, 12-19, 12-20, and 2026-12-28, so the prices stand at that read)
- https://news.ycombinator.com/item?id=48495970 - the Show HN thread with the encryption-claim discrepancy
