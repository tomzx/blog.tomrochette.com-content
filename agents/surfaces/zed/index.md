---
title: Zed
created: 2026-08-23
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3, llm=x-preview-f-free, llm=glm-5.3-flash, surfaces, ai-editors, zed-industries]
readability: 3
audience_notes: >
  Engineers who care about editor latency and want AI optional rather than mandatory.
  Assumes you know what BYOK means and roughly what a GPU-rendered editor is.
---

Zed is the Rust-native editor from Zed Industries whose pitch is performance first, with an AI layer you can pay for, key in, or switch off entirely.

**Zed is the performance ceiling of the editor category, and its free tier is the only one that is genuinely unlimited forever with your own keys or external agents, which matters more than any AI feature delta.**

## What it is

A Rust editor with multiplayer collaboration built in, edit predictions, a large extension system, and weekly releases.
The AI stack supports Zed-hosted models, BYOK across Anthropic, OpenAI, Google, Bedrock, Copilot, Deepseek, LM Studio, Mistral, Ollama, OpenRouter, and others, external agents like Claude Agent and Codex CLI as documented residents, and MCP context servers (the Tools and Prompts features per the MCP docs).
**Turning AI off entirely is a documented setting, not a workaround.**

## Status

**Active and fast-moving.**
About 92k GitHub stars (91,789) as of 2026-10-16, with commits landing daily.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=zed-industries/zed&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=zed-industries/zed&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=zed-industries/zed&type=date&legend=top-left" />
</picture>

The engineering runs deep enough to swap graphics libraries mid-flight (the blade-to-wgpu switch, February 2026) without abandoning the product.

## Strengths

- **The fastest editing experience in the category, by design**: Rust, GPU rendering, and a team that treats latency as the product.
- The free tier is unlimited with your own keys or external agents, and the paid tiers now list edit predictions as unlimited rather than counted.
- Pro model hosting bills at API list price plus 10%, the cheapest transparent markup among the major editors.
- ACP support (Zed co-created the protocol) makes it a host for any ACP-compatible agent, keeping the editor out of the vendor-marriage business.

## Cautions

- **The trust file is not spotless**: a 2024 thread documented the editor downloading binaries and NPM packages without consent, and teams with strict egress policies remember.
- Business at $30/seat still lacks SSO, SAML, and SCIM, documented as planned rather than shipped, as of 2026-10-06.
- AI features trail the dedicated platforms; there is no Cursor-style cloud fleet here.
- The licensing is mixed (there is no single root LICENSE file: LICENSE-GPL carries GPL version 3 and LICENSE-APACHE the Apache License 2.0 text, the README states the source is licensed primarily GPL-3.0-or-later with Apache-2.0 components where marked, and the GitHub API asserts no single license), so policy reviews take longer than the words "open source" suggest.

## Pricing

Personal is $0 forever, with unlimited use through your own keys or external agents (the page no longer states a free-tier edit-prediction count, where 2,000 accepted predictions stood on the 2026-09-18 reading).
Pro is $10/month with unlimited edit predictions and $5 of tokens included, with usage beyond at API list price plus 10%.
Business is $30/seat/month for org model policies, data governance, and spend visibility, as of 2026-12-05 (rotation re-verification, prices unchanged; SSO, SAML, and SCIM still documented as planned).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | Pro, Business | Baseline: Personal $0 (2,000 accepted edit predictions, BYOK unlimited), Pro $10/mo including $5 of tokens with overage at list plus 10%, Business $30/seat/mo. | [zed.dev/pricing](https://zed.dev/pricing) |

## Compared to

- [VS Code + Copilot](../vscode-copilot/index.md): the ecosystem default; pick it for extensions and enterprise policy, Zed for speed.
- [Cursor](../cursor/index.md): the platform bet; Zed is the editor bet.
- [JetBrains IDEs](../jetbrains/index.md): analysis depth versus raw speed.

## Bottom line

**Recommended for engineers who measure editor latency and want AI optional rather than mandatory.**
Not for teams needing enterprise identity plumbing or a turnkey agentic platform.

## Changes

- 2026-08-23 - Created in the Surfaces category seed among its five founding notes.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-10-04 - Linked the new Delta note, Zed Industries' thread-based agentic environment.
- 2026-10-07 - Added the zed-industries/zed star history chart to the Status section.
- 2026-10-18 - Re-verified prices unchanged and corrected the edit-prediction terms: the pricing page no longer states a free-tier count (2,000 accepted predictions stood on 2026-09-18) and now lists edit predictions as unlimited on Pro and Business.
- 2026-10-27 - Rotation re-verification, all cited URLs re-fetched live: the pricing page (Personal $0, Pro $10, Business $30, list plus 10% hosting, SSO, SAML, and SCIM still planned), the LLM providers docs, and both HN threads stand; prices unchanged, no release tracked at note level.
- 2026-11-07 - Rotation re-verification, all cited URLs re-fetched live: the pricing page (Personal $0, Pro $10, Business $30, list plus 10% hosting, SSO, SAML, and SCIM still planned, the Pro trial still naming GPT-6 Luna as its hosted model), the repository (pushed 2026-11-07, not archived), and both HN threads (239 and 317 points) stand; the LLM providers docs page now routes provider setup through model-access paths (Zed-hosted, API access, existing subscription, gateway, local model) with the provider list still grounded by the pricing FAQ; prices unchanged, no release tracked at note level.
- 2026-11-15 - Rotation re-verification, all cited URLs re-fetched live: the pricing page (Personal $0, Pro $10, Business $30, list plus 10% hosting, SSO, SAML, and SCIM still planned, the Pro trial still naming GPT-6 Luna), the repository (pushed 2026-11-15, not archived), the model-access docs, and both HN threads (239 and 317 points) stand; prices unchanged, no release tracked at note level.
- 2026-11-19 - Volatile re-verification on the pushed and released signals: the repository pushed 2026-11-19 (not archived), the weekly train shipped v1.29.1 and v1.29.2 (both November 18) with v1.30.0-pre and v1.30.1-pre above, no release tracked at note level per this note's convention, and prices re-verified unchanged on the pricing page (Personal $0, Pro $10, Business $30, SSO, SAML, and SCIM still planned, the Pro trial still naming GPT-6 Luna).
- 2026-11-22 - Volatile re-verification on the pushed and released signals: the repository pushed 2026-11-22 (not archived), the weekly train added v1.29.3 (November 20) above v1.29.2 with the v1.30.0-pre and v1.30.1-pre prereleases still on top, no release tracked at note level per this note's convention, and prices re-verified unchanged on the pricing page (Personal $0, Pro $10, Business $30; the page's other $5 figure is the Pro token-credit overage text, not a plan price).
- 2026-11-22 - Added the MCP fact the feature matrix's MCP cell carried without a note trace: the MCP docs page (fetched this run) states Zed uses the Model Context Protocol to reach context servers with the Tools and Prompts features supported, so What it is now names MCP support and the docs page joins the references.
- 2026-11-29 - Volatile re-verification on the pushed and released signals: the repository pushed 2026-11-29 (not archived), the weekly train shipped stable v1.30.2 (November 25, reduced GPU usage, a model picker for AI commit-message generation in the Git Panel, a hide-title-bar setting, GPT-6.1 Terra support, and faster scanning of large projects) with the v1.31.0-pre prerelease (thread-only model, profile, and thinking-effort choices in the agent pickers, an Ultrafast response speed for supported OpenAI models, and global agent skills in remote projects) above it, no release tracked at note level per this note's convention, and prices re-verified unchanged on the pricing page (Personal $0, Pro $10, Business $30).
- 2026-12-01 - Volatile re-verification on the pushed signal, and corrected the licensing record the preflight flagged as unknown: the repository pushed December 1, 2026 (not archived), the weekly train unchanged at v1.30.2 (November 25); the root carries no single LICENSE file but LICENSE-GPL (GPL version 3) and LICENSE-APACHE (Apache License 2.0), with the README stating GPL-3.0-or-later primarily and Apache-2.0 components where marked, so the Cautions line that read a root Apache-2.0 LICENSE file now states the mixed record and the GitHub API's no-single-license reading.
- 2026-12-02 - Volatile re-verification on the pushed signal: the repository pushed December 2, 2026 (not archived), the weekly train unchanged at v1.30.2 (November 25) with v1.31.0-pre above it.
- 2026-12-04 - Volatile re-verification on the pushed and released signals: the repository pushed December 4, 2026 (not archived), the weekly train shipped stable v1.31.0 (December 2, thread-only choices in the Zed Agent's model, profile, and thinking-effort pickers, an Ultrafast response speed for supported OpenAI models, global agent skills in remote projects, faster project scanning, and performance improvements to app layout and terminal rendering) with v1.32.0-pre above it.
- 2026-12-05 - Rotation re-verification with every cited URL answering live: the pricing page still reads Personal $0, Pro $10 a month with $5 of tokens included and usage beyond at API list price plus 10%, and Business $30 a seat a month; the weekly train unchanged at v1.31.0 (December 2) with v1.32.0-pre cut beside it on December 2; the repository pushed December 5, 2026 (not archived).
- 2026-12-09 - Volatile re-verification on the pushed signal: the repository pushed December 9, 2026 (not archived), the stable train unchanged at v1.31.0 (December 2).
- 2026-12-10 - Volatile re-verification on the pushed and released signals: the repository pushed December 10, 2026 (not archived), the weekly train shipped stable v1.32.0 (December 9, theme-picker comparison of new themes against your current one, a single-file Git diff picker for switching between uncommitted, unstaged, and staged changes, and app-wide performance work from more responsive editing and rendering to lower memory in large projects and remote sessions) with v1.33.0-pre cut above it on December 9.
- 2026-12-11 - Volatile re-verification on the pushed signal: the repository pushed December 11, 2026 (not archived), the weekly train unchanged at stable v1.32.0 (December 9) with v1.33.0-pre (December 9) above it.
- 2026-12-13 - Volatile re-verification on the pushed signal: the repository pushed December 13, 2026 (not archived), the weekly train unchanged at stable v1.32.0 (December 9) with v1.33.0-pre (December 9) above it.
- 2026-12-15 - Volatile re-verification on the pushed signal: the repository pushed December 15, 2026 (not archived), the weekly train unchanged at stable v1.32.0 (December 9) with v1.33.0-pre (December 9) above it.
- 2026-12-16 - Volatile re-verification on the pushed signal: the repository pushed December 16, 2026 (not archived), the weekly train unchanged at stable v1.32.0 (December 9) with v1.33.0-pre (December 9) above it.
- 2026-12-17 - Volatile re-verification on the pushed and released signals: the repository pushed December 17, 2026 (not archived), the weekly train shipped stable v1.33.0 (December 16, experimental controls over Zed's automatic npm package downloads and command runs, macOS Quick Look in the Project Panel, terminal output opening in an editor tab, more Mermaid diagrams in Markdown preview, and faster multibuffer editing, plus the agent terminal-output limit setting, the agents-sidebar thread import command, and safeguards on prompts imported via zed://agent), graduating the v1.33.0-pre tag above stable v1.32.0.
- 2026-12-18 - Volatile re-verification on the pushed signal: the repository pushed December 18, 2026 (not archived), the weekly train unchanged at stable v1.33.0 (December 16) with the v1.34.0-pre tag (December 16) cut above it.

- 2026-12-22 - Volatile re-verification on the pushed signal: the repository pushed December 22, 2026 (not archived), the weekly train unchanged at stable v1.33.0 (December 16) with v1.34.0-pre (December 16) above it.

- 2026-12-23 - Volatile re-verification on the pushed signal: the repository pushed December 23, 2026 (not archived), the weekly train unchanged at stable v1.33.0 (December 16).
- 2026-12-28 - Volatile re-verification on the pushed and released signals: the repository pushed December 27, 2026 (not archived), the weekly train shipped stable v1.34.0 (December 23, published after that day's pass, its release body reading v1.34.x stable) with v1.35.0-pre above it, no release tracked at note level per this note's convention.

- 2026-12-30 - Correction on the released signal: the December 28 recording of stable v1.34.0 (December 23) and v1.35.0-pre is withdrawn, the releases/tags endpoint answering 404 for v1.34.0 and the releases list carrying neither tag, topping out at v1.34.0-pre (December 16) above stable v1.33.0 (December 16, the latest-release endpoint's answer), the weekly train unchanged at v1.33.0 with v1.34.0-pre above it, no release tracked at note level per this note's convention; the repository pushed December 29, 2026 (not archived).

## See also

- [Delta](../delta/index.md) - Zed Industries' thread-based agentic environment built beside this editor, sharing its account and plans
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the surface layer this note belongs to
- [OpenCode](../../harnesses/opencode/index.md) - the ACP-aligned harness that runs inside Zed
- [The Shifting Bottleneck](../../../the-shifting-bottleneck/index.md) - why raw editing speed stopped being the constraint for agent work
- [my-ai-workflow](../../../my-ai-workflow/index.md) - keeping a lean tool in the rotation

## References

- https://zed.dev/pricing - tiers, list+10% hosting, SSO status, re-verified 2026-11-19 (SSO, SAML, and SCIM still planned; prices unchanged since 2026-09-18; the Pro trial names GPT-6 Luna as its hosted model), re-verified again 2026-11-29 (Personal $0, Pro $10, Business $30 unchanged)
- https://github.com/zed-industries/zed - repository scale and license, as of 2026-10-16, re-fetched 2026-11-19 (pushed 2026-11-19, not archived), re-fetched again 2026-11-29 (pushed 2026-11-29, not archived); re-fetched 2026-12-01 (pushed 2026-12-01, not archived; no root LICENSE file, LICENSE-GPL carrying GPL version 3 and LICENSE-APACHE the Apache License 2.0 text, the README stating GPL-3.0-or-later primarily with Apache-2.0 components where marked, the GitHub API asserting no single license) <!-- preflight-license: unknown -->
- https://zed.dev/docs/ai/llm-providers - the BYOK provider list; the page routes provider setup through model-access paths (Zed-hosted models, API access, existing subscription, gateway, local model), re-verified 2026-12-05
- https://zed.dev/docs/ai/mcp - MCP support for the Zed agent: Zed uses the Model Context Protocol to interact with context servers, Tools and Prompts supported, re-verified 2026-12-05
- https://news.ycombinator.com/item?id=40902826 - the 2024 auto-download consent thread (Zed Editor automatically downloads binaries and NPM packages without consent, July 8, 2024, 239 points and 173 comments as of 2026-12-05, read through Algolia)
- https://news.ycombinator.com/item?id=47002825 - the 2026 graphics-stack switch thread (Zed editor switching graphics lib from blade to wgpu, February 13, 2026, 317 points and 308 comments as of 2026-12-05, read through Algolia)
- https://api.github.com/repos/zed-industries/zed/releases/tags/v1.33.0 - the December 16, 2026 release notes: the experimental npm download and command-run controls, macOS Quick Look in the Project Panel, terminal output in an editor tab, more Mermaid diagrams in preview, faster multibuffer editing, the agent terminal-output limit setting, the thread import command, and the prompt-import safeguards, read 2026-12-17
