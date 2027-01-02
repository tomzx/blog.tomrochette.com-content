---
title: Ripwire
created: 2026-12-11
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, context-engines, code-search, cli, mcp, open-source, llm=deepseek-v4.1-flash]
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

**Active.**
Pushed 2027-01-01 (an off-main push), with main newest-committed 2026-12-31 (as of 2027-01-01).
224 open issues and pull requests as of 2027-01-01 (GitHub API).
Latest release v0.7.3, published 2026-12-22.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=redhat-et/ripwire&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=redhat-et/ripwire&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=redhat-et/ripwire&type=date&legend=top-left" />
</picture>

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
- 2026-12-23 - Caught release v0.7.3 (published 2026-12-22 19:19 UTC, hours after the same-day compare read) shipping the recorded train with the learned `--for` ranking (a first-pass table trained over all languages with noise tiers demoting vendored, amalgamated, and example copies on every query, and a learned second stage re-picking issue-sized answer heads by the task's words; function top-1 up 7.81 points and function top-10 up 6.25 on 349 held-out Multi-SWE-bench instances in seven languages, file top-10 unmoved, JavaScript function top-1 down 6.25), `--given`, Zig in the default build, SystemVerilog/Verilog behind `-DRIPWIRE_GRAMMAR_SYSTEMVERILOG=ON`, and #1086's 16K `--pack-task` default with the review-1084 round, main even with the tag (compare checked 2026-12-23); pushed refreshed to 2026-12-22 and forks and open issues refreshed (200 and 194).
- 2026-12-25 - Recorded the #1088, #1096, and #1097 lanes merged 2026-12-24 above v0.7.3 (the revival lane's own 12-22-dated commits riding inside #1088: the dir watcher not arming past 16,384 dirs from #1003, the two false borrowed-verdict rows red-first and the legend wording fixes from #905, the per-entry help pins from #912, a changed non-test helper under a test tree seeding the walk from #1001, the Windows build-and-test docs from #971, the parity manifest and COMMANDS.md re-recorded from the train binary, the four CodeRabbit findings answered, and the steering-locals walk reading Dart with its metrics cases #873; #1096 running the Dart steering shapes for Dart only, and #1097 naming the two reported-only result sets with LocBench one of them), 21 commits above the tag at the compare re-check (main had sat even with it on 2026-12-23); no release since v0.7.3 (releases feed re-checked); pushed refreshed to 2026-12-24 and forks and open issues refreshed (200 and 199).
- 2026-12-28 - Recorded the 2026-12-25 to 12-27 round above v0.7.3 (the uv workspace resolution fix #1094, the byte-class conversion replacing the C-locale std::isspace through isxdigit call sites with measured strkern::isAscii* helpers whose per-file copies forward to strkern and namesplit with the hand-written range tests calling them, the ASCII-fold performance lanes #1109 and #1112, the flags lane for non-brace bodies #1083, the clang-format comment-spacing pass, and the qd acks recording the gating and clone rows the conversion surfaced), 48 commits above the tag at the compare re-check (was 21); no release since v0.7.3 (releases feed re-checked); pushed refreshed to 2026-12-27 and forks and open issues and pull requests refreshed (202 and 227).
- 2026-12-29 - Recorded the 2026-12-28 to 12-29 round above v0.7.3 (the grep near-miss feature #1144, the C++ std-template member binding round #1117 and #1145, the community-1227 train merge #1120, the mcpreload ASAN cap #1157, the well-formed emit fix #1150, and the Python rebind scope-once perf #1149), 137 commits above the tag at the compare re-check (was 48, the jump reading as the community train folding its span into main); no release since v0.7.3 (feed re-checked); pushed refreshed to 2026-12-29 and forks and open issues and pull requests refreshed (202 and 225, the open-issues figure falling, recorded as-is).
- 2026-12-30 - Recorded the 2026-12-29 evening to 12-30 round above v0.7.3 (the query-depth overflow fix #1155, the opencode v2 install fix #1167 with the opencode plugin's host-version detection covered in the port checks, the Zed MCP support #1148, the Windows skill-installer fix #1147, the near-miss and given-relation performance work #1108, and the QD-KINDS refactor steps five and six), 201 commits above the tag at the compare re-check (was 137); no release since v0.7.3 (feed re-checked); pushed refreshed to 2026-12-30 and forks and open issues and pull requests refreshed (205 and 224).
- 2027-01-01 - Recorded the 2026-12-31 round above v0.7.3 (the Swift params= fix with kParserVer 480 to 484 #1185, the Rust keyword-rooted path-call binding #1161, the --uses Go-call lanes #1162, the shardmatch hardlink fix #1180, the folded raw-band lane #1187, the gpu entry-name bound fix with its disclosure round #1193, and the docs claims-corrections round correcting five published claims per the project's own audit #1156, with the --pack-task and --callers token rows re-measured 2026-12-28), 362 commits above the tag at the compare re-check (was 201, the jump reading as the day's lanes folding their spans into main); no release since v0.7.3 (feed re-checked, the 2027-01-01 push reading as off-main activity); the note's cited README figures re-read on the current README and intact (126 of 213, 57 of the 135, the 4.7-second and 21-second cold indexes, 22.6 percent over-hedging, and the LocBench 73.4 and 18.2 figures); forks and open issues refreshed (210 and 224).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Context Engines Feature Matrix](../context-engines-feature-matrix/index.md) - the category comparison this note joins as the twenty-second column
- [Graft](../graft/index.md) - the shared-team-learnings context layer ripwire benchmarks against directly
- [code-review-graph](../code-review-graph/index.md) - the review-first graph behind the crg column of ripwire's tables
- [Jevgrep](../jevgrep/index.md) - the no-index counterpart answering the same orientation question per query
- [Repomix](../repomix/index.md) - the packer alternative for one-shot whole-repo questions

## References

- https://api.github.com/repos/redhat-et/ripwire - repository stats: Apache-2.0, created 2026-07-29, open issues and pull requests (as of 2026-12-11)
- https://raw.githubusercontent.com/redhat-et/ripwire/main/README.md - mechanism, command surface, the six-tool comparison tables, the token table, the label vocabulary, and the published negatives (fetched 2026-12-11)
- https://raw.githubusercontent.com/redhat-et/ripwire/main/INSTALL.md - installer platforms, RHEL 8+ baseline, x86-64-v3 CPU floor, source-build requirements (fetched 2026-12-11)
- https://api.github.com/repos/redhat-et/ripwire/releases - the releases feed (fetched 2026-12-11, v0.7.1 newest at the time)
- https://api.github.com/repos/redhat-et/ripwire/contributors?per_page=100 - 45 contributors on the REST contributors API default list (fetched 2026-12-11)
- https://api.github.com/orgs/redhat-et - the maker: Red Hat Emerging Technologies (fetched 2026-12-11)
- https://hn.algolia.com/api/v1/items/49593050 - the 19-point 2026-09-07 thread with 10 distinct non-submittee commenters, the independent-discussion and critical source (fetched 2026-12-11)
- https://hn.algolia.com/api/v1/items/50609921 - the second 1-point story, 2026-11-23, zero comments (fetched 2026-12-11)
- https://registry.npmjs.org/ripwire - Not found, re-checked 2026-12-12 <!-- preflight-allow: https://registry.npmjs.org/ripwire -->
- https://crates.io/api/v1/crates/ripwire - a same-named crate exists: casonadams/ripwire, "High-throughput agent context router and deterministic static analysis engine", four versions, default 0.3.1, 46 downloads, created 2026-10-11, unrelated to redhat-et/ripwire (fetched 2026-12-12)
- https://pypi.org/pypi/ripwire/json - no project, re-checked 2026-12-12 <!-- preflight-allow: https://pypi.org/pypi/ripwire/json -->
- https://api.github.com/repos/redhat-et/ripwire/compare/v0.7.3...main - main 362 commits above the v0.7.3 tag, unreleased (fetched 2027-01-01)
