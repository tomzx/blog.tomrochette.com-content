---
title: JetBrains IDEs
created: 2026-08-23
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, surfaces, ai-editors, jetbrains]
readability: 3
audience_notes: >
  Engineers living in IntelliJ-family IDEs who want the current map of JetBrains' AI layer.
  Assumes you know what an IDE inspection is and what BYOK means.
---

JetBrains IDEs are the analysis-heavy editors for Java, Kotlin, Python, and friends, whose AI layer now spans AI Assistant and the Junie agent from IDE to CI.

**JetBrains is the only major IDE vendor whose entire AI layer is removable and provider-agnostic, and it got there by backlash: the late-2023 forced-bundling outcry is why you can now uninstall the whole thing.**

## What it is

The IDEs are proprietary (Community editions excepted) and built on the IntelliJ platform's inspection and refactoring engine.
**The AI stack has two layers: AI Assistant for chat and completion, and Junie, the plan-first agent that ships in the IDEs, in CI, and as an LLM-agnostic CLI.**
ACP-speaking harnesses (OpenCode among them) can host inside JetBrains IDEs, so the editor works with rival agents.
Junie reads project instructions from AGENTS.md at the project root (or `.junie/AGENTS.md`), with the legacy `.junie/guidelines.md` format still supported, as of 2026-11-15.
Pricing runs through JetBrains AI Pro and AI Ultimate subscriptions metered in AI credits, with Junie BYOK at provider rates as the escape hatch.

## Status

**Active and shipping.**
Junie went from IDE agent (January 2025) to GA (April 2025) to an LLM-agnostic CLI with plan files and CI integration; the harness side is profiled in the [Junie](../../harnesses/junie/index.md) note.
On September 22, 2026 the vendor wrapped this stack into JetBrains Air, a system of products spanning Air in the IDEs, Air Teams for coordinating delivery workflows of developers and autonomous agents, and Air Governance (the former JetBrains Central) for organizational policy, cost, and audit, with Junie supported across all Air surfaces.
On October 22, 2026 Air Governance became generally available as that system's organization layer, managing which agents, models, and providers teams use with credit limits, centralized BYOK, company-level MCP servers, and spend analytics, working with Claude Agent, Codex, Gemini CLI, Junie, and other ACP-compatible agents.
The AI family entry page, read 2026-12-02, presents that system with four client surfaces (the IDEs, the browser, the command line through Air Gateway for terminal agents such as Claude Code and Codex, and a phone app), Air Context's semantic indexing, Mellum for routing and specialized tasks, an agent registry, and JetBrains AI credits billed at public API rates alongside BYOK, with cloud runs already available to some customers and rolling out gradually; the system has its own [JetBrains Air](../../orchestration/jetbrains-air/index.md) note.
**The vendor's 2025 statutory results surfaced on October 6, 2026 and show the AI race reaching its income statement: revenue for the Czech entity JetBrains s.r.o. rose 6.3% to a record CZK 16,008 million while the same filing recorded a net loss of CZK 315 million.**
The figures are unconsolidated Czech GAAP statements from the business register, so they describe the home entity rather than the full group, and the story drew a Hacker News thread that has grown to 596 points as of 2026-11-01.
The AI layer was unbundled into a separate, removable plugin in March 2024 after the backlash.

## Strengths

- **The deepest static-analysis grounding in the business**: a decade of inspections feeds edits the way LSP feeds lighter editors.
- One vendor covers IDE, terminal CLI, and CI pipelines with a single AI identity.
- Removability means policy-restricted teams can run the IDEs AI-free without forks or workarounds.
- Junie's plan artifacts land in the repository as reviewable files.

## Cautions

- **Community mindshare is the gap**: launch threads for JetBrains AI drew a fraction of the attention Claude Code or Cursor get, and vendor benchmarks fill the silence.
- The client is proprietary, so unlike VS Code or Zed you cannot audit the editor.
- Subscription credits are thin enough that BYOK is effectively required for heavy work (verified counts are in the [Junie](../../harnesses/junie/index.md) note).
- The December 2023 bundling thread ("cannot be completely removed") is old, but it set the trust baseline some engineers still apply.

## Pricing

AI Pro is $8.33 per user/month (annual) and AI Ultimate is $25 per user/month, metered in AI credits, re-observed on 2026-09-27 (the junie.jetbrains.com page again exposed both numbers to static fetch, as it also did on 2026-09-22 after briefly hiding them on 2026-09-20).
The redesigned page hid both numbers from 2026-10-04 while pitching free-to-start Junie CLI and Junie Local, and the pricing route the AI pages linked (jetbrains.com/ai-ides/buy/) rendered only through JavaScript; as of 2026-10-09 the redesigned page exposes both figures again, unchanged, with the credit metering now stated per 30 days (AI Pro 10 AI Credits, AI Ultimate 35 AI Credits, both with anytime top-ups).
**Junie BYOK bypasses metering at provider rates** (the page states provider-rate pricing with zero markup and support for locally running models), and the tier starts free: the page now describes that start as Junie Lite, a free model always on in every JetBrains account, where the 2026-09-27 reading recorded it as 5 credits with no card.
A static fetch on 2026-10-12 rendered both figures again, unchanged ($8.33 and $25.00 per user/month, 10 and 35 AI Credits per 30 days, Junie Lite as the free start), and one on 2026-10-22 did the same, so the ladder stands re-observed 2026-10-22.
Organizationally, Air Governance is available to all organizational customers under a Business plan at $20 per user per month for each developer with AI access, drawing on a shared pool of AI credits the organization buys separately, as of 2026-10-22; a static fetch on 2026-11-01 rendered junie.jetbrains.com's marketing shell without the individual figures again, and one on 2026-11-08 rendered both figures again, unchanged, so the ladder stands re-observed 2026-11-08; one on 2026-11-21 rendered the marketing shell without the figures again, and one on 2026-12-02 did the same (the shell still stating BYOK at provider rates with zero markup and Junie Lite as the free start, naming AI Pro and AI Ultimate as the credit sources without figures), so the ladder stands dated 2026-11-08; a static fetch on 2026-12-30 rendered the same shell without the figures again, the ladder standing dated 2026-11-08.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-16 | AI Pro, AI Ultimate | Baseline: AI Pro $8.33/user/mo annual, AI Ultimate $25/user/mo, credit-metered; BYOK at provider rates; the tier starts free with 5 credits. | [junie.jetbrains.com](https://junie.jetbrains.com/) |
| 2026-10-22 | Air Governance Business | First observed org-side plan: $20/user/mo for each developer with AI access, on a shared pool of AI credits the organization buys separately; individual AI Pro and AI Ultimate unchanged. | [Air Governance GA post](https://blog.jetbrains.com/blog/2026/10/22/air-governance-manage-ai-agents-access-and-spend-throughout-your-organization/) |

## Compared to

- [VS Code + Copilot](../vscode-copilot/index.md): breadth and openness versus depth of analysis; polyglot teams drift to VS Code, Java and Kotlin shops stay.
- [Cursor](../cursor/index.md): the AI-first bet versus the IDE-first bet.
- [Zed](../zed/index.md): raw speed versus inspection depth.

## Bottom line

**Recommended for teams whose languages are JetBrains-strong and who want one analysis engine under chat, agent, and refactor.**
Not for anyone who needs an open editor or a large community ecosystem.

## Changes

- 2026-08-23 - Created as one of the five seed notes of the Surfaces category.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-27 - Re-confirmed the AI Pro and AI Ultimate prices on junie.jetbrains.com; unchanged.
- 2026-09-29 - Recorded the September 22, 2026 JetBrains Air announcement (Air in IDEs, Air Teams, Air Governance ex-Central) as the system-of-products layer above the AI stack.
- 2026-10-04 - Recorded the junie.jetbrains.com redesign: the page no longer exposes plan prices and now leads with free-to-start Junie CLI and Local, and the new jetbrains.com/ai-ides/buy/ route is a JavaScript shell, so the $8.33 and $25 numbers stand as the 2026-09-27 observation.
- 2026-10-07 - Added the vendor's 2025 statutory results to Status: the Czech entity's revenue up 6.3% to a record CZK 16,008 million against a net loss of CZK 315 million, published October 6, 2026.
- 2026-10-09 - Recorded the redesigned junie.jetbrains.com page exposing both figures again, unchanged ($8.33 and $25.00 per user/month), now with per-30-day credit allotments stated (AI Pro 10 AI Credits, AI Ultimate 35 AI Credits) and the free start described as Junie Lite rather than the earlier 5-credit allotment.
- 2026-10-12 - Re-observed both plan figures on junie.jetbrains.com with a static fetch (the page rendered them again after the 2026-10-11 client-shell reading); prices unchanged.
- 2026-10-22 - Rotation re-verification, all cited URLs re-fetched live: the $8.33 and $25.00 ladder with 10 and 35 AI Credits and Junie Lite stands re-observed on junie.jetbrains.com, the AI family entry page now presents itself as JetBrains Air, and the Air announcement, the 2025 statutory-results coverage, and all three threads stand; prices unchanged.
- 2026-11-01 - Rotation re-verification, all cited URLs re-fetched live: recorded Air Governance's general availability (October 22, the organization layer of Air with credit limits, centralized BYOK, company-level MCP, and spend analytics across ACP-compatible agents) and its $20/user/month Business plan (Price history row); the statutory-results thread has grown to 596 points; the junie.jetbrains.com fetch rendered its marketing shell without the plan figures again, so the AI Pro and AI Ultimate ladder stands dated 2026-10-22.
- 2026-11-08 - Rotation re-verification, all cited URLs re-fetched live: the junie.jetbrains.com page exposed both plan figures again ($8.33 and $25.00, 10 and 35 AI Credits, Junie Lite), the ladder re-observed unchanged; helgilibrary.com now serves a site-wide 403 bot wall (the root included) to non-browser fetches, so the statutory-figures citation stands with the wall recorded, and the 596-point thread and the Air posts stand unchanged.
- 2026-11-15 - Out-of-rotation re-verification after the matrix alignment check found the AGENTS.md cell tracing to nothing in this note: recorded Junie's AGENTS.md support (project-root AGENTS.md or `.junie/AGENTS.md`, the legacy `.junie/guidelines.md` still read, global `~/.junie/AGENTS.md` supported), verified against the Junie docs and the AI Assistant help page fetched this run, grounding the matrix cell.
- 2026-11-21 - Rotation re-verification, all cited URLs re-fetched live: the junie.jetbrains.com page rendered its marketing shell without the plan figures again (the free-to-start pitch now naming Junie CLI and Junie Local), so the $8.33 and $25.00 ladder stands dated 2026-11-08, and the guidelines docs (redated November 19) and the AI Assistant help page restate the AGENTS.md discovery order this note records; the Air announcement, the Air Governance GA post ($20 Business plan unchanged), the Junie launch post, and the three threads (596, 317, and 78 points) stand; helgilibrary.com still serves its site-wide 403 bot wall, the citation standing with the wall recorded.
- 2026-12-02 - Rotation re-verification, all eleven cited URLs re-fetched live: the 2025-results thread still reads 596 points as of 2026-12-02 (86 top-level comments); no content change.
- 2026-12-02 - Read the junie.jetbrains.com page and the AI family entry page: a static fetch and an alternate fetcher both rendered junie.jetbrains.com's marketing shell without the plan figures (the shell still stating BYOK at provider rates with zero markup and Junie Lite as the free start), so the $8.33 and $25.00 ladder stands dated 2026-11-08; the entry page presents Air with the IDE, browser, Air Gateway (terminal agents), and mobile surfaces, Air Context, Mellum, the agent registry, and JetBrains AI credits billed at public API rates, recorded in Status with the Air note linked.
- 2026-12-09 - Rotation re-verification, all cited URLs re-fetched live: the junie.jetbrains.com page again rendered its marketing shell without the plan figures (now pitching "Spend less on AI coding" and the same model at up to 35% lower cost per task), so the $8.33 and $25.00 ladder stands dated 2026-11-08; the Air announcement, the Air Governance GA post, the Junie launch post, the guidelines docs, the AI Assistant help page, and the three threads stand, and helgilibrary.com still serves its site-wide 403 wall with the citation standing.
- 2026-12-12 - Rotation re-verification, all cited URLs re-fetched live: the junie.jetbrains.com page again rendered its marketing shell without the plan figures (the same Spend-less pitch naming the CLI and up to 35% lower cost per task), so the $8.33 and $25.00 ladder stands dated 2026-11-08; the helgilibrary.com 403 wall has lifted, the page again serving the statutory figures to a static fetch (revenue CZK 16,008 million and the net loss CZK 315 million, both readings intact); the Air announcement, the Air Governance GA post, the Junie launch post, the guidelines docs, the AI Assistant help page, and the three threads stand.
- 2026-12-19 - Rotation re-verification, all cited URLs re-fetched live: junie.jetbrains.com rendered a redesigned marketing shell leading with Air (Junie as the coding agent in Air) and the up-to-35%-lower-cost-per-task claim, again without the plan figures, so the $8.33 and $25.00 ladder stands dated 2026-11-08.
- 2026-12-23 - Rotation re-verification on the continuation worker, the seven cited pages re-read live after the sweep: junie.jetbrains.com still renders the Air-led marketing shell without the plan figures (its FAQ now adds an offer-valid-until-31-December-2026 clause), so the $8.33 and $25.00 ladder stands dated 2026-11-08; the guidelines docs restate the AGENTS.md discovery order and the AI Assistant help page (2026.3 docs) still states Junie reads instructions from the AGENTS.md file in the project root; helgilibrary.com serves the 2025 figures to a static fetch (revenue CZK 16,008 million, net loss CZK 315 million); the Air announcement and the Air Governance GA post stand with the USD 20 Business plan line intact, and the AI entry page still presents Air with its four surfaces, agent registry, and credits billed at public API rates; prices unchanged.

- 2026-12-30 - Rotation re-verification, all cited URLs re-fetched live: junie.jetbrains.com renders the same Air-led shell without the plan figures, so the $8.33 and $25.00 ladder stands dated 2026-11-08; the AI entry page still presents Air, helgilibrary serves the 2025 figures, and the guidelines docs, the help page, and both Air posts stand; prices unchanged.

## See also

- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the surface layer this note belongs to
- [Junie](../../harnesses/junie/index.md) - the agent that ships inside these IDEs
- [JetBrains Air](../../orchestration/jetbrains-air/index.md) - the orchestration-layer note on the Air system this vendor's AI family entry page presents
- [Iterating on Agent Skills](../../../iterating-on-agent-skills/index.md) - the skill formats the AI layer consumes
- [my-ai-workflow](../../../my-ai-workflow/index.md) - keeping a heavy IDE and a lean agent in the same rotation

## References

- https://www.jetbrains.com/ai/ - the AI product family entry point, read 2026-12-02 as the JetBrains Air page: Air in IDEs, Air Teams (early access), Air Governance, the agent registry, Air Gateway for terminal agents, Air Context, Mellum, Junie as the vendor's own agent, and JetBrains AI credits billed at public API rates alongside BYOK; re-read 2026-12-23 with the presentation standing (IDEs, web, CLI, and mobile surfaces, the agent registry with Claude Agent, Codex, Junie, Copilot, and OpenCode over ACP, cloud runs in gradual rollout, credits billed at public API rates beside bring-your-own keys and base URLs)
- https://junie.jetbrains.com/ - plans, credits, and BYOK through 2026-09-27; hidden on the redesigned page from 2026-10-04; both figures exposed again as of 2026-10-09 ($8.33 and $25.00 per user/month, 10 and 35 AI Credits per 30 days, Junie Lite as the free start, BYOK at provider rates with zero markup); a static fetch on 2026-10-11 rendered a client shell, one on 2026-10-12 rendered both figures again, one on 2026-11-01 rendered the marketing shell without the figures again, one on 2026-11-08 rendered both figures again unchanged, and one on 2026-11-21 rendered the marketing shell without the figures again, and one on 2026-12-02 did the same (the shell still stating BYOK at provider rates with zero markup and Junie Lite as the free start, naming AI Pro and AI Ultimate as the credit sources without figures), so the ladder stands dated 2026-11-08; the 2026-12-19 fetch rendered a redesigned shell leading with Air (Junie as the coding agent in Air) and the up-to-35%-lower-cost claim, again without figures, the ladder standing dated 2026-11-08; the 2026-12-23 fetch rendered the same Air-led shell without figures and added an offer-valid-until-31-December-2026 clause to the FAQ; the 2026-12-30 fetch rendered the same shell without figures
- https://blog.jetbrains.com/blog/2026/09/22/introducing-jetbrains-air/ - the Air announcement: Air in IDEs, Air Teams, Air Governance (formerly JetBrains Central), and the ACP Registry, re-fetched 2026-11-21 unchanged, re-fetched 2026-12-23 unchanged
- https://junie.jetbrains.com/docs/guidelines-and-memory.html - Junie's guidelines discovery order: `.junie/AGENTS.md` first, then project-root AGENTS.md combined with `.junie/playbook.md` and `.junie/rules/*.md`, then `.junie/guidelines.md` (or folder) the legacy format still supported, plus global `~/.junie/AGENTS.md` with project rules taking precedence, page redated November 19, re-fetched 2026-11-21, re-fetched 2026-12-23 with the order restated
- https://www.jetbrains.com/help/ai-assistant/junie-agent.html - the AI Assistant help page stating Junie reads instructions from the AGENTS.md file in the root project directory, fetched 2026-11-15, re-fetched 2026-11-21 unchanged (2026.3 docs); re-fetched 2026-12-23 with the AGENTS.md statement intact under Add instructions (2026.3 docs)
- https://www.helgilibrary.com/companies/jetbrains - the 2025 Czech statutory figures (revenue CZK 16,008 million, up 6.3%, net loss CZK 315 million), read from the business register and updated October 6, 2026; the page's data timestamp read October 23, 2026 on the 2026-11-01 re-fetch; the domain serves a site-wide 403 bot wall to non-browser fetches as of 2026-11-08 (the root included), citation kept with the wall recorded, wall confirmed standing on the 2026-11-21 re-fetch; the wall lifted by the 2026-12-12 re-fetch, the page again serving the figures to a static fetch with both readings intact; re-fetched 2026-12-23 with both readings serving intact
- https://news.ycombinator.com/item?id=49977072 - the October 6, 2026 thread on the 2025 results, 596 points as of 2026-11-01, re-fetched 2026-11-21 unchanged
- https://blog.jetbrains.com/blog/2026/10/22/air-governance-manage-ai-agents-access-and-spend-throughout-your-organization/ - the October 22, 2026 Air Governance general availability: the organization layer of Air, agent and provider access management with credit limits, centralized BYOK, company-level MCP servers, spend and outcome analytics across Claude Agent, Codex, Gemini CLI, Junie, and other ACP-compatible agents, and the $20/user/month Business plan, fetched 2026-11-01, re-fetched 2026-11-21 unchanged
- https://blog.jetbrains.com/junie/2025/01/meet-junie-your-coding-agent-by-jetbrains/ - Junie's January 2025 launch
- https://news.ycombinator.com/item?id=39238666 - the bundling outcry thread (February 2024)
- https://news.ycombinator.com/item?id=39636060 - the March 2024 unbundling thread
