---
title: Coucou
created: 2026-10-10
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, session-analytics, observability, live-observation, approvals, macos, ios, open-source]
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
It is built by Louis Raillé (the Louis-CFM account), and the contributors table now lists the `claude` account first with 734 commits against his 478, as of 2026-12-20.

## Status

**Active.**
Pushed 2026-12-31 (a side-branch push; the default branch's newest commit is 2026-12-30).
121 open issues and 370 open pull requests as of 2026-12-31.
Latest release Mac v0.11.0, published 2026-12-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Louis-CFM/coucou&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Louis-CFM/coucou&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Louis-CFM/coucou&type=date&legend=top-left" />
</picture>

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
- 2026-12-09 - Recorded brain-v0.15.8 (2026-12-08, published after the morning pass: the memory finding `claude` outside PATH, reading merged commits, saying why a Mochi failed, brain's own sessions kept out of the memory and cleaned, and Ship Log's weekly post restored), with the Open Claude button and two brain commits through 2026-12-09 waiting unreleased; Coucou Cloud re-read at $9 a month on the README; forks 1,265 to 1,266, open issues unchanged at 495.
- 2026-12-11 - Recorded the Windows and Linux 0.8.0 through 0.8.3 builds (2026-12-10, four builds one day: the Mac's window, Memory, the Mochis, and the plans; Memory › Graph and Memory › Copies; Settings › Phone laid out like the Mac's; and the Graph on every GPU, reading depth, and Claude Code's Connect) after 0.7.0 (2026-12-04), with brain 0.16.0 (2026-12-10: other AIs in the memory, brain connect, Windows) landing between them; the Mac line stays at v0.10.0; forks 1,266 to 1,270, open issues 495 to 503, the pushed date moved to 2026-12-11.
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched and live; no release after the 2026-12-10 Windows and Linux 0.8.3 builds and brain 0.16.0 with the Mac line staying at v0.10.0 and the 2026-12-11 push landing unreleased; the contributors table refreshed (Louis Raillé 463 to 475 commits against the claude account's unchanged 731, Ohualtex 57 to 59); forks 1,270 to 1,273, open issues 503 to 502.
- 2026-12-14 - Volatile re-verification: no release after the 2026-12-10 Windows and Linux 0.8.3 builds and brain 0.16.0 with the Mac line staying at v0.10.0 and one unreleased commit landing 2026-12-13 (the memory background digest no longer spending the user's Claude limit unasked); forks 1,273 to 1,280, open issues 502 to 483, the pushed date moved to 2026-12-13.
- 2026-12-15 - Volatile re-verification: no release after the 2026-12-10 Windows and Linux 0.8.3 builds and brain 0.16.0 with the Mac line staying at v0.10.0 and no default-branch commit after the 2026-12-13 memory-digest fix, the 2026-12-15 push landing off the default branch; forks 1,280 to 1,285, open issues 483 to 486, with the repository Reference line swept to the new counts.
- 2026-12-20 - Rotation re-verification: every cited URL re-fetched and live (the README's eleven-agent live row, the $9 Coucou Cloud pricing, and the hook-and-relay mechanism re-read as stated); recorded the Windows and Linux 0.8.4 builds (2026-12-15, published 15:42 and 15:45 UTC after the morning pass, riding coucou-brain 0.16.1: the Claude limit, Connect on Windows, a readable Graph) and coucou-brain 0.16.1 and 0.16.2 read from the npm registry with no tags on the releases feed after brain-v0.15.8 per the npm-without-a-GitHub-release ruling (0.16.2, 2026-12-18, restoring the numbers Mochis watching Instagram, X or YouTube read), with an Android 0.7.0 wave merged 2026-12-19 (winter theme, year recap, Mochi's room, agent picker, memory search) carrying no android-v0.7.0 tag yet; the contributors table refreshed (the claude account 731 to 734 against Louis Raillé's 475 to 478, Rhytam23 51 to 55); forks 1,285 to 1,282, open issues 486 to 483.
- 2026-12-25 - Volatile re-verification: no release after Mac v0.10.0, the Windows and Linux 0.8.4 builds, and brain 0.16.2 on npm with the Botan-on-iPhone onboarding wave landing unreleased through 2026-12-22 (a real first launch with Allowed in Botan's corner, the demo bar above the tabs, and iPhone approvals reaching the Mac again with replies read by name, an Allow landing in 2 s even right after a launch); forks 1,282 to 1,281, open issues and pull requests 483 to 485 on the repos endpoint with the issues-only search reading 118 beside 367 open pull requests (the split recorded with both endpoints named per the count ruling), the pushed date moved to 2026-12-22.
- 2026-12-28 - Recorded the Android 0.7.1 and 0.7.2 builds (both 2026-12-27, tagged 17:36 and 18:38 UTC with no 0.7.0 tag, the notes pairing-flow only), shipping the 0.7.0 wave the 12-20 bullet carried unreleased (winter theme, year recap, Mochi's room, agent picker, memory search) with the year recap hidden until the year holds 3 days of data; brain 0.16.3 and 0.16.4 read from the npm registry per the npm-without-a-GitHub-release ruling (both 2026-12-25, 0.16.4 the team lead that runs after its team) beside the brain 0.16.4 commit landing 2026-12-25; the Status and scrutiny Android lines moved to the released wording per the pending-release ruling, with forks unchanged at 1,281 and open issues and pull requests unchanged at 485 on the repos endpoint (the issues-only search reading 118 beside 367 open pull requests re-verified) and the pushed date moved to 2026-12-27.
- 2026-12-30 - Recorded Mac v0.11.0 (2026-12-29, published 13:29 UTC after the morning pass: AirDrop from the notch with a dedicated disc and an AirDrop button on dropped files, several files taken per drop with the notch counting them, iPhone approvals reaching the Mac in about 2 s by reading only what changed in iCloud, Android-phone chat, task starts, memory search, and outfit switches riding the GitHub build off by default, a Yandex Music pill reading Now Playing, and the recap's blind taps replaced by one See-what's-waiting button whose stale items self-clear hourly through brain 0.15.10) after v0.10.0, with brain at 0.16.4 on npm beside the 0.16.2 the 12-25 pass recorded; the Status's Mac-line head moved from v0.10.0 to v0.11.0; forks 1,281 to 1,284, open issues 118 to 121 through the issues-only search with open pull requests unchanged at 367 (the repos endpoint's 488 agreeing), the pushed date moved to 2026-12-29.
- 2026-12-31 - Volatile re-verification: no release after Mac v0.11.0 and no default-branch commit after 2026-12-30, the 2026-12-31 push landing outside the default branch; open issues unchanged at 121 through the issues-only search with open pull requests 367 to 370 (the repos endpoint's 491 agreeing), forks 1,284 to 1,285, the pushed date moved to 2026-12-31.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Claude Code Agent Monitor](../claude-code-agent-monitor/index.md) - the live control room this note joins as the mobile approval counterpart
- [agents-observe](../agents-observe/index.md) - the lighter hook-fed live view
- [Token Monitor](../token-monitor/index.md) - the usage-widget neighbor for limits without the character
- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins
- [claude-mem](../../memory/claude-mem/index.md) - the session-derived memory plugin whose read-back-at-session-start pattern the 0.7.0 Memory section joins

## References

- https://github.com/Louis-CFM/coucou/releases/tag/v0.9.0 - the release that introduced Coucou Cloud at $9 a month on your own Anthropic key, paid on Stripe (fetched 2026-12-05)
- https://api.github.com/repos/Louis-CFM/coucou - the repository, MIT license, created 2026-09-27, the dated 5,119-star baseline behind the caution, and the issue and PR counts cited in Status (121 issues, 370 pull requests as of 2026-12-31)
- https://raw.githubusercontent.com/Louis-CFM/coucou/main/README.md - the agents table, hook and plugin mechanisms, CloudKit sync and relay design, privacy statements, the Memory and Mochis sections, and the versions table (re-fetched 2026-11-29)
- https://api.github.com/repos/Louis-CFM/coucou/releases - the release feed behind the last-release fact (Mac v0.11.0, 2026-12-29) and the platform build lines
- https://registry.npmjs.org/coucou-brain - the coucou-brain npm package behind the Memory mechanism
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/v0.7.0 - the Mac 0.7.0 release note: Memory (the coucou-brain install and brain index, the Claude.ai export import, the MCP server), Mochis and their write-only limits, the GitHub-build qualifiers, and the Mac-only scope (fetched 2026-11-29)
- https://www.ac0.ai/en/field-notes/coucou-mochi-mac-notch-ai-agent-watcher - the third-party field note (2026-10-02, updated 2026-11-01) that restates the pitch and links the repository without testing it (fetched 2026-11-29)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/v0.6.1 - the Mac 0.6.1 release note: the ProMotion frame-rate fix, the Botan founders list, the crash fixes, and the security-hygiene item (fetched 2026-11-21)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/v0.6.0 - the Mac 0.6.0 release note: the shipped 0.6 wave, the Android-Mac pairing, and the fix list (fetched 2026-11-12)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/windows-v0.6.0 - the Windows 0.6.0 build note: the unsigned installer and the SmartScreen warning (fetched 2026-11-24)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/linux-v0.6.0 - the Linux 0.6.0 build note: AppImage, deb, and rpm packages, the layer-shell requirement (fetched 2026-11-24)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/android-v0.6.0 - the Android 0.6.0 build note: the pairing flow against Coucou 0.4.0 or later for Windows or Linux (fetched 2026-11-24)
- https://api.github.com/repos/Louis-CFM/coucou/releases/tags/v0.4.0 - the Mac 0.4.0 release note: the Dock window, Flow dictation, Parakeet, and the notetaker
- https://api.github.com/repos/Louis-CFM/coucou/contributors - the claude 734, Louis-CFM 478, Ohualtex 59, and Rhytam23 55 commit split behind the machine-written caution (re-fetched 2026-12-20; the caution keeps its dated 2026-11-29 figures)
- https://louis-cfm.github.io/coucou/ - the homepage grounding the product summary, downloads, and the 0.3 voice announcement (re-fetched 2026-11-29 and 2026-12-05 for the Plans section, Free at $0 for good and Coucou Cloud at $9 a month)
- https://github.com/Louis-CFM/coucou/releases/tag/android-v0.5.0 - the Android 0.5.0 release note: the pairing flow against Coucou 0.4.0 or later for Windows or Linux and the SHA-256 check (fetched 2026-11-14)
- https://hn.algolia.com/api/v1/search?query=coucou%20notch&tags=story - zero hits, the empty independent footprint this note states (re-run 2026-11-29, as was a coucou story search whose seven hits are unrelated)
