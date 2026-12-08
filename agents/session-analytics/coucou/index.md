---
title: Coucou
created: 2026-10-10
updated: 2026-12-08
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, session-analytics, observability, live-observation, approvals, macos, ios, open-source]
readability: 3
audience_notes: >
  Engineers running coding agents who want permission requests and session state to follow them
  away from the terminal, and anyone comparing live observation mechanisms.
  Assumes you know what a Claude Code hook is.
---

Coucou is an MIT-licensed Mac notch companion (a top-edge island on Windows and Linux) with an iPhone app beside it, watching coding-agent sessions live across Claude Code, Codex, Cursor, Gemini CLI, Antigravity, Copilot CLI, Muse Code, OpenCode, Amp, Hermes, and Claude Desktop, and letting you answer permission requests from the notch or the Lock Screen.

**Coucou moves the approval surface off the terminal entirely: hooks render the request in the notch, your tap answers the hook, and the same session follows you onto a locked phone through your own iCloud.**

## What it is

A native Swift 6 and SwiftUI macOS app with zero third-party dependencies (Windows and Linux ride a Tauri 2 build), fronted by Mochi, a character that pops out of the notch, waves, and jumps when a session finishes.
Since Mac v0.4.0 (2026-10-15) it is also a windowed Dock app: Flow hold-a-key dictation with an optional offline Parakeet model on Apple silicon, call recording with a speaker-split transcript and summary, and one window gathering the notch settings, all free and open source.
The mechanism is hook-and-relay: an `nb-hook` script receives Claude Code hook events over a Unix socket, waits for your click on the Allow, Deny, or Always card, then answers the hook, and if Coucou is not running the hook exits immediately so Claude Code is never blocked.
Coverage beyond Claude Code comes through hooks (Gemini CLI, Antigravity), `--agent` flags (Codex, Copilot CLI, Muse Code, any agent), and plugins installed into OpenCode, Amp, and Hermes config directories; any agent can tag a hook payload `coucou_agent` for its own pill.
The iPhone app (iOS 18, TestFlight) reads sessions, turns, and service state from a private CloudKit zone in your iCloud with sensitive fields encrypted under your iCloud keys, and writes back decisions the Mac only applies when they match the exact pending request, Face ID required on every Allow; Live Activities update through APNs pushes from a stateless Cloudflare Worker relay that sees only the agent's name and state.
A companion Android app (Android 11 or later), built by Rhytam Biswas as the project's first outside contribution, pairs over your local network with Coucou for Windows or Linux and, since Mac v0.6.0 (2026-11-11), with the Mac itself, answers approvals with a fingerprint, and the link is off by default with a pairing code that re-pairing replaces.
Around that core sit service pills (GitHub, Stripe, Vercel, n8n, Notion, Resend, Cal.com), chat with Claude, Gemini, OpenAI, or local Ollama and LM Studio models, plan-usage pills for Claude and Codex limits, a weekly recap image, and voice control through an "OK Coucou" command.
Since Mac v0.7.0 (2026-11-29) a Memory section (macOS GitHub build, optional) indexes your Claude Code sessions and imported Claude.ai conversations on your Mac through a separate `coucou-brain` npm package (`brain index`), with search, a project graph, Patterns that turn the tasks you keep asking into skills, and a usage view; Claude Code reads it back at the start of a session and through an MCP server, receiving only what relates to what you ask, with secrets masked.
Mochis, in the same release, are small scheduled agents that work from that memory (a morning brief of what moved on your projects, a draft reply when a mail arrives, or any task you write); a Mochi can only write (no tools, no files, no internet), runs on your Claude subscription through Claude Code or on an Anthropic API key kept in the Keychain within a daily number of runs you set, and never sends anything without your click.
It is built by Louis Raillé (the Louis-CFM account), and the contributors table now lists the `claude` account first with 731 commits against his 463, as of 2026-12-05.

## Status

In its tenth week and shipping hard: created 2026-09-27 with v0.1.0 the same day, with the Mac release line moving to v0.10.0 on 2026-12-04 (GitHub build: Mochi teams with a lead, where a Team Lead reads what its Mochis did, what waits for your click, and the team's pull requests, issues, and CI, sends up to four of them with a precise ask, and writes one report, with only the lead speaking once it is on; Mochis reporting on Telegram and WhatsApp; a PR Triage Mochi that reads the pull request queue against the repository's CLAUDE.md and proposes at most 15 closings, each on your click; a four-step Mochi maker with export to and import from a .mochis.json file; and a status board of what each Mochi got done) after v0.9.1 on 2026-12-01 (every ready-made Mochi running in Coucou Cloud on GitHub builds: Issue Triage, Night Shift, CI Fixer, Deps and Security, Ship Log, Release Prep, and Prod Watch checking sites every 15 minutes with no AI, while what a Mochi made still waits for your click) after v0.9.0 the same day (a brand-new first launch that walks through plugging agents in) and v0.8.0 on 2026-11-29 (nine ready-made Mochis for your repositories, GitHub build, among them Night Shift on issues labelled `mochi`, CI Fixer, and PR Reviewer) after v0.7.0 on 2026-11-29 (Memory and Mochis, described under What it is, GitHub build only) after v0.6.2 on 2026-11-24 (Mochi's room, a GitHub-build page of the Coucou window where every object is live data: Mochi at the bed, the desk, or the door with approvals answered there, your CI and Vercel deploys as the window's weather, Stripe, GitHub, Vercel, n8n, and Cal.com as the wall frames, and the clock as time coded today, off by default), on top of the v0.6.0 line of 2026-11-11 (the pending 0.6 wave shipped: starting a Claude Code session from the notch and dropping a file onto a session, a whole-screen screenshot onto the clipboard, Antigravity command approvals from the notch as an opt-in, the Coucoudoro work-and-rest timer, Flow hands-free on a short press, and Flow running on your own Claude plan, plus the Android phone link now pairing with the Mac, review prompts, and a fix wave), after v0.5.8 on 2026-10-31 (community fixes for the approval-behind-a-question flow, waiting questions, Mochi visibility, and duplicate dropped files) after v0.5.7 the same day (Mail in the notch: search across every Apple Mail inbox, an auto-sort section with VIP and banned-word rules and an undo journal, AI chat over your 40 newest messages with a test-first send gate, settings search, and a corner position for Mochi), after v0.5.4, v0.5.5, and v0.5.6 on 2026-10-29 (hook-server reliability and hook-safety fixes; chat answered by your own Claude Code with no API key; chat through the official terminal tools of your own AI subscriptions, Claude, Gemini and Antigravity, Codex, Cursor CLI, and Copilot CLI), after v0.5.3 on 2026-10-22 and v0.5.2 on 2026-10-20 (in-notch update offers verified against the Developer ID signature, a Homebrew cask, Claude Code plan-approval cards offering the terminal's own Auto, Manual, or Change plan choices, and fourteen languages), after v0.5.0 and v0.5.1 on 2026-10-18 (WhatsApp in the notch, behind it a one-click install of the GOWA gateway checked against its published SHA-256), after v0.4.0 on 2026-10-15 (the windowed app with dictation and call recording), Windows and Linux at 0.7.0 since 2026-12-04 (Mochi at the top of your screen, the Windows installer still unsigned, a note with no feature list beyond its title), and Coucou for Android at 0.6.0 since 2026-11-21 (again a pairing-flow release note with no feature list, this one pairing against Coucou 0.4.0 or later for Windows or Linux), then Mac v0.6.1 on 2026-11-19 (Mochi drawn at 60 fps while the island is open and 30 folded on ProMotion Macs instead of 120, ending a 35 to 60 percent CPU cost, the Botan founders list linking Mochi's planned move off the notch onto a device that snaps onto the back of an iPhone, crash fixes for speech permission and Flow on macOS 27, Flow pasting dictation as heard when the rewrite model refuses, Hermes approvals working for shell-script installs, and a terminal fallback when VS Code is absent), as of 2026-12-05.
Two commits landed on 2026-12-08 after v0.10.0 and wait unreleased: the brain finds `claude` outside PATH, reads merged commits, and says why a Mochi failed, and the Open Claude button opens the active Claude Code session.
5,119 stars (the dated baseline) and 1,265 forks, 495 open issues, MIT.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Louis-CFM/coucou&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Louis-CFM/coucou&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Louis-CFM/coucou&type=date&legend=top-left" />
</picture>

**The adoption curve outruns the scrutiny: no Hacker News thread, no hands-on third-party review, and no Reddit trace surfaced in this run's searches, so the vetting so far is the README against the commits.**
The one third-party write-up found is a two-minute newsletter field note (AC0.AI, 2026-10-02, updated 2026-11-01) that restates the README's pitch and links the repository, beside a maker-posted Instagram reel of 2026-10-10 that drew 11,524 likes; neither tests the hook or the phone path.
Windows and Linux moved to 0.7.0 on 2026-12-04 (Mochi at the top of your screen on each), so Mochis are no longer Mac-only, while the v0.8.0 to v0.10.0 releases (ready-made Mochis, Coucou Cloud, teams with a lead, Telegram and WhatsApp) have no Windows, Linux, or Android build and Android stays at 0.6.0 since 2026-11-21, as of 2026-12-05.
No substantive feature remained unreleased as of 2026-11-21: the pending 0.6 wave merged 2026-11-06 shipped in v0.6.0, which also carried the Android link to the Mac and outside contributors' timer, hands-free, and plan-flow merges, while the security-hardening merges of 2026-11-19 (Android pairing verification, Windows pipe and relay hardening) split: by commit order the Windows pipe and relay hardening should ride the Windows 0.7.0 build of 2026-12-04, whose note lists no features, while Android pairing verification still awaits the next Android build.

## Strengths

- **The broadest live coverage in this category: eleven named agents plus a generic flag, against the two or three every other live view watches.**
- The approval loop is safe by construction: the Mac applies only a decision matching the pending request, and Face ID gates every Allow from the phone.
- The phone companion is native (Live Activities, Dynamic Island, Lock Screen actions, Siri, widgets), not a web page in a shell.
- Local-first defaults: no telemetry, no account, keys in the system keychain, sync through your private iCloud database.
- A dated, fast release train with a changelog you can audit release by release.

## Cautions

- **Zero independent footprint at 5.1k stars is the caution: two-plus weeks of stars with no thread and no review is distribution, not verification.**
- The 0.x line moves so fast that documented behavior can change within days, and first-run setup modifies `~/.claude/settings.json` (backed up with a diff shown first, but still an agent-config mutation).
- The Windows installer is unsigned and trips SmartScreen, and the future App Store build will drop the plan-usage, Apple Music, and window-attach features.
- Feature gravity pulls away from analytics: the wardrobe, music, Stripe, WhatsApp, Mail (inbox search, auto-sort rules, and AI chat over your newest messages), voice, dictation, and call recording make it a personal companion that watches agents, not an audit tool, and there is no token-cost accounting anywhere, while the 0.6.1 Botan founders list points at hardware, Mochi leaving the notch for a device that snaps onto the back of an iPhone.
- **The 0.7.0 Memory and Mochis push the tool past session analytics into session memory and scheduled mini-agents**: a local index of your Claude Code sessions and Claude conversations that Claude Code reads back, and write-only agents that run on your plan, so the thing watching your agents now also keeps and acts on what they did, the claude-mem move reached from a notch companion.
- The commit history is majority machine-written: the `claude` account leads the contributors table at 695 commits against the maintainer's 353, as of 2026-11-29, and the first outside contributions are the Android app and its phone link (Rhytam Biswas, 51 commits) and a community fix wave (Ohualtex, 57).

- Coucou Cloud is a paid tier since v0.9.0 (2026-12-01): $9 a month on top of the Anthropic spend your Mochis make on your own key, with that key held encrypted by the cloud host behind a GitHub sign-in and the subscription paid on Stripe, so the free path is Mochis that run only while your Mac is open.

## Pricing

The apps are free and open source under MIT, and the site's Free plan is $0 for good: everything on your Mac (the notch, your agents, Flow, Memory, and the Mochis) runs on the Claude subscription you already have.
Coucou Cloud costs $9 a month as of 2026-12-08 (README re-read), introduced with v0.9.0 on 2026-12-01 (GitHub build): up to 9 Mochis keep working while your Mac sleeps, the AI on your own Anthropic key, so you pay Anthropic directly and Coucou adds nothing on top.
v0.10.0 (2026-12-04) put the plans in the app: the website's Open the plans button opens the Plans page of Coucou 0.10 or later on your Mac (GitHub build).
App Store versions for Mac and iPhone are announced but not published as of 2026-11-29 (the README still says the links will appear once Apple publishes them, and its sandboxed App Store build keeps agents other than Claude Code, Cursor, and Claude Desktop, the plan-usage pills, and the subscription chat in the GitHub build).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-01 | Coucou Cloud | introduced at USD 9 a month (up to 9 Mochis on your own Anthropic key), beside the Free plan at USD 0 | https://github.com/Louis-CFM/coucou/releases/tag/v0.9.0 |

## Compared to

- [Claude Code Agent Monitor](../claude-code-agent-monitor/index.md): the local control room that also launches and resumes agents; Coucou covers far more agents but watches and answers rather than driving runs.
- [agents-observe](../agents-observe/index.md): the lighter hook-fed dashboard for Claude Code and Codex; Coucou adds approvals, service pills, and the phone.
- [Token Monitor](../token-monitor/index.md): the always-on usage widget; Coucou shows plan-limit pills instead of token accounting.

## Bottom line

**Recommended for Mac users of Claude Code or Codex who want permission requests answered from the notch or a locked iPhone, and who accept a weeks-old 0.x dependency that rewrites its own docs weekly.**
Not for token-cost audits (ccusage and agentsview stay the tools for that), and not for Windows-first users unwilling to run an unsigned installer today.

## Changes

- 2026-10-10 - Created from the category entrant scan, admitted on its eleven-agent live coverage and notch-and-Lock-Screen approval mechanism with the empty independent footprint recorded.
- 2026-10-13 - Recorded Coucou for Android 0.1.0 (Rhytam Biswas, Android 11 or later, pairing over the local network with the Windows and Linux apps) and the v0.4.0 Windows and Linux builds that carry the phone link, while the Mac release line stays at v0.3.0; repository counts refreshed (4,736 to 4,993 stars, 785 to 838 forks, 252 to 314 open issues).
- 2026-10-13 - Recorded Coucou for Android 0.2.0 (2026-10-13, two days after 0.1.0, with the release note describing the same pairing flow and no feature list); repository counts refreshed (4,993 to 5,119 stars, 838 to 853 forks, 314 to 321 open issues), and the thin-footprint caution's star figure moved with them.
- 2026-10-16 - Recorded Mac v0.4.0 (2026-10-15): Coucou became a windowed Dock app with Flow hold-a-key dictation, an optional offline Parakeet model on Apple silicon, and call recording with a speaker-split transcript, signed and notarized; Windows and Linux moved to v0.5.0 the same day (still unsigned), and the feature-gravity caution gained the dictation and call-recording evidence.
- 2026-10-19 - Recorded the Mac v0.5.0 and v0.5.1 releases (both 2026-10-18): WhatsApp in the notch with a one-click install of the GOWA gateway verified against its published SHA-256, Mochi reacting to Mac state, a screen capture for Claude, and dictation that writes prompts or translates; the feature-gravity caution gained WhatsApp.
- 2026-10-21 - Recorded the Mac v0.5.2 release (2026-10-20): in-notch update offers that download from GitHub and verify the Developer ID signature before swapping the app, a Homebrew cask, Claude Code plan-approval cards offering Auto, Manual, or Change plan, fourteen languages, and community fixes; Windows and Linux moved to v0.5.1 the same day, the installer still unsigned; repository counts refreshed (forks 853 to 961, open issues 321 to 420).
- 2026-10-25 - Recorded the Windows and Linux 0.5.3 builds (2026-10-23, now matching the Mac line's version number) and Coucou for Android 0.3.0 (2026-10-22, a pairing-flow release with no feature list); repository counts refreshed (forks 961 to 1,029, open issues 420 to 486).

- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).

- 2026-10-31 - Recorded the Mac v0.5.4, v0.5.5, and v0.5.6 releases (all 2026-10-29: hook-server reliability and hook-safety fixes, chat on your Claude plan through your own Claude Code with no API key, and chat through the official terminal tools of your own subscriptions) and v0.5.7 plus v0.5.8 (both 2026-10-31: Mail in the notch with search, auto-sort rules, and gated AI chat over your mail, settings search, a corner position, then community fixes); the Windows and Linux builds moved to 0.5.8 the same day, still unsigned; the feature-gravity caution gained Mail, and repository counts refreshed (forks 1,029 to 1,117, open issues 486 to 469).

- 2026-11-01 - Volatile re-verification: no release after v0.5.8 with unreleased Windows and Linux merges landing 2026-10-31 (Claude API model discovery with the saved choice kept, and Flow edits and history surviving a failed save, the platform path's first merges from outside contributor lazarevtill) plus iPhone App Store iteration fixes; repository counts refreshed (forks 1,117 to 1,125, open issues 469 to 478).
- 2026-11-07 - Recorded the Windows and Linux 0.5.9 builds and Coucou for Android 0.4.0 (both 2026-11-03, pairing-flow releases with no feature list), and the pending 0.6 wave merged 2026-11-06 (Windows and Linux session start and file drop from the island, Antigravity approvals ported, sixteen Mac languages, the Coucoudoro timer, and two more wake-word languages); repository counts refreshed (forks 1,125 to 1,151, open issues 478 to 456).
- 2026-11-12 - Recorded Mac v0.6.0 (2026-11-11), shipping the pending 0.6 wave (session start and file drop from the notch, whole-screen screenshot, opt-in Antigravity command approvals, the Coucoudoro timer, hands-free Flow, Flow on your own Claude plan) and adding the Android phone link to the Mac beside Windows and Linux; repository counts refreshed (forks 1,151 to 1,174, open issues 456 to 460), and the pushed date moved to 2026-11-11.
- 2026-11-14 - Recorded Coucou for Android 0.5.0 (2026-11-13, another pairing-flow release note with no feature list, pairing against Coucou 0.4.0 or later for Windows or Linux) beside the unreleased Windows and Linux relay-settings merge landing 2026-11-12; repository counts refreshed (forks 1,174 to 1,181, open issues 460 to 451), and the pushed date moved to 2026-11-13.
- 2026-11-21 - Recorded Mac v0.6.1 (2026-11-19): Mochi drawn at 60 fps open and 30 folded on ProMotion screens (ending a 35 to 60 percent CPU cost), the Botan founders list (Mochi leaving the notch for an iPhone-back device), speech-permission and macOS 27 Flow crash fixes, Flow pasting dictation as heard, shell-script Hermes approvals, a terminal fallback without VS Code, and clipboard-concealment hygiene, with the Android pairing-verification and Windows pipe-and-relay hardening merges awaiting their platform builds; repository counts refreshed (forks 1,181 to 1,220, open issues 451 to 453), and the pushed date moved to 2026-11-20.
- 2026-11-24 - Recorded the platform builds windows-v0.6.0, linux-v0.6.0, and android-v0.6.0 (2026-11-21), moving Windows, Linux, and Android off 0.5.9 and 0.5.0 (the Windows installer still unsigned, the notes limited to install and pairing steps); rotation re-verification with every cited URL re-fetched live, repository counts refreshed (forks 1,220 to 1,227, open issues 453 to 464), and the pushed date moved to 2026-11-23.
- 2026-11-29 - Recorded Mac v0.6.2 (2026-11-24, Mochi's room, an opt-in page where every object is live data with approvals at the door) and Mac v0.7.0 (2026-11-29, Memory and Mochis: a local index of Claude Code sessions and imported Claude conversations through the separate coucou-brain package that Claude Code reads back at session start and through an MCP server, and write-only scheduled mini-agents that run on your own Claude plan), both macOS GitHub-build features with no Windows, Linux, or Android build since 2026-11-21; a new Caution names the pull from session analytics into session memory and scheduled agents, the maintainer Caution moved to the contributors split (the claude account at 695 commits against the maintainer's 353, with two outside contributors), the scrutiny paragraph gained the AC0.AI field note and the maker's Instagram reel as the only coverage found, and the Pricing date moved; rotation re-verification with every cited URL re-fetched live, repository counts refreshed (forks 1,227 to 1,242, open issues 464 to 478), and the pushed date moved to 2026-11-29.
- 2026-12-03 - Recorded Mac v0.8.0 (2026-11-29, nine ready-made Mochis for your repositories), v0.9.0 (2026-12-01, a brand-new first launch), and v0.9.1 (2026-12-01, every ready-made Mochi running in Coucou Cloud with Prod Watch checking sites every 15 minutes and no AI); forks 1,242 to 1,256, open issues 478 to 491, and the contributors table refreshed (the `claude` account at 731 commits against Louis Raillé's 423).
- 2026-12-05 - Recorded Mac v0.10.0 (2026-12-04: Mochi teams with a lead that reads the team's pull requests, issues, and CI and writes one report, Mochis on Telegram and WhatsApp, a PR Triage Mochi, a four-step Mochi maker with export and import, a status board, and the plans in the app) and the Windows and Linux 0.7.0 builds (2026-12-04, Mochi at the top of your screen, the Windows installer still unsigned); corrected the Pricing section, which said no paid tier although Coucou Cloud has cost $9 a month since v0.9.0 (2026-12-01), seeding the Price history table and moving the Cautions and the matrix Pricing cell the same run; forks 1,256 to 1,263, open issues 491 to 483, and the contributors table refreshed (the `claude` account at 731 commits against Louis Raillé's 463).
- 2026-12-08 - Volatile re-verification: no release after v0.10.0 with two commits landing unreleased on 2026-12-08 (the brain finding `claude` outside PATH, reading merged commits, and saying why a Mochi failed; the Open Claude button opening the active Claude Code session); Coucou Cloud re-read at $9 a month on the README; forks at 1,265 and open issues at 495.

## See also

- [Claude Code Agent Monitor](../claude-code-agent-monitor/index.md) - the live control room this note joins as the mobile approval counterpart
- [agents-observe](../agents-observe/index.md) - the lighter hook-fed live view
- [Token Monitor](../token-monitor/index.md) - the usage-widget neighbor for limits without the character
- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [claude-mem](../../memory/claude-mem/index.md) - the session-derived memory plugin whose read-back-at-session-start pattern the 0.7.0 Memory section joins

## References

- https://github.com/Louis-CFM/coucou/releases/tag/v0.9.0 - the release that introduced Coucou Cloud at $9 a month on your own Anthropic key, paid on Stripe (fetched 2026-12-05)
- https://api.github.com/repos/Louis-CFM/coucou - 5,119 stars (the dated baseline, never refreshed), 1,242 forks, 478 open issues, MIT license, created 2026-09-27, counts as of 2026-11-29
- https://raw.githubusercontent.com/Louis-CFM/coucou/main/README.md - the agents table, hook and plugin mechanisms, CloudKit sync and relay design, privacy statements, the Memory and Mochis sections, and the versions table (re-fetched 2026-11-29)
- https://api.github.com/repos/Louis-CFM/coucou/releases - the Mac line v0.1.0 (2026-09-27) through v0.6.2 (2026-11-24) and v0.7.0 (2026-11-29), the Windows and Linux builds through windows-v0.6.0 and linux-v0.6.0 (2026-11-21), and android-v0.1.0 (2026-10-11) through android-v0.6.0 (2026-11-21) (re-fetched 2026-11-29)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/v0.7.0 - the Mac 0.7.0 release note: Memory (the coucou-brain install and brain index, the Claude.ai export import, the MCP server), Mochis and their write-only limits, the GitHub-build qualifiers, and the Mac-only scope (fetched 2026-11-29)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/v0.6.2 - the Mac 0.6.2 release note: Mochi's room and its live-data objects, off by default (fetched 2026-11-29)
- https://www.ac0.ai/en/field-notes/coucou-mochi-mac-notch-ai-agent-watcher - the third-party field note (2026-10-02, updated 2026-11-01) that restates the pitch and links the repository without testing it (fetched 2026-11-29)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/v0.6.1 - the Mac 0.6.1 release note: the ProMotion frame-rate fix, the Botan founders list, the crash fixes, and the security-hygiene item (fetched 2026-11-21)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/v0.6.0 - the Mac 0.6.0 release note: the shipped 0.6 wave, the Android-Mac pairing, and the fix list (fetched 2026-11-12)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/windows-v0.6.0 - the Windows 0.6.0 build note: the unsigned installer and the SmartScreen warning (fetched 2026-11-24)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/linux-v0.6.0 - the Linux 0.6.0 build note: AppImage, deb, and rpm packages, the layer-shell requirement (fetched 2026-11-24)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/android-v0.6.0 - the Android 0.6.0 build note: the pairing flow against Coucou 0.4.0 or later for Windows or Linux (fetched 2026-11-24)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/v0.4.0 - the Mac 0.4.0 release note: the Dock window, Flow dictation, Parakeet, and the notetaker
- https://api.github.com/repos/Louis-CFM/coucou/contributors - the claude 695, Louis-CFM 353, Ohualtex 57, and Rhytam23 51 commit split behind the machine-written caution (fetched 2026-11-29)
- https://louis-cfm.github.io/coucou/ - the homepage grounding the product summary, downloads, and the 0.3 voice announcement (re-fetched 2026-11-29 and 2026-12-05 for the Plans section, Free at $0 for good and Coucou Cloud at $9 a month)
- https://github.com/Louis-CFM/coucou/releases/tag/android-v0.2.0 - the Android 0.2.0 release note: download, pairing steps, and checksum verification (fetched 2026-10-13)
- https://github.com/Louis-CFM/coucou/releases/tag/android-v0.5.0 - the Android 0.5.0 release note: the pairing flow against Coucou 0.4.0 or later for Windows or Linux and the SHA-256 check (fetched 2026-11-14)
- https://github.com/Louis-CFM/coucou/releases/tag/android-v0.1.0 - the Android 0.1.0 release, its pairing steps, and the Windows-or-Linux requirement (fetched 2026-10-13)
- https://github.com/Louis-CFM/coucou/releases/tag/windows-v0.4.0 - the Windows 0.4.0 build note, still unsigned with the SmartScreen warning (fetched 2026-10-13)
- https://hn.algolia.com/api/v1/search?query=coucou%20notch&tags=story - zero hits, the empty independent footprint this note states (re-run 2026-11-29, as was a coucou story search whose seven hits are unrelated)
