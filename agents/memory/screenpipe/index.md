---
title: Screenpipe
created: 2026-10-08
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, screen-capture, timeline, mcp, source-available]
readability: 3
audience_notes: >
  Engineers who want coding or personal agents grounded in what they actually did on their
  machine, and who need to weigh a capture-everything memory layer against the conventions.
  Assumes you know what MCP is.
---

Screenpipe is a source-available local capture engine (YC S26) that continuously records a computer's screen, audio, and meetings into a searchable local timeline that agents query over MCP and a localhost API.

**Its bet is that the richest memory an agent can have is the recording of what you did, and its risk is the same bet at maximum scale: it captures everything, all the time.**

## What it is

A Rust engine with a Tauri desktop app and a CLI (`npx screenpipe record`) from Negentropy Labs, Inc. (founder Louis Beaumont).
Capture is event-driven: a screenshot is paired with the OS accessibility tree when something changes, falling back to OCR, while system and microphone audio are transcribed locally with Whisper.
Everything lands in a local SQLite store with FTS5 search, a REST API on localhost:3030, and an MCP server (`npx screenpipe-mcp`) that Claude Desktop, Cursor, and coding agents query.
Pipes are scheduled AI agents defined as markdown files, with YAML frontmatter permissions (allowed apps, windows, content types, time ranges) enforced in three deterministic layers rather than by prompting.
`npx screenpipe setup` wires skills and MCP into Claude Code, Codex, Gemini CLI, Cursor, and OpenCode.
The README has led with workflow discovery and off-platform automation since its 2026-11-17 reframe (pull request #7972): screenpipe maps a repeated workflow from a few observed runs (trigger, steps, decisions, exceptions, and links back to the source captures), you review it, and the reviewed workflow runs in any harness (Screenpipe Cloud, Zapier, n8n, Claude Code, Codex, or your own agent) over MCP, the REST API, the SDK, or a pipe, so the capture timeline is now also the evidence base for automating the work it recorded (as of 2026-12-07).

## Status

**Active.**
Pushed 2026-12-31 (GitHub API), with PRs still landing, the latest #8294 (2026-12-31).
Latest release app-v2.7.230, published 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=screenpipe/screenpipe&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=screenpipe/screenpipe&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=screenpipe/screenpipe&type=date&legend=top-left" />
</picture>

## Strengths

- The timeline answers the questions session logs cannot: what did I see, say, and do outside the terminal.
- Event-driven accessibility-tree capture keeps CPU and storage bounded compared with naive frame recording, per its own resource estimates.
- Per-pipe YAML data permissions enforced at the server and agent layers are the most concrete agent-data-governance story in this category.
- Distribution is already in place: MCP, REST, SDK, skills, and desktop installers across macOS, Windows, and Linux.

## Cautions

- **Source-available is not open source**: the Screenpipe Commercial License permits personal and non-commercial use free, gives organizations a 7-day evaluation, and requires a paid license for commercial use, so 21.9k stars do not mean free to deploy.
- Telemetry is on by default (PostHog analytics and Sentry), and local capture does not mean zero network traffic; the README's own FAQ itemizes what leaves the device.
- Capture-everything is this category's known failure mode at its maximum: screen, audio, and keystrokes concentrate more sensitive data than any other member here.
- The production app's full history and sync sit behind paid tiers, and the 2024 business-model skepticism in its own community was never fully answered.

## Pricing

Free: $0, one device, capture, search, and sharing context with AI tools.
Basic (the pricing page labels the plan Personal as of 2026-12-07): $21/month ($250/year billed annually), full searchable history and unlimited scheduled workflows.
From app-v2.7.190 (2026-12-02) Basic desktop recording pauses for the sixth and later eligible Basic accounts on one work email domain until they move to Business; existing recordings stay.
Business: $42/seat/month ($500/seat/year), personal device sync and managed seats, shared context across teammates not included.
Enterprise: custom, scoped per deployment.
An academic discount of 50 percent off the first month applies, as of 2026-12-05.
Source builds follow the commercial license: personal, non-profit, and educational use free, organizational evaluation 7 days.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-08 | Free, Basic, Business, Enterprise | Baseline: Free $0 (one device), Basic $21/mo ($250/yr), Business $42/seat/mo ($500/seat/yr), Enterprise custom; source builds free for non-commercial use. | [screenpipe.com/pricing](https://screenpipe.com/pricing) |
| 2026-12-02 | Basic | Condition added: desktop recording pauses for the sixth and later eligible Basic accounts on the same work email domain (Business billing offered, existing recordings kept); prices unchanged. | [app-v2.7.190 notes](https://github.com/screenpipe/screenpipe/releases/tag/app-v2.7.190) |

## Compared to

- [claude-mem](../claude-mem/index.md): session-compression memory scoped to what your coding agent did; Screenpipe records everything on the screen, including everything outside the agent.
- [Engrim](../engrim/index.md): curated episodic records versus raw capture; Engrim stores what the agent decided to log, Screenpipe keeps what happened.
- [File-based agent memory](../file-based-agent-memory/index.md): the zero-capture convention; the two agree only that the store should live on your disk.

## Bottom line

**Recommended for developers who want coding agents grounded in their actual machine activity and will pay for it and govern it.**
Not for privacy-strict environments, commercial use without a license budget, or anyone who expected an OSI open-source license at this star count.

## Changes
- 2026-10-08 - Created from the 2026-10-08 awesome-list entrant scan, with eight fetched sources and the source-available-license-plus-capture-everything combination recorded as the critical angle.
- 2026-10-09 - Corrected the Status rank claim: at 21,884 stars Screenpipe ranks eleventh of the twenty-two members, not the category's second-largest repository; refreshed stars and the as-of dates.
- 2026-10-11 - Recomputed the rank on the each-member's-own-repository basis (Zep's Graphiti engine no longer carries Zep's rank): tenth of the twenty-three members at 21,903 stars; pricing page re-fetched with all four plan prices unchanged.
- 2026-10-11 - Membership grew to twenty-six (TencentDB Agent Memory, Memanto, and MemMachine joined), moving the rank from tenth of the twenty-three to eleventh of the twenty-six members at 21,903 stars, on the each-member's-own-repository basis (Zep's Graphiti engine and the file convention carry no rank).
- 2026-10-11 - Emulo joined as the twenty-seventh member, moving the rank denominator only (Emulo's 294 stars rank below screenpipe).
- 2026-10-16 - Corrected the rank denominator to twenty-eight after PLUR's 2026-10-14 admission (PLUR's 304 stars rank below screenpipe, so the position holds), and refreshed stars to 21,954.
- 2026-10-18 - Dropped the positional star rank entirely: the denominator went stale again at the category's thirty-two members (OKF Agent Memory and Operator Memory joined 2026-10-17), and the repeated rank-correction rounds showed the claim costs more maintenance than its one line of value; the substance (21.9k stars, YC-backed, strong HN record) is unchanged.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup: the light-theme source carried the dark-theme parameter; it now points at the default chart.
- 2026-10-27 - Recorded app-v2.7.125 (October 26): covered local reads and enterprise uploads now wait for current PII-processing receipts when required PII processing is enabled, keeping capture durable while label processing catches up.
- 2026-10-30 - Recorded the app train to v2.7.132 (October 28-30): upload-starvation repair during retention, interrupted Windows migration retries recovered, excluded windows kept out of screenshots, and no-training Experiential routing that carries the user's training-consent choice.
- 2026-11-04 - Recorded the train to app-v2.7.138 with CLI v0.4.56 and v0.4.57 (November 3-4): fresh hybrid-history search and saved opposite-window filter replacement, stuck-app restarts through independent support polling in enterprise, filtered-screenshot recovery, oversized Experiential compaction recovery, and Windows keeping the user's Enterprise installation authoritative; the push date refreshed to 2026-11-04.
- 2026-11-07 - Recorded app-v2.7.143 and v2.7.145 (November 6): enterprise uploads fail closed when no upload destination pin is deployed, heartbeats report device timezone, fresh histories sync from persistent database sources, silent microphone streams stay running, and Windows uninstall deletes recording data when selected; the push date refreshed to 2026-11-07.
- 2026-11-11 - Recorded the November 7-to-11 default-branch work: the app bumped to v2.7.146 with the consumer export admission fix, Workflows respecting the app theme with semantic icons and more filter groups, periodic feature-flag refreshes reduced, verified enterprise accounting tags carried through inference, and the Wayland portal work (approval persistence, KDE streams mapped by connector, opaque portal tokens accepted without an invented length cap); the push date refreshed to 2026-11-11.
- 2026-11-13 - Volatile re-verification: the pending November 12-13 batch recorded (app v2.7.147: focused-window display text ownership, the enterprise simplified UI mode, and upload pins honored with recovery kept); no new release tag, and the push date refreshed to 2026-11-13.
- 2026-11-14 - Recorded the pending November 13-14 batch (app v2.7.148 through v2.7.150, unreleased: configurable screenshot sampling with a 2 fps default, enterprise device policies without a webview with upload pins scoped to explicit MDM overrides, the macOS redaction capture-order fix, a Windows SQLite WAL-stall fix, and Claude login isolation); the push date refreshed to 2026-11-14.
- 2026-11-16 - Recorded app v2.7.151 (November 15, unreleased): macOS whole-display recording kept independent of scene changes; the push date refreshed to 2026-11-15.
- 2026-11-17 - Volatile re-verification: the pending train extended again (November 16 to 17): Windows audio endpoint re-probing stopped, pipes stop disabled jobs and hide Windows children, the onboarding false stuck state during database initialization removed, storage preserving startup disk-reserve failures with recovery evidence, and the Workflows sidebar card pointing self-serve users to the enterprise product; no release after app-v2.7.145, and the push date refreshed to 2026-11-17.
- 2026-11-19 - Volatile re-verification: the pending train extended again (November 18 to 19, app v2.7.152 unreleased: Windows ONNX Runtime downloaded from NuGet with the staged copy used in releases, and Windows screenshots kept on a persistent redacted display stream); no release after app-v2.7.145, and the push date refreshed to 2026-11-19.
- 2026-11-25 - Recorded app-v2.7.153 (published November 23, shipping the pending train through the Windows ONNX Runtime and redacted display stream work): the OpenAI Decisions enterprise route, verified-organization inference attribution, the Windows SQLite path fix, isolated Claude login in ACP, and the glued-heading meeting summary recovery; the pending train continued through app v2.7.156 and MCP server prereleases v0.20.5 to v0.22.0 with Enterprise screenshot sampling and streaming masks; the push date refreshed to 2026-11-25.
- 2026-11-27 - Recorded app-v2.7.170 (November 26): the MCP activity-summary latency and same-day bounds fix with disabled Data Sync handling, several IMAP accounts with reliable pipe triggers, join reminders through back-to-back calls, Enterprise source captures held before processing, one desktop executable per target for both editions, and the opt-in Mastra workflow runner; repaired the Status chain, which lacked the app-v2.7.143 and app-v2.7.145 (November 6) record its 2026-11-17 and 2026-11-19 bullets lean on.
- 2026-11-29 - Recorded app-v2.7.173 and app-v2.7.175 (November 27): the multilingual ONNX PII redactor upgrade, the FFmpeg mirror, the Windows screenshot fix, raw capture on managed desktops, and the BYOK chat repair; app 2.7.177 bumped on the default branch, unreleased; the push date refreshed to 2026-11-28.
- 2026-12-01 - Recorded app-v2.7.178 and app-v2.7.182 (November 30) and app-v2.7.183 (December 1): policy-enabled raw capture started before SQLite on all managed installs, raw uploads on the verified recording grant with KMS-compatible envelopes, the Windows screenshot, diarization, and streaming capture fixes, the legacy workflow pipes retired, desktop AI Search on Screenpipe Auto, and the managed recording setup recovery; the unreleased 2.7.177 bump shipped inside this train; the push date refreshed to 2026-12-01.
- 2026-12-03 - Recorded app-v2.7.190 (December 2): Basic recording pauses at the work domain limit (the sixth and later eligible Basic accounts on one work email domain, Business billing offered, existing recordings kept), recorded in Pricing and the Price history, plus the managed support-log, Windows network-drive, redaction, Mastra, and OCR-fallback changes, and app-v2.7.192 through app-v2.7.194 (December 2 to 3: the rfdetr_v112c vision PII champion, Enterprise failovers, managed Pi repair, meeting join capture mode, Tinfoil redaction measurement); rotation re-verification with every cited URL re-fetched live and the pricing page unchanged (Free $0, Basic $21/mo, Business $42/seat/mo, as of 2026-12-03); app 2.7.195 bumped on the default branch, unreleased; the push date refreshed to 2026-12-03.
- 2026-12-05 - Recorded app-v2.7.196, app-v2.7.200, and app-v2.7.201 (December 3), app-v2.7.202, app-v2.7.203, and app-v2.7.204 (December 4), and app-v2.7.207 (December 5): the rfdetr_v114b and multilingual text redaction models promoted, personal cloud sync on the unified Enterprise uploader, Enterprise auth-rejection backoff, the AI gateway's Cloudflare native fallback, PostHog DOM autocapture and session recording off, restricted `api_key` deep links, the MCP CORS and tool path validation, Enterprise support logs over OTLP, and throttled background polling, with nothing pending after app-v2.7.207; rotation liveness pass over every cited URL; the push date refreshed to 2026-12-05.
- 2026-12-05 - Rotation claim-level re-read: the README positioning sentence, comparison table, and telemetry FAQ re-read unchanged, and the pricing page's first-month discount re-read under its own wording, an academic discount of 50 percent off the first month.
- 2026-12-07 - Volatile re-verification: no release after app-v2.7.207; recorded the pending December 5-to-6 batch (the built-in Screenpipe browser removed, Claude and Codex chat imports retired, desktop Chat routed to Business workspace recordings, the rfdetr_v130a vision PII redaction champion promoted, Windows capture sessions kept alive after a busy GPU readback, the app bumped to 2.7.208 unreleased); the pricing page re-read at unchanged prices with the $21 plan now labeled Personal (Free $0, $21 a month or $250 a year, Business $42 a seat a month or $500 a seat a year, the 50 percent academic first-month discount); the push date refreshed to 2026-12-06.
- 2026-12-07 - Rotation claim-level re-read: the README positioning sentence, comparison table, and telemetry FAQ re-read unchanged; recorded the README's workflow-discovery and off-platform-automation reframe, in place since 2026-11-17 (pull request #7972) and unrecorded until now, which leads the product description with discovering repeated workflows and handing a reviewed workflow to any harness over MCP, the REST API, the SDK, or a pipe.
- 2026-12-09 - Volatile re-verification: no release object after app-v2.7.207 (the 2.7.208 and 2.7.209 version bumps of December 6 and 7 both unpublished); recorded the pending December 6-to-8 batch additions (the pii_crop_verifier_v6-to-v8 crop-verifier line with the temporal-window sensitivity memory and the fail-closed epistemic uncertainty helper, full keyboard and clipboard text captured and uploaded, screen-capture switches moved into advanced settings, cloud AI apps listed below Suggested in Connections, and the docs' video walkthroughs and team rollout guide); the push date refreshed to 2026-12-08.
- 2026-12-11 - Recorded app-v2.7.210 (December 9): the recorded pending batch shipped (the built-in Screenpipe browser removed, Enterprise UI mode respected in background calendar refreshes, the rfdetr_v130a vision PII champion promoted, Windows capture sessions kept alive after a busy GPU readback, and the Claude Code and Codex chat imports retired); recorded the pending December 9-to-11 batch (the full Windows display captured with excluded regions redacted (#8187), secrets-only capture-time redaction added to the CLI with v0.4.60 prepared (#8184), stacked overlapping meeting reminders prioritizing your invites (#8185), meeting notification recording options moved to dropdowns (#8192), the selected Business workspace openable from desktop (#8191), Bun consoles hidden when local workflows run on Windows (#8186), Enterprise recording recovered in the Rust watcher with sign-in retried after outages, and pinned FFmpeg sidecars on hosted shared Enterprise packaging, with the app bumped to 2.7.211 unreleased); the push date refreshed to 2026-12-11.
- 2026-12-12 - Recorded app-v2.7.213 (December 11): the recorded pending December 9-to-11 batch shipped (the full Windows display captured with excluded regions redacted, secrets-only capture-time CLI redaction, stacked meeting reminders prioritizing your invites, dropdown recording options across meeting notifications, the selected Business workspace openable from desktop, and Bun consoles hidden when local workflows run on Windows), with a Windows Enterprise all-users install kept machine-wide when explicitly selected (#8194) joining them and the 2.7.211 bump unpublished before it; the push date refreshed to 2026-12-12.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched live (the repository, the README, the license, the pricing page, the release-tag citations, and the HN threads), with the README's workflow-discovery positioning re-read unchanged and the pricing page re-fetched at 200 with its figures not surfacing to a plain fetch this run (the ladder stands as of its 2026-12-07 read: Free $0, the $21 plan labeled Personal, Business $42 a seat a month, the 50 percent academic first-month discount); recorded the pending post-v2.7.213 batch (December 14-to-15: corporate domain recording limits enforced on Free and Personal with device_id always sent (#8205), paged screenshot work consumed with uploads overlapped (#8181), the Codex ACP adapter updated to 2.15.0 (#8211), the raw-ledger database-free cutover consolidated with the missing raw-capture streams SCR-1452 through SCR-1471 (#8210), and desktop cloud PII redaction moved to AWS Nitro (#8213), the app bumped to 2.7.214 unreleased); the push date refreshed to 2026-12-15.
- 2026-12-16 - Volatile re-verification: no release after app-v2.7.213; the pending batch extended (December 15-to-16: personal app and website exclusions kept alongside organization rules #8218, false desktop recording status warnings fixed #8219, Codex found outside desktop PATH with recent chats recovered from local sessions #8220, and the app bumped to 2.7.215 and 2.7.216, unreleased); the push date refreshed to 2026-12-16.
- 2026-12-17 - Recorded app-v2.7.218 (December 17): transient macOS updater relaunch failures retried #8196, fresh macOS screenshot streams preserved during recovery #8198 with paged screenshot work consumed and overlapped with uploads #8181, permitted UI events written to the raw capture ledger SCR-1464 #8201 beside the database-free cutover consolidation SCR-1452, SCR-1468, SCR-1470, and SCR-1471, the corporate domain recording limit enforced on Free and Personal with device_id always sent #8205, and the Codex ACP adapter updated to 2.15.0 #8211; the release objects jump from app-v2.7.213 straight to app-v2.7.218 (the recorded 2.7.215 and 2.7.216 bumps never became releases); no commit sits past the tag; the Status lead moved to app-v2.7.218; the push date refreshed to 2026-12-17.
- 2026-12-18 - Recorded app-v2.7.220 (December 18, published after the December 17 pass read the train at app-v2.7.218, the lead moved): live transcripts restored in the floating overlay after slow startup #8235, Dia browser identified with its active tab probed via AppleScript #8240, the enterprise policy allowed to fully exit Screenpipe on Quit #8242, desktop onboarding prevented from reopening checkout after trial confirmation #8248, only confirmed privacy matches blocked across the URL and screenshot filters #8250, and Windows requests recovered after transient proxy script failures #8249, with #8251 riding the release; three commits sit past the tag; the push date refreshed to 2026-12-18.
- 2026-12-19 - Recorded app-v2.7.221 (December 18, published after the December 18 pass read the train at app-v2.7.220, the lead moved): the Windows unified installer bundles ScreenpipeUpdater and strips PE double-NULs #8254; 14 commits sit past the tag; the push date refreshed to 2026-12-19.
- 2026-12-22 - Recorded app-v2.7.224 and app-v2.7.226 (both December 22, published after the December 19 pass read the train at app-v2.7.221, the lead moving, with no v2.7.222 or v2.7.223 release object published between): v2.7.224 reports raw-only frame health from the active capture session (#8253) and enforces `X-Explabs-Storage: none` on unconsented Experiential requests (#8255), and v2.7.226 adds the CLI opt-in for strict capture privacy (#8270), preserves raw-ledger continuity across upload protocol upgrades (#8271), and moves offline raw redaction onto the canonical v61 checkpoint; 2 commits sit past the tag (the CLI v0.4.62 preparation); the push date refreshed to 2026-12-22.
- 2026-12-23 - Volatile re-verification: no release after app-v2.7.226; the pending batch extended to 9 commits past the tag (December 23: the Windows strict-worktrace fix merge #8274 and macOS capture gated during consent with vision stall detection rebased on unlock #8276); the push date refreshed to 2026-12-23.
- 2026-12-26 - Volatile re-verification: recorded app-v2.7.228 (December 26, published after the December 23 pass read the train at app-v2.7.226 with 9 commits pending, the lead moved, shipping that batch): the canonical v61 model for offline raw redaction (#8272), Windows browser screenshots restored under strict URL and included-window rules (#8274), and repeated macOS capture stalls prevented (#8276); zero commits past the tag; the push date refreshed to 2026-12-26.
- 2026-12-28 - Volatile re-verification: no release after app-v2.7.228 and zero commits past the tag; the pushed_at movement to 2026-12-27 sits outside the release branch; no facts changed.
- 2026-12-29 - Volatile re-verification: no release after app-v2.7.228 and zero commits past the tag; the pushed_at movement to 2026-12-29 sits outside the release branch; no facts changed.
- 2026-12-30 - Volatile re-verification: no release after app-v2.7.228; the pending batch moved from zero to six commits past the tag (December 29, desktop build work: signed branch previews #8288, the Windows desktop path and CMake fixes #8289 to #8291, the app_started launch-cause event #8294, and the retention check with lighter SQLite writer time #8292); the push date refreshed to 2026-12-30.
- 2026-12-31 - Volatile re-verification: recorded app-v2.7.230 (December 31, published after the December 30 pass read the train at app-v2.7.228 with zero commits pending, the lead moved; no app-v2.7.229 release object exists): signed desktop branch previews as workflow artifacts (#8288), the Windows hosted desktop release target paths and CMake profile layout fixes (#8289, #8290), the Windows ARM64 Whisper generator preserved (#8291), the launch cause in one app_started event (#8294), and startup retention verification (#8292); zero commits past the tag; the push date refreshed to 2026-12-31.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [claude-mem](../claude-mem/index.md) - the session-scoped capture layer, the nearest architectural cousin
- [Engrim](../engrim/index.md) - the curated-records counterpoint to raw capture
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention at the zero-capture end of the spectrum

## References

- https://github.com/screenpipe/screenpipe - repository, activity
- https://raw.githubusercontent.com/screenpipe/screenpipe/main/README.md - capture model, pipes and their permission model, MCP and API surfaces, positioning
- https://raw.githubusercontent.com/screenpipe/screenpipe/main/LICENSE.md - the Screenpipe Commercial License terms (personal free, 7-day organizational evaluation, commercial paid) <!-- preflight-license: unknown -->
- https://screenpipe.com/pricing - Free, Basic, Business, and Enterprise plans as of 2026-10-11, re-verified unchanged 2026-12-03, with the Basic work-domain recording limit stated only in the app-v2.7.190 notes
- https://github.com/screenpipe/screenpipe/releases/tag/app-v2.7.190 - the app-v2.7.190 notes (2026-12-02): Basic recording paused at the work domain limit, with app-v2.7.192 and app-v2.7.193 the same day and app-v2.7.194 on 2026-12-03
- https://news.ycombinator.com/item?id=49024620 - the YC S26 Launch HN thread (2026-07-23)
- https://hn.algolia.com/api/v1/search?query=screenpipe&tags=story - the footprint scan, including the 2024 business-model skeptic thread
