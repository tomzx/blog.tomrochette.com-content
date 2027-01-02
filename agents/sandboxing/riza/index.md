---
title: Riza
created: 2026-12-22
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, wasm, code-execution, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who need to execute LLM-generated Python or JavaScript safely and are
  weighing a WASM-isolate API against microVM sandboxes; assumes familiarity with
  WebAssembly isolation and its trade-offs.
---

Riza is a code-execution API that runs untrusted Python, JavaScript, TypeScript, Ruby, and PHP inside per-execution WebAssembly isolates, built by the sqlc authors' company.

## What it is

A proprietary Code Interpreter API that runs untrusted code in a fresh WebAssembly isolate per execution, with no filesystem or network access by default, HTTP-only networking when enabled, and tight resource limits.
Custom runtimes add packages, a remote MCP server executes code from MCP clients, and self-hosting ships as a license-keyed Docker image rather than open source.
The SDKs for Python, TypeScript, and Go are Apache-2.0, and the product is Riza's (the sqlc authors' company).

## Status

**Dead.**
The hosted API carries a shutdown banner naming 2025-10-01, and the SDK repositories have been quiet since August 2025 (the Python SDK's last push 2025-08-27).
Last changelog release self-hosted v0.6.0, published 2025-08-04.

## Strengths

- Sub-10 ms execution start with no sandbox cold start, the fastest path to a code result in the category's hosted tier.
- WASM isolates give strong defaults (no shared modules, no network or filesystem) at low cost per execution.
- The POSIX-shell-shaped API (stdin, files, env per request) maps cleanly onto tool-use payloads.

## Cautions

- The hosted product is announced as shut down, so new builds should treat the live pricing page as stale; the self-hosted image requires a vendor license key, not an open-source fallback.
- WASM ceilings are tight: 128 MiB memory, no alternative interpreter versions, HTTP-only networking.
- The community footprint is thin: a 24-point Show HN with 5 comments (2024-04-25) and an 11-point repost (2024-04-30), the liveliest moment a friendly E2B co-founder thread.

## Pricing

Last published tiers, as of 2026-12-22 on a page still live while its hosted product carries the shutdown banner: Hobby free forever (100,000 requests per month, 30-second limit, 3 custom runtimes), Pro $250/month (1,000,000 requests included, 15-minute limit, 50 runtimes, Slack support), Enterprise custom with self-hosting.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-22 | Hobby | Baseline reading: free, 100k requests per month | https://riza.io/pricing |
| 2026-12-22 | Pro | Baseline reading: $250/month, 1M requests included | https://riza.io/pricing |

## Compared to

E2B is the microVM-hosted alternative with an open-source runtime and a live service; pick it when you need real OS environments, arbitrary packages, or more than 128 MiB.
Pyodide or another browser-side WASM runtime covers the same isolation idea without a vendor, at the cost of building the execution API yourself.
Microsandbox keeps execution on your own hardware with libkrun microVMs when the fleet must stay local.

## Bottom line

Recommended as a study in WASM-isolate design, and for self-hosting customers already holding license keys.
Not for new hosted integrations: the shutdown banner says the hosted path is closing, and the pricing page has not caught up.

## Changes

- 2026-12-22 - Created.
- 2026-12-26 - Rotation re-verification: every cited URL re-fetched and alive (the pricing page with every tier figure and rate unchanged, the docs root still carrying the 2025-10-01 shutdown banner, the changelog, the security, client-libraries, and self-hosting docs, both launch threads, the organization and Python SDK API reads); corrected the changelog's final entry to self-hosted v0.6.0 (2025-08-04), the note having carried the year as 2026.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched (the two GitHub API references answered 403 on this run's unauthenticated fetch path and were re-read through the authenticated API: the organization still lists SDK, example, and dependency-fork repositories with no runtime repo, and the Python SDK's latest push holds at 2025-08-27); the pricing page's tiers read unchanged (Hobby free at 100,000 requests, Pro $250/month at 1,000,000, Enterprise custom) and the docs root still carries the 2025-10-01 shutdown banner.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, tightening the isolation-limit enumeration and dropping the source asides; the facts and the references that still ground claims are unchanged.

## See also

- [E2B](../e2b/index.md) - the hosted microVM code-execution alternative in the same category.
- [CubeSandbox](../cubesandbox/index.md) - self-hosted E2B-compatible execution when the hosted path closed.
- [Microsandbox](../microsandbox/index.md) - local-first microVM execution without a vendor.
- [Container Use](../container-use/index.md) - the other lifecycle cautionary column, archived after its train stopped.

## References

- https://riza.io/ - homepage: product claims, Hyperscout testimonial, scale language.
- https://riza.io/pricing - tiers, limits table, SOC 2 and limitations FAQ, self-hosting mention.
- https://riza.io/changelog - the changelog ending at self-hosted v0.6.0 (2025-08-04) and the remote MCP server.
- https://docs.riza.io - docs root carrying the shutdown banner naming 2025-10-01.
- https://docs.riza.io/interpreters/security.md - the WASM isolation guarantees.
- https://docs.riza.io/getting-started/client-libraries.md - the Stainless-generated Python, Node.js, and Go SDKs.
- https://docs.riza.io/self-hosting/quickstart.md - the rizaio/code-interpreter image and its license key requirement.
- https://news.ycombinator.com/item?id=40159630 - the 24-point Show HN of 2024-04-25: founders, sqlc backstory, E2B thread.
- https://news.ycombinator.com/item?id=40212741 - the 11-point repost of 2024-04-30.
- https://api.github.com/orgs/riza-io/repos - the riza-io organization: SDK and dependency-fork repos only, no runtime repo (re-read 2026-12-31 through the authenticated API).
- https://api.github.com/repos/riza-io/riza-api-python - the Python SDK: Apache-2.0, quiet since 2025-08-27 (re-read 2026-12-31 through the authenticated API).
