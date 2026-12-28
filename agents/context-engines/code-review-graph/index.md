---
title: code-review-graph
created: 2026-10-11
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, context-engines, code-graph, mcp, static-analysis]
readability: 3
audience_notes: >
  Engineers shortlisting code-graph context engines for review-heavy agent workflows on large repositories.
  Assumes you know what Tree-sitter, MCP, and blast-radius analysis are; pairs with Graphify and Serena in this category.
---

code-review-graph is a local-first Python tool that parses a repository into a Tree-sitter knowledge graph and serves it to AI coding tools over MCP and a CLI, so a review reads the blast radius of a change instead of the repository.

**The mechanism is a context engine wearing a review badge: the graph decides what enters the window, the smallest file set a change touches, and the project ships the category's most self-critical benchmarks, stating in its own README that its recall metric is circular and its whole-corpus baseline is one no agent pays.**

## What it is

A pip or pipx CLI (MIT, Python 3.10+) by Tirth (tirth8205), solo maintainer, with an MCP server on stdio or localhost HTTP and one SQLite graph per repository in `.code-review-graph/`.
Tree-sitter parses 30-plus languages and notebooks into nodes (functions, classes, imports) and edges (calls, inheritance, tests); queries return blast radius, risk-scored change detection, hub and bridge detection, community maps, execution flows, dead code, and a generated wiki.
`install` detects up to eighteen AI coding tools (Codex, Claude Code, Cursor, Windsurf, Zed, Continue, OpenCode, and more) and writes each one an MCP entry plus hooks, skills, and rules-file text; `uninstall` removes exactly what it wrote.
A composite GitHub Action posts risk-scored PR comments updated in place, with an optional fail-on-risk merge gate, running the graph on your runner with no source sent anywhere; there is no telemetry, and cloud embeddings are opt-in behind a printed egress warning.

## Status

Active and unusually fast-growing: 32,179 stars as of 2026-10-18, 3,050 forks and 108 open issues and pull requests as of 2026-12-28, created 2026-02-26, pushed 2026-12-27, so five figures of stars arrived in under eight months.
PyPI carries 2.4.0.1 across 39 releases on a roughly monthly cadence, and the repo runs a documented staging to testing to main promotion flow, with a person reviewing every promotion since the automatic daily job was removed on 2026-11-06; v2.4.0 shipped the staged train main merged on 2026-11-10 (the release commit landed 2026-11-09: corpus baselines re-recorded for 2.4.0, a fresh-clone setup fix, the determinism check reordering the file list again, the lifecycle suite updated to expect 18 platforms, and maintainer-local agent rules and tracker files kept out of git) with the GitHub release published 2026-11-11 and PyPI uploading 2.4.0 the same day, and main's unreleased 2026-11-12 fixes above it sort ambiguous call targets, teach the upgrade check to skip same-schema releases, and make `eval --report` read only each repo's newest run of each benchmark. Main's unreleased 2026-12-15 batch follows, about twenty merged pulls: parser fixes (a notebook's kernelspec language falling back to language_info, null and non-dict notebook JSON handled, Java records indexed as classes, inline JS/TS/TSX arrow callbacks no longer indexed as standalone functions, C# object creation emitting a call edge to the constructed type, xUnit and MSTest test attributes recognized), graph and refactor fixes (untraced .NET mediator dispatch flagged, REFERENCES edges for functions passed as JSX prop values, renames applied all-or-nothing when a file cannot be written), risk keywords matched inside the repository path rather than its checkout path, bounded parallel parsing against excessive memory use, and Windows context-log rotation serialized, with CI running the tests in parallel. Release v2.4.0.1 (published 2026-12-15, hours after that day's batch was read as unreleased) ships the batch, joined by its own notes' work: a new `doctor` command showing every copy of code-review-graph on the machine, which MCP entry and hook runs which copy, and whether the graph is current; the MCP entry and hooks `install` writes now running the copy that ran `install` and starting Python so it never loads modules from the repository; `install` writing only for the tools it finds and keeping a record of the files it writes; more calls and tests linked to the right code in Go, Python, PHP, C#, Java, JavaScript, and TypeScript; large builds using far less memory; `serve --multi-repo` working over stdio (#311); and Helm YAML templates that access .Values linked to their chart's default values.yaml, with the graph schema unchanged at 15 and PyPI uploading 2.4.0.1 the same day. Staging's unreleased 2026-12-16 batch follows: Python 3.11 or newer required (the drop-Python-3.10 merge, #1298) with doctor's guidance for 3.10 entries and hooks fixed after the requirement change, and the VS Code extension's dev dependencies bumped (undici to 7.30.2 and @vscode/vsce to 4.x with minimatch held at 11, #1210, #1212), staging carrying eleven commits above the v2.4.0.1 tag (compare re-checked 2026-12-20), the batch promoted through testing and then to main (pull requests #1300 and #1301, merged 2026-12-16 and 2026-12-17), so main carries the Python-3.11 requirement unreleased while PyPI stands at 2.4.0.1.
The GitHub API names `staging` the repository's default branch (read 2026-12-28), the writing end of the staging-to-testing-to-main flow whose promotion merges still land on `main`; the 2026-12-27 push landed on the `improve/build-summary` working branch, staging's newest commit is still the 2026-12-16 batch (eleven commits above the v2.4.0.1 tag, now two behind it for the promotion merges), main's newest is the 2026-12-17 promotion merge (thirteen above the tag), and no release has followed v2.4.0.1.
The community footprint is lopsided: a title-restricted Hacker News search returns three story hits, the largest a 12-point launch thread with two comments (one an install failure), so the star count arrived without front-page discussion, the Trendshift-badge pattern this section has seen before.
Every number below is the author's own; no independent benchmark exists.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=tirth8205/code-review-graph&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=tirth8205/code-review-graph&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=tirth8205/code-review-graph&type=date&legend=top-left" />
</picture>

## Strengths

- The benchmark section is the category's most self-critical: recall 1.0 is labelled circular (the ground truth comes from the same graph the predictor walks), the whole-corpus baseline is called an upper bound no agent pays, the co-change mode is reported not yet usable, and pins, seeds, and a reproduction recipe are published.
- Incremental freshness is mechanical and measured: SHA-diffed re-parses through hooks, watch mode, or a daemon, about 2.5 seconds for a two-file edit on a 3,000-file repository.
- The installer is the widest wiring surface in this category's matrix, one command configuring up to eighteen platforms, with an uninstall documented down to atomic config writes.
- Genuinely local: no telemetry, a SQLite file in the repo, and a stated rule that cloud embedding text is identifiers, signatures, and docstring summaries, never function bodies.

## Cautions

- The headline roughly 63x median reduction is measured against that whole-corpus baseline; the fairer agent-baseline comparison now has a published canonical capture (median 6.65x, mean 14.8x, range 4.2x to 72.6x, captured 2026-09-22 in docs/REPRODUCING.md), about a tenth of the headline, which the README itself flags as pre-dating the search-ranking change, so the capture runs stale until redone.
- A third-party write-up quotes older claims (6.8x fewer tokens on reviews, up to 49x on daily coding) that it admits it has not verified and that the current README no longer makes, so secondary coverage lags the primary numbers.
- Solo maintainer, eight months old: bus factor one, and the star velocity is ahead of any independent validation.
- Impact analysis is deliberately low-precision (flagging an extra file beats missing a dependency), which costs tokens on large dependency graphs, and the README's own limitations put flow-detection recall at 33%.
- Small repositories and single-file diffs are named by the project itself as cases where graph context costs more than it saves, and the name oversells the review job: the tool judges nothing on the PR stream.

## Pricing

Free, MIT, entirely local.
Pricing does not apply.

## Compared to

- [Graphify](../graphify/index.md): the closest sibling, also a local AST knowledge graph; Graphify aims at repo-scale Q&A and path tracing, this tool is change-and-review-first with blast radius and a CI action.
- [Serena](../serena/index.md): LSP-backed symbol tools that parse live and edit at symbol level, more precise per symbol; this tool wins multi-hop impact questions from a stored graph.
- [Repomix](../repomix/index.md): the one-file whole-repo pack, simplest for one-shot questions on repos that fit a window; no structural queries, and stale the moment you edit.

## Bottom line

**Recommended for review-heavy teams on multi-thousand-file repositories that want the agent to read only the blast radius, after reading the benchmark caveats and ideally re-running the eval on your own repo; not for small repos, single-file diffs, or anyone expecting a tool that judges code.**

## Changes

- 2026-10-11 - Created from the code-review scan's flag, shelved in context-engines over code-review because the graph serves context and judges nothing, with the whole-corpus-baseline and solo-maintainer cautions recorded as the critical angle.
- 2026-10-22 - Rotation re-verification: every cited URL re-fetched, the star-history picture block corrected (its light-theme source and fallback carried the dark theme), forks and open issues refreshed; no claim changed.
- 2026-10-30 - Rotation re-verification: every cited URL re-fetched and intact (the benchmark tables and their disclaimers, the FAQ size thresholds and no-telemetry statement, PyPI at 2.3.9 across 37 releases with v2.3.9 from 2026-09-18 still latest, the 12-point launch thread, the thin HN story footprint, the third-party write-up, the website); forks and open issues refreshed; no claim changed.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched and intact (the benchmark tables and their disclaimers, the FAQ size thresholds and no-telemetry statement, PyPI at 2.3.9 across 37 releases with v2.3.9 still latest, the 12-point launch thread, the thin HN footprint, the third-party write-up, the website fetched in full this run); recorded the 2026-11-06 removal of the automatic staging-to-testing promotion (a person now reviews every promotion, per the commit and the README's contributing section); forks, open issues, and push date refreshed.
- 2026-11-11 - Recorded main's staged v2.4.0 release train merged 2026-11-10 (release commit 2026-11-09: corpus baselines re-recorded, a fresh-clone setup fix, the determinism check reordered, the lifecycle suite at 18 platforms, maintainer-local agent rules and tracker files kept out of git) with PyPI still at 2.3.9 across 37 releases; forks, open issues, and push date refreshed.
- 2026-11-13 - Recorded v2.4.0 shipping: the GitHub release published 2026-11-11 and PyPI carrying 2.4.0 across 38 releases, and main's unreleased 2026-11-12 fixes (ambiguous call targets sorted, the upgrade check skipping same-schema releases, `eval --report` reading only each repo's newest benchmark run); forks, open issues, and push date refreshed.
- 2026-11-17 - Full rotation re-verification: every cited URL re-fetched and intact (the README's benchmark tables and their disclaimers, the FAQ's few-hundred-files threshold and no-telemetry statement, PyPI still at 2.4.0 across 38 releases, the release feed still listing v2.4.0 as newest, the 12-point launch thread, the three-story HN footprint with the largest at 12 points, the third-party write-up still quoting the 6.8x and 49x figures the README no longer claims, and the website); the 2026-11-16 pushed signal resolved as non-default-branch activity with staging and main both newest-committed 2026-11-12 and no release since v2.4.0; forks and open issues refreshed (2,985 and 62).
- 2026-11-22 - Full rotation re-verification: every cited URL re-fetched and intact (the README's benchmark tables and disclaimers, the FAQ's size thresholds and no-telemetry statement, PyPI still at 2.4.0 across 38 releases, the release feed still listing v2.4.0 as newest, the 12-point launch thread, the three-story HN footprint with the largest at 12 points, the third-party write-up still quoting the 6.8x and 49x figures the README no longer claims, and the website); the 2026-11-16 pushed signal again resolved as non-default-branch activity with main newest-committed 2026-11-12 and no release since v2.4.0; forks and open issues refreshed (2,994 and 66); no claim changed.
- 2026-12-09 - Full rotation re-verification: every cited URL re-fetched and intact (the README's benchmark tables and disclaimers, the FAQ's size thresholds and no-telemetry statement, PyPI still at 2.4.0 across 38 releases, the release feed still listing v2.4.0 as newest with main newest-committed 2026-11-12, the 12-point launch thread, the three-story HN footprint with the largest at 12 points, the third-party write-up still quoting the 6.8x and 49x figures, and the website); corrected the agent-baseline caution, the README and docs/REPRODUCING.md now publishing a canonical capture dated 2026-09-22 (median 6.65x, mean 14.8x, range 4.2x to 72.6x against the grep-and-read baseline) that the README itself flags as pre-dating the ranking change; forks and open issues refreshed (3,012 and 87).
- 2026-12-14 - Full rotation re-verification: every cited URL re-fetched and intact (the README's benchmark tables and disclaimers with the canonical capture paragraph unchanged (median 6.65x, mean 14.8x, range 4.2x to 72.6x, captured 2026-09-22), the FAQ's few-hundred-files threshold and no-telemetry statement, PyPI still at 2.4.0 across 38 releases, the release feed still listing v2.4.0 as newest, the 12-point launch thread with two comments, the three-story HN footprint, the third-party write-up still quoting the 6.8x and 49x figures, and the website); no push since 2026-11-16 and no release since v2.4.0; forks and open issues refreshed (3,019 and 90).
- 2026-12-15 - Recorded main's unreleased 2026-12-15 batch (about twenty merged pulls: the notebook-kernel fallback and null-JSON parser fixes, Java records indexed as classes, inline arrow callbacks no longer indexed as standalone functions, C# object-creation call edges and xUnit/MSTest attribute recognition, untraced .NET mediator dispatch flagged, JSX-prop REFERENCES edges, all-or-nothing renames, risk keywords matched inside the repository path, bounded parallel parsing, and Windows context-log rotation serialized, with parallel CI); pushed 2026-12-15 and forks and open issues refreshed (3,020 and 55), no release since v2.4.0.
- 2026-12-16 - Recorded release v2.4.0.1 (published 2026-12-15, hours after the same-day read carried the twenty-pull batch as unreleased: the batch ships, joined by the doctor command, install writing only for found tools with a record of files written and self-referential MCP and hook entries, larger call-and-test linking across seven languages, lower memory on large builds, serve --multi-repo over stdio (#311), and Helm .Values templates linked to chart defaults; schema unchanged at 15; PyPI 2.4.0.1 across 39 releases) and staging's unreleased 2026-12-16 batch (Python 3.11+ required with doctor's 3.10-entry guidance fixed, VS Code extension dev-dependency bumps #1210 and #1212, eleven commits above the tag); pushed and counts refreshed (3,023 forks and 55 open issues, 2026-12-16).
- 2026-12-20 - Full rotation re-verification: every cited URL re-fetched and intact (the README with its platform list now eighteen and the agent-baseline median carried on the README itself, REPRODUCING.md's canonical capture unchanged at median 6.65x, mean 14.81x, range 4.2x to 72.6x, dated 2026-09-22, the FAQ's few-hundred-files threshold and no-telemetry statement, PyPI at 2.4.0.1 across 39 releases, the release feed still listing v2.4.0.1 as newest, the 12-point launch thread with two comments, the three-story HN footprint, the third-party write-up still quoting the 6.8x and 49x figures, and the website); corrected the installer surface to eighteen platforms with the README's grown list and fixed the Status head's PyPI figure to 2.4.0.1 across 39; recorded the 2026-12-16 batch's promotion through testing to main (#1300, #1301) with staging still eleven above the tag; forks and open issues refreshed (3,031 and 70).
- 2026-12-23 - The 2026-12-23 pushed signal resolved as off-default-branch activity: the staging branch's commits feed read empty above the recorded 2026-12-16 batch with no release since v2.4.0.1; forks and open issues and pull requests refreshed (3,036 and 74, relabeled per the endpoint's count), pushed refreshed to 2026-12-22.
- 2026-12-28 - Full rotation re-verification: every cited URL re-fetched and intact (the README carrying both the 63x headline and the agent-baseline median 6.65x, REPRODUCING.md's canonical capture unchanged at median 6.65x, mean 14.81x, range 4.2x to 72.6x, dated 2026-09-22, the FAQ's few-hundred-files threshold and no-telemetry statement, PyPI at 2.4.0.1 across 39 releases, the release feed still listing v2.4.0.1 as newest, the 12-point launch thread, the title-restricted three-story HN footprint at 12, 2, and 1 points, the third-party write-up, and the website); corrected the default-branch reading, the GitHub API now naming staging the default branch while the promotion flow still lands on main, with the 2026-12-27 push landing on the improve/build-summary working branch and no release since v2.4.0.1; forks and open issues and pull requests refreshed (3,050 and 108, pushed 2026-12-27).

## See also

- [Graphify](../graphify/index.md) - the AST-graph sibling one job over, structure for Q&A instead of change impact
- [Serena](../serena/index.md) - the LSP contrast: live symbol precision against a stored structural graph
- [Repomix](../repomix/index.md) - the pack-everything contrast at the other end of the size curve
- [Context Engines Feature Matrix](../context-engines-feature-matrix/index.md) - the category comparison this note joins
- [Code Review Feature Matrix](../../code-review/code-review-feature-matrix/index.md) - the category the name borrows from, judgment on the PR stream

## References

- https://api.github.com/repos/tirth8205/code-review-graph - forks, issues, license, creation and push dates as of 2026-12-26 (stars kept at the 2026-10-18 baseline)
- https://raw.githubusercontent.com/tirth8205/code-review-graph/main/README.md - mechanism, installer surfaces, benchmark tables, and the limitations list (re-fetched 2026-12-20)
- https://raw.githubusercontent.com/tirth8205/code-review-graph/main/docs/REPRODUCING.md - the Canonical numbers section carrying the agent_baseline capture dated 2026-09-22 (fetched 2026-12-09)
- https://raw.githubusercontent.com/tirth8205/code-review-graph/main/docs/FAQ.md - the when-not-to-use size thresholds, the no-telemetry statement, and the Serena and Repomix comparison (re-fetched 2026-12-09)
- https://pypi.org/pypi/code-review-graph/json - version 2.4.0 and the 38-release train (re-fetched 2026-12-09)
- https://api.github.com/repos/tirth8205/code-review-graph/releases?per_page=5 - release cadence through v2.4.0 (2026-11-11, re-fetched 2026-12-09)
- https://hn.algolia.com/api/v1/items/47314090 - the 12-point launch thread with the install-failure comment (re-fetched 2026-12-09)
- https://hn.algolia.com/api/v1/search?query=code-review-graph&tags=story&hitsPerPage=10 - the thin Hacker News footprint check, re-fetched 2026-12-26 title-restricted (three story hits, 12, 2, and 1 points; the unrestricted query adds a 3-point third-party CodeExplorer Show HN matching in text only)
- https://dev.to/stevengonsalvez/code-review-graph-stop-your-agent-reading-the-whole-repo-4272 - the third-party write-up quoting unverified older figures, the record's skeptical source (re-fetched 2026-12-09)
- https://code-review-graph.com - the website (re-fetched 2026-12-09, client-rendered), cited through the fetched primaries
- https://api.github.com/repos/tirth8205/code-review-graph/commits?since=2026-12-14T00:00:00Z - the 2026-12-15 batch above v2.4.0 (fetched 2026-12-15)
- https://api.github.com/repos/tirth8205/code-review-graph/compare/v2.4.0.1...staging - the staging-batch count re-check and the promotion merges #1300 and #1301 on main (fetched 2026-12-20)
