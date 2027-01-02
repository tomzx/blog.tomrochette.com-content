---
title: ReviewBench
created: 2026-10-07
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, benchmark, evaluation, code-review, ai-review-agents, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers choosing among AI code-review agents who want to know what the public numbers can and cannot tell them.
  Assumes you know what precision, recall, and an LLM-as-judge are.
---

ReviewBench is GitHub's open offline benchmark for AI code review agents: 219 pull requests sampled from the public GitHub corpus, a multi-source golden set, a published rubric graded by Claude Sonnet 5, and a public leaderboard at review-bench.ai.

**ReviewBench is the first code-review benchmark built by the company that sells the leading reviewer, so its value rests entirely on the parts it publishes (the dataset, the rubric, the judge, the self-serve runner) and the part it keeps, a maintainer approval gate before any score goes public, is where a reader has to watch hardest.**

## What it is

A research preview built by GitHub with Microsoft and announced on 2026-10-05, with the corpus, methodology, judge prompt, and runner in an MIT-licensed repository.
The benchmark sampled 219 public pull requests from 187 open source licensed repositories across 19 languages, choosing them to match the language and repository-size distribution of 103.9 million GitHub pull requests while weighting PR size toward the reviewable middle.
Ground truth comes from human review comments, issues inferred from author follow-up commits, deterministic analysis tools, and multiple frontier LLMs, deduplicated and validated under one rubric, with Claude Sonnet 5 as the grader and a separate matcher deciding whether a candidate finding corresponds to a golden one.
Six metrics score each system: grounded precision, recall, and F1 against the golden set, and augmented versions that also judge unmatched findings, with grounded recall as the headline cross-system comparison and an adjustable Fβ weight for precision-versus-recall preferences.
Submission is self-serve: sign in with GitHub, register a container image and your own model key, iterate on a 25-PR test set, then run the full 219 three times under the same judge as every other entry.

## Status

**Active.**
Pushed 2026-12-29 on a repository-level side-branch push, with the default branch last moving 2026-12-28.
6 open issues as of 2026-10-26, with PRs still landing (the Qodo onboarding merge, PR 143, 2026-12-28).
No releases.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=review-bench/ReviewBench&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=review-bench/ReviewBench&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=review-bench/ReviewBench&type=date&legend=top-left" />
</picture>

## Strengths

- Everything needed to reproduce or contest a score is public: the corpus and golden findings, repository mirrors, the rubric, the judge prompt and model configuration, the matcher, and the agent contract.
- The golden set does not depend on any one producer's blind spots, and the augmented metrics give credit for valid findings its creators did not anticipate.
- The Fβ knob plus severity and category slicing let a team re-rank the leaderboard by its own review preference instead of accepting one number.
- GitHub's own usage is a disclosed internal engine: the team states it gates Copilot code review changes on ReviewBench before A/B tests, which is a concrete claim that the offline signal tracks production.

## Cautions

- **The publication gate cuts against the leaderboard's meaning: submissions stay private until a maintainer approves them, and scores publish only if they beat the agent's current leaderboard score (or on first entry), so the public board can only ratchet upward and losing runs stay invisible.**
- GitHub's team generated the initial commercial entries itself by running the publicly available products, the vendors neither conducted nor verified those runs, and the test dates differ (Copilot on 2026-10-01, Greptile and Cubic back in June, per The New Stack).
- 219 PRs is a small corpus, the augmented-recall denominator moves with each agent's own discoveries and is explicitly not cross-comparable, and the judge is a frontier model whose biases the rubric mitigates but does not remove.
- Adoption is early: 52 repository stars as of 2026-10-13 and five third-party reviewers onboarded in the first week, but no independent replication of the leaderboard numbers has published yet.
- The offline-evaluation guide discloses that review threads are part of the answer key and reachable, so any score from a reviewer with GitHub access or hosted connectors needs a leakage check before it means anything.

## Pricing

Free to read and free to submit; GitHub provides the judge, and your cost is your own reviewer's model tokens.
The benchmark datasets are MIT-licensed.

## Compared to

- [FrontierHarness Eval](../frontierharness-eval/index.md): the same vendor-runs-the-benchmark structure one object up, scoring coding-agent harnesses instead of reviewers, with its publisher selling agent infrastructure rather than the top entry itself.
- [HarnessTax](../harnesstax/index.md): the academic counterpart with no product to sell; choose it as the conflict-free cross-examination, ReviewBench for the living leaderboard and self-serve path.
- [Jevals](../jevals/index.md): typed decision-model judges for production traces in your own loop; ReviewBench scores reviewer systems offline, before you have picked one.

## Bottom line

**Recommended for teams comparing AI code reviewers who want a reproducible, fully inspectable yardstick and will read the methodology caveats with the leaderboard.**
Not for CI gating, and not as an unbiased tiebreaker while the publisher runs the leaderboard and its publication gate still controls what the public board may show, with its own reviewer now sitting in the top six behind independent entries.

## Changes

- 2026-10-07 - Created from the daily-refresh entrant resolution, profiling GitHub's open code-review benchmark with the publication-gate and vendor-conflict cautions.
- 2026-10-09 - Recorded the first five third-party reviewer onboardings through the self-service portal (2026-10-07 and 2026-10-08) and refreshed repository counts.
- 2026-10-11 - Recorded the offline-evaluation path (try-agent.sh plus the judging CLI, documented 2026-10-10), the answer-leakage disclosure in its guide, and refreshed repository counts.
- 2026-10-16 - Recorded four more third-party onboardings (block/review and Laude RevEngine Prime on 2026-10-13, intent-review-agent on 2026-10-14, diffox on 2026-10-15, nine total), the golden-set-composition disclosure (2026-10-13), and the per-PR-timeout documentation.
- 2026-10-17 - Recorded the emirtuncer-claude and diffox-ultra onboardings (both 2026-10-16, eleven total) and the Harbor runner path (PR 51, 2026-10-17): the frozen public dataset with a separate Claude Opus 5 verifier.
- 2026-10-19 - Corrected the onboarding count from eleven to thirteen: Klaussy and Sourceant (PRs 75 and 67, both merged 2026-10-12) had been missed by the earlier passes; refreshed the activity line.
- 2026-10-21 - Recorded three more onboardings (opswiki, alma-reviewer, and OhMyBug, all merged 2026-10-19, sixteen total) and the `--exclude-producer` leave-producer-out judging flag (2026-10-20); refreshed the activity line.
- 2026-10-23 - Recorded the TraceHound onboarding (merged 2026-10-22, seventeen total) and refreshed the activity line.
- 2026-10-25 - Recorded the Laude RevEngine Prime rename to Laude RevEngine (PR 98, merged 2026-10-24); the onboarding count stands at seventeen.
- 2026-10-26 - Recorded the Fletcher onboarding (PR 99, merged 2026-10-26, eighteen total) and refreshed the activity line; also corrected the star-history chart light-source markup (the light source carried the dark-theme parameter; it now points at the default chart).
- 2026-10-28 - Recorded the OCR and diffox spark onboardings (PRs 100 and 101, both merged 2026-10-27, twenty total) and refreshed the activity line.
- 2026-11-05 - Recorded the leaderboard-configuration disclosure merge (PR 109, 2026-11-04, which says which configurations the leaderboard shows) and refreshed the activity line; no new onboardings since the twentieth.
- 2026-11-08 - Recorded the aka-code-reviewer and Zeroshot Code Review onboardings (PRs 103 and 106, both merged 2026-11-06, twenty-two total), which the running twenty count had missed; no further merged pull requests re-verified this run.
- 2026-11-13 - Recorded the twenty-third onboarding (ncoder-sonnet-5-5, PR 113, 2026-11-12) and the leaderboard-configuration picker merge (PR 112, 2026-11-12), and refreshed the activity line.
- 2026-11-14 - Recorded the twenty-fourth onboarding (Open Code Review, PR 110, merged 2026-11-14) and refreshed the activity line.
- 2026-11-18 - Recorded the Open Code Review registration's removal (PR 115, merged 2026-11-16, leaving twenty-three registrations standing) and the golden-set cull (PR 107, merged 2026-11-16: 83 same-file duplicate golden findings across 47 corpus PRs removed under the existing deduplication policy, 58 of them true positives and 25 false), and refreshed the activity line.
- 2026-11-20 - Refreshed the activity line: the default branch moved 2026-11-19 with a judge-side robustness fix that reads JavaScript-style escapes in judge JSON answers (PR 117); no new merged pull requests or onboardings after it.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched and live (announcement, repository, README, offline-eval guide, the Harbor-path merge, the closed-PR list with no merge after PR 117, the 4-point zero-comment HN thread, and The New Stack critical read), and the live leaderboard's shift recorded: the page now returns a full ranked table topped by third-party OhMyBug at 83.0 grounded F1 (run dated 2026-10-25) with GitHub's Copilot entries at #4 and #6, replacing the client-rendered-shell reading and the inaugural-board framing in the Bottom line.
- 2026-11-24 - Recorded the 2026-11-23 documentation merges (PR 120, the leaderboard's default view ranks by grounded F1 on high-severity findings, matching the site; PR 121, one credentials form per configuration, the edit-or-new-build path for a new image, and no configuration count on a row) and re-confirmed the live board unchanged as of 2026-11-24 (OhMyBug 83.0 grounded F1 on top, intent-review-agent 82.2, Copilot at #4 and #6); no new onboarding, the Rectifier registration (PR 114) closed unmerged.
- 2026-12-01 - Refreshed the activity line: pushed moved to 2026-11-29 on a side-branch push with the default branch unchanged since 2026-11-23.
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched and live (announcement, repository, README, offline-eval guide, the Harbor-path merge, the closed-PR list with no merge after PR 121, the 4-point zero-comment HN thread, and The New Stack critical read, which 403s to scripted fetches and was read through a second fetcher), the live board re-confirmed unchanged (OhMyBug 83.0 grounded F1 on top, intent-review-agent 82.2, Copilot at #4 and #6), seven onboarding pull requests queued unmerged since 2026-11-23 beside the maintainer-review PR 132, and the activity line refreshed: pushed moved to 2026-12-01 on a side-branch push.
- 2026-12-09 - Refreshed the activity line: pushed moved to 2026-12-08 with the default branch's 26 golden findings relabelled that had been judged against a later diff (PR 135, committed 2026-12-07).
- 2026-12-11 - Recorded the Aethel and Rectifier by Imbik onboarding merges (2026-12-09, PRs 126 and 116), lifting the board to twenty-six onboarded reviewers and twenty-five standing registrations.
- 2026-12-12 - Recorded the CheckVibe, MegaLens.ai, Laborant, and Aira onboarding merges (2026-12-12, PRs 137, 136, 130, and 124), lifting the board to thirty onboarded reviewers and twenty-nine standing registrations, with four of the queued onboarding pull requests still unmerged.
- 2026-12-16 - Completed the 12-15 activity refresh the entrant-queue paragraph had missed: OpenQodex merged (PR 129), leaving Amp Review, cr-agent-bench, and Super Review unmerged.
- 2026-12-19 - Recorded the board's pause: the README and guides now note final runs are paused until ReviewBench 1.0 (PR 148), PR 132's maintainer-review rule for upstream-synced files merged, and lox-reviewbot onboarded (PR 144), lifting the count to thirty-three onboarded and thirty-two standing registrations.
- 2026-12-20 - Recorded the Review Maximus onboarding (PR 139, 2026-12-19, lifting the count to thirty-four onboarded and thirty-three standing registrations) and the lox-reviewbot-to-Quince leaderboard rename (PR 149, 2026-12-20); the live board re-confirmed unchanged (OhMyBug 83.0 grounded F1 on top).
- 2026-12-27 - Refreshed the activity line: pushed moved to 2026-12-26 as a repository-level side-branch push, the default branch still at the 2026-12-20 Quince rename.
- 2026-12-29 - Recorded the Qodo onboarding: the qodo-merge vendor itself self-submitted through review-bench.ai and merged 2026-12-28 (PR 143, a public pinned image, its own model API endpoint, and a 3,600-second per-PR timeout), lifting the count to thirty-five onboarded and thirty-four standing registrations; the activity line moved to the 2026-12-29 repository-level side-branch push.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the no-release fact per the owner Status ruling, removing the star figure, the onboarding and leaderboard narratives, and the validation prose, keeping the star-history chart, and trimmed the References to match.

## See also

- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [FrontierHarness Eval](../frontierharness-eval/index.md) - the vendor-run benchmark precedent for harnesses
- [HarnessTax](../harnesstax/index.md) - the academic, conflict-free counterweight
- [Code Review Feature Matrix](../../code-review/code-review-feature-matrix/index.md) - the reviewer products this benchmark scores

## References

- https://github.blog/ai-and-ml/github-copilot/reviewbench-an-open-benchmark-for-ai-code-review - the announcement: corpus, golden set, judge, metrics, submission flow, and the publication gate
- https://github.com/review-bench/ReviewBench - the repository: corpus, mirrors, agent contract, methodology, MIT license
- https://raw.githubusercontent.com/review-bench/ReviewBench/main/README.md - corpus composition, test-set tables, mirrors, and the self-serve surface
- https://api.github.com/repos/review-bench/ReviewBench - issues, creation and push dates (as of 2026-10-13)
- https://raw.githubusercontent.com/review-bench/ReviewBench/main/docs/OFFLINE_EVAL.md - the offline-evaluation guide and its answer-leakage limits section
- https://github.com/review-bench/ReviewBench/pull/51 - the Harbor runner merge: the frozen public dataset, the separate Claude Opus 5 verifier, and the no-Copilot-adapter note
- https://api.github.com/repos/review-bench/ReviewBench/pulls?state=closed&per_page=100 - the merged pull-request list grounding the PR evidence in Status (as of 2026-10-28)
- https://review-bench.ai/ - the leaderboard site: the full ranked table to fetchers, OhMyBug 83.0 grounded F1 on top (as of 2026-11-21)
- https://thenewstack.io/github-reviewbench-code-review - the critical read: GitHub pre-ran the rival entries, test dates differ, and Copilot's 40.1 grounded F1 leads
