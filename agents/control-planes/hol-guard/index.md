---
title: HOL Guard
created: 2026-10-09
updated: 2026-12-16
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, control-planes, policy-enforcement, guardrails, receipts, open-source, llm=glm-5.4]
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

Active and shipping fast: 879 stars and 153 forks as of 2026-10-18, with 142 open issues and pull requests (31 issues and 111 pull requests by the search API) as of 2026-12-16 and the latest push on 2026-12-16 (its newest default-branch commits of 2026-12-16 checking broker package downloads against lockfile pins and verdicts at fetch time, beside shell parser fixes reading a variable named author as a plain name, treating false and a bare colon like true beside a read, and reading loops over a folder pattern, a competing-edit conflict fix preserving shared notes, and Grok listed as an app that takes CIGAR context, after the 2026-12-15 commits consolidating child launch checks in Rust and routing approval delivery and review hints there, send approval pinned to the reviewed recipient address, #10174, sign-in details retried without restarting consent, #10154, and scanner packages verified without invoking missing native setup beside a scan-baseline score change shown in the action, after the 2026-12-13 commits moving hook settled-evidence selection and dispatch into Rust, #9936, #9935, #9930, #9933, and #9929, beside shell fixes reading a loop piped into awk or sed as its list and filters and letting a poll leave through exit as well as break, #9931 and #9928, and Codex gaining the same post-tool-call pointers as Claude Code, #9934, after the 2026-12-12 commits binding controls and result digests to bounded swarm runs, #9817, letting an agent read Guard's passive doctor reports, #9818, and counting the contained sink's receipt-only question apart from hook answers, #9816, after the 2026-12-11 scanner burst: portable Agent Plugins package scanning, MCP OAuth discovery metadata validation, remote MCP rate-limit reporting, a universal scan-result schema, and a security-score explainer, itself after the gauntlet fix moving a failing round to the open-weight fallback while it runs), created 2026-03-28, with v3.62.0 (2026-12-09, a stable rollup cut from the v3.61.0 line carrying 196 features and 626 fixes, its notes deferring to the commit history) the latest version tag beside the automated extension-artifacts release train.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=hashgraph-online/hol-guard&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=hashgraph-online/hol-guard&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=hashgraph-online/hol-guard&type=date&legend=top-left" />
</picture>

PyPI downloads were 76,527 over the last month as of 2026-10-09 (pypistats, unchanged when re-fetched 2026-10-10 and again 2026-10-11) and read 28,709 over the last month when re-fetched 2026-11-14 and 23,790 when re-fetched 2026-11-29, a rolling-window swing that reads as no trend, and the product page now claims 2.7M+ Guard PyPI downloads plus "6.6K+ HOL GitHub stars" beside a new 37M+ HOL network transactions counter (2M+ and 5.4K+ when this note was written), org-wide figures across all HOL repositories rather than the Guard repo's own count.
The claimed totals still sit awkwardly against the measured rate: at the freshly measured 28,709 downloads for the month (2026-11-14), even the old 2M+ total would take years to reach inside a seven-month-old project, and the tracker stepping up while the measured window dropped is the lagging-source signature again, so treat the headline as self-reported marketing until either number moves.
The coverage assertions on the site still carry their 2026-09-09 verification with an expiry of 2026-10-09, and a re-fetch on 2026-10-19 found the page and its change history unchanged ten days past that expiry, then asserting version 3.0.1 while the release train sat at v3.49.0, so the project is shipping faster than its own verification contract renews and every published coverage cell was lapsed as of that check; a re-fetch on 2026-10-23 found the page live again and unchanged, still pinned to 3.0.1 while the train reached v3.55.1, and a re-fetch on 2026-10-25 found it unchanged again, still pinned to 3.0.1 while the train reached v3.56.0, so every published coverage cell has now been lapsed for more than two weeks; a re-fetch on 2026-10-28 found the page refusing fetchers, so its renewal state stood as last read 2026-10-25 while the train reached v3.58.0; a re-fetch on 2026-11-01 found the page serving again and unchanged, still pinned to 3.0.1 while the train holds at v3.58.0, now 23 days past the expiry; a re-fetch on 2026-11-05 found it unchanged again, still pinned to 3.0.1 while the train reached v3.59.0, now 27 days past the expiry; and a re-fetch on 2026-11-07 found it unchanged again, still pinned to 3.0.1, now 29 days past the expiry; a re-fetch on 2026-11-08 found it unchanged again, still pinned to 3.0.1, now 30 days past the expiry; a re-fetch on 2026-11-11 found it unchanged again, still pinned to 3.0.1, now 33 days past the expiry; and a re-fetch on 2026-11-14 found the page behind a Cloudflare block while the product page on the same domain served, so its renewal state stands as last read 2026-11-11, now 36 days past the expiry; a re-fetch on 2026-11-15 found the page still Cloudflare-blocked while the product page served, so the renewal state carries and the assertions now sit 37 days past the expiry; a re-fetch on 2026-11-18 found the page still Cloudflare-blocked while the product page served, so the renewal state carries and the assertions now sit 40 days past the expiry; a re-fetch on 2026-11-20 found it still Cloudflare-blocked while the product page served, so the renewal state carries and the assertions now sit 42 days past the expiry; a re-fetch on 2026-11-22 found it still Cloudflare-blocked while the product page served, so the renewal state carries and the assertions now sit 44 days past the expiry; a re-fetch on 2026-11-25 found the page serving again, reworked, with the 2026-09-09 verification, the 2026-10-09 expiry, and the 3.0.1 pin no longer on it, so its renewal state was not yet read as renewed; a full read on 2026-11-27 found the contract renewed on the alpha channel: the alpha 3.60.0a106 entry is reviewed 2026-11-16 with 17 harness assertions (the fifteen below plus Muse and Paseo, a Windsurf-to-Devin name migration marked unsupported) and expires 2026-12-16, while the stable 3.59.0 entry of the same review records zero harness assertions reviewed; a re-fetch on 2026-11-29 found the page serving with that alpha-channel renewal unchanged, 17 days before its 2026-12-16 expiry; a re-fetch on 2026-12-11 found the page serving (a 200, liveness only, no content extract this run), so the renewal state carries from the 2026-11-27 full read, five days before the expiry; a re-fetch on 2026-12-12 returned only navigation text, so the renewal state carries, four days before the expiry; a re-fetch on 2026-12-13 also returned only navigation text, so the renewal state carries, three days before the expiry; a re-fetch on 2026-12-14 found the page serving its product copy with the coverage table still absent from the static HTML, so the renewal state carries from the 2026-11-27 full read, two days before the expiry; a re-fetch on 2026-12-15 found it serving the same product copy with the coverage table still absent, so the renewal state carries, one day before the expiry; a re-fetch on 2026-12-16, the expiry date itself, found the same product copy with the coverage table still absent, so the renewal state carries from the 2026-11-27 full read, now at expiry.
A Hacker News search returns no threads about Guard (the single loose query match is an unrelated project), so the adoption evidence is the download count, the release cadence, and Product Hunt testimonials rather than independent technical discussion.

## Strengths

- The coverage contract is the most candid enforcement documentation in this category: every harness row names what Guard cannot see (inline model edits without tool calls, background sessions without a terminal, prompt events on several harnesses) instead of implying complete coverage.
- Breadth beyond the command surface: package, skill, plugin, hook, and MCP-configuration inspection covers the supply-chain paths most command guards ignore entirely.
- The maintainer-side `plugin-scanner` action turns the same checks into a CI gate for plugin publishers, which is a different distribution surface than any other guard here.
- Local-first with an org overlay: Guard Cloud policy that local devices cannot weaken is the feature a team actually needs, and the FAQ states enforcement never depends on cloud connectivity.

## Cautions

- Depth varies by harness and the gaps are the story: Kimi Code, Grok Build, and ZCode fail open, Cursor terminal commands outside agent sessions bypass it, and Claude Code background sessions surface no hook events at all.
- The published assertions expired on 2026-10-09 and stayed lapsed through the 2026-11-11 read; the 2026-11-27 full read found the contract renewed on the alpha channel only (alpha 3.60.0a106, 17 harness assertions reviewed 2026-11-16, expiring 2026-12-16) while the stable-channel entry records zero harness assertions reviewed, so read each coverage cell as an alpha-channel claim that lapses again on 2026-12-16, not as a standing stable guarantee.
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

## See also

- [CC Safety Net](../cc-safety-net/index.md) - the free MIT command guard this most directly extends
- [Veto](../veto/index.md) - the in-code authorization kernel with the same receipts idea
- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [An Agent Is Only as Safe as Its Worst Tool Call](../../../an-agent-is-only-as-safe-as-its-worst-tool-call/index.md) - the corpus argument for gating the call

## References

- https://hol.org/guard - product page: coverage claims, pricing tiers as structured data, scale figures, Guard Cloud scope
- https://hol.org/guard/security/coverage - the per-harness coverage contract: event surfaces, approval paths, fail behavior, limitations, verified and expiry dates
- https://github.com/hashgraph-online/hol-guard - repository: README, install paths, plugin-scanner, license
- https://api.github.com/repos/hashgraph-online/hol-guard - stars, forks, issues, creation and push dates as of 2026-10-14
- https://api.github.com/repos/hashgraph-online/hol-guard/releases - v3.58.0 (2026-10-27) the latest version tag, with the automated extension-artifacts train beside it
- https://pypi.org/pypi/hol-guard/json - version 3.58.0, in step with the GitHub tag as of 2026-10-28
- https://pypistats.org/api/packages/hol-guard/recent - 76,527 downloads in the last month as of 2026-10-09, unchanged when re-fetched 2026-10-10 and 2026-10-11
- https://hn.algolia.com/api/v1/search?query=hol-guard&tags=story - the zero-thread community-footprint check as of 2026-10-09
