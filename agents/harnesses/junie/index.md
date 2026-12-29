---
title: Junie
created: 2026-08-22
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, coding-agents, harnesses, jetbrains, byok]
readability: 3
audience_notes: >
  Engineers living in JetBrains IDEs who want an agent grounded in IDE-grade analysis.
  Assumes you know what a language server or IDE inspection is and what BYOK means.

---

Junie is JetBrains' coding agent: an LLM-agnostic CLI that also ships in JetBrains IDEs and CI, authenticating either to JetBrains or to your own model keys.

**Junie quietly became the most vendor-flexible of the major agents (any provider, any local model, zero markup on keys), and its thin independent community, not its capability, is the actual adoption risk.**

## What it is

The `junie` CLI runs from the terminal, in any IDE, in GitHub Actions (via `/install-github-action`), and in GitLab CI/CD.
Junie plans before it edits: advanced plan mode writes structured requirements, design, and delivery stages into `.junie/plans` files you can edit and commit, with live prompting to steer mid-task and human-in-the-loop execution allowlists.
**Guidelines and Agent Skills are shared across the CLI and the IDEs via ACP, which JetBrains co-created.**
Remote control lets you start work on your laptop and review the PR from your phone.
BYOK covers Anthropic, OpenAI, Google, xAI, OpenRouter, Copilot, and local models.

## Status

**Active.**
Junie started as an IDE agent in January 2025 (53.6% on SWE-bench Verified at announcement), went GA in April 2025, and the LLM-agnostic CLI followed into beta and beyond.
The GitHub repository (installer and release channels: release, EAP, nightly, experimental) shows 478 stars as of 2026-10-15.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=JetBrains/junie&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=JetBrains/junie&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=JetBrains/junie&type=date&legend=top-left" />
</picture>

In August 2026 JetBrains launched Junie Local, a free on-device build for M5 Macs that runs a bundled, tuned model entirely locally with no registration, subscription, or credits ([launch post](https://blog.jetbrains.com/junie/2026/08/junie-local-launch/)).
In October 2026 Junie Local widened past the Mac: it runs on NVIDIA RTX Spark machines (Windows on Arm) from day one of that platform, Windows support on RTX cards with at least 24 GB of VRAM moved from experimental to stable, and the local model is now a choice of Qwen3.6-27B or the merged Qwen3.8-3.6-27B-blend ([RTX Spark post](https://blog.jetbrains.com/junie/2026/10/junie-local-rtx-spark/)).
The client is proprietary under JetBrains AI terms: the repository's `LICENSE.md` reserves all rights to JetBrains s.r.o. and makes use subject to the JetBrains AI Service Terms of Service (read 2026-12-01), so the repo is distribution, not source.

## Strengths

- **The IntelliJ analysis engine grounds edits** the way Crush uses LSPs, but from a decade of IDE inspections.
- Plan artifacts live in your repository as reviewable files, the right place for them.
- BYOK at provider rates with zero markup, including local models, from a major vendor.
- ACP means the same skills run in your IDE and your terminal.

## Cautions

- **Community footprint is small**: launch-era HN threads drew dozens of points and near-zero discussion, which is itself a signal about mindshare versus Claude Code or OpenCode.
- Cloud usage is metered in AI credits (10 per 30 days on AI Pro, 35 on AI Ultimate), so subscription-only users will exhaust quota quickly; BYOK is effectively required for heavy cloud work, though the free Junie Lite tier (October 2026) now absorbs everyday runs and the on-device Junie Local (August 2026, widened to NVIDIA RTX Spark and stable Windows in October 2026) gives Mac and RTX users a free local path (an M5 Mac with 64 GB of RAM, or a 24 GB RTX card, per JetBrains).
- Early IDE reviewers reported crashes, restarts, and fast quota burn.
- Its benchmark claims (SWE-Rebench top performer, per the site) are the vendor's own.

## Pricing

Free to start: Junie Lite, a free model tier included with every JetBrains account (announced October 2, 2026), with virtually unlimited usage of a JetBrains-hosted model in JetBrains Air and the CLI ([announcement](https://junie.jetbrains.com/blog/junie-lite/)).
JetBrains AI Pro $8.33 per user/month (annual) and AI Ultimate $25 per user/month include the credit allowances above; the JetBrains AI store lists them at US $100.00 and US $300.00 per user per year on yearly billing, as of 2026-12-03.
**BYOK bypasses metering at provider rates.**
Junie Local is free: it runs inside Junie on an M5 Mac, an NVIDIA RTX Spark, or a Windows PC with a 24 GB RTX card, with the bundled model downloaded locally, no account or credits at all.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-09 | AI Pro, AI Ultimate | Baseline: free start (5 credits, no card), AI Pro $8.33/user/mo annual, AI Ultimate $25/user/mo, credit-metered; BYOK at provider rates; Junie Local free since August 2026. | [junie.jetbrains.com](https://junie.jetbrains.com/) |

## Compared to

- [Claude Code](../claude-code/index.md) and [Codex](../codex/index.md): subscription-first, single-vendor model access; Junie is the model-agnostic counter.
- [Crush](../crush/index.md): terminal-only LSP grounding; Junie adds the full IDE inspection stack.
- [OpenCode](../opencode/index.md): open client versus JetBrains' proprietary one, similar BYOK economics.

## Bottom line

**Recommended for JetBrains-first teams who want one agent across IDE, terminal, and CI on their own keys.**
Not for anyone who needs an open client or a large community ecosystem today.

## Changes

- 2026-08-22 - Created as one of the eight seed notes of the Harnesses category.
- 2026-08-23 - Style conformance pass: bolded each section's key insight, split a combined sentence into one per line, and named the vague referent.
- 2026-09-02 - Recorded the Junie Local on-device Mac launch.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-07 - Added the JetBrains/junie star history chart to the Status section.
- 2026-10-18 - Recorded Junie Local widening past the Mac: NVIDIA RTX Spark support from day one of that platform and Windows support stable on 24 GB RTX cards, with a Qwen3.6-27B or Qwen3.8-3.6-27B-blend model choice, and refreshed the home-page reference annotation and the Pricing section's Local line.
- 2026-10-26 - Recorded Junie Lite (announced October 2, 2026) as the named free tier in the Pricing section, replacing the 5-credit free-start wording, with the AI Pro and AI Ultimate prices re-verified unchanged; every cited URL re-fetched in the rotation pass.
- 2026-10-31 - Rotation re-verification, every cited reference live: the Junie Lite free tier and the AI Pro ($8.33) and AI Ultimate ($25) prices re-verified unchanged on the product pages, and the repository's release train still rolling (builds published October 30-31).
- 2026-11-07 - Recorded the release train running on: eight installer builds published November 6 alone, through 4040.1, all without release notes attached.
- 2026-11-11 - Recorded the installer train continuing through 4078.1 (published November 10), again without release notes attached.
- 2026-11-14 - Recorded the installer train continuing through 4131.1 (published November 13), again without release notes attached, with 4129.1 and 4130.1 published the same day.
- 2026-11-17 - Recorded the installer train continuing through 4139.1 (published November 17), again without release notes attached, with 4136.1 through 4138.1 published November 16.
- 2026-11-19 - Recorded the installer train continuing through 4169.1 (published November 18), again without release notes attached, with 4162.1 through 4168.1 published the same day.
- 2026-11-21 - Recorded the installer train continuing through 4191.1 (published November 20), again without release notes attached, with 4182.1 through 4190.1 published the same day and 4171.1 through 4181.1 published November 19.
- 2026-11-22 - Recorded the installer train continuing through 4193.1 (published November 21), again without release notes attached, with 4192.1 published earlier the same day.
- 2026-11-24 - Recorded the installer train continuing through 4210.1 (published November 23), again without release notes attached, with 4199.1 through 4209.1 published the same day (no 4207.1 on the feed) and 4194.1 through 4198.1 published November 22.
- 2026-11-27 - Recorded the installer train continuing through 4243.1 (published November 27), again without release notes attached, with the EAP 26.11.4 (4231.2) build and nightlies 4229.1 through 4241.1 published November 26.
- 2026-11-29 - Recorded the installer train continuing through 4253.1 (published November 28), again without release notes attached, with nightlies 4244.1 through 4252.1 published November 27 to 28.
- 2026-12-01 - Recorded the installer train continuing through 4268.1 (published December 1), with 4254.1 through 4266.1 published November 29 to 30; settled the preflight license finding against the repository's LICENSE.md (all rights reserved, use subject to the JetBrains AI Service Terms of Service, reported by GitHub as NOASSERTION).
- 2026-12-03 - Recorded the installer train continuing through 4287.1 (published December 2), again without release notes attached, with 4276.1 through 4286.1 published December 1 to 2 and the 4231.5 backport build published December 2.
- 2026-12-03 - Rotation re-verification, every cited reference live: the Junie Lite announcement (October 2, 2026), the Junie Local launch and RTX Spark posts, and the repository's LICENSE.md (all rights reserved, use subject to the JetBrains AI Service Terms) re-read unchanged, and the home page still leads the free tier with Junie Lite.
- 2026-12-03 - Re-confirmed the AI Pro and AI Ultimate prices on the rendered JetBrains AI store page that the home page's pricing links open (US $100.00 and US $300.00 per user per year on yearly billing, the $8.33 and $25 monthly figures), since the home page itself carries no plan prices, and added the store page to the references.
- 2026-12-04 - Recorded the installer train continuing through 4291.1 (published December 3), again without release notes attached, with 4288.1 through 4290.1 published the same day.
- 2026-12-05 - Recorded the installer train continuing through 4296.1 (published December 4), again without release notes attached, against the GitHub releases feed.
- 2026-12-07 - Recorded the installer train continuing through 4301.1 (published December 6, after 4297.1 on December 5 and 4298.1 through 4300.1 on December 6), again without release notes attached, against the GitHub releases feed.
- 2026-12-08 - Recorded the installer train continuing through 4308.1 (published December 7, after 4302.1 through 4307.1 the same day), again without release notes attached, against the GitHub releases feed.
- 2026-12-09 - Recorded the installer train continuing through 4319.1 (published December 9), again without release notes attached: the note had not recorded the train since 4210.1 (November 23), with the feed publishing 4211.1 through 4319.1 in the interim and 4315.1 through 4319.1 landing December 8-9 alone.
- 2026-12-11 - Recorded the installer train continuing through 4331.1 (published December 10, after 4328.1 and 4329.1 the same day), the release bodies still empty with the compare reads naming installer URL canonicalization (JUNIE-5106) and version-registry bumps, against the GitHub releases feed and compare API.
- 2026-12-12 - Recorded the installer train reaching 4338.1 (published December 12, after 4334.1 through 4336.1 on December 11 and 4337.1 on December 12), the release bodies again empty and the compare read across 4331.1...4338.1 showing only version-registry and update-info bumps, against the GitHub releases API and the compare endpoint.
- 2026-12-14 - Recorded the installer train reaching 4339.1 (published December 14), the compare read across 4338.1...4339.1 (4 commits) again showing only version-registry and update-info bumps, against the GitHub releases API and the compare endpoint.
- 2026-12-15 - Recorded the installer train reaching 4347.1 (published December 14, after 4340.1, 4341.1, and 4343.1 the same day, with the old-line backport 4289.5 and the EAP 4327.3 also published December 14), the release bodies still empty and the compare read across 4337.1...4347.1 (19 commits) again showing only version-registry and update-info bumps with the junie-pi registry files moved to JetBrains/junie-pi-releases; repaired this Changes section's ordering, which had the 2026-12-09 bullet sitting between the 2026-11-24 and 2026-11-27 ones, and dropped the 4331.1...4338.1 compare reference, whose 4338.1 and 4339.1 tags no longer exist on the feed, against the GitHub releases API and the compare endpoint.

- 2026-12-16 - Recorded the installer train reaching 4383.1 (published December 18, after the December 17 run 4368.1, 4370.1, 4371.1, and 4378.1), after 4356.1 (published December 15, after 4352.1 the same day, with the EAP line publishing 4327.4 and 4327.5), the release bodies still empty and the compare read across 4347.1...4356.1 (19 commits) showing the version-registry and update-info bumps for 4347.1 and 4352.1 beside content commits adding Windows and Linux 12 GB VRAM GPU support moving Inkling 2 Mini to 12 GB and a Qwen4 35B A3B model with Windows ZIP model-bundle extraction, against the GitHub releases API and the compare endpoint.
- 2026-12-17 - Rotation re-verification, re-fetching every cited reference (all live): 4356.1 still the newest installer tag with the EAP line at 4327.5, against the GitHub API.
- 2026-12-18 - Recorded the installer train reaching 4368.1, 4370.1, 4371.1, and 4378.1 (all published December 17) and 4383.1 (published December 18) past the recorded 4356.1, sixteen commits across the 4356.1...4383.1 compare, release bodies still empty, with no EAP tag above the installer tags in the feed's newest entries, against the GitHub releases API and the compare endpoint.
- 2026-12-19 - Recorded the installer train reaching 4390.1 (published December 18) past the recorded 4383.1, five commits across the 4383.1...4390.1 compare, bodies still empty, with the 4327.8 and 4327.9 backports (published December 18) riding the old 4327 train, against the GitHub releases API and the compare endpoint.
- 2026-12-22 - Recorded the installer train reaching 4414.1 (published December 22) past the recorded 4390.1, with 4402.1, 4403.1, 4406.1, 4409.1, and 4410.1 (all published December 21) between and the 4327.10 and 4327.11 backports (December 21) riding the old 4327 train, fifteen commits across the 4390.1...4414.1 compare, bodies still empty, against the GitHub releases API and the compare endpoint.
- 2026-12-23 - Recorded the installer train reaching 4428.1 (published December 22) past the recorded 4414.1, with 4415.1, 4416.1, 4418.1, 4419.1, 4422.1, 4424.1, and 4426.1 (all published December 22) between and 4417.1 absent from the feed, bodies still empty, sixteen commits across the 4414.1...4428.1 compare, against the GitHub releases API and the compare endpoint.
- 2026-12-25 - Recorded the installer train reaching 4433.1 (published December 23) past the recorded 4428.1, with 4429.1 and 4430.1 (both published December 23) between, and the 4327.12 and 4327.13 backports (both published December 23) riding the old 4327 train, against the GitHub releases API.
- 2026-12-29 - Rotation re-verification, re-fetching every cited reference (all live except the three blog posts, which answered 202 to the plain fetcher this run and were re-confirmed present on the blog's RSS feed): 4433.1 (published December 23) still the newest installer tag with the 4327 backport train unmoved, and the JetBrains AI store page re-read at AI Pro US $100.00 and AI Ultimate US $300.00 per user per year on yearly billing, against the GitHub API and the fetched pages.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - Junie as the LLM-agnostic outlier in the harness layer
- [agent-skills-that-render](../../../agent-skills-that-render/index.md) - the skills layer Junie shares via ACP
- [Iterating on Agent Skills](../../../iterating-on-agent-skills/index.md) - how these skill formats evolve in practice
- [Crush](../crush/index.md) - the other analysis-grounded terminal agent

## References

- https://junie.jetbrains.com/ - features and BYOK providers, re-fetched 2026-10-31 (the page leads the free tier with Junie Lite and keeps the same plan prices; $8.33 and $25 confirmed on the page again 2026-10-31)
- https://junie.jetbrains.com/blog/junie-lite/ - the October 2, 2026 Junie Lite announcement: a free model tier in every JetBrains account, virtually unlimited, in Air and the CLI
- https://blog.jetbrains.com/junie/2026/08/junie-local-launch/ - the Junie Local on-device launch, free with no credits
- https://blog.jetbrains.com/junie/2026/10/junie-local-rtx-spark/ - the October 2026 widening: NVIDIA RTX Spark support and stable Windows on 24 GB RTX cards
- https://github.com/JetBrains/junie - install channels, GitHub Action, license terms, 475 stars as of 2026-10-11; the LICENSE.md reserves all rights and makes use subject to the JetBrains AI Service Terms of Service (read 2026-12-01, reported by GitHub as NOASSERTION) <!-- preflight-license: unknown -->
- https://www.jetbrains.com/junie/ - the product page, which now redirects to junie.jetbrains.com
- https://www.jetbrains.com/store/ai/?section=personal&billing=yearly - the JetBrains AI store page the home page's pricing links open: AI Pro US $100.00 and AI Ultimate US $300.00 per user per year on yearly billing (rendered read 2026-12-03) - the product entry point
- https://blog.jetbrains.com/junie/2025/01/meet-junie-your-coding-agent-by-jetbrains/ - the January 2025 launch and original benchmark claim
- https://www.devclass.com/ai-ml/2025/04/16/jetbrains-goes-live-with-junie-ai-agent-updates-ai-assistant-adds-free-tier/1620745 - independent GA coverage with reviewer sentiment
- https://github.com/JetBrains/junie/compare/4328.1...4329.1 - compare read December 11, 2026 for the empty December 10 release bodies (installer URL canonicalization, JUNIE-5106, and version-registry bumps)
- https://github.com/JetBrains/junie/compare/4329.1...4331.1 - compare read December 11, 2026 for the empty 4331.1 body (version-registry bumps)
- https://github.com/JetBrains/junie/compare/4347.1...4356.1 - compare read December 16, 2026 for the empty 4352.1 and 4356.1 bodies (version-registry and update-info bumps beside 12 GB VRAM GPU support and a Qwen4 35B A3B model addition, the junie-pi registry files moved to JetBrains/junie-pi-releases)
