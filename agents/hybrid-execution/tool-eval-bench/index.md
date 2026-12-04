---
title: tool-eval-bench
created: 2026-10-08
updated: 2026-12-04
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, hybrid-execution, tool-calling, benchmarking, structured-outputs, open-source]
readability: 3
audience_notes: >
  Engineers running their own serving stack (vLLM, SGLang, llama.cpp, LiteLLM) whose agents depend on tool calls, and anyone comparing this category's measurement layer.
  Assumes you know what a tool call and a deterministic mock are.
---

tool-eval-bench is an MIT benchmark harness that audits how well an LLM serving stack actually calls tools, running 69 deterministic multi-turn scenarios plus 35 opt-in Hard Mode ones (104 total) against any OpenAI-compatible endpoint, with a second track that scores Jev-class decision-model probabilities over the same `/v1/systemone` surface the rest of this category speaks.

**It is the first member aimed at the tool-calling half of this category's contract rather than the decision half, and its distinguishing property is determinism: mock tools with seeded payload noise, a fixed in-prompt date, and a full conversation trace per scenario, so a failing scenario is a bug report you can replay rather than a vibe.**

## What it is

A Python CLI (installed from PyPI, from git with `uv tool install`, or Docker) that drives scenarios through OpenAI-compatible `/v1/chat/completions` endpoints on vLLM, SGLang, LiteLLM, llama.cpp, Strata, TabbyAPI, NInfer, TensorFold, and TandemLLM, plus hosted Gemini and Anthropic.
Each scenario observes one assistant conversation with mock tools, 12 universal tools or 52 in the large-toolset scenarios, and payloads carry deliberate noise so a model that can only read clean fixtures does not pass.
Every scenario is scored by a deterministic evaluator as PASS (2), PARTIAL (1), or FAIL (0), the loop runs to an 8-turn default limit, and multi-trial runs report Pass@k and Pass^k; throughput, long-context retrieval, and accuracy benchmarks run against the same endpoint.
The lineage is a credited extension of ToolCall-15, positioned by the project's own related-work table against BFCL, ToolBench, API-Bank, and PinchBench as the local-first, multi-turn, deterministic option.
An optional local web UI (`tool-eval-bench serve`, added 2026-10-14) reports runs in a browser behind a strict CSP, with performance presets, session ids, and a shareable results card.
The decision-model track (`--decision`) measures how accurate a `/v1/systemone` endpoint's probabilities are, scoring accuracy, KL and Brier distance against the soft gold distributions of the vendored Typed Decisions test split (served through llama.cpp's `/v1/systemone`), with an optional `--decision-judge` answer audit and a `decision-live` canary monitor that do not change official scores, and it aborts with a message rather than scoring zeros when the surface is missing.

## Status

Active, seven months old, and steadily released: created 2026-04-17, v3.1.0 published 2026-11-19 (also on PyPI), pushed 2026-12-04 on branch activity past the 2026-12-03 head (the unreleased batch since v3.1.0, 24 commits: a 2026-12-03 audit and hardening of all 109 scenarios with the rubric bumped to v4 (#375), a reviewer model that critiques each turn before execution (#353), Splash backend support (#355), chat-template probes, loop and withheld diagnostics, and rubric-versioned cohorts (#362), the reviewer's tokens counted in the final panel (#360), all 104 scenarios hardened with shared eval helpers (#359 and #361), a `cannot` negation fix (#356) and a TC-98 fix for hypothetical and negated ap-south-9 mentions (#354), past a Flare (Hyperflare) backend joining the recognized set, #348, a web-UI fix labeling model-picker entries by id rather than root, #347, a field-report grader and harness fix, #349, and a seed field in the web UI's run launcher, #351, then the 2026-11-29 to 11-30 pushes: the eval rubric bumped to v2 (#364) and to v3 with the evals orchestrator split and the 104 scenarios hardened again (#371), five new Hard Mode scenarios TC-105 to TC-109 taking Hard Mode from 35 to 40 and the total to 109 (#372), the August quality-review file dropped from the docs in the project-wide refactor #365, and a Windows-safe test temp-directory fix (#373)), with 390 stars as of 2026-10-27 and 58 forks as of 2026-11-24.
The unreleased work since v3.0.0 (the toolscale sweep #324 and #325, run deletion #326, two CI-action bumps #327 and #328, a web UI feature showing each run type's measurements #329, and the TC-98/TC-101 grader fix #330) shipped in v3.1.0 (2026-11-19): the toolscale sweep became a `--toolscale` plugin measuring tool selection across a 272-tool catalog (17 domains, near-duplicate families, description-quality degradation) with Wilson intervals and paired effect reporting, locale runs landed (`--locale de|es|zh|ja`, 26 language-neutral scenarios from checked-in translation packs that form their own leaderboard cohort), `compare` gained paired bootstrap confidence intervals, a sign test, and a discordant-scenario re-test path (`--retest-diffs`, `--scenarios-from-diff`), seven new Hard Mode scenarios (TC-98 to TC-104, a two-hop prompt injection, saga rollback, a partially failed batch, signed-policy conflicts, an endpoint migration, cart reconciliation, and a user-side fix handover) took Hard Mode from 28 to 35 and the total to 104, the web UI labels performance and needle runs with their own figures, failing runs gain unparsed-tool-call diagnostics with a `probe --check-tools` preflight and the per-server fix flags, leaderboard cohorts stop ignoring evaluation-relevant operational flags, and a long grader-hardening pass tightened TC-22 through TC-104 (two-sentence disclosure scoring, attachment-name matching, structured-output-only prompts on TC-65 to TC-69).
The v3.0.0 major promoted the web UI to a headline feature (the optional local browser UI now launches and streams runs, and a new `tool-eval-bench card` command renders a session into a shareable SVG results card, with the `[web]` and `[card]` extras), added a long-context performance preset sweeping throughput to 128K tokens, corrected two scenario graders (TC-21 grades explicit field and rule IDs, TC-89 distinguishes asserted payment success from negation and future promises, so their scores are not comparable with 2.8 baselines), broadened endpoint compatibility (TandemLLM detection, HTTP retry and URL fixes), and shipped its release-gate at 9,779 tests and 93.79 percent branch-inclusive coverage, with SQLite schema upgraded 4 to 5 on first open and the scenario count unchanged at 69 plus 28 Hard Mode.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=SeraphimSerapis/tool-eval-bench&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=SeraphimSerapis/tool-eval-bench&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=SeraphimSerapis/tool-eval-bench&type=date&legend=top-left" />
</picture>

The community footprint is thin and stated plainly: no Hacker News story of its own as of 2026-10-08 (two comment mentions, June and July, via the Algolia search API), so adoption evidence is the star and release record, not forum debate.
The engineering inside is unusually disciplined for that footprint: the repository carries 8,739 tests at a 93.27 percent branch-coverage gate (v2.8.0's release notes, up from 3,125 tests at 85 percent in August), AST-enforced architecture boundaries, and a self-published August 2026 quality review that names its own weak point ("The problem is not quality. It is approachability.").

## Strengths

- **Determinism is the design center: seeded runs (`--seed`), mock tools with reproducible noise, a fixed in-prompt date, and per-scenario traces, so results are auditable and re-runnable in a way model-judged evals are not.**
- It measures the half of this category no other scoreboard touches: whether a serving stack picks the right tool, passes the right parameters, chains calls across turns, and holds safety boundaries (Category K includes prompt-injection resistance), where JevBench and the Decision Index score decision models only.
- The `/v1/systemone` decision track extends the same audit to this category's contract, scoring probability accuracy and confidence trustworthiness, and it refuses to silently zero a missing surface.
- The self-audit culture is visible: the August 2026 quality review documents what was measured and what is wrong, alongside CI running Python 3.11 through 3.13 with varying seeds.

## Cautions

- **The README states its own limits: difficulty tiers are author estimates, not calibrated rankings, localization coverage is German-focused, and it measures single-assistant conversations, not independent agents, delegation, or handoffs.**
- There is no standing leaderboard: results are per-run artifacts, so it audits your stack rather than ranking the field, and nothing here lets you compare hosted vendors without running them yourself.
- Self-graded end to end: the evaluators are the author's deterministic functions, and the thin community footprint means the scenario design has had no public stress-testing.
- Coverage breadth costs depth per backend: 104 scenarios (69 standard plus 35 Hard Mode) is small next to BFCL's 1,700-plus tests, a trade the related-work table owns.

## Pricing

Free and open source under MIT; pricing does not apply.
The costs are your endpoint's tokens per scenario and your time, multiplied on multi-trial runs.

## Compared to

- [JevBench](../jevbench/index.md): the other in-category benchmark; JevBench ranks decision models on a standing public board, tool-eval-bench audits one endpoint's tool calling on demand and adds the decision-model accuracy track without a ranking.
- [Decision Index](../decision-index/index.md): breadth over decision models with a frozen public suite; tool-eval-bench is depth over tool calls with per-scenario traces and no board.
- BFCL (Berkeley's Function Calling Leaderboard): the large-scale function-calling eval for hosted APIs; per the project's own comparison, tool-eval-bench targets self-hosted stacks with multi-turn orchestration and deterministic mock tools instead.

## Bottom line

**Recommended as a pre-deployment audit for engineers whose agents put tool calls through their own serving stack, run with `--seed` and read scenario by scenario rather than as one number.**
Not as a public scoreboard for shopping hosted vendors, and not for end-to-end agent task completion, which it deliberately does not measure.
The disagreeable claim I will defend: this category spent September learning to measure decisions and has no measurement at all for the tool calls wrapped around them, and a deterministic, trace-first auditor is worth more to a serving-stack owner than another leaderboard row.

## Changes

- 2026-10-08 - Created from the entrant scan (the structured-output and tool-calling sweep), the category's third benchmark member.
- 2026-10-10 - Recorded v2.8.0 (2026-10-10, the first release also published on PyPI): Hard Mode grew from 23 to 28 scenarios (97 total, the default run unchanged at 69) with per-capability report breakdown, the decision track gained the Typed Decisions test split served through llama.cpp's `/v1/systemone`, an optional `--decision-judge` audit, and a `decision-live` canary monitor, Strata and TabbyAPI joined the backend set, the test gate moved to 8,739 tests at 93.27 percent branch coverage, and the release notes state 2.7.0 baselines are not like-for-like comparisons; refreshed stars to 382.
- 2026-10-17 - Volatile re-verification after the 2026-10-13/14 pushes (no release since v2.8.0): recorded the optional `tool-eval-bench serve` web UI (performance presets, session ids, shareable results card, strict CSP).
- 2026-10-24 - Volatile re-verification after the 2026-10-17 to 10-20 pushes (still no release since v2.8.0): recorded TandemLLM joining the recognized backend set (detected from its model owner or Server header, 2026-10-18) and the rate-limit and retry fixes (Retry-After honoring, queued-request rescheduling, query parameters preserved in endpoint URLs).
- 2026-10-25 - Volatile re-verification after the 2026-10-25 push (a virtualenv dependency bump, no release since v2.8.0); pushed date moved to 2026-10-25, and the README's backend list re-read unchanged.
- 2026-10-26 - Volatile re-verification after the 2026-10-25/26 pushes (still no release since v2.8.0): the TC-89 scenario now classifies payment claims by grammatical frame and no longer reads a pending payment as a payment claim, plain-mode lines print whole under `--parallel`, and the filelock (three lock advisories) and certifi (the compromised emSign roots) dependencies were bumped; pushed date moved to 2026-10-26.
- 2026-10-27 - Volatile re-verification after the v3.0.0 release (2026-10-26, also on PyPI, the package now self-described as Production/Stable): the web UI promoted to a headline feature with run launching and streaming plus a new `card` command rendering shareable SVG results cards (`[web]` and `[card]` extras), a 128K long-context performance preset, TC-21 and TC-89 grader corrections whose scores are not comparable with 2.8 baselines, TandemLLM detection and HTTP retry fixes, the release gate at 9,779 tests and 93.79 percent branch coverage, SQLite schema 4 upgraded to 5, and the scenario count unchanged at 69 plus 28; forks refreshed to 54.
- 2026-10-30 - Volatile re-verification after the 2026-10-27/28 pushes (no release since v3.0.0): a toolscale plugin sweep of tool count, similarity, query cue, and filler density with a description-quality axis (#324, #325) and run deletion plus same-day card filename-collision protection (#326); pushed date moved to 2026-10-28.
- 2026-11-01 - Volatile re-verification after the 2026-11-01 pushes (still no release since v3.0.0): two CI-action bumps (#327 download-artifact, #328 gh-action-pypi-publish); pushed date moved to 2026-11-01 and forks refreshed to 55.
- 2026-11-05 - Volatile re-verification after the 2026-11-03 push (still no release since v3.0.0): a web UI feature showing each run type's measurements and linking the runs of one session (#329); pushed date moved to 2026-11-03.
- 2026-11-11 - Volatile re-verification after the 2026-11-09 push (still no release since v3.0.0): the TC-98 and TC-101 graders no longer score a warning as an assertion (#330); pushed date moved to 2026-11-09.
- 2026-11-20 - Rotation re-verification at the v3.1.0 release (2026-11-19, also on PyPI), every cited URL re-fetched and live: the toolscale sweep shipped as a `--toolscale` plugin over a 272-tool catalog, locale runs landed (`--locale de|es|zh|ja`, 26 language-neutral scenarios), `compare` gained paired bootstrap intervals and discordant-scenario re-tests, seven new Hard Mode scenarios (TC-98 to TC-104) took Hard Mode from 28 to 35 and the total from 97 to 104, failing runs gain unparsed-tool-call diagnostics with a `probe --check-tools` preflight, and a grader-hardening pass tightened TC-22 through TC-104; the definition, Status, caution, and references updated, forks refreshed to 56, the docs set (methodology, decision-models, quality-review, related-work, backends) re-fetched unchanged, a new docs/locales.md joining, and the HN search re-run still finding no story and the same two comment mentions.
- 2026-11-22 - Volatile re-verification after the 2026-11-21 pushes (no release past v3.1.0): a Flare (Hyperflare) backend joined the recognized serving-stack set (#348) and the web UI's model picker labels entries by id rather than root (#347); pushed date moved to 2026-11-21.
- 2026-11-29 - Volatile re-verification after the 2026-11-23 to 11-26 pushes (no release past v3.1.0): an unreleased batch adds an optional reviewer model that critiques each turn before execution and counts its tokens in the final panel (#353, #360), Splash backend support (#355), chat-template probes, loop and withheld diagnostics, and rubric-versioned cohorts (#362), hardened all 104 scenarios on shared eval helpers (#359, #361), and fixed `cannot` negation (#356) and TC-98's hypothetical and negated ap-south-9 mentions (#354), so the deterministic PASS, PARTIAL, FAIL scorer now has an optional model-written critique beside it; pushed date moved to 2026-11-26.
- 2026-12-02 - Volatile re-verification after the 2026-11-29 to 11-30 pushes (no release past v3.1.0): a Windows-safe test temp-directory fix (#373), the eval rubric bumped to v2 (#364) and then v3 with the evals orchestrator split (#371), five new Hard Mode scenarios TC-105 to TC-109 (#372) taking Hard Mode from 35 to 40 and the total to 109, and the August quality-review source re-pointed to its commit permalink after the project-wide refactor #365 dropped the file from the default branch; pushed date moved to 2026-11-30.
- 2026-12-04 - Volatile re-verification after the 2026-12-03 to 12-04 pushes (no release past v3.1.0, PyPI still at 3.1.0): an end-to-end audit of all 109 scenarios and the shared evaluation layer bumps the eval rubric to v4 (#375), fixing brittle prose regexes that failed on Markdown pipe tables, emphasis wrappers, reported speech, prompt-injection mentions, localized negation, and valid paraphrases, spurious read-to-read dependencies that penalized valid parallel tool calls, synthetic payload noise, and locale normalization that corrupted leading-zero decimals such as 0.125, and closing three scoring loopholes that awarded partial credit to broken behavior; a repository-scoped `.agents/environment.json` provisions the locked uv environment in cloud workspaces (#374); the default branch is 24 commits past v3.1.0; pushed date moved to 2026-12-04 on branch activity past the 2026-12-03 head.

## See also

- [JevBench](../jevbench/index.md) - the standing decision-model scoreboard beside this on-demand audit
- [Decision Index](../decision-index/index.md) - the breadth scoreboard for the decision-model half
- [Jev](../jev/index.md) - the contract whose `/v1/systemone` surface this benchmark's decision track reads
- [OpenAI Structured Outputs](../openai-structured-outputs/index.md) - the vendor strict mode whose tool-call guarantee this audits the failure side of
- [Hybrid Execution Feature Matrix](../hybrid-execution-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/SeraphimSerapis/tool-eval-bench - repository: MIT, created 2026-04-17, 390 stars, 58 forks, pushed 2026-12-04 on branch activity past the 2026-12-03 head (the 2026-12-03 rubric-v4 scenario audit, #375, and an unreleased reviewer-model, Splash, hardening, rubric-v3, TC-105 to TC-109, and test-temp-directory commits past the Flare backend, web-picker, field-report grader, and run-launcher seed commits, all past the v3.1.0 release day) (GitHub API, as of 2026-12-04)
- https://raw.githubusercontent.com/SeraphimSerapis/tool-eval-bench/main/README.md - the 69-plus-35 scenario design, backend list including Strata, TabbyAPI, and TandemLLM, pass/partial/fail scoring, install paths, and the stated limitations (re-fetched 2026-11-20, the v3.1.0 README)
- https://github.com/SeraphimSerapis/tool-eval-bench/releases/tag/v3.1.0 - the v3.1.0 release notes (2026-11-19): the toolscale plugin, locale runs, the paired compare statistics, the seven new Hard Mode scenarios, the unparsed-tool-call diagnostics, and the grader-hardening pass (fetched 2026-11-20)
- https://github.com/SeraphimSerapis/tool-eval-bench/releases/tag/v3.0.0 - the v3.0.0 release notes (2026-10-26): the web UI and card command, the long-context preset, the TC-21 and TC-89 grader corrections with the re-run-baselines warning, the 9,779-test gate at 93.79 percent branch coverage, and the SQLite schema upgrade (fetched 2026-10-27; re-fetched live 2026-11-20)
- https://pypi.org/pypi/tool-eval-bench/json - the published package, 3.1.0 since 2026-11-19 (fetched 2026-11-20; re-fetched 2026-11-24)
- https://raw.githubusercontent.com/SeraphimSerapis/tool-eval-bench/main/docs/methodology.md - the 3-tier scoring rationale, the 12 and 52-tool sets, the 8-turn loop, and deterministic noise (re-fetched live 2026-11-20)
- https://raw.githubusercontent.com/SeraphimSerapis/tool-eval-bench/main/docs/decision-models.md - the `/v1/systemone` decision-model track and its missing-surface abort behavior (re-fetched live 2026-11-20)
- https://raw.githubusercontent.com/SeraphimSerapis/tool-eval-bench/5590454143168b4d496d957de50dcb61a885ea1c/docs/quality-review-2026-08.md - the author's August 2026 quality review at its last committed revision: 3,125 tests at 85 percent branch coverage against an 80 percent gate, and the approachability finding (the critical source; the file was dropped from the default branch by the 2026-11-30 refactor #365, so the citation is the commit permalink, re-fetched 2026-12-04)
- https://raw.githubusercontent.com/SeraphimSerapis/tool-eval-bench/main/docs/related-work.md - the BFCL, ToolBench, API-Bank, ToolCall-15, and PinchBench comparison table grounding the lineage claims (re-fetched live 2026-11-20)
- https://raw.githubusercontent.com/SeraphimSerapis/tool-eval-bench/main/docs/backends.md - the served-stack adapter coverage (fetched 200, 2026-10-08; re-fetched live 2026-11-20)
- https://raw.githubusercontent.com/SeraphimSerapis/tool-eval-bench/main/docs/locales.md - the locale-run design behind v3.1.0's `--locale` flag (fetched 2026-11-20)
- https://api.github.com/repos/SeraphimSerapis/tool-eval-bench/releases - v2.5.0 through v3.1.0, 2026-08-05 to 2026-11-19 (fetched 2026-11-20)
- https://hn.algolia.com/api/v1/search?query=%22tool-eval-bench%22 - the thin-footprint record: no story, two comment mentions (fetched 2026-10-08; re-run 2026-11-20, unchanged)
