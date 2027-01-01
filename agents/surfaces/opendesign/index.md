---
title: OpenDesign
created: 2026-12-02
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, surfaces, ai-editors, design, open-source, agent-workspace]
readability: 3
audience_notes: >
  Engineers and technical leads who want the coding-agent CLI they already run to produce design artifacts (prototypes, decks, images, motion) instead of adopting another agent product, and anyone tracking the agent workspaces that wrap the CLIs you already pay for.
  Assumes you know what a coding-agent CLI, MCP, and BYOK mean.
---

OpenDesign is a free, Apache-2.0, local-first design agent workspace that turns the coding-agent CLIs already on your PATH into the design engine behind prototypes, websites, decks, images, and motion graphics.

**Its bet is that the agent is not the product: the `claude`, `codex`, or `cursor-agent` you already pay for becomes a designer through skills, an MCP server, and a design-system contract, and the workspace is the surface where the team reviews what it made.**

## What it is

A desktop app for macOS (Apple Silicon and Intel) and Windows x64, with no prebuilt Linux artifact (tracked in issue #4368), plus Docker, Sealos, and from-source installs; the nexu-io organization publishes it as open-source TypeScript under Apache-2.0, and bundled skills and templates keep their own licenses.
It ships no agent of its own: the coding-agent CLIs on your PATH (Claude Code, Codex CLI, Cursor, VS Code and GitHub Copilot, OpenCode, OpenClaw, Antigravity, Cline, Trae, Kimi CLI, Kiro, Pi, Mistral Vibe, Hermes Agent, and more) are the engine, reached through per-agent install scripts (`od mcp install <agent>`), a stdio MCP server that is read-only by default and binds to 127.0.0.1, and one native runtime adapter (DeepSeek Harness).
Every render reads the active package's `DESIGN.md` as the brand contract; the repository ships 151 design-system packages, 100 or more functional skills, a separate rendering-template catalog, and a plugin model where plugins carry workflows, skills carry agent behavior, templates carry rendering blueprints, and design systems carry the brand.
A BYOK proxy exposes Anthropic, OpenAI, Azure, Google, Ollama, and SenseAudio endpoints under `/api/proxy/.../stream` when no CLI is installed, and the artifacts are HTML and CSS you hand back to an engineering agent, or PPTX, PDF, and MP4 exports.
Projects run locally or in your own deployment, and cloud model and OpenDesign Cloud requests go to those services; the README states that product analytics and session replay are consent-gated while scrubbed safety and reliability telemetry is always on.

## Status

**Active, seven months old, and already past 110,000 stars, which is the number to argue with.**
The repository was created 2026-04-28 and shows 110,664 stars, 12,472 forks, and 1,501 open issues as of 2026-12-02, with a push the same day; the organization behind it was created 2026-02-24 and describes itself as "the open-source stack for your design system".
The release train runs on a desktop line: v0.25.0 (October 15), v0.26.0 (October 20) and v0.26.1 (October 22), then v0.27.0 (November 4), v0.27.1 (November 10), v0.27.2 (November 19, a reliability patch for quota-reset and failure signals), and v0.27.3 (December 2, all nine Cloud image models in the picker including Seedream 5.5, Seedream 5.0 Flash, and the GPT Image 2.6 Flare and Sunburst pair, a larger Cloud image and video catalog, previews restored in the design library, and desktop sign-in and quitting fixes), then open-design-v0.27.4 (December 9, a stable-channel build whose release body carries the signed macOS and Windows packaging metadata and an E2E report while pointing at the changelog, whose unreleased section at that tag records the owner-sharing publication polish and the retirement of the official Nix flake and Home Manager/NixOS modules) as the latest, with a new OpenDesign desktop beta train opening beside it on December 25: OpenDesign 1.0.0-beta.1 and beta.2 (both December 25, a new Mac-only OpenDesign desktop app requiring macOS 13, the beta.2 body carrying the DMG install steps), 1.0.0-beta.3 (December 26, the first Windows beta, tested on virtual machines only so far, with downloads waiting to finish on quit or account switch and session-expiry project recovery), and 1.0.0-beta.4 (December 27, projects opening in separate windows with New Window, Continue Last Project reopening the last project after an access check, and the Mac app keeping downloads running in the background when the last window closes), then 1.0.0-beta.5 (December 29, better groundwork for Windows updates with the restart-to-install flow changed) and 1.0.0-beta.6 (December 29, crash and stability reports optional and off by default with sharing behind an explicit opt-in), then desktop-next 1.0.0-beta.10 (December 31, the OpenDesign logo shown while Studio loads on Windows instead of a blank window, and draft-saved checks before a window closes, the app quits, the account switches, or a restart for an update, with attachments and half-typed text included) above desktop-next 1.0.0-beta.7 (December 30, Continue Last Project reopening the latest chat, Design, or TV project after a restart, Windows returning the app to the front after browser sign-in with the taskbar flashing when blocked, new Windows windows opening offset from the one they came from, an interrupted-sign-in notice when the work changed during confirmation, and Save As dialogs titled in the interface language), beside a Desktop Next Updates release entry (December 27) whose body says its files are for automatic updates and points installation at the separate desktop beta release; the `od` CLI on npm is versioned separately (6.0.2).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=nexu-io/open-design&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=nexu-io/open-design&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=nexu-io/open-design&type=date&legend=top-left" />
</picture>

Independent coverage exists and splits two ways.
Hacker News carried "Open Design: Use Your Coding Agent as a Design Engine" at 232 points and 92 comments on 2026-05-02, four days after the repository was created, and its top comments bracket the skepticism: one reader calls the README's voice "Claude-salesman style", and another notes the repository had 14,000 stars within a week and was gaining about 1,400 a day.
A follow-up question thread, "Viable open source Claude Design alternative?", drew 26 points and 7 comments on 2026-05-14, where the asker found the output "nowhere near the same level of polish or consistency as Claude Design" on GPT-5.5, a second reader agreed it was decent but less polished, and the recommendations went to Google Stitch; a 1-point link post on 2026-10-13 is the only other story as of 2026-12-02.

## Strengths

- **No new agent to buy**: the design engine is a CLI subscription you already hold, swappable with one click, and the artifacts are plain HTML and CSS an engineering agent can continue.
- `DESIGN.md` as a brand contract beside 151 design-system packages makes the output look like your brand by default rather than like a template.
- The security model is conservative for a local tool: a read-only stdio MCP server bound to loopback, LAN exposure only through explicit `OD_BIND_HOST` and `OD_ALLOWED_ORIGINS`, and SSRF blocked at the proxy edge.
- Apache-2.0 with a lineage table that names what it borrows (huashu-design, open-codesign, multica, awesome-design-md, HyperFrames, among others).

## Cautions

- **The star count is the marketing, and the velocity is the tell**: 110,664 stars in seven months, a README banner celebrating 100K, a "1st Collaborative AI Design Agent Workspace" headline, and an HN reader's exact-1,400-a-day observation; read the figure as reach, not as a verdict.
- The output is design, not code: the engineering handoff is an HTML file, so this note sits among coding surfaces as the workspace that drives your coding agents, not as an IDE.
- No prebuilt Linux desktop build, and the compatibility story is inconsistent inside one README (a table of nineteen agent clients, "16+ CLIs supported" in prose, and an image caption claiming twenty-six).
- The paid side is credit-metered with sharp edges: credits reset every cycle with no rollover, Free-plan credits cannot fund API calls, plans upgrade mid-cycle but never downgrade, and yearly cancellations are not refunded.
- The paid ladder is promo-heavy (first-month discounts, a doubled-credits 100K-stars offer, a Black Friday ladder in the pricing FAQ), so the prices below are a dated snapshot.

## Pricing

The desktop app and the self-hosted stack are free and Apache-2.0, and the agent is your own coding CLI subscription or key, so the core loop costs nothing beyond that.
The vendor sells model credits under OpenDesign Go, one subscription for the whole team with unlimited members, free invites, and shared credits and concurrency: Go at $10 a month (first month $8, or $84 a year) for up to $220 of Coding Plan credits and 10 shared concurrent tasks, Go Plus at $20 a month (first month $16, or $168 a year) for up to $310 (up to $290 Coding Plan plus $20 Top Models) and 20 tasks, Go Pro at $100 a month (first month $80, or $840 a year) for up to $780 and 30 tasks, and Go Max at $200 a month (first month $160, or $1,680 a year) for up to $1,410 and 50 tasks, as of 2026-12-02.
Go Ultra joined above Go Max, first recorded 2026-12-17: $600 a month against a $1,000 regular monthly price during the Year-End Sale, or $400 a month billed yearly ($4,800 the first year), carrying up to $6,000 a month of Coding Plan credits beside $2,000 of included credits (an $8,000 total monthly pool), 100 shared concurrent tasks, and 365-day unlimited windows on the flagship models.
A Free plan carries no recurring credits and its credits cannot fund API calls; BYOK works on every plan including Free.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-02 | OpenDesign Go | Baseline: Free $0 (no recurring credits, none usable for API calls); Go $10/mo (first month $8, $84/yr; up to $220 Coding Plan credits, 10 shared concurrent tasks); Go Plus $20/mo (first month $16, $168/yr; up to $310, 20 tasks); Go Pro $100/mo (first month $80, $840/yr; up to $780, 30 tasks); Go Max $200/mo (first month $160, $1,680/yr; up to $1,410, 50 tasks); unlimited members on every tier. | [OpenDesign pricing](https://open-design.ai/pricing) |
| 2026-12-17 | Go Ultra | New top tier above Go Max: $600/mo against a $1,000 regular monthly price, or $400/mo billed yearly ($4,800 first year); up to $6,000/mo Coding Plan credits beside $2,000/mo included credits ($8,000/mo total pool), 100 shared concurrent tasks, 365-day unlimited windows. | [OpenDesign pricing](https://open-design.ai/pricing) |

## Compared to

- [puppyone](../puppyone/index.md): the plain-folder editor where coding CLIs and general agents work on documents and code; pick puppyone when the work is the folder's contents, OpenDesign when the deliverable is a designed artifact under a brand contract.
- [Nimbalyst](../nimbalyst/index.md): the co-editing workspace with per-block diffs for humans and agents on markdown, diagrams, and code; Nimbalyst for review-heavy shared editing, OpenDesign for brand-contracted design generation.
- [Whiteboard](../whiteboard/index.md): the canvas where coding agents draw their work as diagrams, traces, and diffs for human review; Whiteboard explains code, OpenDesign produces design.

## Bottom line

**Recommended for engineers who already run Claude Code, Codex, or Cursor and want design artifacts under their own brand contract without adopting a second agent.**
Not for Linux desktop users, anyone who needs a write-capable agent surface for code, or teams wary of a seven-month-old project whose growth curve is its loudest feature.

## Changes

- 2026-12-02 - Created from the cross-category scanner handoff, admitted as a surfaces workspace on the design-os-studio line (the agent workspace that runs your own coding agents) with the star-velocity and credit-metering cautions recorded.
- 2026-12-04 - Volatile re-verification on the released signal, recorded v0.27.3 (December 2, more Cloud image models in the picker with a larger Cloud image and video catalog, design-library previews restored, and desktop sign-in and quitting fixes) as the latest release above v0.27.2; the repository pushed December 4 (Apache-2.0, not archived).
- 2026-12-05 - Volatile re-verification on the pushed signal: pushed_at reads December 5, 2026 while the default branch's latest commit is dated December 3 (Apache-2.0, not archived), the release train unchanged at v0.27.3 (December 2).
- 2026-12-09 - Volatile re-verification on the pushed signal: pushed_at reads December 9, 2026 (Apache-2.0, not archived), the release train unchanged at v0.27.3 (December 2).
- 2026-12-10 - Volatile re-verification on the pushed and released signals, recorded open-design-v0.27.4 (December 9, a stable-channel build whose body carries the signed packaging metadata and an E2E report while pointing at the changelog, whose unreleased section at that tag records the owner-sharing publication polish and the retired official Nix flake and Home Manager/NixOS modules) as the latest above v0.27.3; the repository pushed December 10 (Apache-2.0, not archived).
- 2026-12-11 - Volatile re-verification on the pushed signal: the repository pushed December 11, 2026 (Apache-2.0, not archived), the release train unchanged at open-design-v0.27.4 (December 9).
- 2026-12-13 - Volatile re-verification on the pushed signal: the repository pushed December 13, 2026 (Apache-2.0, not archived), the release train unchanged at open-design-v0.27.4 (December 9).
- 2026-12-15 - Volatile re-verification on the pushed signal: the repository pushed December 15, 2026 (Apache-2.0, not archived), the release train unchanged at open-design-v0.27.4 (December 9).
- 2026-12-17 - Rotation re-verification with every cited URL re-fetched live (8 answering 200, the two api.github.com URLs answering 403 to the batched fetch while the authenticated gh api reads them and the two open-design.ai pages answering 403 to scripted fetchers while the alternate fetcher reads them in full, so no dead source): the release train unchanged at open-design-v0.27.4 (December 9), the changelog at that tag standing, the od CLI re-read at 6.0.2, the repository pushed December 17, 2026 (Apache-2.0, not archived), and the pricing page re-read with the Go, Go Plus, Go Pro, and Go Max ladder and prices unchanged but a new Go Ultra tier above Go Max, recorded in Pricing and Price history, with the site's Year-End Sale running and its stats banner now reading 21 Coding Agents beside the README's inconsistent counts.
- 2026-12-18 - Volatile re-verification on the pushed signal: the repository pushed December 18, 2026 (Apache-2.0, not archived), the release train unchanged at open-design-v0.27.4 (December 9).

- 2026-12-22 - Volatile re-verification on the pushed signal: the repository pushed December 22, 2026 (Apache-2.0, not archived), the release train unchanged at open-design-v0.27.4 (December 9).

- 2026-12-23 - Volatile re-verification on the pushed signal: the repository pushed December 23, 2026 (Apache-2.0, not archived), the release train unchanged at 0.27.4 (December 9).
- 2026-12-28 - Volatile re-verification on the pushed and released signals: recorded the new OpenDesign desktop beta train 1.0.0-beta.1 through beta.4 (December 25 through 27, Mac-only at first with beta.3 the first Windows beta) and the Desktop Next Updates auto-update channel entry (December 27) above the stable line, unchanged at open-design-v0.27.4 (December 9), the repository pushed December 28.

- 2026-12-29 - Volatile re-verification on the pushed signal, recorded desktop betas 1.0.0-beta.5 (December 29, the Windows update restart flow changed) and 1.0.0-beta.6 (December 29, crash and stability reports optional and off by default with sharing behind an explicit opt-in) above beta.4 as the beta train's head; the stable channel unchanged at open-design-v0.27.4 (December 9).

- 2026-12-31 - Volatile re-verification on the pushed signal, recorded desktop-next 1.0.0-beta.7 (December 30, Continue Last Project reopening after a restart, Windows sign-in focus fixes, and Save As dialogs in the interface language) as the beta train's new head above beta.6; the stable channel unchanged at open-design-v0.27.4.

- 2027-01-01 - Volatile re-verification on the pushed and released signals, recorded desktop-next 1.0.0-beta.10 (December 31, the OpenDesign logo shown while Studio loads on Windows instead of a blank window, and draft-saved checks before close, quit, account switch, or update restart, attachments included) as the beta train's new head above beta.7; the stable channel unchanged at open-design-v0.27.4 and the repository pushed January 1, 2027 (Apache-2.0, not archived).

## See also

- [puppyone](../puppyone/index.md) - the folder editor that shares the your-own-agents stance with a code-and-documents deliverable
- [Nimbalyst](../nimbalyst/index.md) - the co-editing workspace neighbor for review-heavy shared artifacts
- [Whiteboard](../whiteboard/index.md) - the canvas where agents draw their work for human review
- [Surface Feature Matrix](../surface-feature-matrix/index.md) - the category comparison this note joins

## References

- https://api.github.com/repos/nexu-io/open-design - repository metadata: Apache-2.0, created 2026-04-28, 110,664 stars, 12,472 forks, 1,501 open issues, pushed 2026-12-02, not archived
- https://raw.githubusercontent.com/nexu-io/open-design/main/README.md - the positioning, platform table, agent compatibility table, `od mcp install`, BYOK proxy presets, security model, lineage, and license note
- https://raw.githubusercontent.com/nexu-io/open-design/main/LICENSE - the Apache License 2.0 text
- https://api.github.com/repos/nexu-io/open-design/releases - the v0.25 to v0.27.2 release line with dates
- https://github.com/nexu-io/open-design/releases/latest - the Open Design 0.27.4 release page (December 9, 2026): a stable-channel build whose body carries the R2 metadata, the E2E report, and the signed macOS arm64/x64 and Windows x64 packaging notes, and points at CHANGELOG.md for the full notes, fetched 2026-12-10
- https://raw.githubusercontent.com/nexu-io/open-design/open-design-v0.27.4/CHANGELOG.md - the changelog at the v0.27.4 tag: the unreleased section recording the owner-sharing publication polish and the retirement of the official Nix flake and Home Manager/NixOS modules, fetched 2026-12-10
- https://open-design.ai/pricing - the OpenDesign Go ladder and Free plan terms, fetched 2026-12-02
- https://open-design.ai/ - the site's positioning and the 100K-stars Go promotion
- https://registry.npmjs.org/od/latest - the `od` CLI package, version 6.0.2
- https://hn.algolia.com/api/v1/search?query=open-design.ai&tags=story - the story record, fetched 2026-12-02
- https://news.ycombinator.com/item?id=47985750 - the 232-point launch thread and its top comments
- https://news.ycombinator.com/item?id=48140859 - the skeptical "Viable open source Claude Design alternative?" question thread
