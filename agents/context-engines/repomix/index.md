---
title: Repomix
created: 2026-08-24
updated: 2026-12-26
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, context-packing, open-source, developer-tools]
readability: 3
audience_notes: >
  Engineers who need to hand a whole repository to a chat model or agent cheaply.
  Assumes familiarity with token limits, .gitignore semantics, and why retrieval pipelines cost setup time.

---

Repomix is an MIT-licensed CLI (npm, Homebrew, Docker) that packs an entire repository into a single AI-friendly file for feeding to LLMs.

**Repomix is the default answer to "how do I give the model my whole repo", and it wins by ignoring retrieval entirely, which is a legitimate engineering strategy that context-engine vendors keep pretending is not one.**

## What it is

**One command, one file, four formats.**
`repomix` emits XML (default, aligned with Anthropic's XML-tag guidance), Markdown, JSON, or plain text, git-aware through .gitignore, with per-file and total token counts (o200k_base default) and a `--token-budget` flag that fails CI when the pack exceeds a limit.
Security is built in: Secretlint scans for credential patterns and excludes matching files.
`--compress` runs tree-sitter extraction of signatures and structure (experimental, vendor-claims about 70% token reduction), and `--include-logs`/`--include-diffs` add git history.
Remote packing takes any GitHub URL, branch, or commit, with remote repo configs untrusted by default, and an MCP server mode (also experimental) exposes pack, read, grep, and file-read tools with a sandbox flag confining it to a workspace root.
It also generates Claude agent skills and Claude Code plugins, runs in watch mode, and has Chrome, Firefox, and community VSCode extensions plus a web UI at repomix.com.
It is built by Kazuki Yamada (yamadashy), sponsored by Warp and CodeRabbit.

## Status

**Active and quietly massive.**
28k stars (28,814) and 1.6k forks on GitHub (as of 2026-10-18), 5,202 commits as of 2026-12-25, and 1,183,132 npm downloads in the trailing month (2026-11-25 to 2026-12-25, summed from the range endpoint, one zero day in the window, the running day, fetched 2026-12-25; the prior windows read 1,019,858 for 2026-11-22 to 2026-12-22, 1,012,682 for 2026-11-20 to 2026-12-20, and 966,764 for 2026-11-19 to 2026-12-19).
Release v1.19.0 (2026-11-08, after 48 days at v1.18.1) moved the MCP server to the TypeScript SDK v2 negotiating the 2026-07-28 protocol, with a clean exit when the client closes stdin and an install roughly halved (171 to 84 packages), added progress notifications and cancellation for long packs (`pack_codebase`, `pack_remote_repository`, and `generate_skill`; sandbox progress messages carry the stage name only, never a host path), and fixed a set of `--compress` accuracy bugs exposed by golden tests for every supported language, alongside a round of first-time-contributor fixes.
Main's commits since v1.19.0 are dependency maintenance plus ten fixes and performance changes: the tree-sitter worker count capped on Bun when compressing (merged 2026-11-14), the security check moved to a scaled worker pool with early returns on Bun (merged 2026-11-20), the handlebars dependency removed in a packaging refactor (merged 2026-11-20), fast-xml-builder replaced with an in-repo XML serializer that keeps the path of a file named `true` in the parsable-style output (merged 2026-11-21), the security check upgraded to Secretlint v14 with its built-in recommend preset (merged 2026-11-26), memory trace logging made best-effort so a failing `process.memoryUsage()` can no longer abort a pack (#2043, merged 2026-12-06), tar updated to v8 for six high-severity symlink-escape advisories with no patched 7.x (#2099, merged 2026-12-06), two performance merges cutting peak memory 11 to 14 percent on a 7,000-file repository by avoiding full-size output copies (#2071) and caching output chunk token counts for the json, parsable, and split styles (#2079, both merged 2026-12-06), and the Docker image moved to node:26-slim with linux/arm/v7 dropped (commit dated 2026-12-05), beside the renovate dependency bumps and the Node.js 26 upgrade running through 2026-12-06; main stood 101 commits above v1.19.0 on 2026-12-08 and 113 on 2026-12-13, the twelve since being renovate dependency bumps only, and 125 on 2026-12-15 after the 2026-12-14 batch: Object.prototype names ignored in path-keyed language lookups, so a path like `a.constructor` stops fencing as `function Object() { [native code] }` and prototype-named paths stay in the git sort and the MCP attach metrics (#2121), and the MCP `--sandbox` path edge cases handled (symlinks checked on the way to a path even when `realpath` fails, one error message for paths resolving outside the workspace root, #2119), beside a fast-check property-test change (#2118), and 159 on 2026-12-17 after the 2026-12-16 website-hardening round (the ZIP upload path enforcing extraction limits while decompressing, reading entries from the central directory, yielding to the event loop while inflating, and bounding ZIP64 extra-field reads while allowing entry names that merely start with two dots, #2134; the server resolving the client IP from cf-connecting-ip with the rate limiter bounded, #2132; and the escape-glob-pattern fix, #2124, beside the localized-anchor and French-sandbox-anchor docs fixes), with no release since v1.19.0. Main's unreleased 2026-12-19 round follows, 183 commits above the tag at the compare re-check (was 159 on 2026-12-17): the MCP grep and read tools requiring integer line counts with the clamped endLine reported, the token-count chunking keeping surrogate pairs whole in metrics output, and the CLI dropping whitespace-only segments from --include and --ignore patterns, beside property tests. Main's unreleased 2026-12-20 round follows, 262 commits above the tag at the compare re-check (was 183): renovate's config split sending every major update to its own PR, the hono v5 and Node.js 26.15.1 bumps, and the website's vite patched-version override, beside --compress fixes (a CSS selector row that starts a comment no longer repeated, comments not repeated inside a multi-line CSS selector list or between a C return type and its name, every trim() whitespace read as blank before numbered lines) and git-sort fixes (newer git change counts kept when packs overlap, the sort working when the target sits outside the repository root), with no release since v1.19.0. The 2026-12-20 round corrected and extended (the same-day read was partial, per the correction convention): the compare now reads 316 commits above the tag (checked 2026-12-22, was 262), the missed wave being the Lua and Kotlin compression round (#2175 through #2178: one-line Lua specs emitted like multi-line ones with nested tables cut, plugin names with callbacks kept, module functions kept without leaking nested code, every require in a multi-value assignment kept, receiver calls and field access after require covered, and Kotlin destructuring declarations and secondary constructors kept with object-expression and enum-entry bodies hidden and multi-line Gradle calls kept whole, stopping at any lambda) and the GitLab URL fixes (#2177: explicit GitLab routes recognized on custom hosts, routes distinguished from dash directories, route separators prioritized over subgroup names, and unadvertised revisions preserved in nested URLs), with golden tests for remove-comments (#2176), the benchmark history tracking Bun and --compress (#2179), and CI verifying the Repomix CLI and MCP server on every PR and main push; the commits feed answered empty since 2026-12-20 until the 2026-12-24 commit, with no release since v1.19.0 (feed re-checked 2026-12-22). Main's unreleased 2026-12-24 commit follows, 317 commits above the tag at the compare re-check (was 316): the strip-comments js-scanner stripping JS and TS comments (#2160), with no release since v1.19.0 (releases feed re-checked 2026-12-25). Main's unreleased 2026-12-26 round follows, renovate dependency bumps only (the root, scripts, browser, website, and github-actions non-major updates and the TypeScript ^7.1.2 bump), 327 commits above the tag at the compare re-check (was 317), with no release since v1.19.0.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=yamadashy/repomix&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=yamadashy/repomix&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=yamadashy/repomix&type=date&legend=top-left" />
</picture>

It was nominated in the Powered by AI category at the JSNation Open Source Awards 2025.
The community footprint is the interesting signal: it inverts the usual pattern, with enormous usage but near-zero discourse (the largest HN story I found has 4 points), because a tool that just works generates no threads.
A clone ecosystem (Gitingest for Python, Unify, Scribe) confirms the pattern is durable rather than incidental.

## Strengths

- **Zero-config and deterministic**: no index, no server, no drift between what you see and what the model sees.
- The `grep_repomix_output` MCP tool turns the pack into a searchable corpus, quietly giving agents incremental retrieval over the snapshot without a vector store.
- Token counting with a hard `--token-budget` exit code is a genuine CI-grade guardrail most fancier pipelines lack.
- Secret scanning before packing addresses the most common whole-repo leak path.

## Cautions

- **Whole-repo packing spends context linearly**: everything lands in the window, including the middle regions where long-context attention is weakest, so quality degrades as repos grow.
- `--compress` is labeled experimental by its own docs, is lossy by design (drops implementations), and defaults to off.
- Freshness is snapshot-time; every edit invalidates the pack (watch mode mitigates locally).
- The imitator crowd is thin forks; adopting a lesser-known clone trades the maintained core for nothing measurable.

## Pricing

**Free tool, metered consequence: the pack's token count is the entire cost model, and the tool hands you the meter.**
MIT-licensed and free; the real price is the tokens the packed file consumes, which the tool itself counts and can budget.

## Compared to

- [Aider](../../harnesses/aider/index.md): tree-sitter repo maps rank what fits a budget, retrieval-first where Repomix is inclusion-first.
- [Sourcegraph code context platform](../sourcegraph-code-context/index.md): indexed cross-repo navigation for agents with an enterprise price; Repomix covers the same need for free until scale breaks it.
- [Augment Code](../augment-code/index.md): sells retrieval as a service inside a platform; Repomix is the static, inspectable alternative that costs nothing to try.

## Bottom line

**Recommended for one-shot whole-repo questions in chat UIs, onboarding packs, and CI guards on context budgets, especially for repos under a few hundred thousand tokens.**
Not for iterative editing of large monorepos, where packing wastes most of the window.
My disagreeable claim: for small and mid repos, a Repomix pack plus a good model beats most bespoke RAG pipelines on both quality and setup cost, and teams buying context engines before measuring the dumb approach are optimizing aesthetics, not results.

## Changes

- 2026-08-24 - Created in the Context engines category seed.
- 2026-09-18 - Refreshed the volatile numbers (28,392 stars, 4,523 commits, 324,145 trailing-month npm downloads); latest release remains v1.18.0.
- 2026-09-22 - Recorded release v1.18.1 (2026-09-21) and refreshed the volatile numbers (28,472 stars, 4,585 commits, 317,597 trailing-month npm downloads).
- 2026-09-25 - Refreshed the volatile numbers (28,482 stars, 4,589 commits); release remains v1.18.1 and the npm download figure is unchanged.
- 2026-09-27 - Refreshed the volatile numbers (28,503 stars, 341,825 trailing-month npm downloads); release remains v1.18.1 and the commit count is unchanged at 4,599.
- 2026-09-29 - Refreshed the volatile numbers (28,546 stars, 354,371 trailing-month npm downloads); release remains v1.18.1.
- 2026-10-07 - Added the yamadashy/repomix star history chart to the Status section.
- 2026-10-20 - Full rotation re-verification: every cited URL re-fetched and intact; v1.18.1 remains the latest release and the trailing-month npm figure refreshed (397,507).
- 2026-10-27 - Full rotation re-verification: every cited URL re-fetched and intact; v1.18.1 remains the latest release and the trailing-month npm figure refreshed (318,873 for 2026-09-27 to 2026-10-26, summed from the range endpoint after npm's point/last-month endpoint returned a stale June window, eight zero days in the window).
- 2026-11-08 - Full rotation re-verification: every cited URL re-fetched and intact (repomix.com, the code-compress and MCP-server guides, the repository, the npm registry and downloads, and the HN thread); recorded release v1.19.0 (2026-11-08, after 48 days at v1.18.1: the MCP server on TypeScript SDK v2 negotiating the 2026-07-28 protocol with a clean stdin exit and a roughly halved dependency install, progress notifications and cancellation for long packs, and per-language golden-test accuracy fixes to `--compress`) and refreshed the volatile numbers (4,889 commits, 392,525 trailing-month npm downloads summed 2026-10-09 to 2026-11-08).
- 2026-11-14 - Full rotation re-verification: every cited URL re-fetched and intact (repomix.com, the code-compress and MCP-server guides, the repository page, the npm registry and trailing-month downloads, the release feed still listing v1.19.0 as newest, and the HN thread); refreshed the volatile numbers (4,907 commits, 425,001 trailing-month npm downloads summed 2026-10-14 to 2026-11-13, five zero days); main's commits since v1.19.0 read as dependency-maintenance only at the time (renovate and dependabot bumps, including a hono security bump), so the note's claims stand.
- 2026-11-17 - Corrected the post-v1.19.0 main summary: one perf fix capping the tree-sitter worker count on Bun when compressing had merged 2026-11-14 alongside the dependency bumps, not dependency maintenance only; the 2026-11-15 pushed signal resolved as off-main activity with main newest-committed 2026-11-14, no release since v1.19.0, so the note's claims stand.
- 2026-11-21 - Corrected the post-v1.19.0 main summary again: two more commits merged 2026-11-20 (the security check moved to a scaled worker pool with early returns on Bun, and the handlebars dependency removed in a packaging refactor); the releases feed confirms no release since v1.19.0, so the note's claims stand.
- 2026-11-24 - Corrected the post-v1.19.0 main summary again: a fourth fix merged 2026-11-21 (fast-xml-builder replaced with an in-repo XML serializer, keeping the path of a file named `true` in the parsable-style output) above the three recorded fixes, with the renovate dependency bumps running through 2026-11-23; the release feed and npm registry confirm no release since v1.19.0, so the note's other claims stand; refreshed the volatile numbers (4,932 commits, 534,110 trailing-month npm downloads summed 2026-10-25 to 2026-11-24, two zero days).
- 2026-11-29 - Corrected the post-v1.19.0 main summary again: a fifth change merged 2026-11-26 (the security check upgraded to Secretlint v14 with its built-in recommend preset, PR #2070) above the four recorded fixes, with the renovate dependency bumps running through 2026-11-29; no release since v1.19.0; refreshed the volatile numbers (4,942 commits, 607,912 trailing-month npm downloads summed 2026-10-30 to 2026-11-29, one zero day, pushed 2026-11-29).
- 2026-12-03 - Full rotation re-verification: every cited URL re-fetched and intact (repomix.com, the code-compress and MCP-server guides, the repository page, the npm registry and trailing-month downloads, the release feed still listing v1.19.0 as newest, and the HN thread); main's commits since the 2026-11-29 check are renovate dependency bumps only (through 2026-12-02), so the note's claims stand; refreshed the volatile numbers (4,944 commits, 59 commits above v1.19.0, 632,206 trailing-month npm downloads summed 2026-11-02 to 2026-12-01, no zero day, pushed 2026-12-02).
- 2026-12-08 - Corrected the post-v1.19.0 main summary: five more changes merged above the recorded fixes (memory trace logging made best-effort, #2043; tar updated to v8 for six high-severity symlink-escape advisories, #2099; two output performance merges, #2071 and #2079; and the Docker image moved to node:26-slim dropping linux/arm/v7), main 101 commits above the tag; the commit count and the trailing-month npm figure refreshed (4,986 and 689,628).
- 2026-12-13 - Full rotation re-verification: every cited URL re-fetched and intact (repomix.com, the code-compress and MCP-server guides with the compress flag's tree-sitter extraction and experimental label and the MCP tool list re-read, the repository page, the npm registry and trailing-month downloads, the compare, the pull requests, the release tag, and the HN thread); the MCP tool surface corrected to name the file-read tool the guide lists beside pack, read, and grep; main's commits since the 2026-12-08 check are renovate dependency bumps only, so the note's claims stand; refreshed the volatile numbers (4,998 commits, 113 above v1.19.0, 819,879 trailing-month npm downloads summed 2026-11-13 to 2026-12-12, no zero day, pushed 2026-12-13).
- 2026-12-15 - Corrected the post-v1.19.0 main summary again: the 2026-12-14 batch above the renovate bumps (Object.prototype names ignored in path-keyed lookups so prototype-named paths keep their language and stay in git sort and MCP attach metrics, #2121, and the MCP --sandbox path edge cases, #2119, beside the fast-check property-test change, #2118), main 125 commits above the tag; the commit count and the trailing-month npm figure refreshed (5,010 and 822,702, one zero day, pushed 2026-12-14).
- 2026-12-17 - Recorded the post-v1.19.0 website-hardening round (merged 2026-12-16: the ZIP upload path enforcing extraction limits while decompressing, reading entries from the central directory, yielding to the event loop while inflating, bounding ZIP64 extra-field reads, and allowing entry names that merely start with two dots, #2134; the server resolving the client IP from cf-connecting-ip with the rate limiter bounded, #2132; and the escape-glob-pattern fix, #2124, beside the localized-anchor and French-sandbox-anchor docs fixes and the sponsor placement change), main 159 commits above the tag; the commit count and the trailing-month npm figure refreshed (5,044 and 879,590, two zero days).
- 2026-12-19 - Recorded main's unreleased 2026-12-19 round (the MCP grep and read tools requiring integer line counts with the clamped endLine reported, the token-count chunking keeping surrogate pairs whole in metrics output, and the CLI dropping whitespace-only segments from --include and --ignore patterns, beside property tests), main 183 commits above v1.19.0 at the compare re-check (was 159); no release since v1.19.0 (releases feed re-checked); the commit count and the trailing-month npm figure refreshed (5,068 and 966,764, two zero days).

- 2026-12-20 - Recorded main's unreleased 2026-12-20 round (renovate's major-update config split, the hono v5 and Node.js 26.15.1 bumps, the website's vite patched-version override, the CSS selector-row and C return-type comment-repeat fixes, the trim() whitespace fix, and the git-change-count and out-of-root git-sort fixes), 262 commits above the v1.19.0 tag at the compare re-check (was 183); no release since v1.19.0; the npm trailing-month figure refreshed (1,012,682 summed 2026-11-20 to 2026-12-20, one zero day, beside the 966,764 read for 2026-11-19 to 2026-12-19); the commit count refreshed (5,147).
- 2026-12-22 - Corrected the 2026-12-20 round (the same-day read was partial) and recorded the missed wave: the Lua and Kotlin compression round (#2175 through #2178, one-line Lua specs emitted like multi-line ones with nested tables cut and requires, receiver calls, module functions, and callback plugin names kept, Kotlin destructuring declarations and secondary constructors kept with object expressions and enum entries hidden and Gradle calls kept whole) and the GitLab URL fixes (#2177, custom-host routes recognized and told apart from dash directories with unadvertised revisions preserved), beside golden tests for remove-comments (#2176), the benchmark history tracking Bun and --compress (#2179), and CI verifying the CLI and MCP server on every PR and main push, the compare now reading 316 commits above the tag (was 262); no commits since 2026-12-20 (feed checked) and no release since v1.19.0; the commit count and trailing-month npm figure refreshed (5,201 and 1,019,858 summed 2026-11-22 to 2026-12-22, two zero days, beside the 1,012,682 read for the prior window).
- 2026-12-25 - Recorded main's unreleased 2026-12-24 commit (the strip-comments js-scanner stripping JS and TS comments, #2160), 317 commits above the v1.19.0 tag at the compare re-check (was 316); no release since v1.19.0 (releases feed re-checked); the commit count and the trailing-month npm figure refreshed (5,202 and 1,183,132 summed 2026-11-25 to 2026-12-25, one zero day, beside the 1,019,858 read for the prior window).
- 2026-12-26 - Recorded main's unreleased 2026-12-26 round as renovate dependency bumps only (the root, scripts, browser, website, and github-actions non-major updates and the TypeScript ^7.1.2 bump), 327 commits above the v1.19.0 tag at the compare re-check (was 317); no release since v1.19.0 (releases feed re-checked).

## See also

- [Tree-sitter code chunking](../../retrieval/tree-sitter-chunking/index.md) - the parser behind both Repomix's compression and fancier chunking strategies
- [Semantic code search in coding tools](../../retrieval/semantic-code-search/index.md) - the indexed-retrieval path this tool deliberately skips
- [Augment Code](../augment-code/index.md) - what paying for retrieval instead looks like
- [Aider](../../harnesses/aider/index.md) - the budgeted repo map as the middle ground

## References

- https://repomix.com/ - feature overview, output formats, awards nomination, sponsors
- https://github.com/yamadashy/repomix - stars, commits, CLI reference including --token-budget, --mcp --sandbox, watch mode
- https://api.npmjs.org/downloads/range/2026-11-07:2026-12-06/repomix - 689,628 downloads summed for 2026-11-07 to 2026-12-06, no zero day in the window, fetched 2026-12-08 (dated-range sums per the trailing-month window rule)
- https://api.npmjs.org/downloads/range/2026-11-13:2026-12-12/repomix - 819,879 downloads summed for 2026-11-13 to 2026-12-12, no zero day in the window (fetched 2026-12-13)
- https://api.npmjs.org/downloads/range/2026-11-17:2026-12-17/repomix - 879,590 downloads summed for 2026-11-17 to 2026-12-17, two zero days in the window (fetched 2026-12-17)
- https://api.github.com/repos/yamadashy/repomix/compare/v1.19.0...main - main's 101 commits above the v1.19.0 tag (fetched 2026-12-08; 59 on 2026-12-03; 113 on 2026-12-13, the twelve since being renovate dependency bumps)
- https://api.github.com/repos/yamadashy/repomix/pulls/2099 - tar updated to v8 for the symlink-escape advisories, with the best-effort memory trace logging (#2043) and the two output performance merges (#2071, #2079) read the same way (fetched 2026-12-08)
- https://api.github.com/repos/yamadashy/repomix/pulls/2070 - the Secretlint v14 upgrade with the built-in recommend preset, merged to main and unreleased (fetched 2026-11-29)
- https://repomix.com/guide/code-compress - tree-sitter compression semantics and its experimental status
- https://repomix.com/guide/mcp-server - MCP tools (pack_codebase, grep_repomix_output) and sandbox confinement
- https://api.github.com/repos/yamadashy/repomix/releases/tags/v1.19.0 - the v1.19.0 release notes: the MCP server on SDK v2 with the 2026-07-28 protocol, progress and cancellation, and the --compress golden-test fixes (fetched 2026-11-08)
- https://news.ycombinator.com/item?id=42028494 - representative HN footprint: 4 points, zero comments
- https://api.github.com/repos/yamadashy/repomix/pulls/2121 - the Object.prototype path-lookup fix with the git-sort and MCP attach-metrics follow-up, merged 2026-12-14 and unreleased (fetched 2026-12-15)
- https://api.github.com/repos/yamadashy/repomix/pulls/2119 - the MCP --sandbox path edge cases, merged 2026-12-14 and unreleased (fetched 2026-12-15)
