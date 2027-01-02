---
title: multi
created: 2026-10-16
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, llm=deepseek-v4.1-flash, code-review, multi-model, open-source, developer-tools]
readability: 3
audience_notes: >
  Developers who already pay for several coding models and want their disagreement
  used as a review signal, and who can weigh a three-month-old solo project with no
  independent quality replication.
---

multi is a CLI and Claude Code/Codex plugin from a solo maintainer, free under a custom MIT-variant license that carves Anthropic out, that runs one review through several model backends in parallel over a frozen snapshot, then merges their findings into a single report sorted by how many model families corroborated each one.

## What it is

**The bet is that the most informative output of several reviewers is where they disagree, so the report buckets findings instead of flattening them.**
Every backend in your profile reads the same snapshot of the change (not the live tree), in parallel, and the merged report marks each finding corroborated (two model families saw it), single-source (one saw it, checked against the code), disagreed (the part the README tells you to read), or dropped with a reason.
Backends are Claude Code on your own subscription (`claude`), Codex, OpenCode, Kilo Code, Gemini, the Google Antigravity CLI (`agy`), the Devin CLI (`devin`, SWE-2 models, added v1.22.0), or headless Claude Code pointed at any Anthropic-compatible endpoint (OpenRouter, z.ai, DeepSeek, local routers), composed in a TOML profile, with a depth knob (lite, normal, ultra) separate from who reviews.
It ships as a plugin for seven harnesses (Claude Code, Codex, agy, OpenCode, omp, Devin, and Gemini, each with a one-line install command in the README as of 2026-12-04), reviews a diff, branch, files, a function, or a whole repository, and a documented `solo` profile runs a single backend when one opinion through the same plumbing is enough.
The command surface has widened past review: `ask` puts one question to several models side by side with no judge, `skill` runs a skill through them, `check-if-done` demands executed proof that a task is done, and `adhd` does divergent planning on several models.
The only mode that edits your tree is the opt-in loop (fix, re-review, repeat until clean or three rounds); everything else is read-only over the snapshot.
It is Shell and Python from szarkans, first published July 5, 2026, with 35 tagged releases (v1.25.0 the newest tag, November 18, 2026, its release page still unpublished on 2026-12-04) and an untagged 1.26.0 commit on main since December 3.
The license is the custom MIT + NO CLAUDE License (MITNC-1.0, adopted December 19, 2026): MIT terms for everyone except Anthropic, PBC, its affiliates, and any crawler, training pipeline, evaluation harness, or model operating for their benefit, which get no rights at all, with an express text-and-data-mining opt-out under EU Directive 2019/790 Article 4(3), flow-down of the exclusion to derivatives, and automatic termination on violation; GitHub asserts no license for the repository because the identifier is not a recognized SPDX license.

## Status

**Active.**
Pushed 2026-12-19, with main's newest commit 3f5c06f adopting the MITNC-1.0 license (GitHub API, as of 2026-12-31).
Pull requests still merge, the latest recorded the #60 merge of 2026-12-07.
Latest release: v1.24.0, published 2026-11-18, with v1.25.0 tagged 2026-11-18 and still without a release page.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=szarkans/multi&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=szarkans/multi&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=szarkans/multi&type=date&legend=top-left" />
</picture>

## Strengths

- **Disagreement becomes an interface, not noise: the corroborated/single-source/disagreed buckets answer the question single-report reviewers never pose, which findings would a second model contest.**
- The vendor ships measurements with the protocol in the open: a 13-bug corpus gated red-green (revert the fix, watch its own test fail), blind majority grading, and a published list of the ways its own numbers could mislead.
- Its measured claim is specific and falsifiable: on 16 cases, the multi-model review found 29 real bugs against the built-in single-model review's 14, at roughly equal Claude cost and false-finding rate but roughly double the wall time (the known-bug subset graded as a tie, 7 of 12 pairs).
- A per-backend training-use disclosure table (yes, no, or unknown per endpoint) and a no-train switch that drops every uncertain backend from the roster, a privacy knob no other reviewer in this category exposes.
- Budget profiles compose free tiers (OpenCode free models, OpenRouter free endpoints) into a working zero-cost review team.

## Cautions

- **The eval is vendor-run on the author's own bugs: the corpus stays private because it is client code, so no independent replication of the 29-versus-14 claim exists as of 2026-10-16.**
- Reviews take roughly twice as long as a single-model pass (about 19 versus 10 minutes per case in the author's own table) and produce roughly twice the findings to read, which is the cost of the signal.
- No forge integration: nothing posts to a pull request, so it is a pre-merge instrument you run, not a reviewer your repository hosts.
- The name is unsearchable ("multi" collides with everything), and third-party citations split across the old multi-code-review name and the new one.
- 23 stars and zero Hacker News threads mean the community footprint is one registry listing whose review post was removed, restored, and then made unavailable again when the registry paused its services (catalog recorded 2026-11-21), and the registry's audit, which once flagged the plugin's shell-execution and credential surface and blocked auto-install pending source review, now shows only a bare source record.

## Pricing

Does not apply: multi bills nothing itself and is free to use under its custom MIT + NO CLAUDE license (MIT terms for everyone except Anthropic and its systems, per What it is); costs are your own model subscriptions and API keys (the author's table puts a normal-depth review at about $3.50 of Claude usage per case plus cents for the external backends).

## Compared to

- [roborev](../roborev/index.md): the other bring-your-own-agents reviewer; roborev is a resident daemon reviewing every commit with panel synthesis on pull requests, multi is an on-demand consensus pass over one target.
- [OpenQodex](../openqodex/index.md): the other local pre-push gate; OpenQodex pairs scanners with one isolated reviewer under a completeness contract, multi pairs several reviewers with a convergence contract and no scanners.
- [Greptile](../greptile/index.md): the hosted swarm with learned rules; multi has no memory between runs, which is the point when you want opinions that did not learn your team's habits.

## Bottom line

**Recommended for developers who already pay for two or more model families and want a second-opinion instrument for risky changes, priced in their existing subscriptions.**
Not for teams that want PR-inbox automation, learned rules, or an independently validated defect-finding rate.
My disagreeable claim: the corroborated-versus-disagreed split is the correct interface for multi-model review, and every single-report reviewer in this category is discarding the one signal their parallel models produce that a human reviewer cannot.

## Changes

- 2026-10-16 - Created after the entrant scan resolved the szarkans/multi candidate (a skills-worker flag resolved to this category on kind); nine sources fetched this run, including the zero-HN-threads search as the coverage signal.
- 2026-10-22 - Rotation re-verification: recorded v1.18.1 and v1.19.0 (OpenCode 2.0 support and the agy Google Antigravity CLI backend, taking the roster to six backend types and 26 releases), and recorded that OpenAgentSkill removed its August review post while its audit page now blocks auto-install; every cited URL re-fetched, the eval page and zero-HN footprint unchanged.
- 2026-10-30 - Rotation re-verification: recorded v1.20.0 (ponytail-5 defect findings now checked against the code instead of filed under the simplicity section, load-scale bugs added to the review scope, single-reviewer findings naming what stays broken) and v1.20.1 (per-reviewer key isolation, ending every reviewer's access to all providers.env keys) with the tag count at 28; every cited URL re-fetched, the eval page and zero-HN footprint unchanged, the registry's audit page returning 503 on the day.
- 2026-11-05 - Volatile re-verification: recorded the November 2 v1.21.0 to v1.21.2 train (omp and OpenCode as native install hosts, the harness-detection fix, and the agy version-manager fix found by a three-model live review of the prior releases), tags at 31 and v1.21.2 latest; the push moved to November 3.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched live; the release state unchanged (31 tags, v1.21.2 latest, pushed November 3), the eval page unchanged (29-versus-14 standing, last update still September 24), and the registry's removed review post is back (the URL serves the August 28, 2026 review again, its track-don't-adopt conclusion unchanged) while its audit page is live again after the 503 and still blocks auto-install pending source review; the README grew Russian and Chinese translation links.
- 2026-11-18 - Volatile re-verification: recorded the v1.22.0 to v1.25.0 train (the Devin CLI backend with SWE-2 models, the agy read-only gate closing `.env`-reaching glob, recursive-grep, and git-blob bypasses, the permanent run journal with per-backend token and verdict records, and the tagged-but-unpublished claude subscription backend), tags at 35 and v1.25.0 the newest; corrected the backend roster to the example config's eight types (GitHub Copilot no longer named in the README's list) and replaced the one-model refusal claim with the documented `solo` profile, whose wording the current README and example config no longer carry; aligned the measured-claim case count with the eval page's 16-bug table (the note's earlier "12 cases" line had conflated the 12 graded known-bug pairs with the run's 16 cases); pushed November 18.
- 2026-11-24 - Rotation re-verification: every cited URL re-fetched (the registry's review post now answering 503), the release state unchanged (35 tags, v1.25.0 the newest tag with v1.24.0 the newest published release, pushed November 18), the README, eval page, example config, and install guide unchanged in substance, the zero-HN footprint standing, and the old multi-code-review URL still redirecting; recorded that OpenAgentSkill paused its services (catalog recorded 2026-11-21, automatic updates and account services paused), with the August 28 review post unavailable and its audit page no longer carrying the auto-install block wording, in Status and Cautions.
- 2026-12-04 - Volatile re-verification: recorded the untagged 1.26.0 commit on main (December 3: agy and Devin host detection, `opencode plugin add`, one-line installs for every harness, and the journal-audit fixes, among them OpenCode isolation that now holds and an API Error in a backend's first output bytes counted as a death), the README's install list widened to seven harnesses, with 35 tags, v1.25.0 still without a release page, and v1.24.0 still the newest published release; the push moved to December 3 on main; the registry's review post still answers 503.
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched live, the release state unchanged (35 tags, v1.25.0 still without a release page and v1.24.0 still the newest published release, the untagged 1.26.0 commit of December 3 still main's newest, pushed December 3), the README, eval page, example config, and install guide unchanged since their last commits, the zero-HN footprint standing, and the registry still paused with its review post answering 503 and its audit page carrying only the source record; added OpenSwarm to See also.
- 2026-12-08 - Volatile re-verification: pushed_at moved to December 7 with main's newest commit the #60 merge (3be2400, review journal entries bound to exact diffs and model families), the 1.26.0 commit of December 3 still untagged, 35 tags, v1.25.0 still without a release page, and v1.24.0 still the newest published release.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live (the registry's review post still answering 503), the release state unchanged (35 tags, v1.25.0 still without a release page, v1.24.0 still the newest published release, pushed December 7 with main's newest commit the #60 merge), the README, eval page, example config, and install guide unchanged in substance, the registry's homepage and audit page still frozen at the 2026-11-21 catalog with the source record reading AI review on file, and the zero-HN footprint standing; no factual drift.
- 2026-12-20 - Rotation re-verification and license resolution: recorded the December 19 commit 3f5c06f adopting the custom MIT + NO CLAUDE License (MITNC-1.0), whose Anthropic exclusion GitHub's license detection does not recognize (hence the pre-flight's license-unknown finding), with the terms stated in What it is and Pricing from the LICENSE file; every cited URL re-fetched live (the registry's review post still answering 503, its homepage and audit page still frozen at the 2026-11-21 catalog), the release state unchanged (35 tags, v1.25.0 still without a release page, v1.24.0 still the newest published release, 1.26.0 still untagged), the README, eval page (the 16-case 29-versus-14 table standing), example config, and install guide unchanged in substance, the zero-HN footprint standing, and main's newest commit moved to December 19.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched live (the two star-history chart URLs 403-throttled in the batch and 200 on solo retry, the registry's review post still answering 503 under its preflight allowance, its homepage and audit page still frozen at the 2026-11-21 catalog), the release state unchanged (35 tags, v1.25.0 still without a release page, v1.24.0 still the newest published release, 1.26.0 still untagged, pushed December 19 with main's newest commit still 3f5c06f), the README, eval page (the 16-case 29-versus-14 table standing), example config, install guide, and LICENSE unchanged in substance, and the zero-HN footprint standing; no factual drift.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched live (the GitHub API URLs through the authenticated client; the registry's review post still answering 503 under its preflight allowance, its audit page's source record still reading AI review on file and its homepage still serving the paused registry), the release state unchanged (35 tags, v1.25.0 still without a release page, v1.24.0 still the newest published release, 1.26.0 still untagged, pushed December 19 with main's newest commit still 3f5c06f), the README, eval page, example config, install guide, and LICENSE unchanged in substance, and the zero-HN footprint standing; no factual drift.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [roborev](../roborev/index.md) - the other review-with-your-own-models tool, daemon versus on-demand
- [OpenQodex](../openqodex/index.md) - the other local pre-merge gate, scanner-plus-one-reviewer versus many reviewers
- [Greptile](../greptile/index.md) - the hosted agent-swarm rival whose reviews multi deliberately does not learn from
- [OpenSwarm](../openswarm/index.md) - the single-reviewer gate that wraps one provider in a fix-and-re-review loop, where multi reads several model families in parallel
- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - where multi now sits among the category's members
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - the corpus essay on what review means when agents write the code

## References

- https://github.com/szarkans/multi - repo facts: MIT, created 2026-07-05, renamed from multi-code-review, pushed 2026-12-19 with main's newest commit 3f5c06f (GitHub API, as of 2026-12-31) <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/szarkans/multi/main/README.md - the bucketed report, backends, profiles, depth knob, loop mode, the training-use table, and one-line install commands for seven harnesses
- https://raw.githubusercontent.com/szarkans/multi/main/evals/RESULTS.md - the eval protocol: red-green bug corpus, blind majority grading, the fix-revert exam discarded as broken, the limitations list, and the 16-case 29-versus-14 table
- https://raw.githubusercontent.com/szarkans/multi/main/config.example.toml - the backend and profile configuration surface: eight backend types including devin, the avoid time-window option, and the documented `solo` one-backend profile
- https://raw.githubusercontent.com/szarkans/multi/main/INSTALL.md - the non-marketplace install path for other hosts
- https://api.github.com/repos/szarkans/multi/tags - 35 tagged releases, v1.25.0 the newest tag
- https://api.github.com/repos/szarkans/multi/releases?per_page=3 - the release ledger: v1.24.0 the newest published release, v1.25.0 tagged with no release page
- https://www.openagentskill.com/blog/introducing-szarkans-multi-code-review - the August 28, 2026 registry review (disagreement as signal, track-don't-adopt), removed, restored, then unavailable after the registry paused its services, grounding the Cautions footprint line <!-- preflight-allow: https://www.openagentskill.com/blog/introducing-szarkans-multi-code-review -->
- https://www.openagentskill.com/skills/szarkans-multi-code-review - the registry's audit page, its source record reading AI review on file after the auto-install block wording went
- https://www.openagentskill.com/ - the registry's homepage, browsing from a catalog recorded 2026-11-21 with automatic updates, AI, accounts, and payments paused
- https://api.github.com/repos/szarkans/multi/commits/315efeb - the December 3, 2026 commit on main titled 1.26.0 (agy and Devin host detection, `opencode plugin add`, one-line installs, and the journal-audit fixes), Devin-generated and still untagged
- https://hn.algolia.com/api/v1/search?query=szarkans%20multi&tags=story - the coverage search returning zero threads, grounding the Cautions zero-HN line
- https://raw.githubusercontent.com/szarkans/multi/main/LICENSE - the custom MIT + NO CLAUDE License (MITNC-1.0): MIT terms for everyone except Anthropic, PBC, its affiliates, and any crawler, training pipeline, evaluation harness, or model operating for their benefit, an express text-and-data-mining opt-out (EU Directive 2019/790 Article 4(3)), flow-down of the exclusion to derivatives, and automatic termination on violation; the unrecognized identifier is why GitHub asserts no license
- https://github.com/szarkans/multi/commit/3f5c06f - the December 19, 2026 commit titled "Adopt MITNC-1.0 for original project material", main's newest commit
