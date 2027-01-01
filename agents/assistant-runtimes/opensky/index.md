---
title: Opensky
created: 2026-12-17
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, assistant-runtimes, desktop-control, voice, computer-use, open-source]
readability: 3
audience_notes: >
  Engineers who want voice- or text-driven control of their own desktop (open apps, click, scroll, type)
  and are weighing a free local-capable client against OpenAI's hosted Skydive.
  Assumes you know what a model API key and screen-capture permissions are.
---

Opensky is an MIT-licensed, free desktop-control agent for macOS, Windows, and Linux that turns voice or text requests into clicks, scrolls, and typing across your own applications, connecting to ChatGPT through Codex, Gemini Live, OpenAI Realtime, OpenRouter, or fully local Ollama and Whisper models.

**Opensky is the first member of this category's Skydive-alternative wave: a four-day-old project at 3.8k stars riding a 514-point front-page Hacker News thread, betting that desktop control should be a client you own rather than a ChatGPT plan feature.**

## What it is

An Electron desktop app (signed Mac and Windows installers, the Mac app also notarized) with a command bar: speak or type a request, and it opens apps, points at buttons, clicks, scrolls, and types across windows, with a per-action approval setting and the local approval checks documented in SECURITY.md.
Model connections span ChatGPT via Codex, Gemini Live with live screen sharing, OpenAI Realtime, OpenRouter, TrustedRouter, and custom OpenAI-compatible APIs, or an offline path of Whisper speech plus local vision models (Ollama, MiniCPM Live, a Studio-loaded model), with 74 interface languages.
It was created 2026-12-14 by GitHub user saadkamal, with 31 contributors listed in its first three days while every release tag publishes under his account, and it ships GOVERNANCE.md, ROADMAP.md, and coordinated-disclosure security text unusual for its age, beside a README comparison table against OpenAI Skydive.

## Status

New and explosive: 3,803 stars and 557 forks as of 2026-12-17, three days after creation on 2026-12-14, 157 open issues and pull requests (94 of them issues) as of 2027-01-01 (a count that fell from 292 on the 2026-12-20 read through 18 on 12-22, 34 on 12-23, and 40 on 12-27 before climbing back through 54 on 12-28 and 102 on 12-29, the rebound and the collapse both still unexplained in the tracker), pushed 2026-12-31, MIT.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=saadkamal/opensky&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=saadkamal/opensky&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=saadkamal/opensky&type=date&legend=top-left" />
</picture>

The launch ran through a 514-point, 125-comment Hacker News thread (item 50920909, opened 2026-12-16 by alfanick rather than the maker), and an independent 2026-12-15 Tokenstrom comparison of the Skydive clones recommends Opensky for Windows and Linux while measuring every clone, Opensky included, still well behind Skydive's response times.
v0.8.0 released 2026-12-16 with signed installers, after 0.7.0 drew Windows Smart App Control blocks that the 0.8.0 signing of the native module and DLLs addresses. v0.9.0 followed on 2026-12-17 (a new look and voice that works right away: talking to it immediately after install on Mac or Windows, no separate voice setup, and no model knowledge assumed) and v0.9.1 the same day (fewer interruptions: it keeps working while you use your mouse, Settings closes with a click, it asks only when it matters, and it updates itself from this version on).
v0.9.2 followed on 2026-12-18 (the over-pausing fixes: no more pausing with "You took control" or "The target changed. Ask again." with hands off mouse and keyboard, every case the maker could reproduce addressed, mostly on Windows). v0.9.3 followed on 2026-12-19 (fixes for two ways ChatGPT could get stuck, more false pauses on Windows, and the update check working again after leaving a prompt) and v0.9.4 the same day (voice control of other apps and supported buttons while you keep typing, plus Mac UI additions), with v0.9.5, v0.9.6, and v0.9.7 landing 2026-12-20 (longer voice commands with the transcription bar staying visible, workflow Save-button clicks looking beyond the first control group so duplicate buttons do not break a run, and workflow steps that assert a tab's selected state so Opensky stops before repeating a click). v0.9.8 followed on 2026-12-20 (Whisper local voice gaining its own stop phrase: saying stop or stop listening on its own ends the session, with the whole sentence awaited before it acts) and v0.9.9 on 2026-12-21 (scroll commands checking the page actually moved in the scroll direction and typing waiting for a visible change in the field before the run continues). v0.9.10 followed on 2026-12-22 (fewer false pauses, requests working on the screen holding your window on Mac, Windows, and Linux X11, and hearing you in a noisy room) and v0.9.11 on 2026-12-23 (it waits out a screen change while the AI thinks, showing the model a new picture to decide again instead of pausing with "The target changed", and it works on pages that never stand still). v0.9.12 through v0.9.17 followed between 2026-12-23 and 2026-12-26 (scrolling fixed on Apple-silicon Macs and the did-that-work prompts cut in v0.9.12, own-Codex tools barred from bypassing Opensky's checks and Windows-ARM speech and private AI two to three times faster in v0.9.13, Gemini Live small-button accuracy lifted in v0.9.14 and again in v0.9.16 with a clear screenshot after every step, an old-Codex ChatGPT refusal fixed with a one-click bundled copy in v0.9.15, and v0.9.17 closing more than 25 reported problems, long requests past 20 steps now pausing with a carry-on choice instead of failing). v0.9.18 followed later the same day, 2026-12-26 (about 30 reported problems fixed, headed by the false pauses and stops that fired when nothing had gone wrong, with scroll detection on 18 real pages up from 69 to 81 percent noticed). v0.9.19 followed on 2026-12-28 (more than 40 reported problems fixed: button labels such as Delete, Don't Save, Send, and Replace recognized in more languages so the questions it asks get answered right, fewer needless questions, and fewer false pauses). v0.9.20 followed on 2026-12-29 (day-after fixes for the 0.9.19 reports: a list row whose button could fire on the wrong row when new content landed between screenshot and click now presses nothing while the AI looks again, confirmation before Accept and Agree buttons in all sixteen languages, and two close-up misreads fixed, one found on Linux). v0.9.21 and v0.9.22 followed on 2026-12-30 (v0.9.21 answering every question out loud with numbered voice confirmations for paying, deleting, and running commands, and Linux speech working right after the download, v0.9.22 keeping short answers visible until closed).
**The evidence is launch-week velocity, not durability: one release publisher, one release train at v0.9.22, and a scrutiny record one launch thread and one third-party comparison deep.**

## Strengths

- Desktop control as an owned client: MIT, three platforms, and an offline voice path where built-in commands need no account or API key.
- Provider freedom unusual for the kind: cloud connections (ChatGPT, Gemini Live, Realtime, OpenRouter) and local models (Ollama, MiniCPM) behind one permission checklist.
- Security written down early: per-action approval, input-guard and workflow tests, coordinated disclosure, and contribution-review rules in SECURITY.md.

## Cautions

- Six days old with every release published by one account beside 31 code contributors: 292 open issues already, and a v0.9.7-in-six-days release train that reads as pre-1.0 churn.
- The desktop-control surface is this category's hardest trust problem: a misread click reaches your real apps, and SECURITY.md itself notes Stop cannot undo a click that already happened.
- Cloud connections mean your screen and audio leave the machine (Gemini Live streams continuously while sharing is on), and the local alternative trades that away at 1 to 2 seconds per step per Tokenstrom's measurement.
- The "best open-source alternative" framing is the maker's own; the independent comparison measures the whole clone field behind Skydive on latency.

## Pricing

Free under MIT; built-in commands and local models carry no fees.
Cloud connections cost what the provider charges, and the README publishes an assumptions table estimating an hour of use per connection (OpenAI Realtime mini about $0.22, DeepSeek V4.1 Flash about $0.02 off-peak, Gemini Live about $0.63 to $3.08 depending on sharing time).

## Compared to

- OpenAI Skydive: the hosted original, ChatGPT Pro on macOS only, streaming your desktop to OpenAI's cloud since its 2026-12-14 announcement; the category's call keeps hosted desktop agents as compared-to anchors, not members.
- Freefall: the other above-band alternative (21.9k stars as of 2026-12-17), macOS-only, held on stars-only standing pending independent coverage.
- DeskDive: the ~17 MB Rust entry (1.6k stars as of 2026-12-17), held on the same maker-coverage line.

## Bottom line

**Recommended for tinkerers who want to own their desktop-control client and accept pre-1.0 risk, with the local path the interesting one.**
Not for anyone who needs a supported or audited product, and not yet evidence of a durable project.

## Changes

- 2026-12-17 - Created from the cross-category handoff as the category's seventeenth member, the first Skydive-alternative to clear the category's floors (above the band on a 514-point launch thread plus an independent third-party comparison), recording the maker-framing and latency cautions beside them.
- 2026-12-18 - Recorded v0.9.0 (2026-12-17, the new-look release with voice working right away after install and no separate voice setup) and v0.9.1 (2026-12-17, fewer interruptions and self-updating from this version on), with the open issue count and the last push date refreshed.
- 2026-12-19 - Recorded v0.9.2 (2026-12-18: the over-pausing fixes, every reproducible case of pausing with "You took control" or "The target changed" with hands off the input addressed, mostly on Windows), with the open issue count refreshed and the Status train reference moved to v0.9.2.
- 2026-12-20 - Recorded the v0.9.3 through v0.9.7 train (v0.9.3 and v0.9.4 on 2026-12-19, v0.9.5 through v0.9.7 on 2026-12-20: ChatGPT stuck fixes, voice control of other apps mid-typing, longer voice commands, duplicate-Save workflows, and tab-selected assertions), with the open issue count and the last push date refreshed and the Status train reference and the Cautions count moved to the 2026-12-20 read.
- 2026-12-22 - Recorded the v0.9.8 and v0.9.9 releases (2026-12-20 and 2026-12-21: the Whisper stop phrase, scroll-direction checks, and visible-field-change checks), with the open issue count and the last push date refreshed and the Status train reference moved to v0.9.9.
- 2026-12-23 - Recorded the v0.9.10 and v0.9.11 releases (2026-12-22 and 2026-12-23: multi-screen targeting with the window you are in, noisy-room voice, and no more pausing when the screen changes under the AI), with the open issue count and the last push date refreshed and the Status train reference moved to v0.9.11.
- 2026-12-27 - Recorded v0.9.18 (2026-12-26, about 30 reported problems fixed: the false pauses and stops that fired when nothing had gone wrong, with scroll detection on 18 real pages up from 69 to 81 percent noticed), with the open issue count and the last push date refreshed and the Status train reference moved to v0.9.18.
- 2026-12-28 - Recorded v0.9.19 (2026-12-28, more than 40 reported problems fixed: button labels recognized in more languages, fewer needless questions, and fewer false pauses), with the tracker count re-read at 54 open issues and pull requests (47 of them issues), the rebound dated beside the collapse and both left unexplained, and the last push date refreshed.
- 2026-12-29 - Recorded v0.9.20 (2026-12-29, day-after fixes for the 0.9.19 reports: the wrong-row button press now presses nothing while the AI looks again, confirmation before Accept and Agree buttons in all sixteen languages, and two close-up misreads fixed, one found on Linux), with the Status train reference moved to v0.9.20, the tracker count re-read at 102 open issues and pull requests (61 of them issues), and the last push date refreshed.
- 2026-12-30 - Recorded v0.9.21 (2026-12-30: spoken confirmations answered with a per-question number so a video cannot say yes for you, listening continuing after a pause or a problem, voice control of the settings, Linux speech working right after the download, and many rare-problem fixes), with the Status train reference moved to v0.9.21, the tracker count re-read at 123 open issues and pull requests (78 of them issues), and the last push date refreshed.

- 2027-01-01 - Recorded v0.9.21 (2026-12-30: hands-free spoken answers with numbered voice confirmations and Linux speech working right after the download) and v0.9.22 (2026-12-30: short answers staying visible until closed), with the open issue count and the last push date refreshed.

## See also

- [Assistant Runtimes Feature Matrix](../assistant-runtimes-feature-matrix/index.md) - the category comparison this note joins
- [OpenWork](../openwork/index.md) - the Cowork-style desktop member it sits beside on the desktop
- [Eigent](../eigent/index.md) - the other desktop member, coworker-style rather than control-style

## References

- https://github.com/saadkamal/opensky - repository, description, license, and adoption as of 2026-12-17 (via the API)
- https://raw.githubusercontent.com/saadkamal/opensky/main/README.md - features, platform and model tables, the Skydive comparison, the latency and cost figures, and the maintainer framing
- https://saadkamal.github.io/opensky/ - the project site (demos, latency write-up, FAQ)
- https://raw.githubusercontent.com/saadkamal/opensky/main/SECURITY.md - the security and privacy stance (approval checks, input guards, coordinated disclosure)
- https://hn.algolia.com/api/v1/search?query=opensky&tags=story&hitsPerPage=5 - the launch-thread evidence (item 50920909, 514 points and 125 comments as of 2026-12-17, opened 2026-12-16)
- https://tokenstrom.com/posts/skydive-for-free-the-open-source-clones-compared-and-where-local-hits/ - the independent comparison (2026-12-15), the critical source measuring the clones behind Skydive
- https://openai.com/index/meet-skydive/ - the Skydive announcement (2026-12-14), the hosted product this note positions against
- https://www.theverge.com/ai-artificial-intelligence/1055846/openai-skydive-chatgpt-computer-use - the Skydive launch coverage
