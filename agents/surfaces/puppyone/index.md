---
title: puppyone
created: 2026-10-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, surfaces, ai-editors, open-source, agent-context]
readability: 3
audience_notes: >
  Engineers and technical teams choosing where agents should work when the job spans code
  and business documents, and anyone tracking the editor generation that treats the folder,
  not the chat, as the product.
  Assumes you know what a coding-agent CLI and a git diff are.
---

puppyone is a free, Apache-2.0 desktop editor that opens any folder on your machine and lets AI agents work in it, tracking every change in Git down to a redline view for Word documents.

**Its bet is that the folder, not the chat or the editor project, is the durable unit of agent work: agents come and go, your folder stays, and every change any of them made is one rollback away.**

## What it is

An Electron desktop app for macOS and Windows (or an npm-installed CLI) that renders documents, spreadsheets, slides, PDFs, images, audio and video, 3D models, and code in place, so an agent works in the same folder you open.
Agents connect four ways: a built-in puppyone Agent (trial credit, then pay as you go, or your own API key or local model), a bundled WorkBuddy agent, your installed coding CLIs (Claude Code, Codex, OpenCode, Cursor, Pi), and through the optional puppyone Cloud, consumer agents such as ChatGPT, Claude, and Manus or any MCP client.
Every write lands in Git automatically: text gets line diffs, Word documents get a tracked-changes redline, binaries get a change summary, and any file or the whole folder rolls back to an earlier version.
The same vendor runs a cloud service of the same name that its docs call a Context File System: SaaS connectors (Notion, GitHub, Gmail, Google Drive, Airtable) mounted into one file tree, per-agent access points scoped by path, audit logs, and distribution over MCP, REST, CLI, or local sync; the desktop app's cloud panel is Early Access.
The maker is puppyone Tech Pte Ltd, and desktop telemetry is two documented pseudonymous events you can switch off.

## Status

**Active and very young, with zero independent coverage.**
The repository was created 2026-06-29 and shows 1,331 stars and 124 forks as of 2026-10-27, with commits landing the same day.
The desktop train reached the v0.4 line with signed and notarized builds: v0.4.0 (October 28), then v0.4.1 and v0.4.2 (both November 5), then v0.4.3 and v0.4.4 (both November 11), carrying build and mirror metadata, with v0.4.4's entry additionally naming its two changes through PR titles (a Whiteboard feature with native login networking, and proxy-aware sign-in), and v0.7.2 (December 29, the signed and notarized desktop release promoted from internal v0.7.2-internal.104, its body naming the build commit alone) above v0.7.1 (December 28, the signed and notarized desktop release promoted from internal v0.7.1-internal.97, its body naming the build commit alone) above v0.7.0 (December 25, the signed and notarized desktop release promoted from internal v0.7.0-internal.91, its body naming the build commit alone) above v0.6.2 (December 21, the signed and notarized desktop release, its body naming the build commit alone) above v0.6.1 (December 17, the signed and notarized macOS build beside the unsigned Windows x64 Rust GPUI bundle, promoted from internal release v0.6.1-internal.82 with binaries mirrored at downloads.puppyone.ai, its What's Changed naming the CI verification of the Host and live suites with stabilized native checks, the personal Home opening and Screen binding to the selected machine, and mobile Agent sessions unified with account isolation and non-waking history, through PR titles) above v0.6.0 (December 14, a signed and notarized macOS build beside the Windows x64 Rust GPUI bundle kept unsigned, promoted from internal release v0.6.0-internal.78 with binaries mirrored at downloads.puppyone.ai and matching SHA-256 metadata, its What's Changed naming the v0.5.1 promotion to main and secure-credential-storage errors localized and failing before the browser opens, both through PR titles) above v0.5.1 (November 28) as the earlier stables: a signed and notarized macOS build beside the first Windows bundle (unsigned) with binaries mirrored at downloads.puppyone.ai, whose What's Changed names the cross-platform Windows and Linux desktop architecture landing (PR #130 and #131) alongside the interrupted v0.4.4 upload recovery, written through PR titles, and a host-v0.1 prerelease line opening above it (host-v0.1.0 on December 10 through host-v0.1.3 on December 11, each body the same one-liner naming the headless PuppyOne Host for cloud computers, pinned per build by sha256).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=puppyone-ai/puppyone&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=puppyone-ai/puppyone&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=puppyone-ai/puppyone&type=date&legend=top-left" />
</picture>

A Hacker News search returns no story about the project through 2026-12-18, only substring matches, and no third-party review has appeared; the footprint is the repository and the vendor's own site.
The dual identity is the thing to watch, and the two sides are converging: the README now headlines "the (local & cloud) folder built for your agents" and documents self-hosting the cloud through a separate repository, the agent table widened (Hermes joining locally, ChatGPT Web, Grok Bot, Manus, Muse, and Viktor reachable cloud-only), and the docs still sell a governed context file system, with the Meirtz context-engineering list carrying it under that second label.

## Strengths

- **Agent-swap without migration is the core promise, and it holds**: the same plain folder serves coding CLIs today and a different agent tomorrow, which is the portability most editors only approximate.
- Git-tracked changes with redlines give agent review a format non-engineers already read.
- The format list (DOCX, XLSX, PPTX, PDF, 3D) reaches work the code editors ignore.
- Per-agent access points with path scoping are a cleaner answer than shared credentials.

## Cautions

- **The product's center of gravity is business context, not code**: the vendor's own docs say not to use it as a code repository host, so the coding support is genuine but not the spine.
- The two-sided story (desktop editor versus context file system) is still settling, and the cloud side is Early Access.
- Young and fast-moving; expect churn.
- Zero third-party coverage means every claim beyond the vendor's own is untested.

## Pricing

The desktop app is free and open source; the built-in agent runs on trial credit, then pay as you go, or on your own API key or local model at no charge.
The cloud plans are Free $0 (one editing member, five cloud computer hours a month, 1 GB storage, one cloud computer, 100 MB single files, 30-day history), Pro at $20 for one person (40 cloud computer hours, 10 GB storage, five cloud computers, 1 GB files, 30-day history), and Team at $40 per paid seat from one seat (100 cloud computer hours, 20 GB storage, 20 cloud computers, and 365-day history per seat, pooled within the team, activity logs included), as of 2026-12-23; the November Spaces ladder with its $20 Team, $40 Enterprise, and monthly packs is gone, and the meter renamed from cloud agent hours to cloud computer hours with per-seat computer counts. Remote viewing and control require an active paid seat even between your own computers; local use stays free.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-27 | Cloud plans | Baseline: Free $0, Developer $19/project/mo, Team $99/project/mo, Enterprise custom. | [puppyone pricing](https://www.puppyone.ai/pricing.md) |
| 2026-11-29 | Cloud plans | Restructured around Spaces: Free $0 (1 editing member, 1 project, 1 GB, 5 cloud agent hours/mo), Team $20 per paid seat from 1 seat (20 projects, 10 GB, 40 pooled cloud agent hours per seat), Enterprise $40 per paid seat from 1 seat (adds Team collaboration and project audit records); the per-project Developer $19 and Team $99 plans retired. | [puppyone pricing](https://www.puppyone.ai/pricing.md) |
| 2026-12-18 | Enterprise | Enterprise storage raised from 10 GB to 20 GB per seat (Team collaboration and project audit records already included) and monthly packs added to Team and Enterprise at $5 per 100 cloud agent hours or $5 per 10 GB storage; Free and Team unchanged. | [puppyone pricing](https://www.puppyone.ai/pricing.md) |
| 2026-12-23 | Cloud plans | Ladder replaced again: Pro introduced at $20 (40 cloud computer hours, 10 GB, five computers), Team raised from $20 to $40 per paid seat (100 cloud computer hours, 20 GB, 20 computers, and 365-day history per seat), Enterprise retired and the monthly packs withdrawn (the page states no add-ons or automatic overage fees); the meter renamed from cloud agent hours to cloud computer hours. | [puppyone pricing](https://www.puppyone.ai/pricing.md) |

## Compared to

- [Nimbalyst](../nimbalyst/index.md): the richer co-editing workspace for people and agents on code and documents; pick it for per-block diff review of editor artifacts, puppyone for a plain folder any agent already knows how to work in.
- [Cate](../cate/index.md): the canvas of agent terminals for hands-on supervision; puppyone is for leaving agents in a folder and reviewing what they wrote.
- [OpenChamber](../openchamber/index.md): the OpenCode session cockpit; choose it for parallel session management, puppyone for document-heavy shared work.

## Bottom line

**Recommended for engineers and technical teams who want coding CLIs and general agents working in one ordinary folder with reversible, reviewable changes.**
Not for anyone needing a session grid, scheduled work, or a product with an independent track record.

## Changes

- 2026-10-27 - Created from the context-engines scanner handoff (surfaced by the Meirtz context-engineering list under a context-filesystem label), admitted as a local-first agent editor with the dual-positioning caution recorded.
- 2026-11-06 - Rotation re-verification, all cited URLs re-fetched live: the zero-footprint HN search, the Context File System docs, and the cloud pricing ladder (Free, Developer $19, Team $99) all stand; recorded the desktop release train reaching v0.4.2 (November 5, signed and notarized builds carrying no written changelog), the README and site now pitching the local and cloud folder with the cloud side self-hostable through a separate repository, and the agent table widened with Hermes locally and five consumer agents cloud-only.
- 2026-11-13 - Volatile re-verification on the released signal, recorded v0.4.3 and v0.4.4 (both November 11, signed and notarized builds whose notes still carry build and mirror metadata only) as the new latest desktop releases.
- 2026-11-17 - Volatile re-verification on the pushed signal, release train unchanged at v0.4.4, and corrected the release-notes reading: v0.4.4's entry does carry written content, naming a Whiteboard feature with native login networking and proxy-aware sign-in through two PR titles, where the November 13 pass recorded the 0.4.x notes as build and mirror metadata only.
- 2026-11-19 - Volatile re-verification on the pushed signal resolved per the default-branch ruling: pushed_at reads 2026-11-19 on side branches while the default branch's latest commit sits at 2026-11-11 (the v0.4.4 upload recovery), release train unchanged at v0.4.4.
- 2026-11-29 - Rotation re-verification, all cited URLs re-fetched live, and recorded v0.5.1 (November 28, the signed and notarized macOS build beside the first unsigned Windows bundle, its What's Changed naming the cross-platform Windows and Linux desktop architecture through PR titles) as the new latest release; the cloud pricing was restructured around Spaces (Free $0 with 5 cloud agent hours, Team $20 per paid seat, Enterprise $40 per paid seat, the per-project Developer and Team plans retired), recorded in the Pricing section and a Price history row.
- 2026-12-01 - Volatile re-verification on the pushed signal: the repository pushed November 30, 2026 (Apache-2.0, not archived), the release train unchanged at v0.5.1 (November 28).
- 2026-12-04 - Volatile re-verification on the pushed signal: the repository pushed December 3, 2026 (Apache-2.0, not archived), the release train unchanged at v0.5.1 (November 28).
- 2026-12-09 - Volatile re-verification on the pushed signal: the repository pushed December 9, 2026 (Apache-2.0, not archived), the release train unchanged at v0.5.1 (November 28).
- 2026-12-10 - Volatile re-verification on the pushed signal: the repository pushed December 10, 2026 (Apache-2.0, not archived), the release train unchanged at v0.5.1 (November 28).
- 2026-12-11 - Volatile re-verification on the pushed signal: the repository pushed December 11, 2026 (Apache-2.0, not archived), the release train unchanged at v0.5.1 (November 28).
- 2026-12-13 - Volatile re-verification on the pushed and released signals: the repository pushed December 13, 2026 (Apache-2.0, not archived), the desktop train unchanged at v0.5.1 (November 28) with a host-v0.1 prerelease line opening above it (host-v0.1.0 on December 10 through host-v0.1.3 on December 11, each body the same one-liner naming the headless PuppyOne Host for cloud computers, pinned per build by sha256).
- 2026-12-15 - Volatile re-verification on the pushed and released signals, recorded v0.6.0 (December 14, the signed and notarized macOS build beside the unsigned Windows x64 Rust GPUI bundle, promoted from internal v0.6.0-internal.78 with mirrored SHA-256 metadata, its notes naming the v0.5.1 promotion to main and the localized secure-credential-storage errors through two PR titles) as the new latest desktop release above v0.5.1; the repository pushed December 14 (Apache-2.0, not archived).
- 2026-12-17 - Volatile re-verification on the pushed signal: the repository pushed December 17, 2026 (Apache-2.0, not archived), the release train unchanged at v0.6.0 (December 14) with the host-v0.1 prerelease line unchanged since December 11.
- 2026-12-18 - Rotation re-verification with every cited URL re-fetched live: recorded v0.6.1 (December 17, the signed and notarized macOS build beside the unsigned Windows x64 Rust GPUI bundle, promoted from internal v0.6.1-internal.82, its What's Changed naming the Host and live-suite CI verification with stabilized native checks, the personal Home with Screen bound to the selected machine, and unified mobile Agent sessions through PR titles) as the new latest desktop release above v0.6.0, published after that day's pass had fetched; the pricing re-read with Enterprise's storage raised to 20 GB and monthly packs added to Team and Enterprise, recorded in Pricing and a Price history row; the HN search re-run still finding only substring matches; the repository stands pushed December 17, 2026 (Apache-2.0, not archived).

- 2026-12-23 - Rotation re-verification with every cited URL re-fetched live (all 200): recorded v0.6.2 (December 21, the signed and notarized desktop release, its body naming the build commit alone) above v0.6.1, and recorded the pricing page's ladder replacement, Pro introduced at $20, Team raised from $20 to $40 per paid seat with computer counts and 365-day history, Enterprise retired with the monthly packs withdrawn, and the meter renamed from cloud agent hours to cloud computer hours; the repository pushed December 22, 2026 (Apache-2.0, not archived).

- 2026-12-26 - Volatile re-verification on the pushed and released signals: recorded v0.7.0 (December 25, signed and notarized desktop build with a metadata-only body) above v0.6.2 as the train head, the repository pushed December 25.
- 2026-12-28 - Volatile re-verification on the pushed and released signals: recorded v0.7.1 (December 28, signed and notarized desktop build promoted from internal v0.7.1-internal.97, metadata-only body) above v0.7.0 as the train head, the repository pushed December 28.

- 2026-12-29 - Volatile re-verification on the pushed and released signals, recorded v0.7.2 (December 29, promoted from internal v0.7.2-internal.104, its body naming the build commit alone) above v0.7.1 as the desktop train's head.

- 2027-01-01 - Volatile re-verification on the pushed signal: the repository pushed January 1, 2027 (Apache-2.0, not archived), the desktop train unchanged at v0.7.2 (December 29).

## See also

- [Nimbalyst](../nimbalyst/index.md) - the co-editing workspace neighbor with the same agents-swap stance and richer editors
- [Cate](../cate/index.md) - the canvas workspace supervising the same parallel-agent problem from the terminal side
- [OpenChamber](../openchamber/index.md) - the session cockpit that shares the your-machines-only stance on where work runs
- [Surface Feature Matrix](../surface-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/puppyone-ai/puppyone - repository, Apache-2.0, 1,331 stars and 124 forks as of 2026-10-27 (GitHub API); re-fetched 2026-12-01 (pushed 2026-11-30, not archived); re-fetched 2026-12-18 (pushed 2026-12-17, not archived)
- https://raw.githubusercontent.com/puppyone-ai/puppyone/main/README.md - the desktop editor: formats, the agent connection table, Git tracking with redlines, the telemetry contract
- https://www.puppyone.ai/ - the site's positioning and developer entry points (CLI, REST API, MCP, agent auth)
- https://www.puppyone.ai/en/docs - the Context File System framing: connectors, access points, audit logs, distribution channels
- https://www.puppyone.ai/pricing.md - the cloud plans, fetched 2026-10-27 (Free, Developer $19, Team $99, Enterprise custom), re-fetched 2026-11-04 and again 2026-11-06 (unchanged), and re-fetched 2026-11-29 restructured around Spaces (Free $0, Team $20 per paid seat, Enterprise $40 per paid seat, the per-project plans retired), re-fetched 2026-12-18 with Enterprise's storage raised to 20 GB per seat and monthly packs added to Team and Enterprise ($5 per 100 cloud agent hours or $5 per 10 GB storage)
- https://api.github.com/repos/puppyone-ai/puppyone/releases - the desktop v0.4 train (v0.4.0 October 28, v0.4.1 and v0.4.2 November 5, v0.4.3 and v0.4.4 November 11, 2026), signed and notarized builds whose notes carry build and mirror metadata only, fetched 2026-11-13; re-fetched 2026-11-29 with v0.5.1 (November 28, signed and notarized macOS beside the first unsigned Windows bundle, mirrored at downloads.puppyone.ai) above them, its What's Changed naming the cross-platform Windows and Linux desktop architecture (PR #130 and #131) and the v0.4.4 upload recovery, re-fetched 2026-12-15 with v0.6.0 (December 14) above it, re-fetched 2026-12-18 with v0.6.1 (December 17) above v0.6.0
- https://hn.algolia.com/api/v1/search?query=puppyone&tags=story - the zero-coverage footprint evidence, fetched 2026-10-27, re-fetched 2026-11-06 (still only substring matches), re-fetched again 2026-12-18 (79 hits, still only substring matches)
