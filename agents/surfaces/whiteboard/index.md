---
title: Whiteboard
created: 2026-10-04
updated: 2026-12-18
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, surface, review, open-source]
readability: 3
audience_notes: >
  Engineers whose agents ship work faster than they can review it and who want
  a visual surface for understanding what an agent did. Assumes you run Claude
  Code, Codex, or a similar harness daily.
---

Whiteboard is an MIT-licensed desktop app (YC W26) where a coding agent draws its work on a shared canvas, giving humans a review surface made of diagrams, traces, and diffs instead of terminal scrollback.

## What it is

Whiteboard by /dev/fast is a beta desktop app for macOS, Windows, and Linux that plugs into the harnesses you already run (Claude Code and Codex named first) and hands the agent an SDK to draw on an in-app canvas as it works.
The canvas holds Whiteboard-specific objects: Commits, Diffs, Traces, and a source tree, with diffs rendered semantically by the team's Rust diffr library, plus copy-for-agent selection that turns any highlighted region into a prompt-ready snippet.
The public site is served by dev.fast (the GitHub homepage points at whiteboard.dev.fast, which serves the same dev.fast-hosted page directly as of 2026-10-06, after a stretch where it 301-redirected), and its 2026-12-18 reading pitches a hosted PR-review product built around the same boards: a pull request opens as a visual, interactive RFC, Devbot (the vendor's hosted agent) writes the PR's whiteboard and answers questions in comments, a GitHub App syncs threads with the PR, your own agent writes whiteboards over MCP through the wb CLI, and self-hosting is in alpha with the hosted source promised after security hardening; the site still documents the diff-search API proposal (parse, hydrate, postprocess) that pins agent-found evidence to exact Git blobs, so a diagram claim can be checked against source.
It shipped v0.2.0 on 2026-10-02 after three releases in its first public week and kept the train running: v0.2.1 and v0.2.2 on 2026-10-08, v0.2.3 later the same day (an Electron bump fixing wasm loading in software-rendered maps and a fix for lag when scrolling diffs), and v0.2.4 on 2026-10-09 (diffr imported into the whiteboard monorepo, with diff loading up to 8.5x faster per the team's benchmarks), and the repo shows 3,217 stars and 158 forks as of 2026-10-16.
The v0.3 train landed on 2026-10-16: v0.3.0, the team's "big one", added experimental SSH remote hosts, so review can run against code that lives on a Linux dev server or cloud VM, with the desktop app installing and updating a Whiteboard server on the host, Ask Agent, LSP, and source windows running remotely, and a trust model following CodeOSS; v0.3.1 added open-in-editor handoffs (VS Code, Cursor, Zed, or any application) and telemetry covering the 0.3.0 features; v0.3.2, Windows only, stops the MCP server before a Windows update so auto-update works; v0.3.3 (October 18) adds a prompt asking power users for product feedback; and v0.3.4 (October 20) stops the survey re-prompting every launch and lands two Windows fixes, one contributed from outside the team.
The v0.4.0 release (October 23) turns the canvas toward planning: plan-mode whiteboards that exist before any code, with the agent nesting each change stack's review board under the plan board as it implements, human creation and Markdown editing of boards, 34 bundled themes with VS Code theme import, a TypeScript 7 language server (first hover on a 5,000-file project at 0.33 s versus 4.7 s), syntax highlighting for 27 more languages, and sharing moved behind an experimental setting while a new implementation lands.
v0.5.1 (November 1) turns the canvas outward again: a share link now opens a board in any browser without the app installed (sign-in required, snapshots rather than live copies), and an experimental animations mode lets the agent draw theme-matched HTML, CSS, and JavaScript animations inside a sandboxed iframe, clickable through to the code they explain.

## Status

New with traction: the Show HN launch on 2026-09-24 drew 424 points, and the repository, created 2026-08-18, was pushed 2026-12-09, with v0.5.2 (November 9, experimental animation tours where frames carrying code expand into a walkthrough with the panel and frames moving together, animations painting in as they stream, a new clip block holding one continuous timeline with markers, and scene cards taking forms, outlines, and colors so a database reads differently from a service, plus the stuck-toast and update-badge fix) the latest desktop-app release above v0.5.1 (November 1, browser share links and experimental agent-drawn animations), above the monorepo's release train under the diffr tag family (diffr/0.1.22, October 26, diffr deferring slow plugins and an open Diff updating in place when its comparison changes; diffr/0.1.23, October 30, picking the model and effort a new whiteboard is drawn with and giving pinned checkouts time on large repositories; diffr/0.1.24, November 22, read-only hosts adding selection actions, marks, and margin notes to the document; diffr/0.1.25, December 5, highlighted spans in the diffr protocol, WIT, and context plugin, a verbatim diffr-web port onto the native plugin-sdk with wasm32 shims, and diffr-core decoupled from tree-sitter behind a ParseProvider trait; diffr/0.1.26, December 5, a bugfix converting web-tree-sitter's UTF-16 positions to UTF-8 bytes as diffr-web reads them; diffr/0.1.27, December 9, diffr-web running its WASM shaping and tree-sitter parsing in a Web Worker and the @dev.fast/diffr-web npm package published through diffr-release, the rest of the entry build metadata through PR titles).
The team is four (Sid, Alex, Ketan, and Milan), YC W26-backed, and built the app for themselves first.
Distribution on the desktop side stays free and open source in beta, local-first with the v0.3.0 SSH remote hosts extending review to your own machines; the hosted PR-review product now carries the revenue model, with Free and Open source tiers at $0 and Team at $0 through January 31, 2027, then $20 per user per month, and Devbot reviews metered at 100 a month on Free and Team and unlimited on Open source.
The category question is unresolved even in its own launch thread, where commenters reached for orchestrator, control plane, and agent multiplexer before the authors placed it as deliberately not opinionated about where your agent runs.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=devdotfast/whiteboard&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=devdotfast/whiteboard&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=devdotfast/whiteboard&type=date&legend=top-left" />
</picture>

## Strengths

- **Review is a separate product slot from orchestration, and Whiteboard is the first entrant in it with distribution.**
- The evidence-pinning design (agent claims hydrated against exact Git blobs) attacks the real problem with agent diagrams, which is whether the picture still matches the code.
- Local-first and MIT: the canvas, the agent SDK, and the review artifacts stay on your machine.
- The agent-draws-while-it-works interaction is genuinely new as a shipped product, not a demo.

## Cautions

- The launch thread's own debate (is it an IDE, an orchestrator, a control plane?) reflects a real risk: a review surface nobody can categorize is hard to adopt into a workflow.
- A skeptical comment called the animated hand-drawn diagrams a technique heading everywhere, which cuts both ways: the medium may age faster than the function.
- The hosted product's Team tier reaches $20 per user per month on January 31, 2027, so the everything-free reading of the site has a deadline, and beta desktop apps churn.
- Ten open issues and twenty-three open pull requests as of 2026-10-06 against seven weeks of life (the earlier fifty-issue reading included pull requests, and the queue has moved fast since), with every major OS build user-reported rather than vendor-certified.
The counts keep moving: eight open issues and thirty-one open pull requests as of 2026-10-08, nine open issues and forty-one open pull requests as of 2026-10-09 as the pull-request queue grew as fast as the release train, then ten open issues and thirty-one open pull requests as of 2026-10-10 once the diffr imports merged and the queue drained, eleven open issues and thirty-four open pull requests as of 2026-10-11, ten open issues and twenty-seven open pull requests as of 2026-10-12, ten open issues and twenty open pull requests as of 2026-10-16, eleven open issues and twenty-three open pull requests as of 2026-10-19, ten open issues and twenty-five open pull requests as of 2026-10-22, fourteen open issues and twenty-six open pull requests as of 2026-10-25, eleven open issues and thirty-two open pull requests as of 2026-11-03, twelve open issues and twenty-nine open pull requests as of 2026-11-07, eleven open issues and twenty-seven open pull requests as of 2026-11-13, and twelve open issues and twenty-nine open pull requests as of 2026-11-16, and thirteen open issues and thirty-two open pull requests as of 2026-11-19, and thirteen open issues and thirty-six open pull requests as of 2026-12-18.
- v0.3.1 added telemetry covering the 0.3.0 features, the first data-out signal in a product whose launch story leaned on staying local; the privacy docs now document the contract: anonymous categories, counts, and durations under a random installation ID, on by default, off through Settings or DO_NOT_TRACK=1, with crash dumps kept 30 days and deleted without upload when telemetry is off.
- v0.5.1's browser share links are a second, bigger data-out path: sharing requires sign-in and uploads a snapshot carrying the document text, complete trace conversations, the referenced source lines, your GitHub login, and the repository's clone URL to the vendor's servers, readable by anyone with the link until revoked.

## Pricing

The desktop app stays free and open source under MIT in beta.
The hosted PR-review product carries three tiers as of 2026-12-18: Free $0 for organizations with fewer than 5 people (up to 4 people, 100 Devbot reviews a month, reviews over MCP unlimited with your own agent), Team $0 through January 31, 2027, then $20 per user per month (any number of people, 100 Devbot reviews a month or your own Anthropic, Gemini, or OpenAI-compatible key), and Open source $0 free forever for public repositories with an open-source license (unlimited Devbot reviews).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-18 | Team (hosted) | Baseline: Team $0 through January 31, 2027, then $20 per user per month; Free and Open source tiers $0. | [Whiteboard pricing](https://whiteboard.build/pricing) |

## Compared to

- Zed ships agent review inside a production editor with its Delta multiplayer environment; choose Zed when review should live where you edit, Whiteboard when you want a dedicated canvas.
- Delta replaces pull requests with in-thread review on DeltaDB; Whiteboard stays harness-agnostic and draws rather than hosts.
- OpenChamber is the session cockpit for running many agents; Whiteboard is for understanding the work one agent did.

## Bottom line

Recommended for engineers whose agent output outpaces their diff-reading capacity and who accept beta churn on a six-week-old app.
Not for teams that need a supported, priced, categorized tool, and not for anyone whose review loop already lives happily in their editor.

## Changes

- 2026-10-04 - Created.
- 2026-10-05 - Recorded the product site's move to dev.fast (whiteboard.dev.fast 301-redirects there), the hosted-Whiteboard coming-soon notice on that site, the diffr semantic-diff library, and refreshed stars to 2,791 and forks to 131.
- 2026-10-06 - Corrected the site-direction claim: whiteboard.dev.fast serves the dev.fast-hosted product page directly again (the GitHub homepage field points there), where the 10-05 entry recorded a 301-redirect; the claim stands for 2026-10-05.
- 2026-10-06 - Corrected the open-work count in Cautions from fifty open issues to ten open issues plus twenty-three open pull requests per the GitHub API, where the earlier figure had counted both; stars refreshed to 2,860 and forks to 134, with the repository pushed October 6.
- 2026-10-07 - Added the devdotfast/whiteboard star history chart to the Status section.
- 2026-10-08 - Recorded v0.2.1 and v0.2.2 (both 2026-10-08: the diffr 0.1.16 bump with a roughly 50 MB smaller binary and better folding, several Asks kept open at once, and folding plus code-peek fixes) as the new latest releases, and refreshed the moving counts to 2,942 stars, 147 forks, 8 open issues, and 31 open pull requests.
- 2026-10-09 - Recorded v0.2.3 (2026-10-08, an Electron bump fixing wasm loading in software-rendered maps and a diff-scrolling lag fix) and v0.2.4 (2026-10-09, diffr imported into the monorepo with diff loading up to 8.5x faster on the team's benchmarks) as the new latest releases, and refreshed the moving counts to 3,031 stars, 151 forks, 9 open issues, and 41 open pull requests.
- 2026-10-17 - Recorded the v0.3.0 to v0.3.2 train (all 2026-10-16: experimental SSH remote hosts with a host-installed, self-updating Whiteboard server under the CodeOSS trust model, open-in-editor handoffs, telemetry for the 0.3.0 features, and a Windows auto-update fix) as the new latest releases, ending the local-only framing, and added the telemetry caution.
- 2026-10-19 - Recorded v0.3.3 (October 18, a power-user feedback prompt) as the new latest release; the repository stands pushed 2026-10-19 with the open-work queue at eleven issues and twenty-three pull requests.
- 2026-10-22 - Recorded v0.3.4 (October 20, the survey-repetition fix and two Windows fixes, one contributed) as the new latest release; the repository stands pushed 2026-10-22 with the open-work queue at ten issues and twenty-five pull requests.
- 2026-10-25 - Recorded v0.4.0 (October 23, plan-mode whiteboards with the agent nesting each stack's review board under the plan board, human Markdown editing of boards, 34 themes with VS Code theme import, the TypeScript 7 language server, and sharing moved behind an experimental setting) as the new latest release; the repository stands pushed 2026-10-25 with the open-work queue at fourteen issues and twenty-six pull requests.
- 2026-10-31 - Recorded the monorepo's train continuing past v0.4.0 under the diffr tag family (diffr/0.1.22, October 26, and diffr/0.1.23, October 30, the model-and-effort pick for new whiteboards); the repository stands pushed 2026-10-31.
- 2026-11-03 - Recorded v0.5.1 (November 1, browser share links with sign-in-required snapshot uploads and the experimental agent-drawn animations mode) as the new latest desktop release, added the share-upload caution per the privacy docs, and refreshed the open-work queue to eleven issues and thirty-two pull requests; the repository stands pushed 2026-11-03.
- 2026-11-07 - Volatile re-verification on the pushed signal: no release after v0.5.1 (the diffr tag family unchanged), the repository stands pushed 2026-11-06, and the open-work queue reads twelve issues and twenty-nine pull requests.
- 2026-11-13 - Volatile re-verification on the released signal, recorded v0.5.2 (November 9, animation tours over code-carrying frames, streaming paint-in, the clip block with markers, scene cards with forms and colors, and the stuck-toast fix) as the new latest desktop release; the repository stands pushed 2026-11-13 and the open-work queue reads eleven issues and twenty-seven pull requests.
- 2026-11-16 - Volatile re-verification on the pushed signal: no release after v0.5.2 (the diffr tag family unchanged), the repository stands pushed 2026-11-16, and the open-work queue reads twelve issues and twenty-nine pull requests.
- 2026-11-19 - Volatile re-verification on the pushed signal: no release after v0.5.2 (the diffr tag family unchanged), the repository stands pushed 2026-11-19, and the open-work queue reads thirteen issues and thirty-two pull requests.
- 2026-11-22 - Volatile re-verification on the pushed signal: no desktop release after v0.5.2, the diffr tag family released 0.1.24 (November 22), the repository stands pushed 2026-11-22, and the open-work queue reads eleven issues and twenty-nine pull requests; the repository description's new "open-source canvas for thoughtful software design" tagline keeps the README's humans-and-agents pitch as the lead, so no repositioning is recorded.
- 2026-11-25 - Rotation re-verification with every cited URL re-fetched live, and repaired the Status release chain, which still closed the diffr tag family at diffr/0.1.23 (October 30) after the November 22 pass logged diffr/0.1.24 in Changes without adding it to the chain: the chain now carries diffr/0.1.24 (November 22, read-only hosts adding selection actions, marks, and margin notes to the document); diffr/0.1.25, December 5, highlighted spans in the diffr protocol, WIT, and context plugin, diffr-core decoupled from tree-sitter behind a ParseProvider trait, and a 64-grammar WASM build for diffr-web; no desktop release after v0.5.2.
- 2026-12-01 - Volatile re-verification on the pushed signal: the repository pushed November 30, 2026 (MIT, not archived), the release train unchanged with v0.5.2 (November 9) the newest desktop release and diffr/0.1.24 (November 22) the newest diffr tag.
- 2026-12-04 - Volatile re-verification on the pushed signal: the repository pushed December 3, 2026 (MIT, not archived), the release train unchanged with v0.5.2 (November 9) the newest desktop release and diffr/0.1.24 (November 22) the newest diffr tag.
- 2026-12-05 - Volatile re-verification on the pushed and released signals: the repository pushed December 5, 2026 (MIT, not archived), the desktop train unchanged at v0.5.2 (November 9) with diffr/0.1.25 (December 5, highlighted spans in the diffr protocol, WIT, and context plugin, a verbatim diffr-web port onto the native plugin-sdk with wasm32 shims, diffr-core decoupled from tree-sitter behind a ParseProvider trait with native grammars gated, and bundled grammars dropped from diffr-web for a 64-grammar WASM build) the newest diffr tag above diffr/0.1.24 (November 22).
- 2026-12-07 - Volatile re-verification on the released signal, recorded diffr/0.1.26 (December 5, a bugfix converting web-tree-sitter's UTF-16 positions to UTF-8 bytes as diffr-web reads them) as the newest diffr tag and added it to the Status chain with diffr/0.1.25, which the December 5 pass logged in Changes without adding to the chain; the desktop train unchanged at v0.5.2 and the repository pushed December 7.
- 2026-12-09 - Volatile re-verification on the pushed signal: the repository pushed December 9, 2026 (MIT, not archived), the trains unchanged (desktop v0.5.2, newest diffr tag diffr/0.1.26).
- 2026-12-13 - Rotation re-verification re-reading the release list, recorded diffr/0.1.27 (December 9, diffr-web's WASM shaping and tree-sitter parsing moved into a Web Worker and the @dev.fast/diffr-web npm package published through diffr-release, the remainder build metadata through PR titles) above diffr/0.1.26 in the chain; the release published December 9 after that day's pass had fetched.
- 2026-12-18 - Rotation re-verification with every cited URL re-fetched live, and recorded the product site's pivot to a hosted PR-review product around the same boards (a pull request opening as a visual, interactive RFC, Devbot writing the PR's whiteboard and answering in comments, GitHub App thread sync, MCP authoring through the wb CLI, self-hosting in alpha): the hosted tiers recorded in Pricing with the Price history table seeded (Free and Open source $0, Team $0 until January 31, 2027, then $20 per user per month), the telemetry caution updated to the privacy docs' documented contract, the open-work queue re-read at thirteen issues and thirty-six pull requests, and the release train re-read with diffr/0.1.27 (December 9) still the newest tag above desktop v0.5.2 (November 9).

## See also

- [Zed](../zed/index.md) - the editor-anchored contrast, whose Delta environment puts review inside the IDE instead of a canvas.
- [Delta](../delta/index.md) - the PR-replacing review experiment closest to Whiteboard's ambition, hosted rather than harness-agnostic.
- [OpenChamber](../openchamber/index.md) - the running-side cockpit that complements rather than overlaps the review surface.
- [Cursor](../cursor/index.md) - the platform-scale alternative where review, editing, and agents share one vendor surface.

## References

- https://github.com/devdotfast/whiteboard - repository, MIT license, 3,217 stars, 158 forks, pushed through the v0.3.0 to v0.3.2 train of 2026-10-16 (stars and forks as of 2026-10-16, repository re-fetched 2026-10-22); re-fetched 2026-12-01 (pushed 2026-11-30, not archived); re-fetched 2026-12-18 (pushed 2026-12-09, not archived)
- https://api.github.com/repos/devdotfast/whiteboard/releases/tags/v0.4.0 - the October 23 release: plan-mode whiteboards with nested review boards, human board editing, themes, the TypeScript 7 language server, and the experimental-sharing move, fetched 2026-10-25
- https://api.github.com/repos/devdotfast/whiteboard/releases/tags/v0.5.2 - the November 9 release notes: animation tours with the panel and frames moving together, streaming paint-in, the clip block with markers, scene-card forms and colors, and the stuck-toast and update-badge fix, fetched 2026-11-13
- https://github.com/devdotfast/whiteboard/releases - the release list showing the desktop train at v0.5.2 (November 9) above v0.5.1 (November 1) and the diffr tag family (diffr/0.1.21 October 23, diffr/0.1.22 October 26, diffr/0.1.23 October 30, the model-and-effort pick and the pinned-checkout patience), re-fetched 2026-11-13, re-fetched again 2026-11-19 (v0.5.2 still the latest desktop release); re-fetched 2026-11-25 (diffr/0.1.24 of November 22 still the newest diffr tag, v0.5.2 still the newest desktop release); re-fetched 2026-12-05 (diffr/0.1.25 of December 5 the newest diffr tag, v0.5.2 still the newest desktop release); re-fetched 2026-12-18 (diffr/0.1.27 of December 9 still the newest tag, v0.5.2 still the newest desktop release)
- https://api.github.com/repos/devdotfast/whiteboard/releases/tags/v0.5.1 - the November 1 release notes: browser share links with sign-in-required snapshot uploads, faster sharing, and the sandboxed agent-drawn animations with theme matching and code links, fetched 2026-11-03
- https://dev.fast/docs/privacy - the privacy docs grounding the share caution: what a share upload carries (document text, trace conversations, source lines, GitHub login, clone URL), the revoke path, the opt-out telemetry contract, and the consent-gated hosted trace store, fetched 2026-11-03, re-fetched 2026-12-18 with the telemetry contract documented (anonymous categories, counts, and durations under a random installation ID, off through Settings or DO_NOT_TRACK=1)
- https://api.github.com/repos/devdotfast/whiteboard/releases/tags/v0.3.4 - the October 20 release: the survey no longer re-prompting every launch and two Windows fixes, one contributed, fetched 2026-10-22
- https://api.github.com/repos/devdotfast/whiteboard/releases/tags/v0.3.3 - the October 18 release: a prompt asking power users for product feedback, fetched 2026-10-19
- https://dev.fast/ - the host of the product site, which whiteboard.dev.fast also serves directly as of 2026-10-06 (fetched then, after the 301-redirect stretch recorded on 2026-10-05): canvas objects (Commits, Diff, Trace, source tree), the Rust diffr library, the diff-search API proposal with Git-blob hydration, copy-for-agent selection, downloads for three OSes, and the hosted-Whiteboard coming-soon notice when fetched 2026-11-03; the 2026-12-18 re-read pitches the hosted PR-review product with its pricing, Devbot, and the GitHub App.
- https://whiteboard.build/pricing - the hosted product's tiers: Free $0 for organizations under five people, Team $0 through January 31, 2027 then $20 per user per month, Open source $0 free forever, Devbot reviews 100 a month on Free and Team and unlimited on Open source, fetched 2026-12-18
- https://news.ycombinator.com/item?id=49833867 - the 424-point Show HN launch (2026-09-24) with the team, the harness integrations, the free-local-only answer, and the categorization debate, fetched via the Algolia items API this run.
- https://github.com/devdotfast/whiteboard/releases - the v0.1.3, v0.1.5, and v0.2.0 release train across the launch week (fetched 2026-10-04) and the v0.2.1 through v0.2.4 train of 2026-10-08 to 2026-10-09 (v0.2.3 the Electron wasm and diff-scroll fixes, v0.2.4 the diffr monorepo import with up to 8.5x faster diff loading), fetched 2026-10-09.
- https://hn.algolia.com/api/v1/items/49833867 - the thread text and comment tree grounding the skeptical and categorical commentary, fetched 2026-10-04.
- https://api.github.com/repos/devdotfast/whiteboard/releases/tags/v0.3.0 - the October 16 "big one": experimental SSH remote hosts, the host-installed and self-updating Whiteboard server, remote Ask Agent, LSP, and source windows, and the CodeOSS trust model, fetched 2026-10-17
- https://api.github.com/repos/devdotfast/whiteboard/releases/tags/v0.3.1 - open-in-editor handoffs and the telemetry addition for the 0.3.0 features, fetched 2026-10-17
- https://api.github.com/repos/devdotfast/whiteboard/releases/tags/v0.3.2 - the Windows-only auto-update fix (stop the MCP server before a Windows update), fetched 2026-10-17
- https://api.github.com/repos/devdotfast/whiteboard/releases/tags/diffr%2F0.1.24 - the November 22 diffr release notes: read-only hosts adding selection actions, marks, and margin notes to the document, and the telemetry key shipped in Windows releases, fetched 2026-11-25
- https://api.github.com/repos/devdotfast/whiteboard/releases/tags/diffr%2F0.1.25 - the December 5 diffr release notes: highlighted spans in the protocol, WIT, and context plugin, the diffr-web port onto the native plugin-sdk with wasm32 shims, diffr-core decoupled from tree-sitter behind a ParseProvider trait, and a 64-grammar WASM build, fetched 2026-12-05
