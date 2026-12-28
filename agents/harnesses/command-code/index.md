---
title: Command Code
created: 2026-10-05
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, coding-agents, harnesses, open-models, personalization, closed-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers choosing a terminal coding agent for open-weight models on a budget, and anyone evaluating whether a
  personalization layer can carry a closed client. Assumes you know what BYOK, MCP, and prompt-cache hit rates mean.
---

Command Code is a closed-source terminal (plus desktop) coding agent from CommandCodeAI, the company formerly operating as Langbase, pitched as the best harness for open-weight models and differentiated by taste-1, a personalization model that learns your coding conventions from every accept, reject, and edit.

**Command Code is the first harness whose product is a learned model of you rather than a better loop, and the bet stands or falls on whether a large install base converts into trust in a closed client from a five-month-old pivot.**

## What it is

An npm-distributed CLI (`command-code`) plus a desktop app for macOS, Linux, and Windows, running interactive, headless (`-p`, `--yolo`), and background-sandbox sessions.
The signature mechanism is taste-1: interaction signals distill into project-level skills and personal memory, stored as human-readable markdown under `.commandcode/taste/`, and shareable across a team with `npx taste push` and `pull`.
The surface is complete for a young tool: `/skills`, `/commands`, `/mcp` servers, custom `/agents`, persistent `/memory`, plugins, session sharing, and ACP support so Zed-class editors can host it (`cmd acp`, shipped in v1.74.0).
Model access is the actual pitch: a vendor roster spanning Anthropic, OpenAI, Google, xAI, DeepSeek, Qwen, Kimi, GLM, and MiniMax, sold through credit bundles with per-model allowances and deal multipliers, with free stealth-preview models on every plan.
The company raised a $5 million seed led by Tom Preston-Werner, with Amjad Masad and Luca Maestri among the angels, per the Tech Stackups comparison, which is now that raise's only live source (the company's own home page no longer names it, 2026-12-19 re-read), and previously ran Langbase, which Tech Stackups reports processed about 1.2 billion agent runs per month.

## Status

**Active and fast-growing in distribution, with an evidence base that is mostly the vendor's own.**
The npm package's latest build is 1.100.3 (published December 24, 2026, after 1.100.2 on December 23 and 1.100.1 on December 19, and 1.100.0 and 1.99.1 on December 18, 1.99.0 and 1.98.1 on December 17, 1.98.0 and 1.97.0 on December 16, 1.96.3 on December 15, and 1.96.2 on December 14, taking 1.96.1 from December 8 through eleven more builds), the site's changelog counter still reading 468 releases as of 2026-11-07 while npm kept publishing, and the package did 265,293 downloads in the month of November 25 to December 24 (as of 2026-12-25, read through a dated-range query).
The `CommandCodeAI/command-code` repository has 4,132 stars as of 2026-10-15 (GitHub API) but hosts issues only: no source, no license, the client is closed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=CommandCodeAI/command-code&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=CommandCodeAI/command-code&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=CommandCodeAI/command-code&type=date&legend=top-left" />
</picture>

The first public release dates to about May 2026 (a 3-point Show HN on May 6), and the GOAT plan announcement drew 6 points in August; the site's home page claimed 100,000-plus developers and 40,000-plus paying customers when this note was written and carried neither claim on the 2026-12-19 re-read, numbers I could never verify from anywhere independent.
I treat the install count as the one solid signal and the discussion vacuum as a warning: a genuinely adopted tool usually leaves more community trace than this.

## Strengths

- **Open-model focus backed by harness engineering claims**: tool-call validation and repair on every model (about 1 million repairs per trillion tokens, it says), claimed 99-percent-plus cache hit rates, and free stealth-preview models (Space Bunny Alpha, Laguna S 2.1, the Ling 3.x line) on every plan.
- taste-1 is a genuinely different mechanism: conventions become learned, inspectable markdown files you can version and share, not rules files you maintain by hand.
- Aggressive pricing: $1/month entry with $10 of credits, and $70 of credits for $10 on the GOAT plan across roughly 50 models.
- BYOK breadth including local models, per the Tech Stackups model-flexibility table.

## Cautions

- **The client is closed and the trust model is the vendor's word**: no source repository, no license file, a privacy page, and a personalization layer that watches how you code.
- First-release quality was rough: Tech Stackups recorded 25 open issues filed within 48 hours of the May launch, all paste, crash, and integration failures.
- The efficiency claims are self-published: the token-efficiency and cache-rate benchmarks it leads are its own.
- A near-zero Hacker News footprint against the claimed install base, so treat the vendor's adoption numbers as marketing until independently confirmed.
- The price structure is genuinely complex: per-model allowances, effective-usage multipliers of up to 2x to 5x on deal models, a processing fee on every plan, and free models whose credits cost nothing only while capacity lasts.

## Pricing

Individual plans as of 2026-10-30: Go $1/month ($10 of credits, open models), GOAT $10/month (up to $100 of credits, 29-plus models per the pricing page's FAQ including GPT-5.6 Sol; the credit grant rose from $70), Pro $20/month (up to $110 of credits, premium models; rose from $80), Max 10x $100/month ($150 of credits), and Max 20x $200/month ($300 of credits), each plus a processing fee.
The Provider plan at $15/month is an OpenAI- and Anthropic-compatible API with zero markup; Teams is $40/month with pooled credits; Enterprise is custom.
Top-up credits are bought at model cost, roll over, and never expire; free stealth-preview models consume no credits while they last.
The 1.79.2 changelog entry (October 9) names Claude Haiku 5.5 joining the GOAT plan at the $20 default and Glyph Cluster added as a free model, the first closed Anthropic model the changelog has named on a plan ladder pitched on open models.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-05 | Individual plans | Baseline: Go $1/mo ($10 credits), GOAT $10/mo ($70 credits), Pro $20/mo ($80 credits), Max 10x $100/mo ($150 credits), Max 20x $200/mo ($300 credits), processing fee on each. | [commandcode.ai/pricing](https://commandcode.ai/pricing) |
| 2026-10-05 | Provider | Baseline: $15/mo API plan, OpenAI- and Anthropic-compatible endpoints, zero markup, rollover top-ups. | [commandcode.ai/pricing](https://commandcode.ai/pricing) |
| 2026-10-05 | Teams | Baseline: $40/mo with pooled credits and central admin. | [commandcode.ai/pricing](https://commandcode.ai/pricing) |
| 2026-10-30 | GOAT | Credit grant raised from $70 to up to $100 per month; the plan price is unchanged at $10. | [commandcode.ai/pricing](https://commandcode.ai/pricing) |
| 2026-10-30 | Pro | Credit grant raised from $80 to up to $110 per month; the plan price is unchanged at $20. | [commandcode.ai/pricing](https://commandcode.ai/pricing) |

## Compared to

- [Kimi Code](../kimi-code/index.md): the other challenger-model harness; Kimi Code is open source and tuned by its own model vendor, Command Code is closed and vendor-neutral across open models.
- [MiMo Code](../mimo-code/index.md): the other cheap-token open-weights play; MiMo Code is MIT and auditable, Command Code is closed with a personalization layer as the differentiator.
- [Claude Code](../claude-code/index.md): the premium closed rival; Command Code undercuts its entry price by an order of magnitude and bets open models plus harness repair close the gap.

## Bottom line

**Recommended for token-payers who want open-weight models in a polished harness and will accept a closed client plus self-reported benchmarks to get them.**
Not for open-client mandates, and not for anyone who needs independent evaluation before trusting an agent with their repository.

## Changes

- 2026-10-05 - Created from the same-day entrant scan, with the site, pricing page, npm registry, repository, third-party review, and Hacker News record fetched.
- 2026-10-07 - Added the CommandCodeAI/command-code star history chart to the Status section.
- 2026-10-07 - Recorded the npm build train moving to 1.75.1, 1.76.0, and 1.77.0 (October 6-7) and refreshed repository counters.
- 2026-10-08 - Recorded the npm train reaching 1.79.1 (four builds on October 7) and the site changelog counting 399 releases, with pricing and download totals unchanged on the same API windows.
- 2026-10-09 - Recorded the npm train reaching 1.79.2 (published October 8), the changelog counting 431 releases with the 1.79.2 entry naming Claude Haiku 5.5 on the GOAT plan at the $20 default and Glyph Cluster as a free model, the plan ladder re-verified unchanged, and download and repository counters refreshed.
- 2026-10-13 - Recorded the npm train reaching 1.81.0 (published October 12) after 1.80.0 the same day, and refreshed download and repository counters.
- 2026-10-17 - Recorded the npm train reaching 1.84.0 (published October 16) after 1.82.3 (October 15), and refreshed download counters.
- 2026-10-25 - Recorded the npm train reaching 1.88.0 (published October 23) after 1.84.0 (October 16), and pinned the changelog count to its 2026-10-17 reading.
- 2026-10-30 - Rotation re-verification, re-fetching every cited reference (all live): recorded the npm train reaching 1.88.2 (published October 29) and the changelog counting 468 releases, and recorded the credit-grant raises (GOAT $70 to up to $100, Pro $80 to up to $110) with Price history rows; download window refreshed via a dated-range query.
- 2026-11-07 - Rotation re-verification, re-fetching every cited reference (all live): recorded the npm train reaching 1.88.5 (published November 6) after 1.88.3 and 1.88.4, refreshed the monthly download window to 174,498 (October 8 to November 7, range query), and noted the site's changelog counter still reading 468 while npm kept publishing.
- 2026-11-14 - Recorded the npm train reaching 1.89.1 (published November 13) after 1.89.0 the same day, and refreshed the monthly download window to 196,115 (October 15 to November 14, range query).
- 2026-11-19 - Rotation re-verification, re-fetching every cited reference (all live): recorded the npm train reaching 1.91.1 (published November 18) after 1.89.2, 1.89.3, 1.90.0, 1.90.1, and 1.91.0, and refreshed the monthly download window to 217,553 (October 20 to November 19, range query).
- 2026-11-29 - Rotation re-verification, re-fetching every cited reference (all live): recorded the npm train reaching 1.93.5 (published November 27) after 1.92.0 and 1.93.0 (November 20), 1.93.1 and 1.93.2 (November 22), 1.93.3 (November 24), and 1.93.4 (November 25), refreshed the monthly download window to 247,598 (October 24 to November 23, range query), and noted the default branch's one commit since the last check (the clacketier mods-registry addition, #1181).
- 2026-12-09 - Rotation re-verification, re-fetching every cited reference (all live): recorded the npm train reaching 1.96.1 (published December 8) after 1.96.0, 1.95.0, 1.94.0, and 1.93.6, and refreshed the monthly download window to 270,602 (November 9 to December 9, range query); the changelog's release counter and its 1.79.2 entries ride a JS payload the fetch could not re-read this run.

- 2026-12-13 - Rotation re-verification, re-fetching every cited reference (all live): npm latest re-read at 1.96.1 (published December 8) still the newest build, the monthly window re-read at 282,622 (range-recalc drift, the as-of standing), every pricing figure and credit grant re-read unchanged, and the 1.79.2 changelog entries and the 48-hour launch-issue record re-read in raw HTML the text extractor drops, against the registry, the downloads API, the pricing, changelog, and comparison pages.

- 2026-12-19 - Rotation re-verification, re-fetching every cited reference (all live): recorded the npm train reaching 1.100.1 (published December 19) after 1.96.2 through 1.100.0 on December 14-18, refreshed the monthly download window to 270,823 (November 19 to December 18, range query), re-read every pricing figure and credit grant unchanged, re-read the 1.79.2 changelog entries in the raw payload with the 468 counter still absent from it, and recorded the home page no longer carrying the $5 million seed line or the 100,000/40,000 adoption claims it named at creation (the seed facts now resting on the Tech Stackups comparison), against the registry, the downloads API, the pricing and changelog pages, and the Algolia API.

- 2026-12-25 - Rotation re-verification, re-fetching every cited reference (all live): recorded the npm train reaching 1.100.3 (published December 24) after 1.100.2 (December 23), refreshed the monthly download window to 265,293 (November 25 to December 24, range query), re-read every pricing figure and credit grant unchanged, re-read the 1.79.2 Haiku and Glyph entries in the raw payload with the 468 counter still absent from it, and re-read the home page still carrying neither the seed line nor the adoption claims, against the registry, the downloads API, the pricing and changelog pages, and the raw payload.
- 2026-12-28 - Rotation re-verification, re-fetching every cited reference (all live): the npm latest still 1.100.3 (December 24) with the rolling 30-day downloads window re-read at 243,042, the changelog counter still absent from the payload with the 1.79.2 entries present, the pricing figures unchanged on re-read, the repository still issues-only and unpushed since November 27, and the critical source re-read with the Preston-Werner seed figures intact, against the npm registry, the downloads API, and the fetched pages.

## See also

- [Kimi Code](../kimi-code/index.md) - the open-source challenger-model harness it competes with on price
- [MiMo Code](../mimo-code/index.md) - the auditable cheap-tokens alternative
- [Claude Code](../claude-code/index.md) - the premium closed incumbent it undercuts
- [Harness Feature Matrix](../harness-feature-matrix/index.md) - the capability rows this column joins

## References

- https://commandcode.ai/ - product surface, taste-1 claims, and company positioning; the $5M seed line and the 100,000/40,000 adoption claims it carried on 2026-10-05 are absent from the page and its raw payload on the 2026-12-19 re-read
- https://commandcode.ai/pricing - plan ladder, credits, Provider API plan, and Teams pricing, as of 2026-10-30 (GOAT and Pro credit grants raised; re-read 2026-12-25 and again 2026-12-28, figures unchanged with Pro $20 in the payload)
- https://commandcode.ai/changelog - the release train (468 releases counted 2026-10-30, counter still reading 468 on 2026-11-07) and the 1.79.2 entries naming Claude Haiku 5.5 on the GOAT plan and Glyph Cluster as a free model (re-read in the page's raw payload 2026-12-28 with the counter still absent (the 468 matches are SVG coordinates) and the 1.79.2 entries still present, earlier reaad 2026-12-13, 2026-12-19, and 2026-12-25, the counter not present in the payload so its dated reads stand)
- https://registry.npmjs.org/command-code - latest build 1.100.3 published 2026-12-24, package created 2025-08-07 (verified via the registry API, most recently 2026-12-28, 1.100.3 of December 24 still latest)
- https://api.npmjs.org/downloads/point/2026-11-25:2026-12-24/command-code - 265,293 downloads, window November 25 to December 24, as of 2026-12-25 (range query; the cited November 19 to December 18 window read 270,823 on 2026-12-19; the November 28 to December 28 window read 243,042 on 2026-12-28)
- https://github.com/CommandCodeAI/command-code - issues-only repository, 4,121 stars, no source and no LICENSE file (re-checked 2026-12-28), as of 2026-10-13 (verified via the GitHub API) <!-- preflight-license: unknown -->
- https://techstackups.com/comparisons/coding-agent-harness-comparison-2026/ - the critical source: closed-source classification, funding details, ex-Langbase history, and the 48-hour launch-issue record (re-read 2026-12-28 with the Preston-Werner seed figures intact, earlier rea, the 25-issues 48-hour record, and the Langbase history standing; now the seed line's only live source)
- https://hn.algolia.com/api/v1/items/48031887 - the May 6, 2026 Show HN, 3 points (verified via the Algolia API, re-read 2026-12-28, unchanged)
- https://hn.algolia.com/api/v1/items/49188656 - the August 5, 2026 GOAT-plan Show HN, 6 points (re-read 2026-12-28, unchanged)
