---
title: LiveBench
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, trackers-and-leaderboards, benchmarks, open-data, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who want an objective model score they can download and rerun themselves,
  and who need to know what changed when the site's benchmark jumped from rotated public questions to long-horizon agent work.
  Assumes you know what test-set contamination and a ground-truth-checked benchmark are.
---

LiveBench is a public LLM benchmark in two generations: the website fronts LiveBench 2.0, a long-horizon leaderboard that gives models end-to-end work (apps, research reports, bug fixes, documents) and grades what they hand back, while v1, the rotated-question benchmark that scores every answer against objective ground truth instead of an LLM judge, sits frozen in a folder of the same repository, which has carried 2.0's harness, sandbox image, graders, and example tasks since 2026-12-01.

**v1 is still this category's checkable number, with questions, model answers, and judgments all published; 2.0 now publishes the harness and graders that produce a score (Apache-2.0, since 2026-12-01) but keeps the scored tasks private, so a 2.0 leaderboard number still cannot be recomputed from outside.**

## What it is

A public LLM benchmark in two generations: v1 scores model answers against objective ground truth and publishes every question, answer, and judgment, while v2.0 gives models long-horizon work (apps, research reports, bug fixes, documents) and grades what they hand back, with the harness open and the scored task sets kept private to limit contamination.
It runs as a hosted leaderboard site with its code on GitHub and its v1 data published on Hugging Face.
The code is Apache-2.0 and the published results are CC BY 4.0.
It grew out of an ICLR 2025 paper by Colin White and collaborators including Yann LeCun, and it is run day to day by Abacus.AI engineers, with Abacus.AI as the site's sponsor.

## Status
**Active.**
Pushed 2026-12-16 (as of the 2027-01-01 API read).
47 open issues and pull requests as of 2027-01-01.
No versioned release; the 2.0 restructuring shipped as pull request #600 on 2026-12-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=LiveBench/LiveBench&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=LiveBench/LiveBench&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=LiveBench/LiveBench&type=date&legend=top-left" />
</picture>

## Strengths

- v1's objective ground-truth scoring avoids the judge biases the project itself documents (its changelog cites GPT-4-Turbo pass/fail judgments erroring on up to 46% of hard reasoning and math answers).
- v1's full transparency stands: questions, answers, and judgments are downloadable, and the whole run pipeline is public.
- 2.0 measures the deployed-stack work almost no one else in this category scores (fixes checked by hidden tests, documents rendered and checked, browser jobs checked against expected outcomes), with per-task score breakdowns published for every cell.

## Cautions

- The contamination-limiting premise can no longer be checked from outside on 2.0: its scored tasks are private by stated policy (the changelog: a public task is a contaminated task), so the v1 mechanism (rotate questions, publish everything) has no public counterpart, and v1's own question set has been frozen since 2026-01-08 and now for good.
- The authors themselves downgraded the claim, retitling the paper from Contamination-Free (v1, 2024) to Contamination-Limited (v2, 2025), and the November 2025 changelog entry says rotation only resolved saturation and contamination "to some extent".
- The site's operator is now also 2.0's declared sponsor (Abacus.AI, a commercial ML-platform vendor), so the benchmark functions still more directly as that company's research marketing.
- One run per suite at a single effort setting, with unmeasurable tasks scored 0 after one rerun rather than excluded, makes each cell a noisy single sample that punishes infrastructure faults as capability failures; the one disclosed exception (the Long Agentic, Research, and Design leader is shown at xhigh because its max-effort run scored lower) also makes the effort setting a per-model choice the methodology page discloses rather than a constant.
- The harness being public narrows the audit gap without closing it: the agent loop, tools, and graders can now be read and run against the example tasks and demo suite, but the scored task sets stay private, so a leaderboard score can be checked for method and not reproduced; v1's frozen README still carries the stale 2025-04-25 release note and the 150GB agentic-track warning.

## Pricing

Free: the repository, the v1 questions, the answers, the judgments, and the leaderboard are public, the 2.0 code is Apache-2.0 and the published results CC BY 4.0, and the team evaluates requested models at no charge.
2.0's board, methodology page, and per-suite data files are public too, with Abacus.AI named as sponsor and no reader-facing price.
No paid tier exists, so no price history applies.

## Compared to

- [Artificial Analysis](../artificial-analysis/index.md): the operator's private evals with closed question sets; v1 publishes everything it scores, and 2.0 sits between the two.
- [LLM Stats](../llm-stats/index.md): aggregates other benchmarks' published numbers; LiveBench generates its own evidence.
- [Margin Lab](../margin-lab/index.md): the other member grading deployed-stack work; Margin Lab watches a few stacks daily on a fixed subset, 2.0 boards 48 models across seven work suites (as of 2026-12-15).

## Bottom line

**Recommended for v1's auditable read (download every question, answer, and judgment and rerun the whole chain), and for 2.0 as a directional read on long-horizon agent work whose method you can now read but whose scores you cannot yet reproduce; not for preference, spend, or trend questions.**
My disagreeable claim: the interesting event in this note is still not any score but the openness trade, because the 2026-12-01 release opened the harness and kept the tasks shut, which makes 2.0 an instrument whose method anyone can audit and whose results no one can reproduce, the trade every commercial rival already made in less public form.

## Changes

- 2026-10-06 - Created.
- 2026-10-07 - Added the LiveBench/LiveBench star history chart to the Status section.
- 2026-10-16 - Rotation re-verification with every cited URL re-fetched live: the configuration train continued through 2026-10-15 (Muse Wonder, Step 5 Preview, MiMo-V2.6-Pro-Max, Gemma 4, Nemotron 3.5 Super VL, plus litellm streaming and Gemini continuation fixes), while the newest question release stayed 2026-01-08, stretching the frozen-set gap past nine months.
- 2026-10-28 - Rotation re-verification with every cited URL re-fetched live: nothing has moved since the 2026-10-18 push (no new commits, the config gate idle), the newest question release still 2026-01-08 with the frozen-set gap approaching ten months, the README's stale-release note and 150GB agentic warning unchanged, and the launch thread still the whole HN footprint at 6 points and 0 comments.
- 2026-11-08 - Rotation re-verification caught what the 2026-10-28 pass (reading only an empty client shell) missed: livebench.ai rebranded to LiveBench 2.0 between the 2026-10-13 and 2026-10-23 Wayback captures, a long-horizon benchmark over seven suites (five agentic) sponsored by Abacus.AI, with 32 models in its newest published table (2026-10-25), one run per model per suite, and unmeasurable tasks scoring 0 after one rerun; the repository documents v1 only (no commits since 2026-10-18, newest question release still 2026-01-08), an HN search for "LiveBench 2.0" returns zero stories, and the note reframed around the v1/2.0 split.
- 2026-11-29 - Rotation re-verification with every cited URL re-fetched live: the 2.0 board moved to a 2026-11-06 snapshot (41 models, up from 32; Claude Fable 5.2 now leads Long Agentic, Research, and Design, GPT-6.2 Astra Coding, Gemini 4 Neon Browser, Gemini 4 Argon Reasoning, Gemini 4 Carbon Data Analysis) that the rebuilt application bundle names beside the 2026-10-14 and 2026-10-25 snapshots, the snapshot folders carrying a cost CSV this note had not recorded; the cited bundle address now returns 404 and was replaced by the rebuilt one, whose methodology text is unchanged; the repository still shows no commits after 2026-10-18 and the newest question release stays 2026-01-08, and the HN searches are unchanged (the launch thread at 6 points, zero stories for "LiveBench 2.0").
- 2026-12-02 - Volatile re-verification after the repository's 2026-12-01 and 12-02 pushes, with every cited URL re-fetched: PR #600 put LiveBench 2.0 at the repository root (the harness, the sandbox image, the graders, one example task per category, and a demo suite, with the scored task sets private as stated policy), froze v1 in v1/ and at the tag v1-final, replaced the LICENSE with plain Apache-2.0 (the FastChat credit moved to NOTICE), and licensed the published results CC BY 4.0; the changelog gained a 2026-12-01 entry promising to list score-moving changes, PR #603 added Amazon Bedrock authentication on 12-02, the open-issue count fell from 197 to 12 (159 issues closed), the dead bundle address was replaced with the rebuilt one (main.539d14c6.js, the same three snapshots, newest still 2026-11-06 with 42 ranked models), and the note reframed around the harness being public while the tasks stay private; the HN searches are unchanged (zero stories for "LiveBench 2.0" as of 2026-12-02).
- 2026-12-03 - Bundle re-citation after the site rebuilt again: the shell now loads main.2fb667bf.js and the cited 2026-12-02 build returns 404, so the bundle line here and in the matrix was replaced; the rebuilt bundle still names the three snapshots (20261014, 20261025, 20261106) and the v1-for-cost-data note, but its methodology's Effort entry carries an exception this note had not recorded (Claude Fable 5.2 is shown at xhigh because its max-effort run scored lower overall, 84.2 at max against 84.9, after Anthropic flagged a possible effort cap at max), now stated in the methodology, Status, and caution sections; the 2026-11-06 table grew to 43 ranked models (42 on 2026-12-02) with every per-suite leader unchanged, and the repository is unmoved (pushed 2026-12-02).
- 2026-12-05 - Bundle re-citation after the site rebuilt again: the shell now loads main.c4466d1c.js and the cited 2026-12-03 build returns 404, so the bundle line here and in the matrix was replaced; the rebuilt bundle carries the same three snapshots, the v1-for-cost-data note, the Abacus.AI sponsorship paired with the results license, and the Effort exception with Anthropic's flag (now also a per-model note on Claude Fable 5.2); the 2026-11-06 table grew to 45 ranked models (43 on 2026-12-03) with every per-suite leader unchanged, and the repository moved again on 12-03 and 12-04 with example model configurations for GLM-5.4, MiniMax-M4, and Qwen4 35B A3B (PRs #605 and #606) and a litellm-independent Bedrock test (PR #607), leaving 13 open issues and pull requests (9 issues by the search API).
- 2026-12-09 - Bundle re-citation after the site rebuilt again: the shell now loads main.e53534c2.js and the cited 2026-12-05 build (main.c4466d1c.js) returns 404, so the bundle line here and in the matrix was replaced; the rebuilt bundle carries the same three snapshots, the same v1-for-cost-data note and Abacus.AI footer, and the same methodology with the Fable 5.2 effort exception (fetched 200, 2026-12-09).
- 2026-12-10 - Bundle re-citation after the site rebuilt again: the shell now loads main.971fc673.js and the cited 2026-12-09 build (main.e53534c2.js) returns 404, so the bundle line here and in the matrix was replaced; the rebuilt bundle carries the same three snapshots, the same v1-for-cost-data note and Abacus.AI footer, and the same methodology with the Fable 5.2 effort exception (fetched 200, 2026-12-10); the 2026-11-06 table grew to 46 ranked models (45 on 2026-12-05) with every per-suite leader unchanged, and the repository moved again on 12-10 with the harness sync (PR #610), the sandbox-isolation fix whose commit cites GHSA-phf8-425f-7p9c (PR #611), and the fixture-image fix (PR #612), leaving 15 open issues and pull requests (11 issues by the search API).
- 2026-12-12 - Bundle re-citation after the site rebuilt again: the shell now loads main.cc7b26fc.js and the cited 2026-12-10 build (main.971fc673.js) returns 404, so the bundle line here and in the matrix was replaced; the rebuilt bundle carries the same three snapshots, the same v1-for-cost-data note and Abacus.AI footer, and the same methodology with the Fable 5.2 effort exception and the 0-100 task-scale sentence (fetched 200, 2026-12-12).
- 2026-12-15 - Rotation re-verification with every cited URL re-fetched live: the site rebuilt its bundle again, so the shell loads main.e1431949.js and the cited 2026-12-12 build returns 404, and the bundle line here and in the matrix was replaced with the same three snapshots, v1-for-cost-data note, Abacus.AI footer, and methodology text carried unchanged; the 2026-11-06 board grew to 48 ranked models (46 on 2026-12-10) with the Browser lead moving from Gemini 4 Neon (95.6) to GPT-6.3 Astra (96.6) and every other per-suite leader unchanged, Research still tied at 94.5; the repository shows no commits after its 2026-12-10 batch with 16 open issues and pull requests.
- 2026-12-17 - Bundle re-citation after the site rebuilt again: the shell now loads main.66801f8e.js and the cited 2026-12-15 build (main.e1431949.js) returns 404, so the bundle line here and in the matrix was replaced; the rebuilt bundle carries the same three snapshots, the same v1-for-cost-data note and Abacus.AI footer, and the same methodology with the Fable 5.2 effort exception and the 0-100 task-scale sentence (fetched 200, 2026-12-17); the 2026-11-06 board still holds 48 ranked models (table.csv re-fetched 200, 48 rows, every per-suite leader unchanged), and the repository moved again on 2026-12-16 with the server-side context-editing cut measuring the request as sent (PR #615) and the GPT-6.3 Astra and DeepSeek V4.1 Flash 1214 example configurations (PR #616), leaving 16 open issues and pull requests (11 issues and 5 pull requests by the search API).
- 2026-12-18 - Bundle re-citation after the site rebuilt again: the shell now loads main.384a6c5b.js and the cited 2026-12-17 build (main.66801f8e.js) returns 404, so the bundle line here and in the matrix was replaced; the rebuilt bundle carries the same three snapshots, the same v1-for-cost-data note and Abacus.AI footer paired with the results license, and the same methodology with the Fable 5.2 effort exception and its single-run and unmeasured-task rules (an unmeasured task scores 0 after one rerun and never leaves the mean) (fetched 200, 2026-12-18); the 2026-11-06 board still holds 48 ranked models (table.csv re-fetched 200, 48 rows, every per-suite leader unchanged).
- 2026-12-19 - Bundle re-citation after the site rebuilt again: the shell now loads main.40fb2f5f.js and the cited 2026-12-18 build (main.384a6c5b.js) returns 404, so the bundle line here and in the matrix was replaced; the rebuilt bundle carries the same three snapshots, the same v1-for-cost-data note and Abacus.AI footer paired with the results license, and the same methodology with the Fable 5.2 effort exception and its single-run and unmeasured-task rules (an unmeasured task scores 0 after one rerun and never leaves the mean) (fetched 200, 2026-12-19); the 2026-11-06 board still holds 48 ranked models (table.csv re-fetched 200, 48 rows, every per-suite leader unchanged).
- 2026-12-22 - Bundle re-citation after the site rebuilt again: the shell now loads main.b846557d.js and the cited 2026-12-19 build (main.40fb2f5f.js) returns 404, so the bundle line here and in the matrix was replaced; the rebuilt bundle carries the same three snapshots, the same v1-for-cost-data note and Abacus.AI footer paired with the results license, and the same methodology with the Fable 5.2 effort exception and its single-run and unmeasured-task rules (an unmeasured task scores 0 after one rerun and never leaves the mean) (fetched 200, 2026-12-22); the 2026-11-06 board still holds 48 ranked models (table.csv re-fetched 200, 48 rows, every per-suite leader unchanged).
- 2026-12-23 - Bundle re-citation after the site rebuilt again: the shell now loads main.0fbe8384.js and the cited 2026-12-22 build (main.b846557d.js) returns 404, so the bundle line here and in the matrix was replaced; the rebuilt bundle carries the same three snapshots, the same v1-for-cost-data note and Abacus.AI footer paired with the results license, and the same methodology with the Fable 5.2 effort exception and its single-run and unmeasured-task rules (each cell the mean task score for the suite, 0-100, from a single run; a task the run could not measure scores 0 after one rerun and never leaves the mean) (fetched 200, 2026-12-23)
- 2026-12-30 - Rotation re-verification with every cited URL re-fetched (the Wayback snapshot host answered 429 on the day's solo tries, so the two capture claims stand on their 2026-12-15 reads): the shell now loads main.588c6e20.js and the cited 2026-12-23 build (main.0fbe8384.js) returns 404, so the bundle line here and in the matrix was replaced; the rebuilt bundle carries the same three snapshots, the same v1-for-cost-data note and Abacus.AI footer paired with the results license, and the same methodology with the Fable 5.2 effort exception and its single-run and unmeasured-task rules (each cell the mean task score for the suite, 0-100, from a single run; a task the run could not measure scores 0 after one rerun and never leaves the mean) (fetched 200, 2026-12-30); the 2026-11-06 board still holds 48 ranked models (table.csv re-fetched 200, 48 rows, every per-suite leader unchanged); the repository shows no commits after its 2026-12-16 batch, the changelog's newest entry moved to 2026-12-16 (the server-side context editing change), and open issues and pull requests rose from 16 to 46.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the methodology walkthrough, the suite enumeration, and the rebrand and repository-restructuring history; the references that grounded only that removed content went with it, and the facts are unchanged.

## See also

- [Artificial Analysis](../artificial-analysis/index.md) - the closed-evals counterpart to a fully published benchmark
- [LLM Stats](../llm-stats/index.md) - the aggregator that consumes benchmark outputs like LiveBench's
- [AI Release Tracker](../ai-release-tracker/index.md) - the release stream that dates every model on the leaderboard
- [Trackers and Leaderboards Feature Matrix](../trackers-and-leaderboards-feature-matrix/index.md) - the category comparison this note joins
- [Model Selection for Coding Tasks](../../model-selection-for-coding-tasks/index.md) - where benchmark scores land when a model choice gets made

## References

- https://api.github.com/repos/LiveBench/LiveBench - repository state: 1,342 stars as of 2026-10-11, pushed 2026-12-16, license Apache-2.0, 47 open issues and pull requests (re-fetched 200, 2027-01-01)
- https://raw.githubusercontent.com/LiveBench/LiveBench/main/README.md - the 2.0 README: harness, sandbox image, graders, example tasks, the private scored task sets, v1 frozen in v1/ and at v1-final, and the Apache-2.0 and CC BY 4.0 terms (re-fetched 200, 2026-12-30)
- https://raw.githubusercontent.com/LiveBench/LiveBench/main/changelog.md - v1 release history through the 2026-01-08 question set, the 2026-12-01 LiveBench 2.0 entry, and the 46% GPT-4-Turbo judge-error figure (re-fetched 200, 2026-12-30, newest entry 2026-12-16)
- https://arxiv.org/abs/2406.19314 - the paper: ICLR 2025 Spotlight, the 18-author list including LeCun, and the Contamination-Free to Contamination-Limited title change (re-fetched 200, 2026-12-30)
- https://livebench.ai/ - the 2.0 leaderboard surface, switched generations between the 2026-10-13 and 2026-10-23 Wayback captures (re-fetched 200, 2027-01-01)
- https://livebench.ai/static/js/main.588c6e20.js - the 2.0 application bundle: the seven-suite methodology text, the Effort exception for Claude Fable 5.2, the "sponsored by Abacus.AI" footer paired with "results licensed", the v1-for-cost-data note, and the three snapshot names (fetched 200, 2026-12-30)
- https://livebench.ai/data/20261106/table.csv - the newest published 2.0 board: 48 rows with every per-suite leader unchanged (re-fetched 200, 2027-01-01)
- https://livebench.ai/data/20261106/categories.json - the seven suites and their overall weights (Long Agentic 2.0, Coding 1.5, Design 1.5) (re-fetched 200, 2026-12-30)
- https://livebench.ai/data/20261106/breakdown.json - per-suite task parts for the 2026-11-06 board (re-fetched 200, 2026-12-30)
- https://api.github.com/repos/LiveBench/LiveBench/pulls/600 - the 2026-12-01 release pull request: 2.0 at the root, v1 frozen in v1/ and at v1-final, the plain Apache-2.0 LICENSE with the FastChat credit in NOTICE, and the scored task sets kept private (re-fetched 200, 2026-12-30, still merged)
- https://raw.githubusercontent.com/LiveBench/LiveBench/main/v1/README.md - the frozen v1 README: the frozen notice, the stale 2025-04-25 release note, and the 150GB agentic warning (re-fetched 200, 2026-12-30)
- https://raw.githubusercontent.com/LiveBench/LiveBench/main/LICENSE - the plain Apache License 2.0 text under the name "LiveBench open harness" (re-fetched 200, 2026-12-30)
