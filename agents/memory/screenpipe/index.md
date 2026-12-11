---
title: Screenpipe
created: 2026-10-08
updated: 2026-12-11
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

**Active and large, on a YC-backed company.**
21,954 stars with the repository pushed 2026-12-11 (app-v2.7.210 released 2026-12-09), created 2024-06-19, stars as of 2026-11-29 (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=screenpipe/screenpipe&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=screenpipe/screenpipe&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=screenpipe/screenpipe&type=date&legend=top-left" />
</picture>

The Hacker News record is the strongest in this category: a 218-point Show HN in September 2024 (125 comments), an 88-point Launch HN with 67 comments as a YC S26 company in July 2026, and a 2024 Ask HN thread questioning the business model.
The README positions it as the source-available alternative to Limitless, Microsoft Recall, Granola, and Otter.
The app train keeps moving: app-v2.7.125 (2026-10-26) gates covered local reads and enterprise uploads on current PII-processing receipts when required PII processing is enabled, so capture stays durable while labels are processed but sensitive reads wait for the privacy pass to complete, and app-v2.7.129 through v2.7.132 (2026-10-28 to 30) repaired upload starvation during retention, recovered interrupted Windows migration retries, and stopped excluded windows from appearing in screenshots, while the AI gateway added no-training Experiential routing that carries the user's current training-consent choice.
The train continued to app-v2.7.138 (2026-11-03) with the CLI shipping v0.4.56 and v0.4.57 the same day (fresh hybrid-history search and replacement of saved opposite-window filters), enterprise deployments restarting stuck apps through independent support polling, filtered screenshots recovering after missing native completions, oversized Experiential compaction requests recovering instead of failing, and Windows keeping the user's own Enterprise installation authoritative.

The train's next cuts, app-v2.7.143 and app-v2.7.145 (November 6), repaired the enterprise and Windows paths: stuck apps restart through independent support polling, oversized Experiential compaction requests recover, the user's Enterprise installation stays authoritative, enterprise heartbeats report the device timezone, recording data is deleted when selected during uninstall, and enterprise uploads fail closed when no upload destination pin is deployed.
App-v2.7.143 and v2.7.145 (2026-11-06) keep the same maintenance character: enterprise uploads fail closed when no upload destination pin is deployed, enterprise heartbeats report the device timezone, fresh histories sync from persistent database sources, silent microphone streams stay running, macOS browser click URLs populate across URL schemes, and Windows uninstall now deletes recording data when selected.
The default-branch train continued (November 12-13, pending release): the app bumped to v2.7.147 with display text restricted to the focused window's native ownership, an enterprise simplified UI mode, simplified overlay localization extraction, and enterprise honoring local upload pins while keeping recovery available.
The pending train continued again (November 13-14, through app v2.7.150, unreleased): configurable screenshot sampling with a 2 fps default, enterprise device policies applied without a webview and required upload pins scoped to explicit MDM overrides, a macOS fix capturing the display before applying screenshot redaction, a Windows SQLite WAL-stall fix, and Claude login isolated from external ACP sessions; app v2.7.151 (November 15) keeps macOS whole-display recording independent of scene changes so a scene transition no longer interrupts it.
The pending train extended again (November 16 to 17): Windows audio stops re-probing endpoint formats every 30 seconds, pipes stop disabled jobs and hide Windows children, onboarding no longer shows a false stuck state during database initialization, storage preserves startup disk-reserve failures with recovery evidence, and a Workflows sidebar card points self-serve users to the enterprise product.
The pending train, including the Windows ONNX Runtime and redacted display stream work tracked as v2.7.152, shipped as app-v2.7.153 (published November 23): an OpenAI Decisions route for enterprise filters, semantic workflow filter icons, enterprise inference attributed by verified organization hashes, less routine telemetry, Linux Wayland approval persisted, gateway authentication recovered after canceled entitlement lookups, SQLite opened with plain Windows paths to stop WAL stalls, Claude login isolated from external sessions in ACP, and meeting summaries recovered when the heading is glued to narration.
The pending train continued after it (November 24 to 25, app v2.7.154 to v2.7.156 unreleased, with MCP server prereleases mcp-v0.20.5, v0.21.0, and v0.22.0): Enterprise screenshot sampling and streaming masks, managed desktop recordings streamed from the redacted frame cache, screen frame references in MCP meeting reads, recorded screenshots easier to use in MCP and skills, a GPU redaction prototype for streaming screenshots, and Windows consoles hidden during MCP startup.

app-v2.7.170 (November 26) followed that train: MCP activity-summary tail latency and same-day bounds fixed with disabled Data Sync handled, several IMAP accounts and more reliable pipe triggers, join reminders kept visible through back-to-back calls, Enterprise source captures held safe before processing, workflow editor schemas kept compatible across bundled modules, one desktop executable built per target for both editions, and an opt-in Mastra runner for local workflow generation.

app-v2.7.173 and app-v2.7.175 (November 27) followed: the ONNX text PII redactor moved to `v52_multilingual_sensitive_int8`, the macOS CLI and desktop take Screenpipe's FFmpeg mirror, black regions in Windows screenshots are fixed, raw capture is enabled on managed desktop installs, screenshot requests are retired for confirmed missing media, and stale Claude thinking is recovered in saved BYOK chats; the default branch bumped the app to 2.7.177 on November 28, unreleased.

app-v2.7.178 and app-v2.7.182 (November 30) and app-v2.7.183 (December 1) followed: policy-enabled raw capture now starts before SQLite on all managed installs, two days after app-v2.7.175 enabled it on managed desktops, raw uploads start on the verified recording grant with KMS-compatible RSA-OAEP envelopes, the Windows screenshot path stays independent of display capture and Windows Streaming capture keeps moving during GPU readback, local diarization alignment and STT backpressure are fixed, the legacy workflow pipes are retired with the 2.7.61 workflow-maintain migration, desktop AI Search runs on Screenpipe Auto, and managed recording setup recovers on its own; the 2.7.177 default-branch bump recorded on 2026-11-29 shipped inside this train without its own release.

app-v2.7.190 (December 2) pauses Basic recording at the work domain limit: the sixth and later eligible Basic accounts on one work email domain get desktop recording paused behind a centered modal that opens Business billing and offers a manual access refresh, the app retries on its own, a native admission check blocks starts and restarts while the block stands, and existing recordings are kept; the same cut prioritizes managed support logs with a bounded disk inventory, simplifies the Workflows AI training consent, blocks Windows recording on network drives, loads hybrid accessibility payloads in the image worker for redaction, bundles Mastra for Workflows (app 2.7.189), shows recorder startup across Timeline, Memory, and Workflows, fails Enterprise policy requests over on transport failures, and falls back to OCR for slow Windows UIA providers.
app-v2.7.192 and app-v2.7.193 (December 2) and app-v2.7.194 (December 3) followed: the V5 vision PII champion rfdetr_v112c promoted, the expired Black Friday banner removed, Enterprise upload requests failing over on transport errors, broken managed Pi installs repaired while Screenpipe runs, the last meeting join capture mode remembered, the Enterprise sync transport reused for native policy refresh, idle desktop support-log polling reduced, and Enterprise Tinfoil text redaction reliability measured, with the docs site's native PostHog analytics turned off; the default branch bumped the app to 2.7.195 on December 3, unreleased.
app-v2.7.196 (December 3), app-v2.7.200 and app-v2.7.201 (December 3), app-v2.7.202, app-v2.7.203, and app-v2.7.204 (December 4), and app-v2.7.207 (December 5) followed: the redaction models promoted again (rfdetr_v114b for vision and v53_multilingual_sensitive_int8 for text, #8114), personal cloud sync running on the unified Enterprise uploader (#8051), Enterprise log and diagnostic loops backing off exponentially on auth rejection (#8145), the AI gateway falling back to Cloudflare native on upstream 5xx and policy errors (#8143), desktop PostHog dropping DOM autocapture and session recording (#8129), `api_key` deep links restricted to auth routes with account switches confirmed (#8131), and the MCP server quoting the pipe schedule, validating tool path ids, and restricting CORS (#8128); app-v2.7.207 also carries Enterprise support logs streamed over OTLP (#8155), throttled background polling and routine health reporting (#8151), and the Windows Ollama origins build fix (#8156), the unreleased 2.7.195 bump never published, and nothing was pending on the default branch at its publication.

The December 5-to-8 batch (shipped as app-v2.7.210 on December 9, the 2.7.208 bump of December 6 and a 2.7.209 bump of December 7 having been unpublished before it): the built-in Screenpipe browser removed (#8159), Claude and Codex chat imports retired (#8167), desktop Chat routed to Business workspace recordings (#8168), the rfdetr_v130a vision PII redaction champion promoted (#8162), Enterprise UI mode respected in background calendar refreshes, Windows capture sessions kept alive after a busy GPU readback (#8166), a Stage-2 zero-OCR native crop verifier introduced as pii_crop_verifier_v6 and promoted to v8 with the temporal-window sensitivity memory and a fail-closed epistemic uncertainty helper (#8171, #8175, #8180), full keyboard and clipboard text captured and uploaded (#8178), screen-capture switches moved into advanced settings (#8173), cloud AI apps listed directly below Suggested in Connections (#8169), and video walkthroughs plus a team rollout guide added to the docs (#8172).
The pending December 9-to-11 batch (no release object after app-v2.7.210, the app bumped to 2.7.211 unreleased): the full Windows display captured with excluded regions redacted (#8187), secrets-only capture-time redaction added to the CLI with v0.4.60 prepared (#8184), stacked overlapping meeting reminders prioritizing your invites (#8185), meeting notification recording options moved to dropdowns (#8192), the selected Business workspace openable from desktop (#8191), Bun consoles hidden when local workflows run on Windows (#8186), Enterprise recording recovered in the Rust watcher with sign-in retried after outages, and pinned FFmpeg sidecars on hosted shared Enterprise packaging.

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

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [claude-mem](../claude-mem/index.md) - the session-scoped capture layer, the nearest architectural cousin
- [Engrim](../engrim/index.md) - the curated-records counterpoint to raw capture
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention at the zero-capture end of the spectrum

## References

- https://github.com/screenpipe/screenpipe - repository, 21,903 stars, activity, as of 2026-10-11
- https://raw.githubusercontent.com/screenpipe/screenpipe/main/README.md - capture model, pipes and their permission model, MCP and API surfaces, positioning
- https://raw.githubusercontent.com/screenpipe/screenpipe/main/LICENSE.md - the Screenpipe Commercial License terms (personal free, 7-day organizational evaluation, commercial paid) <!-- preflight-license: unknown -->
- https://screenpipe.com/pricing - Free, Basic, Business, and Enterprise plans as of 2026-10-11, re-verified unchanged 2026-12-03, with the Basic work-domain recording limit stated only in the app-v2.7.190 notes
- https://github.com/screenpipe/screenpipe/releases/tag/app-v2.7.190 - the app-v2.7.190 notes (2026-12-02): Basic recording paused at the work domain limit, with app-v2.7.192 and app-v2.7.193 the same day and app-v2.7.194 on 2026-12-03
- https://news.ycombinator.com/item?id=49024620 - the YC S26 Launch HN thread (88 points, 67 comments, 2026-07-23)
- https://news.ycombinator.com/item?id=41695840 - the 2024 Show HN (218 points, 125 comments), the category's largest community record
- https://github.com/screenpipe/screenpipe/releases/tag/app-v2.7.153 - the app-v2.7.153 change list (published 2026-11-23)
- https://hn.algolia.com/api/v1/search?query=screenpipe&tags=story - the footprint scan, including the 2024 business-model skeptic thread
- https://github.com/screenpipe/screenpipe/releases/tag/app-v2.7.182 - the app-v2.7.182 change list (published 2026-11-30), app-v2.7.178 the same day
- https://github.com/screenpipe/screenpipe/releases/tag/app-v2.7.183 - the app-v2.7.183 change list (published 2026-12-01)
