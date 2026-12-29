---
title: FinShield
created: 2026-12-20
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, proprietary, cross-platform, agent-clis]
readability: 3
audience_notes: >
  Engineers who run third-party agent CLIs (Codex, Claude Code, Gemini, Kimi Code, Copilot)
  on their own machines and want OS-enforced sandboxing without changing the agent;
  assumes familiarity with OS sandbox mechanisms like AppContainer and Seatbelt.
---

FinShield is a proprietary, drop-in sandboxing layer that runs existing AI agent CLIs and their tools under OS-native sandboxes (AppContainer, Seatbelt, bubblewrap) with content inspection before requests leave the machine.

## What it is

A binary distribution by Finogeeks (repo finogeeks/finsafe) that wraps supported Python and Node.js agent CLIs, including Codex, Claude Code, Pi, Gemini, Kimi Code, GitHub Copilot, OpenCode, and others, without rewrites.
The command-line tool is `finsafe`; it applies file-access, system-operation, and Windows desktop/device limits, and its Inspector component can retain supported model interactions and check sensitive text before a request is sent, with warn, ask, or block policy actions.
The core engine is closed source; the repository publishes releases, integrations, and docs, not the engine.
It targets Windows, macOS, and Linux, and carries a documentation site plus a self-published "Safety Arena" benchmark.

## Status

Active. The repository was created 2026-05-08 and showed 17 stars as of 2026-12-20.
Its release train is dense: v0.12.7 (2026-12-17), v0.12.8 (2026-12-18), and v0.12.9 (2026-12-20), with the repository pushed the day I read it.
v0.12.10 followed 2026-12-24 as the newest release, and the main batch since v0.12.9 is docs-only (sitemap freshness with post-deploy IndexNow updates, SEO/GEO review required for every article change, the bilingual reference pages retired, and the legacy documentation entry points redirected), with the repository pushed 2026-12-25.
Community footprint is thin: a 1-point Show HN on 2026-11-30 with 3 comments is the only independent thread I found, and every benchmark and case study on its site is self-published.
On 2026-12-21 the project added a self-published, AI-assisted cryptographic-code-audit article to its blog (an explainer on why encrypted data can still leak information, published with an experiment record), which is disclosure evidence rather than an audit.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=finogeeks/finsafe&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=finogeeks/finsafe&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=finogeeks/finsafe&type=date&legend=top-left" />
</picture>

## Strengths

- Drop-in across the mainstream agent CLIs, with per-agent integration guides instead of per-agent forks.
- Cross-platform OS-native enforcement, which most local CLI sandboxes in this category do not attempt.
- Inspector adds request-content inspection with warn/ask/block, a layer beyond filesystem and network policy.

## Cautions

- Proprietary: the core engine is closed, the license is revocable, and commercial use requires separate written authorization from Finogeeks.
- Every security claim and benchmark (case studies, Safety Arena, latency posts) is self-published; there is no third-party audit as of 2026-12-23 (the 2026-12-21 cryptographic-audit blog post is self-published and AI-assisted, disclosure evidence rather than an audit).
- Inspector retaining model interactions means the sandbox itself sees prompt and response content, a privacy consideration the docs acknowledge but the user must weigh.

## Pricing

The Personal Edition is free for personal, non-commercial use as a binary download.
Commercial use, including business workstations and internal CI or agent environments, requires prior written authorization under a separate agreement whose terms are not published.
No prices are stated, so no price history table applies.

## Compared to

nono is the open-source cross-platform alternative with a public security-advisory record, so pick it when auditability matters more than drop-in convenience.
mantrap covers Linux-only command wrapping under MIT, simpler but narrower.
Fence wraps single commands across macOS, Windows, and Linux with OS-native tools, but without FinShield's inspector layer or agent-specific integrations.

## Bottom line

Recommended for Windows-first developers who want sandboxing around agent CLIs they did not build, and who accept a closed engine.
Not for anyone who requires open source, an audit, or unrestricted commercial use without negotiating with the vendor.

## Changes

- 2026-12-20 - Created.
- 2026-12-23 - Recorded the self-published, AI-assisted cryptographic-audit blog article of 2026-12-21 as disclosure evidence rather than an audit, with the no-third-party-audit caution re-dated to 2026-12-23, and the docs-only main batch (the audit article, the experiment-record link, and the README syncs) recorded with the repository pushed 2026-12-21.
- 2026-12-25 - Volatile refresh: recorded v0.12.10 (2026-12-24, the newest release) and the docs-only main batch (the sitemap-freshness and IndexNow commit, the SEO/GEO review requirement, the bilingual reference-page retirement, and the legacy documentation-entry redirect), with the repository pushed 2026-12-25.

- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and alive (the repository, the LICENSE file, the product site, the docs blog post, and the HN search and story records); the GitHub API citations re-checked through the authenticated API (v0.12.10 of 2026-12-24 still the newest release, pushed 2026-12-25), with the recorded reading unchanged.

## See also

- [nono](../nono/index.md) - the open-source cross-platform alternative with a public advisory record.
- [mantrap](../mantrap/index.md) - Linux-only MIT command wrapping, the minimal alternative.
- [Fence](../fence/index.md) - multi-OS CLI sandbox without the inspector layer.

## References

- https://github.com/finogeeks/finsafe - repository, supported agents, Inspector description, CLI name.
- https://api.github.com/repos/finogeeks/finsafe - license (NOASSERTION), stars, created and pushed dates as of 2026-12-20.
- https://api.github.com/repos/finogeeks/finsafe/releases - release train, v0.12.10 newest on 2026-12-24.
- https://raw.githubusercontent.com/finogeeks/finsafe/main/LICENSE.md <!-- preflight-license: unknown --> - proprietary license terms: free personal non-commercial use, commercial use requires written authorization.
- https://finshield.finogeeks.club/en/ - documentation site, download, Safety Arena, case studies.
- https://raw.githubusercontent.com/finogeeks/finsafe/main/docs/en/blog/ai-crypto-code-audit.md - the self-published, AI-assisted cryptographic-audit article of 2026-12-21, disclosure evidence rather than an audit.
- https://hn.algolia.com/api/v1/search?query=finsafe&tags=story - the 1-point Show HN of 2026-11-30 with 3 comments, the footprint signal.
