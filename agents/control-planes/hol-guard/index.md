---
title: HOL Guard
created: 2026-10-09
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, control-planes, policy-enforcement, guardrails, receipts, open-source, llm=glm-5.4, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Developers who want risky coding-agent actions (destructive commands, secret reads, package installs, MCP calls) allowed, held, or blocked before they run, and who are comparing the freemium guards.
  Assumes you know what a PreToolUse hook is and the difference between a gate and a sandbox.
---

HOL Guard (hashgraph-online/hol-guard) is an Apache-2.0 local-first runtime security gate from the HOL (Hashgraph Online) consortium that evaluates a coding agent's shell commands, file reads, MCP tool calls, prompts, and package or skill installs before they run, returning allow, observe, ask, or block, and records a local trail of security receipts.

**Its design point is a published coverage contract: instead of advertising blanket protection, it asserts per-harness which event surfaces it can see, whether approvals are native or fall back to a browser, and whether failure blocks or fails open, with each assertion dated, commit-linked, and given an expiry.**

## What it is

A local runtime installed per harness with one script (`curl -fsSL https://hol.org/guard/install.sh | bash -s -- --harness <name> --mode install --verify`) or from PyPI, with no account required for local use.
The coverage contract asserts seventeen harnesses on its alpha channel (Codex, Claude Code, OpenCode, GitHub Copilot CLI, Cursor, Cline, Antigravity CLI, Hermes, OpenClaw, Antigravity, Kimi Code, Grok Build, Pi, Oh My Pi, ZCode, Muse, and Paseo), each with its event surfaces, approval path, fail behavior, and named limitations, while its stable-channel entry records no reviewed assertions.
Beyond command and secret guarding it inspects the supply chain around the agent: bundled skills, plugins, hooks, agent settings, and MCP server configuration, with a separate `plugin-scanner` CI action for publishers.
Guard Cloud is the commercial layer on top: synced and searchable module settings, org-wide policy that local devices cannot weaken, team dashboards, and receipt sync across machines, while enforcement stays local and works offline.
The vendor is HOL, a consortium (its site lists 34 ecosystem partners and 65 public repositories) that positions the guard as part of an agentic-AI standards effort rather than a single-company product.

## Status

**Active.**
Pushed 2027-01-01 (the clusters features asking linked agents in order and about reviewed replies).
34 open issues and 67 open pull requests as of 2027-01-01 by the search API.
Latest release v3.63.0, published 2026-12-23.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=hashgraph-online/hol-guard&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=hashgraph-online/hol-guard&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=hashgraph-online/hol-guard&type=date&legend=top-left" />
</picture>

## Strengths

- The coverage contract is the most candid enforcement documentation in this category: every harness row names what Guard cannot see (inline model edits without tool calls, background sessions without a terminal, prompt events on several harnesses) instead of implying complete coverage.
- Breadth beyond the command surface: package, skill, plugin, hook, and MCP-configuration inspection covers the supply-chain paths most command guards ignore entirely.
- The maintainer-side `plugin-scanner` action turns the same checks into a CI gate for plugin publishers, which is a different distribution surface than any other guard here.
- Local-first with an org overlay: Guard Cloud policy that local devices cannot weaken is the feature a team actually needs, and the FAQ states enforcement never depends on cloud connectivity.

## Cautions

- Depth varies by harness and the gaps are the story: Kimi Code, Grok Build, and ZCode fail open, Cursor terminal commands outside agent sessions bypass it, and Claude Code background sessions surface no hook events at all.
- The published assertions expired on 2026-10-09 and stayed lapsed through the 2026-11-11 read; the 2026-11-27 full read found the contract renewed on the alpha channel only (alpha 3.60.0a106, 17 harness assertions reviewed 2026-11-16, expiring 2026-12-16) while the stable-channel entry records zero harness assertions reviewed, so read each coverage cell as an alpha-channel claim whose 2026-12-16 expiry has passed with the renewal still unpublished as of the 2026-12-27 read, not as a standing stable guarantee.
- No independent audit or adversarial review exists; a Hacker News footprint of zero six months in means the security claims rest on the project's own evidence links.
- The freemium ladder (Solo $4.99, Pro $15, Team $30 per month) puts receipt sync and org policy behind payment, and the latest release page still carries an unresolved "attribution for this release is being verified" notice, a small but odd provenance wrinkle for a security product.
- The org-wide tracker totals on the product page (2.7M+ downloads, 6.6K+ stars as of 2026-11-14) still outrun anything the measured pypistats rate can support, so they remain marketing figures, not adoption evidence.

## Pricing

Guard Local is free and open source under Apache-2.0, no account required.
Paid tiers, published as structured data on the product page: Solo $4.99 per month, Pro $15 per month, Team $30 per month, and Enterprise by contact, adding receipt sync, org policy, dashboards, and alerts.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-09 | Free | Recorded at $0, Guard Local, Apache-2.0, no account | https://hol.org/guard |
| 2026-10-09 | Solo | Recorded at $4.99/month | https://hol.org/guard |
| 2026-10-09 | Pro | Recorded at $15/month | https://hol.org/guard |
| 2026-10-09 | Team | Recorded at $30/month | https://hol.org/guard |

## Compared to

- [CC Safety Net](../cc-safety-net/index.md): the closest neighbor, also a per-CLI hook guard, MIT and entirely free, with parse-then-decide command blocking across sixteen CLIs; choose CC Safety Net for the simplest free command-and-secrets guard, HOL Guard when you also want approvals, receipts, package and skill scanning, or org policy.
- [Veto](../veto/index.md): an authorization kernel you wrap tools with in code, with approval routing and offline-verifiable receipts; choose Veto for in-process gates on money-and-data actions, HOL Guard for hook-based coverage of desktop coding agents.
- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md): the programmatic multi-language governance program; choose it when governance must live in your application code rather than in the agent's hook surface.

## Bottom line

**Recommended for developers who want one guard across many coding-agent CLIs that covers commands, secrets, packages, skills, and MCP configuration, with approvals and local receipts and a paid path to team policy.**
Not for org-scale governance (that is a control plane, not a workstation guard), and not where a fail-open harness surface is an unacceptable risk, since three asserted harnesses say so in the project's own contract.

## Changes

- 2026-10-09 - Created from the awesome-ai-governance entrant scan, profiling the consortium-backed coverage-contract guard with its freemium cloud.
- 2026-10-10 - Recorded the release train at v3.39.0 (2026-10-10) with PyPI trailing at 3.38.0, the coverage contract passing its 2026-10-09 expiry without a re-verification, and the product page's download claim moved to 2M+, a total the measured monthly rate cannot back.
- 2026-10-11 - Release train moved to v3.42.0 (2026-10-10, three stable releases that day, PyPI caught up), the coverage contract re-checked still expired and now pinned to version 3.0.1, and the 2M+ claim re-checked against the pypistats figure that stayed bit-for-bit identical across two re-fetches.
- 2026-10-13 - Release train moved to v3.43.1 (2026-10-12, PyPI caught up) with v3.44.0 alphas staging; scale refreshed (865 stars, 116 open issues, pushed 2026-10-13).
- 2026-10-14 - The coverage contract re-checked five days past its 2026-10-09 expiry and still unrenewed (page and change history unchanged, assertions pinned to 3.0.1 against the v3.43.1 train), the release references corrected from the v3.42.0 record to v3.43.1, and scale refreshed (879 stars, 124 open issues, pushed 2026-10-14).
- 2026-10-16 - Release train moved to v3.46.0 (2026-10-15, PyPI in step) and the coverage contract re-checked still unrenewed seven days past its expiry.
- 2026-10-17 - Release train moved to v3.49.0 (2026-10-17, PyPI in step) and the coverage contract re-checked still unrenewed eight days past its expiry.
- 2026-10-18 - Coverage contract re-checked still unrenewed nine days past its expiry, still pinned to 3.0.1 against the v3.49.0 train.
- 2026-10-19 - Coverage contract re-checked still unrenewed ten days past its expiry, still pinned to 3.0.1 against the v3.49.0 train.
- 2026-10-21 - Release train moved to v3.51.0 (2026-10-20, two stable releases that day, PyPI in step); the coverage-contract page refused fetchers this run, so its renewal state stands as last verified 2026-10-19.
- 2026-10-23 - Release train moved to v3.55.1 (2026-10-23, PyPI in step); the coverage-contract page fetchable again and its assertions still unrenewed fourteen days past expiry, still pinned to 3.0.1.
- 2026-10-25 - Release train moved to v3.56.0 (2026-10-24, PyPI in step); the coverage contract re-checked still unrenewed sixteen days past expiry, still pinned to 3.0.1.
- 2026-10-26 - Release train moved to v3.57.0 (2026-10-25, PyPI in step); the coverage-contract page refused fetchers this run, so its renewal state stands as last read 2026-10-25.
- 2026-10-28 - Release train moved to v3.58.0 (2026-10-27, PyPI in step); the coverage-contract page refused fetchers again this run, so its renewal state stands as last read 2026-10-25.
- 2026-11-01 - The coverage-contract page serves fetchers again and is still unrenewed, pinned to 3.0.1 with the 2026-09-09 assertions now 23 days past their 2026-10-09 expiry while the train holds at v3.58.0; the counters refreshed (93 open issues and pull requests, pushed 2026-11-01).
- 2026-11-05 - Release train moved to v3.59.0 (2026-11-04, PyPI in step); the coverage contract re-checked still unrenewed 27 days past expiry, still pinned to 3.0.1; the counters refreshed (69 open issues and pull requests, pushed 2026-11-05).
- 2026-11-14 - Full rotation re-verification with drift: every cited URL re-fetched, with the coverage-contract page now Cloudflare-blocking fetchers while the product page on the same domain serves, so its renewal state stands as last read 2026-11-11, 36 days past the 2026-10-09 expiry; the product-page tracker moved from 2M+ to 2.7M+ Guard PyPI downloads and from 5.4K+ to 6.6K+ HOL GitHub stars with a new 37M+ network transactions counter, while pypistats re-read 28,709 downloads for the month as of 2026-11-14 (a rolling-window swing, no trend read); the release train holding at v3.59.0 with PyPI in step, the tier prices unchanged, and the HN search still returning zero Guard threads; the counters refreshed (77 open issues and pull requests, pushed 2026-11-14).
- 2026-11-20 - Release train moved to v3.60.0 (2026-11-19, PyPI in step); the coverage-contract page still Cloudflare-blocked this run, so the renewal state carries as last read 2026-11-11, 42 days past the 2026-10-09 expiry; the counters refreshed (86 open issues and pull requests, pushed 2026-11-20).
- 2026-11-22 - Counters refreshed (77 open issues and pull requests, pushed 2026-11-22 on the default branch); the release train holding at v3.60.0 with the coverage-contract page still Cloudflare-blocked, the renewal state carrying as last read 2026-11-11, 44 days past the 2026-10-09 expiry.
- 2026-11-25 - Release train moved to v3.61.0 (2026-11-23, PyPI in step, 319 commits and 264 merged pull requests since v3.60.0); the coverage-contract page served again on re-fetch, reworked without the lapsed 2026-09-09 assertions, so its renewal state is left at last read 2026-11-11 pending a full re-read; the counters refreshed (74 open issues and pull requests, pushed 2026-11-25 on the default branch).
- 2026-11-27 - The coverage-contract page read in full: the per-harness assertions are renewed, reviewed 2026-11-16 from alpha 3.60.0a106 with 17 harness assertions and expiring 2026-12-16, superseding the lapsed 2026-09-09 set, while the stable 3.59.0 entry of the same review records zero harness assertions reviewed, so the renewal is an alpha-channel one, with Muse and Paseo added beside the fifteen asserted harnesses and a Windsurf-to-Devin migration marked unsupported; the Status chain, the What it is harness line, and the lapse caution rewritten to the renewed state; the default branch moved to 2026-11-27 with managed policy provider settings applied in the decide step (#8709) and a test that the decision path never reaches a provider or the worker (#8706); the counters refreshed (79 open issues and pull requests).
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched and live, with the coverage-contract page serving and its alpha-channel renewal unchanged (alpha 3.60.0a106, reviewed 2026-11-16, 17 harness assertions, expiring 2026-12-16; stable 3.59.0 with zero assertions), PyPI holding at 3.61.0 in step with the latest version tag, pypistats re-read at 23,790 downloads for the month (a rolling-window swing, no trend read), the Solo, Pro, and Team prices unchanged at $4.99, $15, and $30 per month, and the HN search still returning zero Guard threads; the counters refreshed (87 open issues and pull requests, default-branch push 2026-11-29).
- 2026-12-03 - No version tag past v3.61.0, only the automated extension-distribution prerelease train; the default branch pushed 2026-12-03 with guard containment fixes (a fed Python program naming the workspace by its absolute path), Qoder hook and review-scope fixes, and a gauntlet qualification fix; the counters refreshed (86 open issues and pull requests as of 2026-12-03).
- 2026-12-07 - No version tag past v3.61.0; the default branch pushed 2026-12-07 (a Windows fix containing an inline Python run behind src:$PYTHONPATH, #9461) and the open counters moved to 91 issues and pull requests, 22 of them issues.
- 2026-12-11 - No version tag past v3.62.0; the default branch pushed 2026-12-11 with a scanner burst (portable Agent Plugins package scanning, MCP OAuth discovery metadata validation, remote MCP rate-limit reporting, a universal scan-result schema, a security-score explainer, and a quickstart refresh); the counters refreshed (93 open issues and pull requests, 22 of them issues), and the coverage-contract re-fetch answered 200 with the renewal state carried from its 2026-11-27 full read, five days before the expiry.
- 2026-12-16 - No version tag past v3.62.0; the default branch pushed 2026-12-16 (the broker checking package downloads against lockfile pins and verdicts at fetch time, beside shell parser fixes reading a variable named author as a plain name and false or bare-colon reads like true, folder-pattern read loops, a competing-edit conflict fix preserving shared notes, and Grok listed as a CIGAR context app); the counters moved to 142 open issues and pull requests, 31 of them issues with 111 open pull requests; the coverage-contract re-fetch on its 2026-12-16 expiry date served the same product copy with the coverage table still absent from the static HTML, so the renewal state carries from the 2026-11-27 full read, now at expiry.
- 2026-12-17 - No version tag past v3.62.0; the default branch pushed 2026-12-17 (remote MCP discovery hardened with scope differences reported privately, oversized post-tool evidence split in Rust, #10392, and the macOS gate shards split within the runner cap); the counters moved to 127 open issues and pull requests, 31 of them issues with 96 open pull requests; the coverage-contract re-fetch past its 2026-12-16 expiry served the same product copy with the coverage table still absent, so the renewal state carries from the 2026-11-27 full read.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com URLs read through the authenticated API), the coverage-contract re-fetch again serving product copy with the coverage table absent from the static HTML so the renewal state carries from the 2026-11-27 full read, two days past expiry, PyPI verified in step at 3.62.0, pypistats re-read at 31,470 downloads for the month (the rolling-window swing again), the Solo, Pro, and Team prices confirmed unchanged at $4.99, $15, and $30 per month from the page's structured data, the README head unchanged, and the HN search still returning one loose unrelated match with no Guard threads; the counters refreshed by type (33 open issues and 78 open pull requests as of 2026-12-18, pushed 2026-12-18).
- 2026-12-23 - Volatile refresh: the coverage table serves again on the site still carrying the expired alpha-channel contract (reviewed 2026-11-16, expires 2026-12-16, alpha 3.60.0a106), no renewal published six days past expiry while the train sits at v3.62.0; the default branch moved to the 2026-12-23 ripgrep-chain and here-string fixes; the counters refreshed by type (34 open issues, 106 open pull requests as of 2026-12-23).
- 2026-12-26 - The expired alpha-channel coverage contract carried: the table served to the browser fetcher on 2026-12-25 still showing the same expired contract (reviewed 2026-11-16, expires 2026-12-16, alpha 3.60.0a106) nine days past expiry, and the 2026-12-26 re-fetch met a Cloudflare block on both fetchers with the state carried, ten days past; the release train moved to v3.63.0 (2026-12-23, a stable rollup headlining the silent sandbox on macOS), and the counters refreshed (102 open items, 34 issues and 68 pull requests by the search API).
- 2026-12-27 - Volatile refresh: the coverage-contract page serves fetchers again with the same expired alpha-channel contract (reviewed 2026-11-16, expires 2026-12-16, alpha 3.60.0a106) unchanged, eleven days past expiry with no renewal published, the release train holding at v3.63.0; the default branch moved to the 2026-12-27 Windows fixes (review retained for unbound entered-directory saves, #11108, a Python script saved to a log run in the sandbox, and a file read after cd allowed without asking); the counters refreshed by type (36 open issues, 70 open pull requests as of 2026-12-27).
- 2026-12-29 - Volatile refresh: the default branch moved to the 2026-12-29 commits (the sandbox feature running everyday commands in the sandbox by default on Linux and Windows, beside guard fixes stopping needless prompts about Git reads that start with command and about a PATH setting that changes nothing); the counters refreshed by type (39 open issues, 75 open pull requests as of 2026-12-29).
- 2027-01-01 - Volatile refresh: the default branch moved to the 2027-01-01 commits (the clusters features asking linked agents in order and about reviewed replies, the Spectra for A2UI opt-in command protection extension, and the sandbox cleanup); the counters refreshed by type (34 open issues, 67 open pull requests as of 2027-01-01); the expired coverage contract's renewal state carries, the 2027-01-01 re-fetch Cloudflare-blocked sixteen days past expiry.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star, fork, and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [CC Safety Net](../cc-safety-net/index.md) - the free MIT command guard this most directly extends
- [Veto](../veto/index.md) - the in-code authorization kernel with the same receipts idea
- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [An Agent Is Only as Safe as Its Worst Tool Call](../../../an-agent-is-only-as-safe-as-its-worst-tool-call/index.md) - the corpus argument for gating the call

## References

- https://hol.org/guard - product page: coverage claims, pricing tiers as structured data, scale figures, Guard Cloud scope
- https://hol.org/guard/security/coverage - the per-harness coverage contract: event surfaces, approval paths, fail behavior, limitations, verified and expiry dates
- https://github.com/hashgraph-online/hol-guard - repository: README, install paths, plugin-scanner, license
- https://api.github.com/repos/hashgraph-online/hol-guard - repository API: creation and push dates, read through 2027-01-01, and the open issue and pull request counts
- https://api.github.com/repos/hashgraph-online/hol-guard/releases - the release list, most recently v3.63.0 (2026-12-23)
- https://pypi.org/pypi/hol-guard/json - the hol-guard package on PyPI
- https://pypistats.org/api/packages/hol-guard/recent - the measured monthly download rate behind the tracker-totals caution (28,709 for the month as of 2026-11-14)
- https://hn.algolia.com/api/v1/search?query=hol-guard&tags=story - the zero-thread community-footprint check as of 2026-10-09
