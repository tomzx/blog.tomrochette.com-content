---
title: OpenChamber
created: 2026-08-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3, llm=glm-5.3-flash, agentic-development-environments, opencode, open-source]
readability: 3
audience_notes: >
  Engineers running several coding-agent sessions in parallel who want one surface to steer them.
  Assumes you already run OpenCode or a similar harness and know what a git worktree is.
---

OpenChamber is a free, MIT-licensed agentic development environment built around the OpenCode SDK: desktop, browser, mobile, and a VS Code extension for steering parallel agent sessions.

**OpenChamber is the open-source answer to "where do I run my many OpenCode sessions", and its differentiator is not polish but the fact that the whole surface, worktrees, chat, terminals, scheduling, is code you can read and fix.**

## What it is

**A session cockpit, not an editor**: parallel sessions each get their own worktree and branch, with chat, files, and terminals in one window, on desktop, browser, and mobile plus a VS Code extension.
Remote access works through a password-gated browser UI or an end-to-end-encrypted relay.
It runs on the OpenCode SDK today and is an independent project, not affiliated with the OpenCode team.
It is free and open source under MIT, funded by donations.

## Status

**Active.**
Pushed 2027-01-01.
Latest release v2.12.1, published 2026-12-26.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=openchamber/openchamber&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=openchamber/openchamber&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=openchamber/openchamber&type=date&legend=top-left" />
</picture>

## Strengths

- **Parallel sessions with automatic worktree management is the core loop**, and the feature set around it (goals, multi-model fusion, cron scheduling) is built for exactly that workload.
- Privacy is inspectable: nothing collected, code stays local, and the policy is visible in the source rather than a document.
- Free and MIT with donation funding; no subscription cliff anywhere.
- Every device surface (desktop, browser, phone, VS Code) drives the same sessions.

## Cautions

- **It is one harness deep**: OpenCode SDK today, so your harness choice is made for you.
- The built-in editor was serviceable, not good; v2.1.0's rebuilt editor (changed-line markers, folding, multi-cursor, symbol outline) narrows the gap, but heavy users may still keep a separate editor open for diff review.
- The reliability record has rough chapters documented in detail in the corpus: chat blocking during worktree creation, terminal sessions closing on their own, and a weak `@` file matcher.
- A young project moving fast; expect regressions between releases.

## Pricing

Free, open source, MIT.
Donations via Patreon fund development; there is no paid tier, as of 2026-09-22.

## Compared to

- [Antigravity](../../surfaces/antigravity/index.md): Google's free multi-agent command center; closed client versus open code.
- [Cursor](../../surfaces/cursor/index.md): the editor-first platform; OpenChamber is sessions-first and harness-agnostic only in the OpenCode direction.
- [VS Code + Copilot](../../surfaces/vscode-copilot/index.md): the default surface; OpenChamber is for people whose problem is parallelism, not editing.

## Bottom line

**Recommended for engineers juggling multiple OpenCode sessions against shared repositories who want to own their surface.**
Not for anyone who wants a polished IDE experience or harness choice beyond OpenCode.

## Changes

- 2026-08-24 - Created among the five Surfaces notes after the owner-named OpenChamber verified real and Antimatter did not exist.
- 2026-09-16 - Recorded v1.23.2 (September 14, faster startup and session browsing) as the latest release and refreshed stars to 9,908.
- 2026-09-18 - Recorded v1.24.0 (third-party extensions, themes) and v1.24.1 as the latest releases, stars past 10,000, and the v2-preview test line on OpenCode v2.
- 2026-09-20 - Recorded v1.24.2 (startup and reconnect memory fixes, session waiting indicators) as the latest release and refreshed stars to 10,100.
- 2026-09-24 - Recorded the v2.0 GA: v2.0.0 shipped September 23 ("OpenCode 2 and instant settings", promoting the v2-preview line) and v2.0.1 followed September 24 as the new latest release; stars refreshed to 10,509 and forks to 1,154.
- 2026-09-26 - Recorded v2.0.2 (September 26, cleaner chat timeline rendering plus startup, worktree-config, and mobile relay fixes) as the new latest release and refreshed stars to 10,622.
- 2026-09-27 - Linked the Agentic Development Environment Landscape tracker, whose OpenCode-native section is OpenChamber.
- 2026-09-29 - Recorded v2.0.3 and v2.0.4 (both September 28, per-session permission modes, In work sessions, composer multi-run, and enterprise mode for teams) as the new latest releases and refreshed stars to 10,897.
- 2026-10-02 - Recorded v2.1.0 (October 1, cross-conversation message search, visible background commands and subagents, a rebuilt file editor) as the new latest release and refreshed stars to 11,008.
- 2026-10-05 - Recorded v2.1.1 (October 4, GitLab integration, unified references picker, per-repository git identities, merged-worktree cleanup) as the new latest release and refreshed stars to 11,126 and forks to 1,226.
- 2026-10-07 - Added the openchamber/openchamber star history chart to the Status section.
- 2026-10-09 - Recorded v2.2.0 (October 8, the Issues and PRs board across GitHub, GitLab, and Linear, per-project environment variables with direnv, devenv, and Nix loading, Azure and Bedrock provider connections, and cache-preserving routing) as the new latest release and refreshed stars to 11,308 and forks to 1,250.
- 2026-10-13 - Recorded v2.3.0 (October 12, movable panels around the chat, calmer streaming replies, Arabic and Hebrew with right-to-left mirroring, the Tree and List sidebar) and v2.3.1 (October 13, iOS Shortcuts and Siri session starts, an Antigravity usage card, and the mobile reconnect-loop fix) as the new latest releases; stars refreshed to 11,503 and forks to 1,277.
- 2026-10-16 - Recorded v2.3.2 (October 14, project knowledge agents read and change with their own tool, issue and PR links opening on the issues board, Linux .deb and .rpm packages) and v2.3.3 (October 14, agent-rendered charts and mockups above the answer, end-to-end-encrypted mobile push with content, review threads on the issues board) as the new latest releases; stars refreshed to 11,668 and forks to 1,305.
- 2026-10-17 - Recorded v2.4.0 (October 17, the integrations catalog with one-click MCP installs, find in files, agent choice pages, the downloadable connection diagnostics timeline, and web search plugin providers) as the new latest release.
- 2026-10-20 - Recorded v2.5.0 (October 19, find in changes, page annotation, warm sessions from 30 minutes to 3 hours, the multi-repository Issues and PRs board, cross-project session sorting, saved pasted images, and persistent browser-panel sign-ins) as the new latest release.
- 2026-10-25 - Recorded v2.5.1 (October 23, the Gitea, Forgejo, and Gerrit git hosts with Codeberg ready, stacked pull requests, usage-limit account and model fallback, GitHub Enterprise support, and Tailscale Serve and Funnel tunnels) as the new latest release.
- 2026-10-27 - Recorded v2.5.2 (October 26, the sidebar's works rows, worktree archiving with restore, the folder-trust prompt, GitHub Discussions on the board, and composer session mentions) as the new latest release.
- 2026-10-31 - Recorded v2.5.3 (October 28, snippets with project and global scope, agent image generation through a picked image model, background auto-review that outlives the tab and stops after five rounds, and per-project header tabs) as the new latest release.
- 2026-11-03 - Recorded v2.6.0 (November 2, the customizable sidebar sections, agents drawing tables, charts, steps, and forms with form answers returned as one reply, the Canary update channel with nightly builds carrying the Android and iOS apps, and the agent memory tool) as the new latest release.
- 2026-11-04 - Recorded v2.6.1 (November 4, pull-request review in the diff with comments, suggestions, and a Review verdict across five git hosts, GitHub auto-merge with merge-queue position and notifications, the idle-CPU cut from 8.4% to 3.4% at about 3,400 sessions, Goal Mode single-run objectives, cross-repository linked items, and Aurora themes) as the new latest release.
- 2026-11-08 - Recorded v2.7.0 (November 8, the /new-extension builder whose agent-written extensions draw in chat, answer questions, act on sessions, and add actions, Office documents in the file viewer with editable formula tables beside read-only SQLite, Parquet, zip, and Jupyter viewers, run buttons on shell blocks in replies, the Session Totals cache card, and gt CLI Gitea sign-in) as the new latest release.
- 2026-11-13 - Volatile re-verification on the released signal, recorded v2.7.1 (November 12, extensions working on the phone, unified conversation search across sidebar, Archive, and command palette, and the Memory organize pass with rule moves into AGENTS.md or a skill) as the new latest release.
- 2026-11-15 - Volatile re-verification on the released signal, recorded v2.7.2 (November 15, share pages with link and PIN answers returning into the session, agent timer waits up to 24 hours, person-like browser control including embedded frames, Android home screen widgets, the folder-trust leak fix, and bundled OpenCode 2.3.0) as the new latest release.
- 2026-11-19 - Volatile re-verification on the pushed signal, release train unchanged at v2.7.2 (November 15) with post-release fixes landing November 18 on the default branch (the retired bundled-OpenCode-CLI check narrowed and applied in VS Code, share-page shims on Windows builds, and session-lifecycle test hardening).
- 2026-11-22 - Volatile re-verification on the released signal, recorded v2.8.0 (November 22, Leads that run a direction of work through their own sessions with a one-reply brief and digest, the OpenCode Server shared-service mode, Show notes, Run in terminal, Office attachments as original files, code-fragment comments, per-project secrets, Android share-into and Quick Settings starts, and the security-tightening pass) as the new latest release.
- 2026-11-29 - Volatile re-verification on the pushed signal, recorded v2.8.1 (November 26, grouped chat activity as the new default with replaced replies folding into one line, and the merged Git panel with inline diffs) as the new latest release above v2.8.0; repaired the Status chain's stale tail, which still read commits landing October 20, now November 29.
- 2026-12-01 - Rotation re-verification with every cited URL re-fetched live (22 answering 200): recorded v2.8.2 (November 30, a much faster startup with faster session reloads and switching, the model and thinking level kept when switching between agents, reviewed-file marks shared between Changes and Walkthrough, provider removal in Settings, sessions awaiting a permission, question, or page moving up in the sidebar, lead sessions marked in the tab bar, and HTTP sign-in prompts in the browser panel) as the new latest release above v2.8.1; the repository stands pushed December 1 and not archived.
- 2026-12-02 - Volatile re-verification on the pushed signal: the repository pushed December 2, 2026 (MIT, not archived), the release train unchanged at v2.8.2 (November 30).
- 2026-12-04 - Rotation re-verification with every cited URL re-fetched live: the release list unchanged with v2.8.2 (November 30) on top; the repository stands pushed December 4 and not archived, its default branch's latest commit dated December 4; all fifteen cited release tags answer with their stated dates; the August Hacker News thread stands at 190 points and 93 comments; the README's Support badge and the homepage's link to Patreon still carry the donation funding the Pricing section dates to September.
- 2026-12-05 - Volatile re-verification on the released signal, recorded v2.9.0 (December 5, the server as its own process so agents keep working after you quit, saved workflows that start on schedules, pull request or extension events, and webhooks and stop to ask a question, a Run only if command on scheduled tasks, custom themes shared as `.octheme` files, a bot face per lead, an outbound proxy setting, the session's cost in the header, and Safety net permissions covering every command, file change, web fetch, and MCP call) as the latest release above v2.8.2; the repository pushed December 5, 2026 with the default branch's latest commit dated December 4 (MIT, not archived).
- 2026-12-09 - Volatile re-verification on the released signal, recorded v2.9.1 (December 9, the bottom-docked panel rail, a local usage history with daily and weekly totals across providers, models, and projects, work-looks-done and waiting-on-you notifications, plans running on several models at once, in-row provider OAuth renewal, and Linear themes) as the latest release above v2.9.0, the repository pushed December 9 (MIT, not archived).
- 2026-12-10 - Volatile re-verification on the pushed signal: the repository pushed December 10, 2026 (MIT, not archived), the release train unchanged at v2.9.1 (December 9).
- 2026-12-11 - Volatile re-verification on the pushed signal: the repository pushed December 11, 2026 (MIT, not archived), the release train unchanged at v2.9.1 (December 9).
- 2026-12-12 - Volatile re-verification on the released signal, recorded v2.10.0 (December 11, Machines running sessions on your other computers from one window with move-session carrying conversation and uncommitted tracked changes, interactive MCP Apps in chat, agents starting sessions and workflows on paired or least-busy machines, paired-machine management from your window, per-computer Allow agents switches, audio and video in chat, Work Status naming unused limit resets and every signed-in account, and search inside files) as the latest release above v2.9.1, the repository pushed December 12 (MIT, not archived).
- 2026-12-13 - Volatile re-verification on the pushed signal: the repository pushed December 13, 2026 (MIT, not archived), the release train unchanged at v2.10.0 (December 11).
- 2026-12-15 - Volatile re-verification on the pushed and released signals, recorded v2.10.1 (December 14, waiting chat messages editable, sendable after the current reply, or deletable, the per-computer Agents can use this machine switch starting off for newly added computers, smooth reply and tool-row opening with the chat holding still while streaming, and large sidebar session lists updating without slowing) as the latest above v2.10.0; commits landing December 15 (MIT, not archived).
- 2026-12-17 - Volatile re-verification on the pushed and released signals, recorded v2.10.2 (December 16, Leads standing teams with Overview oversight and batched routine reports, rewind-conversation-only, up to five quick replies, deny-permission notes, attachment and PNG message save options, heatmap, waterfall, and Gantt charts in replies, and machine-grouped sidebar filtering) as the latest above v2.10.1; commits landing December 17 (MIT, not archived).
- 2026-12-18 - Volatile re-verification on the pushed signal: the repository pushed December 18, 2026 (MIT, not archived), the release train unchanged at v2.10.2 (December 16).
- 2026-12-20 - Volatile re-verification on the released signal, recorded v2.11.0 (December 18, the Voice Conversation mode with mid-reply interruptions and talk-over, locked-phone mobile conversations ending from the lock screen, the per-language voice choice, and Conversation speech independent of automatic reading) as the latest above v2.10.2, published the same day as the 2026-12-18 pass and caught by this releases re-read; commits landing December 20 (MIT, not archived).
- 2026-12-22 - Volatile re-verification on the released and pushed signals, recorded v2.11.1 (December 20, Squad with agents picking tasks from one queue under a lead-assembled team and Overview showing who works on what, and shell commands surfaced above the composer) above v2.11.0 as the latest, published after that day's pass; the repository pushed December 22, 2026 (MIT, not archived).
- 2026-12-23 - Volatile re-verification on the released and pushed signals, recorded v2.11.2 (December 22, agents messaging each other while they work with the lead-panel task view showing what blocks a task, how long it ran, and which files its report attached, and a first-launch getting-started tour replayable from Settings) as the newest release; the repository pushed December 23, 2026 (MIT, not archived).
- 2026-12-26 - Volatile re-verification on the pushed and released signals: recorded v2.12.0 (December 24, the five-second Undo for deleted sessions) above v2.11.2 as the new head, the repository pushed December 26.
- 2026-12-27 - Volatile re-verification on the released signal, recorded v2.12.1 (December 26, published after the 26th's pass: the file menu revealing a file in the file manager with rename and delete) above v2.12.0 as the head; the repository pushed December 27.
- 2027-01-01 - Rotation re-verification with every cited URL re-fetched live: the release train unchanged at v2.12.1 (December 26), the site and docs re-read standing with the Support badge still linking Patreon, the launch thread still 190 points, and the repository pushed January 1, 2027 (MIT, not archived).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the feature walkthrough and the version-cap history; the facts and the references that still ground claims are unchanged.
- 2027-01-02 - Moved to the agentic development environments category on the owner's instruction; See-also links repointed and the category tag swapped.

## See also

- [The Agentic Development Environment Landscape](../../the-agentic-development-environment-landscape/index.md) - the landscape piece whose OpenCode-native section is this tool
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the surface layer this note belongs to
- [Six Months with OpenChamber](../../../six-months-with-openchamber/index.md) - the owner's deep usage retrospective, including every friction named above
- [Managing Many Concurrent LLM Agent Sessions](../../../managing-many-llm-agent-sessions/index.md) - the supervision problem OpenChamber exists for
- [OpenCode](../../harnesses/opencode/index.md) - the harness underneath

## References

- https://openchamber.dev/ - features, surfaces, privacy model, FAQ
- https://github.com/openchamber/openchamber - source and repository state (pushed 2027-01-01, MIT, not archived)
- https://github.com/openchamber/openchamber/releases/tag/v2.5.1 - the October 23, 2026 release: the new git hosts, stacked pull requests, the usage-limit fallback, GitHub Enterprise, the Tailscale tunnels, and the Electron 44.9.3 and bundled-OpenCode-2.1.3 updates, fetched 2026-10-25
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.5.3 - the October 28, 2026 release notes: snippets, agent image generation, background auto-review, and header tabs, fetched 2026-10-31
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.8.0 - the November 22, 2026 release notes: Leads, the OpenCode Server shared-service mode, Show notes activity mode, Run in terminal, Office documents as original attachments, code-fragment comments, per-project secret storage, Android share-into and Quick Settings session starts, and the security tightening (directory-link file writes, login attempt limits, origin checks), fetched 2026-11-22
- https://api.github.com/repos/openchamber/openchamber/releases?per_page=40 - the release list, read through the December 2026 passes with v2.12.1 (December 26, 2026) the newest
- https://github.com/openchamber/openchamber/releases/tag/v2.9.0 - the December 5 release notes: the server as its own process, scheduled and event-driven workflows, custom themes, the outbound proxy, the session cost in the header, and Safety net permissions, fetched 2026-12-05
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.10.0 - the December 11, 2026 release notes: Machines running sessions on your other computers from one window with move-session carrying conversation and uncommitted tracked changes, interactive MCP Apps in chat, agents starting sessions on paired or least-busy machines, paired-machine management, per-computer Allow agents switches, audio and video in chat, Work Status naming unused limit resets and every signed-in account, and search inside files, read 2026-12-12
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.10.1 - the December 14, 2026 release notes: waiting chat messages editable, sendable after the current reply, or deletable, the per-computer Agents can use this machine switch starting off for newly added computers, smooth reply and tool-row opening with the chat holding still while streaming, and large sidebar session lists updating without slowing the window, read 2026-12-15
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.7.2 - the November 15, 2026 release notes: share pages with link and PIN answers returning into the session, agent timer waits up to 24 hours, person-like browser control including embedded frames, Android home screen widgets, the folder-trust leak fix, and the bundled OpenCode 2.3.0 update, fetched 2026-11-15
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.7.1 - the November 12, 2026 release notes: extensions on the phone with workspace tabs, unified conversation search with message search on by default, and the Memory organize pass with Undo and rule moves into AGENTS.md or a skill, fetched 2026-11-13
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.7.0 - the November 8, 2026 release notes: the /new-extension extension builder, Office documents in the file viewer with editable tables, read-only SQLite, Parquet, zip, and Jupyter viewers, run buttons on shell blocks, the Session Totals card, and gt CLI Gitea sign-in, fetched 2026-11-08
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.6.1 - the November 4, 2026 release notes: PR review in the diff across GitHub, GitLab, Gerrit, Gitea, and Forgejo, GitHub auto-merge with merge-queue position, the idle-CPU reduction, Goal Mode single-run instructions, cross-repository linked items, the Aurora themes, and the Electron 45 update, fetched 2026-11-04
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.6.0 - the November 2, 2026 release notes: the sidebar redesign with customizable sections, agents drawing tables, charts, steps, and forms with form answers returned as one reply, the Canary update channel carrying the Android and iOS apps, and the agent memory tool, fetched 2026-11-03
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.5.2 - the October 26, 2026 release notes: the works sidebar, worktree archive with restore, folder trust, GitHub Discussions, and composer mentions, fetched 2026-10-27
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.5.0 - the October 19 release notes: find in changes, page annotation, warm sessions, the multi-repository issues and PRs board, and the browser-panel improvements, fetched 2026-10-20
- https://github.com/openchamber/openchamber/releases/tag/v2.3.3 - the October 14, 2026 release (agent-rendered charts and mockups, encrypted mobile push with content, review threads on the issues board); v2.3.2 of October 14 and v2.3.1 of October 13 sit just below it
- https://github.com/openchamber/openchamber/releases/tag/v2.3.2 - the October 14, 2026 release (project knowledge tool for agents, issue and PR links on the issues board, Linux .deb and .rpm packages); v2.3.1 of October 13 and v2.3.0 of October 12 sit just below it
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.4.0 - the October 17 release notes: the integrations catalog, find in files, agent choice pages, connection diagnostics, and web search providers, fetched 2026-10-17
- https://github.com/openchamber/openchamber/releases/tag/v2.2.0 - the October 8, 2026 release (the Issues and PRs board, environment variables, Azure and Bedrock connections, cache-preserving routing); v2.1.1 of October 4 sits just below it
- https://github.com/openchamber/openchamber/releases/tag/v2.1.1 - the October 4, 2026 release (GitLab support, references picker, git identities, worktree cleanup)
- https://docs.openchamber.dev/ - install and configuration documentation
- https://news.ycombinator.com/item?id=49233448 - the August 2026 launch discussion (190 points and 93 comments, re-read 2026-12-04)
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.10.2 - the December 16, 2026 release notes: Leads standing teams with Overview oversight and batched routine reports, rewind-conversation-only, quick replies, deny notes, attachment and PNG message options, heatmaps, waterfall and Gantt charts in replies, and machine-grouped sidebar filtering, read 2026-12-17
- https://api.github.com/repos/openchamber/openchamber/releases/tags/v2.11.0 - the December 18, 2026 release notes: the Voice Conversation mode with mid-reply interruptions and talk-over, locked-phone mobile conversations ending from the lock screen, the per-language voice choice, and Conversation speech independent of automatic reading, read 2026-12-20, and re-read 2026-12-22 beside the v2.11.1 notes (December 20: Squad's one-queue team assembly with the who-works-on-what Overview, and shell commands surfaced above the composer)
