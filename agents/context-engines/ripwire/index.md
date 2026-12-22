---
title: Ripwire
created: 2026-12-11
updated: 2026-12-22
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, context-engines, code-search, cli, mcp, open-source]
readability: 3
audience_notes: >
  Engineers deciding whether a coding agent should open a ranked repo map
  before it greps, and whether Red Hat's call-graph CLI beats the index,
  packer, and per-query alternatives in this category. Assumes you know what
  MCP, tree-sitter, and token budgets are.
---

Ripwire is a zero-dependency C++23 CLI with an opt-in MCP server, built by Red Hat Emerging Technologies, that crawls a repository into a ranked, deterministic call graph and answers an agent's orientation, call-site, blast-radius, and test-selection questions in one labelled stdout response.

**Its bet is a map as a fixed cost paid once per cold context: orient the lane in one call instead of a grep-and-read tour, check the edit on the way out, and label every guess the name-based graph cannot settle instead of hiding it.**

## What it is

**One binary, two jobs: orient, then check.**
`ripwire .` prints a ranked map of subsystems, entry points, and symbols, and the question verbs answer from the same graph (`--for`, `--callers`, `--impact`, `--defs`, `--dead-code`, `--from-trace`, `--recall`, `--pack-task`).
The checking verbs watch the edit: `--edit-check` names the callers a signature change breaks, `--quality-delta` reports the sixteen quality kinds a change made worse and exits 2 on a gating finding, and `--test-gate` names the tests that reach it.
Parsing runs on 27 vendored tree-sitter grammars (C/C++ through CUDA, Metal, Lua, Clojure, and Markdown), the references resolve into a name-based call graph, Personalized PageRank ranks it, and the answer streams as minified XML to stdout.
Because resolution runs on names, the output grades itself: ambiguity counts, counts labelled floors, unresolved sites, and skipped files all ship disclosed, and `--scip` can replace name-based guesses with compiler-grade edges.
It is Apache-2.0 under Red Hat's Emerging Technologies organization (redhat-et), with 45 contributors on the REST contributors API default list.

## Status

**Active and unusually disciplined for its age: created 2026-07-29, pushed 2026-12-19, with v0.7.2 (published 2026-12-15, its notes dated 2026-12-14) the newest release of a train that stepped v0.6.7, v0.6.8, v0.6.9, v0.6.10, v0.7.0, and v0.7.1 across October, November, and early December, shipping the release prep this note carried as unreleased with [0.7.2] led by the large-repository speed-ups (a --callers right after a --for reusing the warm snapshot for 5.8 s of CPU instead of 34.4 s on openclaw's 66k files, with --html, --communities, and --plan-lanes falling 76 to 85 percent) and main sixty-eight commits above the tag (compare checked 2026-12-17, correcting the twenty-four the 2026-12-16 same-day read recorded) carrying the unreleased 2026-12-14 to 12-16 growth: the MCP review round (canonical refusal sentences, a flat dispatcher, fail-closed subsets, out-of-workspace edits disclosed on the bare stdio tier with paths[] containment decided per member, and the plain-path fallback never judging a workspace key as a path, #1025), js/ts generator function expressions indexed (#730), the Kotlin steering-locals work (destructured names shadowing, steer scopes for members and lambda, catch, and when bindings, do-while and named args, #873), the parser bump to kParserVer 398 (#1019, #1024), the per-TU compile-memory CI workflow landed then reduced to report-only (#1040), the --format=lines feature (one line per result for the ten row verbs), --clones listing exact groups at the duplication floor, --help-task symbol-grain routing (#1027), the CALLER-RANGE batch (--callers and --uses rows carrying the enclosing function's line range), the defect-shape wrap-scanner floor fix rounds, and --callers seeing calls through a Python package re-export (#935), beside the #1052, #1056, and #1057 integration-train merges, the #1050 python re-export callers work with LIMITS.md regenerated, and the README's contributor count at fifty-three.**
Main's unreleased growth above the recorded reading continues: the #1069 review round merged 2026-12-18 (the Python-only dunder test reading its LangFacts column, the dunder exemption named as Python's only, the --quality-delta tier-1 row fitting 132 columns with its changelog note, and the dmm A.. floor honouring --ignore-tests while its verdict diffs against A), with the 2026-12-17 quality-delta, grep-hint, page-bytes, confusable-pair, GCC-memory, and threshold-width commits inside the span, main 94 commits above the v0.7.2 tag (compare checked 2026-12-18).
Main's unreleased growth continues with the #1070 lane merged 2026-12-18 (the counts snapshot refresh reading 1,086 gate scripts, up from 1,075, the lint legend defining zero_rules ran_unread_for_lang= sentences with a mixed-corpus ran= zero naming the languages it never read, and the goldens and COMMANDS.md samples re-pinned to match), main 108 commits above the v0.7.2 tag (compare checked 2026-12-19, was 94), with no release since v0.7.2 (releases feed re-checked 2026-12-19). Main's unreleased growth continues with the #1068 and #1076 lanes merged 2026-12-19 (the CodeRabbit rounds 3 and 4 on the #1031 comment-and-attribute scanner: raw-string brackets keeping the cut, the byte limit inside block comments honored, a `*`-led code line above a decorator read as code, and the attribute scan cut disclosed where docs print, with the lane rebased onto main at kParserVer 436; the stale function-home cites re-pointed at the post-split headers, comment-only), main 124 commits above the v0.7.2 tag (compare checked 2026-12-20, was 108), with no release since v0.7.2 (releases feed re-checked 2026-12-20). Main's unreleased growth continues with the train-073-final integration merge (#1084, merged 2026-12-22, folding a 226-commit span into main): kParserVer 446 to 448 (rich 449) for #1049, with the changelog notes naming the combined train's real 438 to 448 move, the #1084 review round (grepPattern's trailing -e bounds folded through takesAsFile with wordAt reading the next word, PowerShell `$env:NAME` read in its own helper, the exit status checked on every tanglelangcheck run, status-unread listed in the precision ledger's defect-shape row, b/B bytes literals rejected as Python docstrings, a Zig `@"A"` member keyed to its container, gpuDeclHead's empty head checked before the pointer subtraction, SystemVerilog given its tangle row in the optional-grammar list, and the judged-test legend keyed on grade=), the train fixes (#489's m! impl pin flipping under Train E's RS-MACRO-ITEMS rule and #1078's RESIDUAL receiver pins flipping under Train E, beside the acknowledged trimWs/docCommentText duplication row and the precision ledger mapping Lang::SystemVerilog to sv), the changelog.d note that a Go method's receiver is not a parameter (#937), and the README's contributor count at fifty-six (samupitto via #1078), main 350 commits above the v0.7.2 tag (compare checked 2026-12-22, was 124), with no release since v0.7.2 (releases feed re-checked 2026-12-22).
2,605 stars as of 2026-12-11 and 200 forks and 192 open issues and pull requests as of 2026-12-22 (GitHub API), and 1,086 gate scripts at the project's own 2026-12-18 counts snapshot.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=redhat-et/ripwire&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=redhat-et/ripwire&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=redhat-et/ripwire&type=date&legend=top-left" />
</picture>

Distribution is a SHA-256-verified one-line installer (macOS Apple silicon and Linux arm64/x86-64 on a RHEL 8+ baseline; 0.6.1 was the last Intel-macOS binary and prebuilt x86-64 needs an AVX2-class CPU) or a C++23 source build, and redhat-et publishes no npm or PyPI package as of 2026-12-12; the crates.io crate named ripwire is casonadams's unrelated agent context router (four versions, default 0.3.1, 46 downloads as of 2026-12-12), a name-twin to know about, not this project's distribution.
Trendshift carried it as a C++ repository of the week, and Glama lists the MCP server.

## Strengths

- **The speed column of its own six-tool tables**: cold index of vscode in 4.7 s at a 1.2 GB peak and llvm-project in 21 s, where the five rivals took minutes, failed parsing, or hit the hour limit (vendor-run, one machine, methodology published).
- The held-out answers table reads 126 of 213 commit-derived tasks complete against 68 for the next tool, and 57 of the 135 multi-file tasks against 16, over 37 repositories in 11 languages with a grader whose rules were fixed before any tool ran.
- The label discipline is measurable, not marketing: a 34-query sweep against a scip-clang oracle recorded zero silent misses and 22.6 percent over-hedging, and negatives are published on purpose (`--grep` costs more tokens than it saves; PageRank fails as a co-change ranker at 3.8 percent recall@5).
- The check verbs turn review judgments into gates an agent or CI can act on, with exit code 2 on a gating finding.
- Delivery stays CLI-first so verb schemas never ride in every session's context; the MCP server (33 verbs) is opt-in, and `ripwire wrap` prints recipes for nine agents without editing any config.

## Cautions

- **The reception is divided**: the 19-point Hacker News thread (2026-09-07) drew 10 distinct non-submittee commenters and most argued with the README's sprawling style, calling the project vibecoded, while one commenter reported a weekend of use at half the tokens; the submitter may be connected to the project, and a second 1-point story (2026-11-23) drew no comments.
- Every performance number is vendor-run on one machine, ripwire's column is a profile-guided build against rivals' default builds (worth 6 to 16 percent by its own measurement), its multi-agent field report is model-authored and self-reported, and the orchestrator-compounding claim is pre-registered and unrun in the project's own words.
- A name-based call graph cannot see dynamic dispatch, table-routed callbacks, or macro-expanded symbols; the labels disclose that horizon rather than remove it.
- The map is charged even on a question one grep answers, and `--top-k` is inert on `--for` (the run warns on stderr and emits the full bundle anyway), a footgun the README documents after the fact.
- Strict multi-file localization stays hard everywhere by its own LocBench numbers (single-file gold 73.4 percent, multi-file 18.2), and strict C++ retrieval on the public SFML corpus reads 28.7 percent file@10, materially below a retired private figure the project itself pulled.

## Pricing

Free and Apache-2.0, with no paid tier, hosted service, or commercial license; pricing does not apply.

## Compared to

- [Graft](../graft/index.md), [Graphify](../graphify/index.md), and [code-review-graph](../code-review-graph/index.md): ripwire's comparison tables benchmark directly against all three (graft 0.29.0, graphify 0.9.108, crg 2.4.0), claiming the best cell in every speed, memory, and answers row; treat it as the speed-first, label-first member of that local-graph set until a third party reruns the tables.
- [Repomix](../repomix/index.md): the packer answers one-shot whole-repo questions with one deterministic file; ripwire answers per question from a cached graph and adds the checking verbs a pack cannot.
- [Jevgrep](../jevgrep/index.md): the no-index counterpart pays a model per query instead of maintaining anything; ripwire indexes in seconds and answers from the cache, the indexed answer to the same where-do-I-start question.
- [Serena](../serena/index.md): Serena parses live through language servers and edits symbols; ripwire trades live-parse precision for a fixed map with disclosed floors and its own span-addressed edit verbs.

## Bottom line

Recommended for agents starting cold on large polyglot repositories, especially C/C++ trees and orchestrator fleets spawning many cold lanes, and for teams that want review judgments enforced as CI-able gates.
Not for tiny repos where grep wins outright, for anyone needing an independently replicated benchmark, or for teams whose distribution story needs npm or PyPI, where the installer remains the only first-party channel and the crates.io name belongs to an unrelated project.
My disagreeable claim: the label discipline, not the speed, is the contribution here, and the rest of this category's vendors will either publish their own negative results within a year or keep charging for claims nobody checked.

## Changes

- 2026-12-11 - Created from the skills-scan handoff (VoltAgent/awesome-agent-skills 2026-12-11 batch), with the six-tool vendor benchmark, the published-losses discipline, and the divided Hacker News reception recorded.
- 2026-12-12 - Preflight repair: the npm and PyPI absence citations re-checked still 404 and annotated for the pre-flight, and the crates.io line corrected, its 200 carrying a same-named unrelated crate (casonadams's agent context router, default 0.3.1, 46 downloads) rather than proof of a ripwire package; the distribution and Bottom line sentences reworded to match.
- 2026-12-13 - Recorded main's v0.7.2 release prep (the five-commit batch merged 2026-12-12 through pull request #1037: the nine release-note sentences, the CHANGELOG heading carrying the tag date, and a CONTRIBUTING sizing note) while the tags and the releases feed carry no v0.7.2 object yet, per the successor-version status-fact ruling; pushed refreshed to 2026-12-13 and forks and open issues and pull requests refreshed (195 and 200).
- 2026-12-14 - Recorded main's unreleased v0.7.2 growth, still with no v0.7.2 tag or release object: the #1038 sprint ranking batch (literal-run owners held per clean run, a scan that missed a file lifting nothing and saying so, row-signal slot rules for named function and class rows, an equally scored definition placed above its declaration, and the query-template and legend follow-ups) and the #1039 changelog fold leading [0.7.2] with the large-repository speed-ups, beside the 2026-12-13 counts-snapshot refresh; pushed refreshed to 2026-12-14 and forks and open issues and pull requests refreshed (195 and 206).
- 2026-12-15 - Recorded release v0.7.2 (published 2026-12-15, notes dated 2026-12-14: the release prep recorded below as unreleased shipped together, [0.7.2] led by the large-repository speed-ups with a --callers right after a --for reusing the warm snapshot for 5.8 s of CPU instead of 34.4 s on openclaw's 66k files and --html, --communities, and --plan-lanes falling 76 to 85 percent, beside the parse-pool default ceiling and literal-anchor index (#1044, #1045), the LTR ordered-search rerank (#1042), and the XML noncharacter fix (#1041), sixteen pull requests #1011 through #1047 counted in its own section), main even with the tag; pushed refreshed to 2026-12-15 and forks and open issues and pull requests refreshed (196 and 201).
- 2026-12-16 - Recorded main's unreleased growth above v0.7.2 (twenty-four commits, 2026-12-14 to 12-16: the MCP review round #1025, js/ts generator function expressions indexed #730, the Kotlin steering-locals work #873, the parser bump to kParserVer 398 #1019 and #1024, and the per-TU compile-memory CI workflow landed then reduced to report-only #1040, beside the #1052 and #1056 merges and the README's contributor count at fifty-three); pushed refreshed to 2026-12-16 and forks and open issues and pull requests refreshed (196 and 202).
- 2026-12-17 - Corrected the 2026-12-16 round's reading per the partial same-day read ruling (main 68 commits above v0.7.2 at the compare re-check, not the twenty-four recorded: the missed 2026-12-15 second wave carrying the --format=lines feature for the ten row verbs, --clones listing exact groups at the duplication floor, --help-task symbol-grain routing #1027, the CALLER-RANGE batch with --callers/--uses rows carrying the enclosing function's line range, the defect-shape wrap-scanner floor fix rounds, and --callers seeing calls through a Python package re-export, #935) and recorded main's 2026-12-16 close (the #1050 python re-export callers work with LIMITS.md regenerated and the #1057 integration train); pushed refreshed to 2026-12-17 reading as off-main activity with main newest-committed 2026-12-16 and forks and open issues and pull requests refreshed (197 and 201).
- 2026-12-18 - Recorded main's unreleased #1069 review round above v0.7.2 (the naminglens Python-only dunder test reading its LangFacts column and its exemption named as Python's only, the --quality-delta tier-1 row fitting 132 columns with its changelog note, and the dmm A.. floor honouring --ignore-tests with its verdict diffing against A), main 94 commits above the tag at the compare re-check (was 68, the 2026-12-17 quality-delta, grep-hint, page-bytes, confusable-pair, GCC-memory, and threshold-width commits inside the span); no release since v0.7.2 (releases feed re-checked); pushed refreshed to 2026-12-18 and forks and open issues and pull requests refreshed (197 and 199).
- 2026-12-19 - Recorded main's unreleased #1070 lane (merged 2026-12-18: the counts snapshot refresh reading 1,086 gate scripts, the lint legend defining zero_rules ran_unread_for_lang= sentences with a mixed-corpus ran= zero naming the languages it never read, and the goldens and COMMANDS.md samples re-pinned), main 108 commits above the v0.7.2 tag at the compare re-check (was 94); no release since v0.7.2 (releases feed re-checked); pushed refreshed to 2026-12-19 and forks and open issues and pull requests refreshed (197 and 203).

- 2026-12-20 - Recorded main's unreleased #1068 and #1076 lanes (merged 2026-12-19: the CodeRabbit rounds 3 and 4 on the #1031 scanner with the kParserVer 436 rebase, and the comment-only function-home cite re-pointing), 124 commits above the v0.7.2 tag at the compare re-check (was 108); no release since v0.7.2 (releases feed re-checked); forks and open issues refreshed (198 and 206).
- 2026-12-22 - Recorded the train-073-final integration merge (#1084, merged 2026-12-22: kParserVer 446 to 448 for #1049, the #1084 review round over grepPattern bounds, PowerShell env reads, tanglelangcheck exit status, Python docstring rejection, Zig member keying, SystemVerilog's tangle row, and the judged-test legend, the Train E pin flips for #489 and #1078, the Go receiver changelog note #937, and the README's contributor count at fifty-six), the train span folding main to 350 commits above the v0.7.2 tag at the compare re-check (was 124); no release since v0.7.2 (releases feed re-checked); forks and open issues refreshed (200 and 192, the open count falling while the train merged 226 commits, recorded as-is beside the climb).

## See also

- [Context Engines Feature Matrix](../context-engines-feature-matrix/index.md) - the category comparison this note joins as the twenty-second column
- [Graft](../graft/index.md) - the shared-team-learnings context layer ripwire benchmarks against directly
- [code-review-graph](../code-review-graph/index.md) - the review-first graph behind the crg column of ripwire's tables
- [Jevgrep](../jevgrep/index.md) - the no-index counterpart answering the same orientation question per query
- [Repomix](../repomix/index.md) - the packer alternative for one-shot whole-repo questions

## References

- https://api.github.com/repos/redhat-et/ripwire - repository stats: 2,605 stars, 194 forks, Apache-2.0, created 2026-07-29, pushed 2026-12-11, 196 open issues and pull requests (as of 2026-12-11)
- https://raw.githubusercontent.com/redhat-et/ripwire/main/README.md - mechanism, command surface, the six-tool comparison tables, the token table, the label vocabulary, and the published negatives (fetched 2026-12-11)
- https://raw.githubusercontent.com/redhat-et/ripwire/main/INSTALL.md - installer platforms, RHEL 8+ baseline, x86-64-v3 CPU floor, source-build requirements (fetched 2026-12-11)
- https://api.github.com/repos/redhat-et/ripwire/releases - the release train, v0.7.1 (2026-12-05) newest of the feed (fetched 2026-12-11); re-read 2026-12-13 with v0.7.1 still newest
- https://api.github.com/repos/redhat-et/ripwire/commits?since=2026-12-12T00:00:00Z - the v0.7.2 release-prep batch on main (merged through pull request #1037, 2026-12-12), with no v0.7.2 tag or release object (fetched 2026-12-13)
- https://api.github.com/repos/redhat-et/ripwire/contributors?per_page=100 - 45 contributors on the REST contributors API default list (fetched 2026-12-11)
- https://api.github.com/orgs/redhat-et - the maker: Red Hat Emerging Technologies (fetched 2026-12-11)
- https://hn.algolia.com/api/v1/items/49593050 - the 19-point 2026-09-07 thread with 10 distinct non-submittee commenters, the independent-discussion and critical source (fetched 2026-12-11)
- https://hn.algolia.com/api/v1/items/50609921 - the second 1-point story, 2026-11-23, zero comments (fetched 2026-12-11)
- https://registry.npmjs.org/ripwire - Not found, re-checked 2026-12-12 <!-- preflight-allow: https://registry.npmjs.org/ripwire -->
- https://crates.io/api/v1/crates/ripwire - a same-named crate exists: casonadams/ripwire, "High-throughput agent context router and deterministic static analysis engine", four versions, default 0.3.1, 46 downloads, created 2026-10-11, unrelated to redhat-et/ripwire (fetched 2026-12-12)
- https://pypi.org/pypi/ripwire/json - no project, re-checked 2026-12-12 <!-- preflight-allow: https://pypi.org/pypi/ripwire/json -->
- https://api.github.com/repos/redhat-et/ripwire/releases/tags/v0.7.2 - the v0.7.2 release notes led by the large-repository speed-ups with the warm-snapshot, --html, --communities, and --plan-lanes timings (fetched 2026-12-15)
- https://api.github.com/repos/redhat-et/ripwire/compare/v0.7.2...main - main 94 commits above the v0.7.2 tag on 2026-12-18, the #1069 review round merged (fetched 2026-12-18)
