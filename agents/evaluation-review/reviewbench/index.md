---
title: ReviewBench
created: 2026-10-07
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, benchmark, evaluation, code-review, ai-review-agents]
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

A research preview launched 2026-10-05: the repository (review-bench/ReviewBench) was created 2026-09-04 and sits at 52 stars as of 2026-10-13 and 6 open issues as of 2026-10-26, last pushed 2026-12-29 (a repository-level side-branch push; the default branch last moved 2026-12-28 with the Qodo onboarding merge, PR 143, after 2026-12-20 with the lox-reviewbot-to-Quince leaderboard rename, PR 149, after 2026-12-19 with the Review Maximus onboarding merge, PR 139, after 2026-12-18 with lox-reviewbot's onboarding merge, PR 144, the maintainer-review requirement for files synced from upstream merged, PR 132, and the README and guides noting final runs are paused until ReviewBench 1.0, PR 148, after 2026-12-15 with the cr-review onboarding merge, PR 141, and the OpenQodex onboarding merge, PR 129, after 2026-12-12 with four onboarding merges: CheckVibe, PR 137, MegaLens.ai, PR 136, Laborant, PR 130, and Aira, PR 124, after 2026-12-09 with the Aethel and Rectifier by Imbik onboarding merges, PRs 126 and 116, after 2026-12-07 with 26 golden findings relabelled that had been judged against a later diff, PR 135, after the 2026-12-01 side-branch push), with the 2026-11-23 documentation corrections (PR 120, saying the leaderboard's default view ranks by grounded F1 on high-severity findings, and PR 121, a credentials form per configuration and the edit-or-new-build path for a new image) after the 2026-11-19 judge-side robustness fix that reads JavaScript-style escapes in judge JSON answers (PR 117), after the 2026-11-16 culls (the Open Code Review registration removed again, PR 115, and 83 same-file duplicate golden findings across 47 corpus PRs culled under the existing deduplication policy, PR 107), which followed the twenty-fourth reviewer onboarding (Open Code Review, PR 110) and the twenty-third (ncoder-sonnet-5-5, PR 113) plus the merge saying submitters can pick which configurations the leaderboard shows (PR 112) on 2026-11-12.
The first independent entrants arrived through the self-service portal in the benchmark's first week: five third-party reviewers (Hermes Reviewer on 2026-10-07, then HeyDeer, mesrai, pr-review-agent, and DeepSeek Harness Reviewer on 2026-10-08) merged onboarding registrations, and eighteen more followed (Klaussy and Sourceant on 2026-10-12, block/review and Laude RevEngine on 2026-10-13, intent-review-agent on 2026-10-14, diffox on 2026-10-15, emirtuncer-claude and diffox ultra on 2026-10-16, and opswiki, alma-reviewer, and OhMyBug on 2026-10-19, TraceHound on 2026-10-22, Fletcher on 2026-10-26, OCR and diffox spark on 2026-10-27, and aka-code-reviewer and Zeroshot Code Review on 2026-11-06, and ncoder-sonnet-5-5 on 2026-11-12, and Open Code Review on 2026-11-14, whose registration was then removed on 2026-11-16, and Aethel and Rectifier by Imbik onboarding on 2026-12-09, and OpenQodex and cr-review on 2026-12-15, and Qodo (the qodo-merge vendor itself, self-submitted through review-bench.ai) on 2026-12-28), so thirty-five have onboarded in total and thirty-four registrations stand (Qodo joining 2026-12-28, Review Maximus joining 2026-12-19, then lox-reviewbot joining 2026-12-18 and renamed to Quince on the leaderboard on 2026-12-20), and the submission pipeline works well beyond GitHub's own pre-ran entries, with third-party scores now published on the board (OhMyBug tops it and intent-review-agent holds #2 and #3 as of 2026-11-21), though none had published as of 2026-10-11.
On 2026-10-17 the benchmark also gained a Harbor path: the 219 pull requests ship as a frozen, content-addressed Harbor dataset (review-bench/reviewbench-public@v1) with a separate verifier reusing the same matcher, classifier, and scoring under Claude Opus 5 as judge, runnable through the reviewbench-harbor runtime with no checkout of this repository and, per the merge, no Copilot adapter in the public package.
The repository documented an offline evaluation path on 2026-10-10: run the reviewer image with try-agent.sh, then judge the findings locally, no registration required, and a 2026-10-13 commit additionally discloses the golden set's composition by producer while registration now documents its per-PR timeout (default 1,800 seconds).
A 2026-10-20 merge turned that producer disclosure into a scoring control: an `--exclude-producer` flag judges leave-producer-out runs against the golden set.
Its guide discloses the answer-leakage test behind the container boundary: golden findings come partly from public review threads, one test reviewer fetched them through the unauthenticated GitHub API, and a Codex reviewer restricted to its model host still read upstream review comments through the hosted GitHub connector on about half the pull requests, a path an egress allowlist cannot block.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=review-bench/ReviewBench&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=review-bench/ReviewBench&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=review-bench/ReviewBench&type=date&legend=top-left" />
</picture>

Validation is the strongest published number: senior engineers who did not build the dataset re-labeled every ground-truth finding and agreed with it 96.6 percent of the time, with 47 findings manually corrected, and GitHub reports the benchmark's offline movement has anticipated production A/B directions for Copilot code review (the lite-tier ensemble experiment: addressed rate up 8.0 percent, recall up 13.6 percent, cost per review down 8.0 percent).
**The inaugural leaderboard's top entry was GitHub's own Copilot code review at 40.1 grounded F1 in its Balanced configuration as of 2026-10-06, and the Hacker News footprint is a 4-point, zero-comment thread from launch day, so the benchmark's reach so far is press and vendor channels, not community debate.**
The live leaderboard page, a client-rendered shell to fetchers at every earlier check, returned a full ranked table on 2026-11-21: third-party OhMyBug tops it at 83.0 grounded F1 (92.0 precision, 75.6 recall, run dated 2026-10-25), intent-review-agent sits second at 82.2, and GitHub's own Copilot entries have slipped to #4 (Max, 75.7) and #6 (Balanced, 72.7), so the publisher's reviewer no longer holds the top it launched with.
The table held on 2026-11-24 and again on 2026-12-03, and the page's caption states what the default view ranks: AI code review agents on high-severity issues, by grounded F1, the ranking the methodology file was corrected to describe on 2026-11-23 (PR 120).
The board's scale sits far above the launch figures, which the reworked golden set behind the 2026-11-16 duplicate cull plausibly rebased; the site states no re-scoring, so that reading is inference from the two scales, and the ratchet-up publication gate still applies to every entry.
Seven further onboarding pull requests sat unmerged as of 2026-12-03 (Aira opened 2026-11-23, then Amp Review, Aethel, cr-agent-bench, and Super Review on 2026-11-28, and OpenQodex and Laborant on 2026-11-29); Aethel (PR 126) and Rectifier by Imbik (PR 116, a submission that count had not listed) merged on 2026-12-09, and Aira (PR 124) and Laborant (PR 130) followed on 2026-12-12, OpenQodex (PR 129) merged on 2026-12-15 alongside cr-review, leaving three of that queue unmerged (Amp Review, cr-agent-bench, and Super Review), beside PR 132 (opened 2026-12-01, merged 2026-12-18) requiring maintainer review for files synced from upstream, so the board's next entrants queue behind the same maintainers the publication gate names.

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

## See also

- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [FrontierHarness Eval](../frontierharness-eval/index.md) - the vendor-run benchmark precedent for harnesses
- [HarnessTax](../harnesstax/index.md) - the academic, conflict-free counterweight
- [Code Review Feature Matrix](../../code-review/code-review-feature-matrix/index.md) - the reviewer products this benchmark scores

## References

- https://github.blog/ai-and-ml/github-copilot/reviewbench-an-open-benchmark-for-ai-code-review - the announcement: corpus, golden set, judge, metrics, submission flow, and the publication gate
- https://github.com/review-bench/ReviewBench - the repository: corpus, mirrors, agent contract, methodology, MIT license
- https://raw.githubusercontent.com/review-bench/ReviewBench/main/README.md - corpus composition, test-set tables, mirrors, and the self-serve surface
- https://api.github.com/repos/review-bench/ReviewBench - stars, issues, creation and push dates as of 2026-10-13
- https://raw.githubusercontent.com/review-bench/ReviewBench/main/docs/OFFLINE_EVAL.md - the offline-evaluation guide and its answer-leakage limits section
- https://github.com/review-bench/ReviewBench/pull/51 - the Harbor runner merge: the frozen public dataset, the separate Claude Opus 5 verifier, and the no-Copilot-adapter note
- https://api.github.com/repos/review-bench/ReviewBench/pulls?state=closed&per_page=100 - the merged pull-request list behind the onboarding count: twenty third-party entries between 2026-10-07 and 2026-10-27, alongside GitHub's own test and pre-ran registrations (as of 2026-10-28)
- https://review-bench.ai/ - the leaderboard site, now returning a full ranked table to fetchers (OhMyBug 83.0 grounded F1 on top as of 2026-11-21, re-fetched 2026-11-24 with the table unchanged and the caption naming the high-severity grounded F1 default ranking)
- https://thenewstack.io/github-reviewbench-code-review - the critical read: GitHub pre-ran the rival entries, test dates differ, and Copilot's 40.1 grounded F1 leads
- https://hn.algolia.com/api/v1/items/49967574 - the 4-point, zero-comment launch-day thread, the thin-footprint signal
