---
title: OpenCodeReview
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, evaluation, code-review, ci, open-source]
readability: 3
audience_notes: >
  Teams automating code review on pull requests who want deterministic control over what an LLM reviewer sees and says.
  Assumes you know what a git diff and a CI pipeline are.
---

OpenCodeReview (`ocr`) is Alibaba's Apache-2.0 Go CLI for AI code review that combines deterministic engineering pipelines, file selection, bundling, and rule matching, with an LLM agent to produce line-precise review comments, runnable locally, in CI, or inside coding agents.

**OpenCodeReview's thesis is that a reviewer agent needs engineering around it, not just a prompt, and its own benchmark discloses the cost of that thesis: higher precision, deliberately lower recall, real defects will slip through.**

## What it is

A Go binary (npm-distributed) that reads git diffs, workspace, branch range via merge-base, single commit, or whole directories with `ocr scan`, and emits structured, line-level comments with resumable sessions and JSON output.
The deterministic side picks and filters files, bundles related files for isolated sub-agents, and matches template-engine rules; the agent side carries review-tuned prompts and a toolset distilled from production traces, with the README now framing the trade as balancing review quality, token usage, and review time (its earlier claim of about one ninth the tokens against a general agent on the same model is no longer displayed, dropped from the README by the 2026-12-18 read).
Deployment is unusually broad: local CLI, GitHub Action, GitLab CI, Gerrit, plugins for Claude Code, Codex, Cursor, and OpenCode (Google Antigravity since v1.14.7 on December 2), an MCP server, a VS Code extension, and a delegation mode where your own coding agent reviews while `ocr` handles selection and rules.
Apache-2.0, from Alibaba, open-sourced in May 2026 after two years of internal use at claimed tens of thousands of developers, with an OpenSSF Gold badge and a public benchmark (AACR-Bench: 200 real PRs, 10 languages).

## Status

**Active.**
Pushed 2026-12-31, with main's latest commit the #2408 merge (GitHub API, as of 2027-01-01).
306 open issues and pull requests as of 2026-10-13, with merges continuing through #2408 on 2026-12-31.
Latest release: v1.15.7, published 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=alibaba/open-code-review&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=alibaba/open-code-review&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=alibaba/open-code-review&type=date&legend=top-left" />
</picture>

## Strengths

- The architecture targets real agent failure modes: incomplete coverage, line-number drift, prompt instability, on large changesets.
- Ships a public benchmark and transparently discloses its recall disadvantage, which is better evidence behavior than most of the category.
- One tool covers local, CI, plugin, and delegation deployments with model choice and BYO keys.
- Rules cover roughly 47 languages and file types, from NPE and thread-safety to XSS and SQL injection.

## Cautions

- The one independent benchmark run so far was ugly: about 12 percent precision on 10 Martian-benchmark PRs, disputed by the maintainer as a tool-call anomaly and fixed, with no independent post-fix validation.
- Recall is deliberately lower than a general agent; teams wanting maximum defect-finding should know that is not this tool's bet.
- Rule docs originated in Chinese with community translations later mainlined, and the docs site is a client-rendered SPA that resisted verification.
- Alibaba-priority dependency on a single dominant contributor.

## Pricing

Free and open source under Apache-2.0, no paid tiers.
Costs are your own LLM API calls, or zero in delegation mode where your existing agent does the judging.

## Compared to

- [Greptile](../greptile/index.md): hosted, codebase-indexed review; choose OpenCodeReview when code must stay in-house and you want model and token control.
- [CodeRabbit](../coderabbit/index.md): turnkey commercial bot with per-seat pricing; choose it for zero-wiring convenience, `ocr` for the same category at license cost zero plus wiring effort.
- [Qodo](../qodo/index.md): the open-core middle path, MIT PR-Agent to self-host or paid Qodo Merge.
- Plain agent review of `git diff`: free and fine for small diffs; `ocr`'s pitch is exactly that agents alone cut corners on large changesets, and its delegation mode is the middle path.

## Bottom line

**Recommended for teams that want self-hosted, rule-aware, line-precise automated review in CI with their own model keys, and that understand the precision-over-recall trade.**
Not for teams needing independently validated precision numbers today, or turnkey hosted review without wiring.

## Changes

- 2026-08-30 - Created as an evaluation note on Alibaba's hybrid reviewer.
- 2026-08-30 - Moved into the new Code review category, with see-also links updated to the category matrix.
- 2026-09-16 - Refreshed the growth record: 29.5k stars and 2.1k forks (up from 23k in three days), 127 releases with v1.12.3 shipping September 16.
- 2026-09-18 - The star burst continued: 35.7k stars and 2.5k forks (up roughly 21 percent in two days), 129 releases with v1.12.5 shipping September 17, still with no new HN catalyst.
- 2026-09-20 - The burst kept compounding: 37.9k stars and 2.7k forks (up roughly 6 percent in two days), 131 releases with v1.12.7 shipping September 19, still with no new HN catalyst.
- 2026-09-21 - Growth continued: 38.7k stars and 2.8k forks, v1.12.7 still latest, and the launch thread still stalled at 284 points with no new HN catalyst.
- 2026-09-24 - The burst continues: 40.8k stars and 2.9k forks (up roughly 6 percent in three days), 133 releases with v1.12.9 shipping September 22, still with no new HN catalyst.
- 2026-09-27 - The burst slows but continues: 41.7k stars and 3.0k forks (up roughly 2 percent in three days), v1.12.9 still latest, and the launch thread still at 284 points with no new HN catalyst.
- 2026-09-29 - The burst continues: 42.4k stars and 3.0k forks (up roughly 2 percent in two days), 134 releases with v1.12.10 shipping September 28 (OpenRouter as a provider, an `ocr session rm` command), still with no new HN catalyst.
- 2026-10-07 - Added the alibaba/open-code-review star history chart to the Status section.
- 2026-10-09 - Refreshed the growth ledger: 44,730 stars, v1.12.13 (October 8) as release 137, launch thread unchanged at 284 points.
- 2026-10-13 - Recorded v1.13.0 (October 13): ChatGPT-plan reviews through the public Responses API and a new ACP service, taking the ledger to 138 releases and 46,915 stars; launch thread unchanged at 284 points.
- 2026-10-18 - Recorded the Agent Skills Hub end-to-end eval (October 10): 7 of 8 planted defects at 0.6 findings per PR, among the quietest tools tested, the two misses being test-only PRs it deliberately skipped; the precision-first trade held under independent testing.
- 2026-10-20 - Recorded v1.13.2 (October 20): Nushell and PowerShell review support plus Shader Languages allowlist entries, taking the ledger past 140 releases.
- 2026-10-22 - Recorded v1.13.3 (October 22): empty review-comment batches now reported instead of silently succeeding, MCP tools/list pagination honored, CI checkout-state pollution fixed, and a NixPkgs provider directory added.
- 2026-10-27 - Rotation re-verification: every cited URL re-fetched live; v1.13.3 still the latest release with the push still October 22, the launch thread unchanged at 284 points, the AACR-Bench dataset live at 2.15k rows under Apache-2.0, the Martian benchmark site up, and the Agent Skills Hub eval table unchanged (7 of 8, 0.6 findings per PR, pr-12 the only miss); no factual drift.
- 2026-10-30 - Volatile re-verification: the push moved to October 30 with no release after v1.13.3.
- 2026-11-05 - Volatile re-verification: recorded v1.13.4 (November 2) and v1.13.5 (November 3) and counted the ledger at 143 releases; the push moved to November 5 with main active the same day.
- 2026-11-07 - Volatile re-verification: recorded v1.13.6 (November 5), the Starlark and C# review coverage, the supported-model-providers showcase page, and the Action summary-comment fix, taking the ledger to 144 releases; the push moved to November 6 with main active the same day.
- 2026-11-11 - Volatile re-verification: recorded v1.13.7 (November 10), the file-size gate on PLAN_TASK, saved sessions inspectable by ID from any directory, Clojure and ClojureScript review rules, the postinstall 404 fix, and the runtime split of review tasks from the shared loop, taking the ledger to 145 releases; the push moved to November 11 with main active the same day.
- 2026-11-13 - Volatile re-verification: recorded v1.13.8 (November 12), GitHub Copilot CLI integration (plugin manifest and guide), review of both comparison sides, MiniMax M3.1 Flash in model suggestions, tool bindings refactored into task templates, and the breaking removal of `--tools` CLI overrides, taking the ledger to 146 releases; the push moved to November 13 with main active the same day.
- 2026-11-14 - Volatile re-verification: recorded v1.13.9 (November 13), excluded files recorded in run coverage, Action warnings shown in zero-finding PR summaries, vulnerable dependencies updated, `session list --json` emitting [] instead of null, and tool declarations enforced per request, taking the ledger to 147 releases; the push moved to November 14 with main active the same day.
- 2026-11-15 - Volatile re-verification: recorded v1.13.10 (November 15), `--to` defaulting to HEAD when only `--from` is given, Markdown summaries with styled progress output in the CLI, `--resume` for workspace mode, and comparison-side code access in workspace mode, taking the ledger to 148 releases; the push and main's latest commit both moved to November 15.
- 2026-11-18 - Volatile re-verification: recorded v1.13.11 (November 17, branch-filtered session listing and Move review rules, plus session-compare, multibyte-path, dotted-MCP-name, and rune-boundary summary fixes) and v1.13.12 (November 18, finding-identity fields kept separate, file_read byte bounds, non-zero exits on partial operational failures, lazy telemetry serialization), taking the ledger to 150 releases; the push and main's latest commit both moved to November 18.
- 2026-11-20 - Volatile re-verification: recorded v1.13.13 (November 19, the AACR-Bench leaderboard linked from the pages, the complete compression-context budget reserved, OAuth callback responses drained, documentation content lazy-loaded by language), taking the ledger to 151 releases; the push and main's latest commit both moved to November 20.
- 2026-11-21 - Volatile re-verification: recorded v1.14.0 (November 21, a minor bump: the optional behavior-and-impact analysis pass, severity-ordered findings in review and scan output, SQL, Dhall, and Ruby review rules, refined Rust rules with Cargo test and benchmark path exclusions, CUDA and HIP review support, and the GitLab-CI failed-review LGTM fix), taking the ledger to 152 releases; the push and main's latest commit both moved to November 21.
- 2026-11-22 - Volatile re-verification: the push and main's latest commit both moved to November 22 (a workspace named-pipe fix); v1.14.0 still the latest release at 152 releases.
- 2026-11-24 - Volatile re-verification: recorded v1.14.1 (November 22, behavior and impact included in native and delegated reviews, workspace named pipes rejected before opening, the GitFlic and Gerrit example jobs failing when a review fails, token usage shown in analysis reports) and v1.14.2 (November 23, a Turkish README, site docs, and VS Code localization, plus a rule fix for BOM-prefixed Objective-C source), taking the ledger to 154 releases; pushed_at moved to November 23 with main's latest commit November 22 (the Turkish localization merge).
- 2026-11-26 - Volatile re-verification: recorded v1.14.3 (November 24, a model-facing error for an invalid code_search regex and OpenTelemetry v1.47.0) and v1.14.4 (November 26, C and C++ test and benchmark paths excluded from the allowlist, a Vietnamese translation, GitHub pull requests reviewed from pinned snapshots in the skills integration, retry reports persisted at session end, and binary matches preserved in code_search), taking the ledger to 156 releases; pushed_at and main's latest commit both moved to November 25 (the code_search binary-match fix).
- 2026-11-29 - Rotation re-verification: every cited URL re-fetched live; v1.14.4 still the latest release at 156 releases and npm at 145 versions, the push still November 26 with main's latest commit November 25, the launch thread unchanged at 284 points with the disputed 12 percent precision run and maintainer replies intact, the AACR-Bench dataset live (v1 at 2.15k rows, v2 at 944 rows, Apache-2.0), and the Agent Skills Hub eval row unchanged (7 of 8, 0.6 findings per PR, pr-12 the only miss); no factual drift.
- 2026-12-02 - Volatile re-verification: recorded v1.14.5 (November 30, `OCR_HOME` for persistent CLI storage, delegated review execution in opencode, an Indonesian UI localization, rules check in non-git directories, review coverage in PR and MR summaries, session affinity headers for ChatGPT plan cache routing) and v1.14.6 (December 1, gitignored files reported as excluded, a live review shown as running, negated gitignore directories honored, review-language configuration docs), taking the release count to 158 and npm to 147 versions; the push moved to December 2 with main's latest commit December 1 (the #2155 review-capture merge); benchmark re-read: the AACR-Bench dataset holds (v1 at 2.15k rows, v2 at 944 rows, Apache-2.0) and the Agent Skills Hub eval row is unchanged (7 of 8, 0.6 findings per PR, pr-12 the only miss), which corrects the Status sentence and the Reference line from "both misses" to the one recorded miss.
- 2026-12-04 - Volatile re-verification: recorded v1.14.7 (December 2: Git lazy fetching in partial clones, analysis attempts in the review capture, the Google Antigravity plugin integration), v1.14.8 (December 3: the code_search search-mode report, directories told from missing files in file_read, H3 and H4 report headings), and v1.14.9 (December 4: a JSON provider catalog output, context limits on tool-less retries, the OCR build identified in analysis), taking the release count to 161 and npm to 150 versions; the push and main's latest commit both moved to December 4 (#2216); the launch thread (284 points), the AACR-Bench dataset (v1 at 2,145 rows, v2 at 944), and the Agent Skills Hub eval row (7 of 8, pr-12 the only miss) re-read unchanged; de-duplicated a repeated re-query clause in the repo Reference line.
- 2026-12-09 - Volatile re-verification: recorded v1.14.10 (December 9, a Brazilian Portuguese translation and a Qwen Cloud token plan preset, with the VS Code noisy-CLI-output fix, the plugin's Codex installation-root isolation, and GitLab CI review-publication failures), taking the release count to 162 and npm to 151 versions; the push and main's latest commit both moved to December 9 (the #2243 merge).
- 2026-12-10 - Volatile re-verification: the push and main's latest commit both moved to December 10 (#2254, skipping suggestions equal to existing code), with main's unreleased merges since v1.14.10 carrying the versioned AACR benchmark leaderboards (#2253), agent-skill installation pages with simplified onboarding (#2255), a README benchmark-guidance refresh (#2257), and literal search matches shown in long lines with byte-offset reads (#2144); v1.14.10 still the latest release.
- 2026-12-11 - Volatile re-verification: recorded v1.14.11 (published December 10 after the previous run's fetch: the versioned AACR benchmark leaderboards and agent-skill installation pages shipped from the unreleased pool, regex search excerpts bounded around the first match, suggestions equal to existing code skipped, the README benchmark-guidance refresh, and main-branch Go coverage on Codecov), taking the ledger to 163 releases and npm to 152 versions; main's latest commit is the #1376 requirements-aware review-context docs merge (December 10, after the release), pushed_at moved to December 11.
- 2026-12-12 - Volatile re-verification: recorded v1.14.12 (December 12, at least 164 releases): workspace review analysis with isolated snapshots (#2273), the CI Go 1.26.12 and x/net v0.64.0 update (#2274), and the coding-agent-integrations overview plus the requirements-aware review-context guide shipped with the release; main's latest commit is the #2273 merge (December 11) and pushed_at moved to December 12.
- 2026-12-14 - Volatile re-verification: recorded v1.14.13 (December 14, workspace reviews pinned to a shared snapshot (#2282), commit previews rejected across a shallow boundary (#2281)), taking the ledger to at least 165 releases and npm to 154 versions (1.14.12 shipping between reads); the push and main's latest commit both moved to December 14 (#2303, literal placeholders preserved in review and scan inputs).
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched live and the claim-bearing pages re-read; the launch thread unchanged at 284 points, the AACR-Bench dataset holding v1 at 2,145 and v2 at 944 rows with a v2.1 configuration now present at 863 rows, the npm registry at 154 versions with v1.14.13 latest, the README's origin story standing, and the Agent Skills Hub eval row unchanged (7 of 8, 0.6 findings per PR, pr-12 the only miss); the push and main's latest commit moved to December 15 (#2307, a regression-coverage and test-isolation commit); no factual drift.
- 2026-12-16 - Volatile re-verification: recorded v1.14.14 (published December 15, the ledger at 166 releases): Tera template support in the allowlist (#2157), full-PR reviews on push with inline-comment deduplication in the GitHub Action (#2250), string-typed file_patterns accepted in code_search (#2165), and the literal-placeholder fix (#2303) shipped from the unreleased pool; main's latest commit is the #2165 merge (December 15, after #2307 and #2157), with pushed_at December 16.
- 2026-12-18 - Volatile re-verification: recorded v1.14.15 (published December 17, the ledger at 167 releases): the file_read fix coercing string-typed line arguments (#1900) beside the documentation batch (localized README highlights screenshots, the rejected-comment-submission CLI guide, and the Indonesian review, diagnostics, setup, and CLI guides); npm reads 156 versions with v1.14.15 latest; main's latest commit and pushed_at moved to December 18 (#2299, the GitLab CI old_line fix for unchanged line-range endpoints); the README re-read and its earlier one-ninth-the-tokens claim no longer displayed (the benchmark section now framing the balance of review quality, token usage, and review time), so the What-it-is sentence was reworded; the launch thread still 284 points, the AACR-Bench dataset standing (v1 at 2,145 rows, the v2.1 configuration at 863), and the Agent Skills Hub eval row unchanged (alibaba/open-code-review 7 of 8, 0 false positives, 0.6 findings per PR, 7 minutes, pr-12 the only miss).
- 2026-12-20 - Volatile re-verification: recorded v1.14.16 (published December 19, the ledger at 168 releases): the agent's review-file grouping using diff evidence and file relationships (#2316); main's latest commit and pushed_at moved to December 19 (the same #2316 merge).
- 2026-12-22 - Volatile re-verification: recorded v1.14.17 (published December 21, the ledger at 169 releases): the homepage-rendering fix with blank production builds caught (#2380), review planning made opt-in (#2379), unchanged completed summaries reused in session list (#2375), and the documentation batch (the default exclude list corrected, Indonesian integrations and troubleshooting guides); main's latest commit moved to December 22 (the #2220 Node 24 example pin).
- 2026-12-23 - Volatile re-verification: recorded v1.15.0 (published December 22, the ledger at 170 releases): the Node 24 Debian Trixie pins in the CI OCR reviews and examples (#1563, #2220), the --background-file and npm cached-hints documentation (#2261, #2262), review evidence reassessed after three code search rounds (#2398), and root Go jobs skipped for independent changes (#2399); npm reads 159 versions with 1.15.0 latest; main's latest commit and pushed_at moved to December 23 (the #2238 session-release fix).
- 2026-12-25 - Volatile re-verification: recorded v1.15.1 (published December 23, the ledger at 171 releases): telemetry honoring OTEL_METRICS_EXPORTER=none (#2121), the session released after setup errors (#2238), and Go jobs selected by path for Markdown and skill changes (#2418); npm reads 160 versions with 1.15.1 latest; main's latest commit and pushed_at moved to December 25 (the #2459 config fix unsetting LLM and provider request overrides, after #2218's DeepSeek Harness bundle and #1120's configurable SDK retry limit).
- 2026-12-26 - Volatile re-verification: recorded v1.15.2 (published December 25, the ledger at 172 releases): the #2459 unset-overrides feature, the #2218 DeepSeek Harness bundle with OCR health checks, the configurable SDK retry limit (#1120), Claude Opus 5.6 and Sonnet 5.6 in model suggestions (#2437), token-budget rechecks after worker waits, check cancellation on closed or merged pull requests, and git-branch recording in saved sessions; npm reads 161 versions with 1.15.2 latest.
- 2026-12-27 - Volatile re-verification: recorded v1.15.3 (published December 27, the ledger at 173 releases): OCR reviews and previews added to the DeepSeek Harness (#2466), the GitLab incremental-comment fix with inclusive IoU (#2502), ACP accepting a review object encoded as a JSON string (#2504), session fixes matching overlapping LLM responses to their requests (#2377) and leaving findings unresolved while a review runs (#2430), and the site's unused WhySection and Font Awesome dropped (#2496); npm reads 162 versions with 1.15.3 latest; main's latest commit and pushed_at moved to December 27 (the #2502 merge).
- 2026-12-28 - Volatile re-verification: recorded v1.15.4 (published December 28, the ledger at 174 releases): review groups resolved locally from file relationships and model suggestions (#2468), the unwrapped code_comment-submission recovery (#2471), the Cursor skills path resolved from the plugin root (#2456), DSH checks cancelled with CI watching all workflow changes (#2473), caller context passed to session branch lookup in scan (#2425), and the MiniMax Code skill installation guide with the scan max-tools documentation; npm reads 163 versions with 1.15.4 latest; main's latest commit and pushed_at both moved to December 28 (the #2524 analysis-tracing fix).
- 2026-12-29 - Volatile re-verification: recorded v1.15.5 (published December 29, the ledger at 175 releases): the file_read_diff oversized-line bound (#1607), the ACP extra-choices tool-call preservation (#2052), the commit-background fix for a ref also naming a path (#2493), the analysis tool-call tracing (#2524), the empty-results search-selection clamp (#2433), and the docs navigation fix (#2528), beside the workflow-redesign documentation (#2527); npm reads 164 versions with 1.15.5 latest; main's latest commit moved to December 29 (the #2492 rooted-path rejection in scan).
- 2026-12-30 - Volatile re-verification: recorded v1.15.6 (published December 30, the ledger at 176 releases): review summaries showing rename paths and mode changes (#2538), the rooted-path rejection (#2492) and empty-file skip (#2455) shipped from the unreleased pool, elapsed time kept for successful synchronous tool calls (#2531), and planning shared and streamlined across review and scan (#2395); npm reads 165 versions with 1.15.6 latest; main's latest commit and pushed_at moved to December 30 (the #2452 Gerrit CI fix not posting the LGTM summary on failed or partial reviews).
- 2027-01-01 - Volatile re-verification: recorded v1.15.7 (published December 31, the ledger at 177 releases): the shared documentation provider catalog (#2540), the Gerrit CI LGTM-summary fix (#2452), hunkless diffs skipped (#2101), and the #2408 and #2555 perf merges shipped from the unreleased pool; npm reads 166 versions with 1.15.7 latest; main's latest commit and pushed_at both December 31 (the #2408 merge).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - the category comparison this note joins
- [Greptile](../greptile/index.md) - the hosted review alternative
- [Plannotator](../../evaluation-review/plannotator/index.md) - the human-annotation surface for the same problem
- [Hybrid Execution Feature Matrix](../../hybrid-execution/hybrid-execution-feature-matrix/index.md) - the deterministic-orchestrates-LLM principle at review scale

## References

- https://github.com/alibaba/open-code-review - repository, architecture, integrations, license; pushed 2026-12-31 with main's latest commit the #2408 merge, v1.15.7 the latest release (GitHub API, as of 2026-12-31)
- https://raw.githubusercontent.com/alibaba/open-code-review/HEAD/README.md - the hybrid design, benchmark claims, and recall trade-off; the earlier one-ninth-token claim no longer displayed as of 2026-12-18
- https://news.ycombinator.com/item?id=48406358 - the launch thread carrying the disputed 12-percent precision run and the maintainer responses, 284 points
- https://huggingface.co/datasets/Alibaba-Aone/aacr-bench - the public benchmark backing the claims (v1 at 2,145 rows, v2 at 944, a v2.1 configuration at 863, Apache-2.0)
- https://registry.npmjs.org/@alibaba-group/open-code-review - distribution and release facts: 166 npm versions with 1.15.7 latest, as of 2027-01-01
- https://api.github.com/repos/alibaba/open-code-review/releases?per_page=3 - the release ledger's top entries, v1.15.7 (December 31) latest at 177 releases
- https://codereview.withmartian.com - the independent benchmark used for the critical precision measurement in Cautions
