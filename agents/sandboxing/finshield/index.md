---
title: FinShield
created: 2026-12-20
updated: 2027-01-02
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

FinShield wraps existing coding-agent CLIs on Windows, macOS, and Linux so they run under file-access, system-operation, and desktop-device restrictions without rewrites.
Its Inspector component can retain model interactions and check sensitive text before a request is sent, with warn, ask, or block actions.
The command-line tool is free for personal, non-commercial use under a proprietary license, with commercial use requiring authorization from the maker, Finogeeks.
The core engine is closed source: the repository publishes releases and documentation, not the code.

## Status

**Active.**
Pushed 2026-12-25.
Latest release v0.12.10, published 2026-12-24.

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

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the wrapped-agent enumeration and the benchmark naming.

## See also

- [nono](../nono/index.md) - the open-source cross-platform alternative with a public advisory record.
- [mantrap](../mantrap/index.md) - Linux-only MIT command wrapping, the minimal alternative.
- [Fence](../fence/index.md) - multi-OS CLI sandbox without the inspector layer.

## References

- https://github.com/finogeeks/finsafe - repository, supported agents, Inspector description, CLI name.
- https://api.github.com/repos/finogeeks/finsafe - license (NOASSERTION), created and pushed dates as of 2026-12-20.
- https://api.github.com/repos/finogeeks/finsafe/releases - release train, v0.12.10 newest on 2026-12-24.
- https://raw.githubusercontent.com/finogeeks/finsafe/main/LICENSE.md <!-- preflight-license: unknown --> - proprietary license terms: free personal non-commercial use, commercial use requires written authorization.
- https://finshield.finogeeks.club/en/ - documentation site, download, Safety Arena, case studies.
- https://raw.githubusercontent.com/finogeeks/finsafe/main/docs/en/blog/ai-crypto-code-audit.md - the self-published, AI-assisted cryptographic-audit article of 2026-12-21, disclosure evidence rather than an audit.
- https://hn.algolia.com/api/v1/search?query=finsafe&tags=story - the 1-point Show HN of 2026-11-30 with 3 comments, the footprint signal.
