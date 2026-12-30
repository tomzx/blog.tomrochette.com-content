---
title: Tessl
created: 2026-08-27
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, spec-driven-development, platform, venture-backed]
readability: 3
audience_notes: >
  Engineers deciding whether spec-driven development is something you buy as a platform rather than adopt as files in a repo.
  Assumes you know what spec-driven development means and what a Series A implies about a product's incentives.
---

Tessl is Guy Podjarny's (Snyk founder) spec-centric AI-native development platform: a web-first product where specs drive AI-generated (and human-written) software, funded by a $125M Series A and extended in 2026 with a skills package manager.

**Tessl is the bet that spec-driven development is a platform business rather than a CLI convention, and its $125M raise, while the open tools give the method away free, is the category's purest experiment in whether specs become infrastructure you rent.**

## What it is

A hosted platform positioned around zero-maintenance, spec-centric development: you express intent as specs, the platform manages the loop around them, and since January 2026 [Skills on Tessl](https://tessl.io/blog/skills-are-software-and-they-need-a-lifecycle-introducing-skills-on-tessl/) treats agent skills as software with a lifecycle and a package manager.
Its positioning has widened since the spec-centric launch: the site now leads with a control plane for agent context, selling a registry, review loops, and "software factories" built from skills.
Its public-code surface is deliberately thin, and none of it is open source by license: the [tesslio/cli](https://github.com/tesslio/cli) helper (70 stars) exists mainly as an enablement tool, its LICENSE.md holds "Copyright 2025 Tessl. All rights reserved" and names the software proprietary and bound by Tessl's Terms of Service with unauthorized reproduction or distribution prohibited, and the substance lives on tessl.io.

## Status

Funded and building, quiet on GitHub.
The Series A announcement (November 2024) declared $125M for the platform; the founding announcement (October 2024) frames Podjarny's pivot from Snyk's security mission to AI-native development.
**The strongest third-party signal is Birgitta Böckeler's October 2025 analysis on Martin Fowler's site, which names Tessl one of the three SDD pillars alongside Kiro and Spec Kit (the 128-point thread), notes it was then the least mature of the three, and credits it as the only one of the three explicitly aspiring to spec-anchored specs and exploring spec-as-source.**
The CLI has not been pushed since 2026-03-05, which is consistent with a web-first roadmap and worth re-checking before adopting (re-confirmed unchanged, now at 70 stars, on 2026-10-17).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=tesslio/cli&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=tesslio/cli&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=tesslio/cli&type=date&legend=top-left" />
</picture>

## Strengths

- Founder pedigree and $125M mean the platform has runway the community tools will never have.
- Skills-as-software with lifecycle management is ahead of the ecosystem and pairs naturally with the Skills category's direction.
- Being a platform, it can enforce the review gates that file-based conventions can only suggest.
- The Fowler analysis treats its spec-centric model as coherent, not a fad.

## Cautions

- Web-first means your specs live in someone else's platform; export and portability are the questions to ask before committing.
- Venture-scale expectations in a category where the free tools (spec-kit about 140k stars, OpenSpec about 71k, BMad about 54k) set the price anchor at zero.
- The Vibe Kanban shutdown record in this section shows what happens to agent-layer SaaS without a business model; Tessl's counter-bet is that specs are stickier than boards.
- Third-party coverage beyond the Fowler piece is thin, and its GitHub surface is too small to audit.

## Pricing

Platform tiers are now published on tessl.io (free since 2026-09-08, re-verified 2026-11-14): Free at $0 per month with 1,000 credits, Team at $100 per month with 5x the credits, and Enterprise custom.
The credit model is subscription metering, not open source, as the raise implied.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-08 | All tiers | Platform pricing first published: Free $0/mo with 1,000 credits, Team $100/mo with 5x credits, Enterprise custom. | [tessl.io/pricing](https://tessl.io/pricing) |

## Compared to

- [GitHub Spec Kit](../spec-kit/index.md) and [OpenSpec](../openspec/index.md): the free, repo-native toolkits; choose them when the specs must stay yours.
- [Kiro](../../surfaces/kiro/index.md): the other closed, paid spec-first bet, an IDE rather than a platform; Kiro gates credits, Tessl gates the workflow.
- [BMad Method](../bmad-method/index.md): the free full method; choose it when you want the process without the platform.

## Bottom line

**Recommended only for teams that evaluate it against a written exit plan: export what, portability where, cost at scale.**
Not for anyone whose spec ledger is a long-lived asset they intend to own.
The disagreeable claim I will defend: Tessl will either prove specs are buyable infrastructure or become this category's cautionary funding tale, and by its own metrics (an open-source footprint of zero by license, its only public repository all rights reserved) it has chosen the riskiest possible position to prove it from.

## Changes

- 2026-08-27 - Created in the Spec-driven development expansion, recording the $125M Series A, Skills on Tessl, and the Fowler analysis; pricing left unverified.
- 2026-09-08 - Recorded the first published platform pricing and rewrote the Pricing section (Free, Team $100 per month, Enterprise).
- 2026-09-12 - Recorded the Tessl Code Review launch, with pricing tiers unchanged.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-07 - Added the tesslio/cli star history chart to the Status section.
- 2026-10-17 - Rotation re-verification of every cited source: corrected the third-party analysis attribution to Birgitta Böckeler writing on Martin Fowler's site and added its spec-anchored and spec-as-source credit for Tessl, recorded the widened registry-and-loops positioning, and re-confirmed the CLI quiet (70 stars, untouched since 2026-03-05) and the pricing tiers unchanged.
- 2026-10-27 - Rotation re-verification of every cited source (all alive: the platform and pricing pages still showing Free at $0 and Team at $100 per month, the Series A and Skills posts, the Fowler analysis, the Series A thread, and the CLI still quiet with no push since 2026-03-05); no facts changed.
- 2026-11-07 - Rotation re-verification of every cited source (all alive: the platform and pricing pages still showing Free at $0 and Team at $100 per month with the same credit model, the Series A and Skills posts, the Fowler analysis, the Series A thread, and the CLI still quiet with no push since 2026-03-05); no facts changed.
- 2026-11-14 - Rotation re-verification of every cited source (all alive: the platform and pricing pages still showing Free at $0 with 1,000 credits and Team at $100 per month with the same credit model, the Series A and Skills posts with their claims intact, the Fowler analysis, the Series A thread, and the CLI still quiet with no push since 2026-03-05); no facts changed.
- 2026-11-29 - Rotation re-verification of every cited source (all alive: tessl.io, the pricing page, the two blog posts, the Böckeler analysis, the repository, and the founding HN thread): the CLI stays dormant at its 2026-03-05 push with no releases, and the note's claims stand as written.
- 2026-12-02 - Settled the preflight license finding against the repository's LICENSE.md: tessl/cli is proprietary (all rights reserved, under Tessl's Terms of Service), so the CLI is now described as public code rather than an open-source surface and the zero-open-source reading of the footprint is exact.
- 2026-12-09 - Rotation re-verification of every cited source (all alive: tessl.io, the pricing page read from its raw HTML still showing Free at $0 with 1,000 credits and Team at $100 per month with 5x the credits, the two blog posts, the Fowler analysis, the Series A thread at 24 points, and the CLI still quiet with no push since 2026-03-05); no facts changed.

- 2026-12-14 - Rotation re-verification of every cited source (all alive; the Fowler analysis read through a browser user agent after answering DEAD to the scripted fetcher): pricing tiers re-read unchanged on tessl.io/pricing (Free $0 with 1,000 monthly credits, Team $100, Enterprise custom).

- 2026-12-20 - Rotation re-verification of every cited source (all alive, the Fowler analysis answering 200 to the scripted checker this run): the pricing page re-read showing Free at $0 with 1,000 monthly credits and Team at $100 per month unchanged, the Series A and Skills posts alive, the Series A thread re-read at 24 points through the Firebase API, the LICENSE.md still all rights reserved under Tessl's Terms of Service, the tessl.io root still leading with the software-factory and agent-context control-plane framing, and the CLI still quiet with no push since 2026-03-05; no facts changed.
- 2026-12-27 - Rotation re-verification of every cited source (all alive): the pricing page re-read still showing Free at $0 with 1,000 monthly credits and Team at $100 per month with the same credit model, and the CLI still quiet with no push since 2026-03-05; no facts changed.
- 2026-12-30 - Rotation re-verification of every cited source (all alive): the pricing page re-read still showing Free at $0 per month with 1,000 monthly credits and Team at $100 per month with the same credit model, and the CLI still quiet with no push since 2026-03-05; no facts changed.

## See also

- [GitHub Spec Kit](../spec-kit/index.md) - the free movement root
- [OpenSpec](../openspec/index.md) - the free living-ledger alternative
- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category compared
- [Vibe Kanban](../../orchestration/vibe-kanban/index.md) - the shutdown record for funded agent-layer SaaS

## References

- https://tessl.io - the platform
- https://tessl.io/blog/announcing-our-series-a-for-ai-native-software-development - the $125M Series A announcement
- https://tessl.io/blog/skills-are-software-and-they-need-a-lifecycle-introducing-skills-on-tessl - Skills on Tessl, January 2026
- https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html - the third-party analysis of Kiro, Spec Kit, and Tessl
- https://github.com/tesslio/cli - the thin public-code surface (70 stars, quiet since 2026-03-05), proprietary under its LICENSE.md <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/tesslio/cli/main/LICENSE.md - the all-rights-reserved license read 2026-12-02 (Copyright 2025 Tessl, proprietary software under Tessl's Terms of Service)
- https://tessl.io/pricing - the Free, Team, and Enterprise tiers re-verified on 2026-12-09; re-read 2026-12-30, unchanged
- https://news.ycombinator.com/item?id=42137464 - the 24-point Series A thread
