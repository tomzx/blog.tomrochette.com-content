---
title: SkillOpt
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, skills, self-improving-agents, research, microsoft, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who maintain skill files for LLM agents and wonder whether those files can be trained instead of hand-written.
  Assumes you know what a held-out validation set and a SKILL.md are.
---

SkillOpt is a Microsoft Research text-space optimizer that trains a reusable natural-language skill document for a frozen LLM agent the way deep learning trains weights: trajectory-driven bounded edits, a textual learning rate, and a held-out validation gate, exporting a deployable `best_skill.md`.

**SkillOpt turns the skill file into a trainable parameter, and the part that matters is not the optimization loop but the gate: an edit is kept only when it strictly improves a held-out score, which is exactly the discipline hand-written skills never get.**

## What it is

A Python package (`skillopt` on PyPI) where the target model runs scored rollout batches with the current skill, a separate optimizer model proposes bounded add, delete, and replace edits, an edit budget clips each step, and candidates are accepted only on strict validation improvement, with rejected edits feeding a negative-feedback buffer.
The deployable artifact is one compact markdown file, median around 920 tokens, consumed by the unchanged target model with zero extra inference-time calls.
The paper reports best or tied-best results across six benchmarks, seven models, and three harnesses, including runs through Codex CLI and Claude Code, with skills transferring across model scales and between harnesses.
CLI tooling, a Gradio dashboard, multiple chat backends, and v0.2.0 integration shells for Claude Code, Codex, Copilot, Devin, and OpenClaw; a nightly SkillOpt-Sleep mode harvests and consolidates behind the same gate.
MIT, from Microsoft Research Asia with university collaborators, Python 3.10+.

## Status

**Active.**
Main's last content batches landed 2026-12-30; pushes since are the repository's automated stargazer page update, latest 2027-01-01.
43 open issues by the search API as of 2027-01-01, 119 by open_issues_count, which counts pull requests.
Latest release v0.2.0, published 2026-07-02.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=microsoft/SkillOpt&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=microsoft/SkillOpt&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=microsoft/SkillOpt&type=date&legend=top-left" />
</picture>

## Strengths

- Validation-gated by construction, and the ablations show why: an ungated rewrite pushed one benchmark score down.
- The artifact is small, auditable markdown, so trained skills remain readable and reviewable as practitioner rules.
- Documented transfer across model scales and between Codex and Claude Code, which is what makes the artifact worth training at all.
- A working ecosystem: PyPI releases, multi-backend support, and third-party adoptions within months.

## Cautions

- The guarantee is only as good as the automatic scorer: open-ended or subjective tasks weaken the gate, which the authors acknowledge.
- Optimization is not free; training reached hundreds of millions of tokens on academic benchmarks, with community-quoted costs of a few dollars per task plus the engineering cost of a verifier and a representative held-out split.
- Single-document scope: it trains one skill file, not a skill library.
- All results are self-reported on the authors' benchmarks; no independent replication was found as of 2026-09-18, and the NeurIPS Spotlight and hackathon recognitions are the repo's own announcements.

## Pricing

Free and open source under MIT.
The costs are training-time tokens on your own API budget and the verifier engineering.

## Compared to

- [Anthropic Agent Skills](../anthropic-agent-skills/index.md): hand-authored SKILL.md folders, free to write but unvalidated; a natural workflow is hand-authoring a seed and letting SkillOpt train it against scored tasks.
- [Agent Skills open standard](../agent-skills-open-standard/index.md): the portability layer; SkillOpt's output is standard-compatible markdown, so trained artifacts slot into ordinary skill folders.
- [Ouroboros](../../software-factory/ouroboros/index.md): wraps whole build loops with verification gates; SkillOpt distills experience into one portable artifact, and the two address different layers of self-improvement.

## Bottom line

**Recommended for teams that already have scored tasks and a verifier, who want their skill files to earn their place empirically.**
Not for subjective domains without reliable scoring, or anyone expecting trained-skill magic without building the evaluation harness first.

## Changes

- 2026-08-30 - Created in the owner-directed star sweep as a Skills note.
- 2026-09-25 - Refreshed the volatile numbers (17,456 stars, 1,630 forks, 53 open issues and PRs); release v0.2.0 and the commit count unchanged.
- 2026-09-29 - Refreshed the volatile numbers (17,824 stars, 1,672 forks, 55 open issues and PRs); release v0.2.0 and the commit count unchanged.
- 2026-10-07 - Added the microsoft/SkillOpt star history chart to the Status section.
- 2026-10-20 - Rotation re-verification: every cited URL re-fetched live except the VentureBeat piece, which answered HTTP 429 rate limits on two tries this run (last live fetch 2026-10-18); all other claims held and the volatile figures refreshed (55 open issues and PRs, 369 commits past v0.2.0, pushed 2026-10-18 with two further Sleep fixes).
- 2026-10-24 - Volatile refresh: the 2026-10-23 pushes landed three further fixes (Sleep harvest checkpoint keyed by project and transcript source, generated Codex replay sessions excluded from harvest, a dsh 0.2.x executor-bridge fix), moving main to 372 commits past v0.2.0 with 58 open issues and PRs; v0.2.0 still the newest release.
- 2026-10-26 - Volatile refresh: the 2026-10-25 pushes landed six commits (an offline reproducibility checker for saved evaluation artifacts, keyless Parallel search for OfficeQA rollouts, Sleep fixes harvesting pasted briefs and capping re-run hook templates, plus test and import organization), moving main to 378 commits past v0.2.0 with open issues and PRs down to 52; v0.2.0 still the newest release.
- 2026-10-31 - Volatile refresh: the 2026-10-29 pushes landed two security fixes (Sleep no longer imports or runs code from the project directory, the web UI refuses training controls without auth), moving main to 380 commits past v0.2.0 with open issues and PRs up to 62; v0.2.0 still the newest release.
- 2026-11-07 - The repo's News section (added 2026-11-04) announces NeurIPS 2026 Spotlight acceptance and a first-place Executive Challenge win at the Microsoft Global Hackathon 2026, the first venue signal the note has recorded for the paper, whose arXiv page remains the preprint; volatile refresh alongside: main pushed 2026-11-07 with provenance tracking on proposed edits, protected-region overlap refusal, Sleep OAuth-replay and legacy-adoption guards, and SearchQA empty-answer handling, moving main to 391 commits past v0.2.0 with open issues and PRs up to 73; v0.2.0 still the newest release.
- 2026-11-12 - Volatile refresh: the 2026-11-10 batch hardened Sleep harvesting and scoring (cutoffs compared as instants, unreadable transcript lines skipped, api-request-blob records no longer harvested as prompts, the judge's 0-to-1 score contract enforced before gating, learned items kept across apply_edits, self-reported tool calls not credited on a measured route, held-out-twin recall blocked as a leak) alongside OfficeQA and livemath scoring fixes, DocVQA evaluator tests, and an ALFWorld output confinement, moving main to 409 commits past v0.2.0 with open issues and PRs up to 86; v0.2.0 still the newest release.
- 2026-11-17 - Rotation re-verification: every cited URL re-fetched live and all claims held (the arXiv paper still the preprint at v2, the project page serving 200 and now carrying the NeurIPS Spotlight badge plus a companion-project link to SkillLens, the MSR blog unchanged, v0.2.0 still the newest release, The Decoder piece unchanged, VentureBeat answering 429 again through both fetch clients with its last live fetch 2026-10-18), the default branch unchanged since 2026-11-10 with main still 409 commits past v0.2.0, and open issues and PRs moved up to 93; no claims moved.
- 2026-11-22 - Volatile refresh: the 2026-11-17 batch (opt-in leave-one-out edit ablation for accepted gate trials, force-written slow-update skill re-measure, dsh host peer-dependency declaration, Sleep scope-forwarding and Windows scheduled-task and Claude/Codex home-expansion fixes, OfficeQA numeric-zero, DocVQA stray-tag, and SearchQA single-string gold loader fixes) and the 2026-11-21 batch (decided nights kept through edit-ablation replay failures, Standard Compute documented as an openai_compatible provider example, hard-selection-accuracy run reporting, pre-answer `<answer>` tags ignored, curly-apostrophe refusal detection) moved main to 429 commits past v0.2.0 with open issues and PRs down to 80; v0.2.0 still the newest release.
- 2026-11-24 - Added the SkillEvaluator See also link (NVIDIA's output-quality evaluator for skills, admitted to evaluation-review), the measurement side this trainer optimizes against.
- 2026-11-25 - Volatile refresh: the 2026-11-23 batch landed seven fixes (scheduled Sleep jobs run with the PATH they were scheduled from, a non-zero Claude CLI exit a failed call, the same learned item no longer written twice on replace, exact and keyword scores matched on token boundaries, SpreadsheetBench codegen routed to the configured target backend, a boxed answer scored as the choice it names, numeric gold answers scored as text), moving main to 436 commits past v0.2.0 with open issues and PRs up to 97; v0.2.0 still the newest release.
- 2026-11-29 - Rotation re-verification and volatile refresh: every cited URL re-fetched live and all claims held (the arXiv paper still the v2 preprint, the project page and the MSR blog unchanged, v0.2.0 still the newest release, The Decoder unchanged, and VentureBeat answering 200 after the 429 walls of 2026-10-20 and 2026-11-17, its cost figures and scorer caveat unchanged); the 2026-11-28 batch landed twenty commits (provider API keys redacted from config.json and summary.json, Sleep symlinked-directory harvest matching and whole-word feedback phrase matching, gate metric normalization with the evaluation gate's CLI arguments wired, null and non-numeric metrics handled in scoring, a trajectory budget and parse retries for slow-update and meta skills, plus OfficeQA, DocVQA, SearchQA, SpreadsheetBench, and ALFWorld scorer fixes), moving main to 456 commits past v0.2.0 with open issues and PRs down to 95.
- 2026-12-02 - Volatile refresh: the README's 2026-12-01 and 12-02 pushes added an AgentOpt series section (SkillOpt beside EnvOpt, EvalOpt, and Freehand, each with an arXiv paper, repository, and project page), recorded in Status; main moved to 459 commits past v0.2.0 with v0.2.0 still the newest release.
- 2026-12-10 - Volatile refresh on the pushed signal: the 2026-12-09 batch landed a broad fix wave (the web UI's Results tab showing actual training runs, ALFWorld Windows evaluation-path classification, tool-call objects returned from the Responses API path, the codex_exec prompt sent over stdin, a non-zero Claude Code CLI exit counted as a failed target call, Sleep reading the learned block up to its own END marker and treating a score-less judge reply as unparsable, the trajectory memory kept in the success analyst prompt, a fenced extract_json returning only a JSON object, OfficeQA keeping the tool loop going on malformed tool arguments, and SpreadsheetBench fixes preferring the Python block, treating non-object tool arguments as empty, finding the output file solution.py names, and returning unclosed fenced-block code), and the 2026-12-10 push led each AgentOpt project with its insight on the project page, moving main to 477 commits past v0.2.0 with open issues and PRs down to 98; v0.2.0 still the newest release.
- 2026-12-11 - Volatile refresh on the pushed signal: the 2026-12-11 batch added a stargazers page linked from the project page footer and a News thank-you to stargazers, moving main to 480 commits past v0.2.0 with open issues and pull requests at 100 as of 2026-12-11; v0.2.0 still the newest release.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live and all claims held (the arXiv paper still the v2 preprint, the project page still carrying the NeurIPS Spotlight badge, the MSR blog and The Decoder unchanged, v0.2.0 still the newest release, the README still carrying the News section and stargazers page, VentureBeat answering 429 again after its 2026-11-29 200), the 12-12 and 12-13 pushes confirmed as the stargazers bot's own page updates, main at 482 commits past v0.2.0 with open issues and pull requests up to 110; no claims moved.
- 2026-12-14 - Volatile refresh on the pushed signal: the 12-13 and 12-14 pushes confirmed again as the stargazers bot's own page updates (19,873 then 19,901 stargazers recorded), main at 483 commits past v0.2.0 with open issues and pull requests up to 115; v0.2.0 still the newest release.
- 2026-12-15 - Volatile refresh on the pushed signal: the 12-15 push confirmed again as the stargazers bot's own page update (19,942 stargazers recorded), main at 484 commits past v0.2.0 with open issues and pull requests at 117; v0.2.0 still the newest release.
- 2026-12-16 - Volatile refresh on the pushed signal: the 12-16 push confirmed again as the stargazers bot's own page update (19,978 stargazers recorded), main at 485 commits past v0.2.0 with open issues and pull requests at 125; v0.2.0 still the newest release.
- 2026-12-17 - Volatile refresh on the pushed signal: the 2026-12-16 afternoon batch landed nine fixes (per-task regressions preserved when validation IDs repeat, the harvest cursor preserved on task-file replays, replayed dream tasks kept out of held-out splits, follow-up context preserved across task deduplication, configured splits honored in harvested task exports, feedback order respected when mining outcomes, skill-aware appendix notes validated through the candidate gate, patch application, gradient clipping, and the autonomous learning rate hardened against null values and zero budgets, and the protected-region end-marker search bounded after its start marker), moving main to 494 commits past v0.2.0 with open issues and pull requests down to 117; the 12-17 push is the stargazers bot's own page update again (20,024 recorded); v0.2.0 still the newest release.
- 2026-12-18 - Volatile refresh on the pushed signal: the 12-18 push confirmed as the stargazers bot's own page update again (20,048 stargazers recorded after 20,024 on 12-17), main at 496 commits past v0.2.0 with open issues and pull requests at 118; v0.2.0 still the newest release.
- 2026-12-19 - Volatile refresh on the pushed signal: the 12-19 push confirmed again as the stargazers bot's own page update (20,067 stargazers recorded after 20,048 on 12-18), main at 497 commits past v0.2.0 with open issues and pull requests up to 136; v0.2.0 still the newest release.
- 2026-12-22 - Volatile refresh on the pushed signal: the 12-21 and 12-22 pushes confirmed again as the stargazers bot's own page updates (20,127 and 20,213 stargazers recorded after 20,094 on 12-20), main at 500 commits past v0.2.0 with open issues and pull requests up to 144; v0.2.0 still the newest release.
- 2026-12-23 - Volatile refresh on the pushed signal: the 12-23 morning batch landed 22 fixes (Sleep tasks-file split honoring, archived-task deduplication, and JSON-true mining, the meta-skill memory kept through empty updates, whitespace-only slow-update retries, protected-region markers out of slow-update guidance, Responses API multimodal input parts, MiniMax model preservation, Claude prompt-cache usage, Devin reply-prompt pairing, SpreadsheetBench lowercase columns and stale-run files, OfficeQA numeric-list, tool-error, and search-query fixes, livemath beyond seven choices, single-record dataset loading, and no retry on permanent HTTP errors), with the 02:12Z push the bot's own page update (20,245 recorded), moving main to 523 commits past v0.2.0 with open issues at 42 by the search API and 107 by open_issues_count as of 2026-12-23 (144 issues and pull requests as of 2026-12-22); v0.2.0 still the newest release.
- 2026-12-25 - Volatile refresh on the pushed signal: the movement is the repository's automated stargazer commits, no content change past the 2026-12-23 fix batch; open_issues_count re-read at 128 with 31 issues by the search API (107 and 42 on 2026-12-23) and forks at 1,917; v0.2.0 still the newest release.
- 2026-12-26 - Volatile refresh on the pushed signal: the movement is again the repository's automated stargazer commits (20,269, 20,285, and 20,306 recorded across 12-24 to 12-26), no content change past the 2026-12-23 fix batch; main at 526 commits past v0.2.0, open issues re-read at 49 by the search API with open_issues_count at 129 (31 and 128 on 2026-12-25), forks at 1,918; v0.2.0 still the newest release (PyPI re-read 2026-12-26).
- 2026-12-28 - Volatile refresh on the pushed signal: the 2026-12-28 batch landed three fixes (the web UI's launch-check config resolved the way train.py does, #576, CJK characters counted as words in the gate's semantic density, #563, and optimizer notes kept from every appendix block, #565), the first content past the 2026-12-23 fix batch after the stargazer-bot runs of 12-24 to 12-27 (20,355 recorded on 12-28), moving main to 531 commits past v0.2.0 with open issues at 46 by the search API and 125 by open_issues_count and forks at 1,929 as of 2026-12-28; v0.2.0 still the newest release (PyPI re-read 2026-12-28).
- 2026-12-29 - Volatile refresh on the pushed signal: the 12-28 afternoon batch landed ten more fixes with a docs commit (#605 livemath dataloader normalize_label reuse, #603 SpreadsheetBench partial-batch resume finishing missing tasks, #604 resumed QA scores excluding unrelated saved tasks, #602 unknown evaluation splits rejected before validation scoring, #607 an OfficeQA int-parsing guard, hosted MiniMax-M4 requests dropping the temperature parameter, #597 UTF-8 across all CLI backends, #595 Sleep adopting a first night without a skills directory, #591 Sleep keeping other cron jobs on an invalid crontab, #610 Sleep bounding review excerpts when merging repeated tasks, plus CHANGELOG notes for #602 to #605 and review norms added to CONTRIBUTING), and the 12-29 push is the bot's own page update (20,378 recorded), moving main to 543 commits past v0.2.0 with open issues at 43 by the search API and 113 by open_issues_count and forks at 1,932 as of 2026-12-29; v0.2.0 still the newest release (PyPI re-read 2026-12-29).
- 2026-12-30 - Volatile refresh on the pushed signal: the 12-30 push is the repository's automated stargazer page update again (20,391 recorded), no content change past the 12-28 fix batches; open issues re-read at 44 by the search API with open_issues_count at 115 (43 and 113 on 2026-12-29) and forks at 1,934; v0.2.0 still the newest release (releases/latest re-read 2026-12-30 through the GitHub API).
- 2026-12-31 - Volatile refresh on the pushed signal: the 12-30 afternoon and evening batches landed content past the morning's stargazer-bot reading (three fixes, #609, #611, and #601, then weighted objectives for skill selection #556, CJK-aware tokenization for recall, mining, and feedback #583, sweep resumes preserving completed benchmark results #617, an inline-fence extraction skip in SpreadsheetBench #619, LF line endings #620, and CHANGELOG notes #621), and the 12-31 push is the bot's own page update again (20,413 recorded), moving main to 556 commits past v0.2.0 with open issues at 41 by the search API and 109 by open_issues_count and forks at 1,940 as of 2026-12-31; v0.2.0 still the newest release.
- 2027-01-01 - Volatile refresh on the pushed signal: the 2027-01-01 push is the repository's automated stargazer page update again (20,427 recorded), no content change past the 12-30 batches; open issues re-read at 43 by the search API with open_issues_count at 119 (41 and 109 on 2026-12-31) and forks at 1,943; v0.2.0 still the newest release (releases/latest re-read 2027-01-01 through the GitHub API).

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
## See also

- [Skills Feature Matrix](../skills-feature-matrix/index.md) - the category comparison this note joins
- [Anthropic Agent Skills](../anthropic-agent-skills/index.md) - the format it trains artifacts for
- [Agent Skills open standard](../agent-skills-open-standard/index.md) - the portability layer
- [Ouroboros](../../software-factory/ouroboros/index.md) - the loop-level counterpart in self-improvement
- [SkillEvaluator](../../evaluation-review/skillevaluator/index.md) - NVIDIA's output-quality evaluator for skills, the measurement side this trainer optimizes against

## References

- https://github.com/microsoft/SkillOpt - repository, method, benchmarks, license; News section announcing the NeurIPS 2026 Spotlight acceptance and the Microsoft Global Hackathon 2026 Executive Challenge first place; repo state pushed 2027-01-01 with main at 556 commits past v0.2.0 (the 2026-12-30 content batches the last changes, later pushes the automated stargazer page update), 43 open issues by the search API and 119 by open_issues_count as of 2027-01-01
- https://arxiv.org/abs/2605.23904 - the paper behind the method and results (still the v2 preprint, last revised 2026-05-25)
- https://microsoft.github.io/SkillOpt/ - project page, ablations, and transfer numbers (still carrying the NeurIPS Spotlight badge and linking the companion SkillLens project page)
- https://www.microsoft.com/en-us/research/blog/skillopt-agent-skills-as-trainable-parameters/ - the MSR blog on skills as trainable parameters
- https://github.com/microsoft/SkillOpt/releases/tag/v0.2.0 - release status and harness integrations (still the newest release)
- https://venturebeat.com/orchestration/microsofts-open-source-skillopt-automatically-upgrades-ai-agent-skills-without-touching-model-weights - the interview with cost figures ($1 to $5 per task, community-quoted) and the scorer caveat (429 walls through 2026-12-13, a standing wall to re-read)
- https://the-decoder.com/microsofts-skillopt-boosts-gpt-5-5-by-using-nothing-but-a-trained-markdown-file/ - coverage noting the acknowledged limitations
