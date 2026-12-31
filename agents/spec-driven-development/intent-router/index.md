---
title: Intent-Router
created: 2026-10-10
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, intent-specs, clarification, skills, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers who get better spec adherence from agents by fixing the request itself, without adopting a full spec workflow.
  Assumes you know what spec-driven development is and have used a coding-agent skill.
---

Intent-Router is a single MIT skill that compiles a vague request into a typed IntentSpec contract, asking only what the repository cannot answer, then checks the delivered work against that spec one constraint at a time.

**The mechanism is the convergence gate plus the cross-session artifact: it probes the repo before interrupting you, refuses to emit while the intent is underspecified, writes the settled contract to `.intent/<intent>.intent.yaml` with evidence pointers, and writes the delivery check back into the same file so the next session starts from what was decided instead of zero.**

## What it is

An installable skill (`npx skills add angel291592/dsh-myintent`, the repository's slug since the 2026-12-27 rename from Intent-Router) that runs as parse, resolve, typecheck, emit: it looks up what it can (deps, routes, git history, docs, ticket systems), asks the one question no file holds, calls out contradictions and disproved premises, and refuses to emit while anything material stays open.
The emitted IntentSpec is machine-readable YAML whose state records whether it is still waiting on a question, settled, or carried out, and a later session reads it before probing anything, so an answered question is never asked twice.
When the work is handed off, the skill checks the result against the spec constraint by constraint and records the outcome in the artifact.
The README positions it against plan modes (which prefer looking up over verifying premises), spec-kit (which asks you to buy its whole workflow), Kiro's specs (three files and an IDE), and Jev and Laya (typed decisions one layer down, the input layer this skill feeds).

## Status

Oscillating under apparent engagement purges: 108 stars and 21 forks as of 2026-11-22 (GitHub API), created 2026-09-22, pushed_at 2026-12-30 (main last committing 2026-12-30, the commits recording dsh-myintent@3.4.0's candidate verification and publication after the opt-in correction-alerts work and its release notes, following the 3.2.0 commits documenting its candidate verification and update checks, following the 12-24 commits preparing dsh-myintent@3.1.0 with its conditional first-draft reminder and recording its publication, desktop deployment, and live check, following the 12-21 commits recording dsh-myintent@3.0.0's publication with the intent-tool argument-shape fixes beside, following the UI title-mark sizing and guidance-state fixes that followed the 12-18 publish-as-dsh-myintent commit, whose publish landed as dsh-myintent@2.0.0 at 12:55 UTC after that morning's read found the name Not Found on npm, following the 12-17 commits that added the Intent-Router DSH plugin and published its 1.0.0 and 1.1.0 releases, following the 2026-12-15 evals commit adding a per-run evidence table and a raw transcript manifest, which followed the 2026-12-09 CI maintenance commit that bumped the astral-sh/setup-uv action) with the release train's newest entry now dsh-myintent@3.4.0 (2026-12-30 16:32, the opt-in correction-alerts cut: a Try correction alerts setting with its own Try change and failure alerts switch, off by default, that when enabled watches for your request changing in conversation or a tool step reporting a failure and may show one short reminder in the conversation), following dsh-myintent@3.3.0 (2026-12-27 10:28, the automatic-updates cut: an Automatic updates switch in the plugin settings, on by default, checking for a newer compatible stable latest release about 30 seconds after DSH starts and then every 6 hours and installing it in the background through DSH's plugin manager, with prereleases, deprecated, incompatible, and non-bundle targets skipped), following dsh-myintent@3.2.0 (2026-12-27 08:21, the DSH 0.4 cut: running on DeepSeek Harness 0.4.0-rc.1 beside the 0.3.0-rc.5 line with the intent pane, input strip, commands, tool, and reminder keep working as before, and records, requirements, direction topics, receipts, checks, permissions, and session formats unchanged, and a one-time thank-you card on first page load asking whether to star the project on GitHub), following dsh-myintent@3.1.0 (2026-12-24, the self-retiring reminder cut: a short conditional reminder added to the ordinary DSH system prompt while a root session has no goal yet, asking the model to read the current intent and propose its first draft before other tool calls, hidden for subagents and unavailable scopes and adding no tool, permission, or approval, beside the waiting message no longer promising the understanding within minutes, targeting DeepSeek Harness ^0.3.0-rc.5), following dsh-myintent@3.0.0 (2026-12-21 08:55, the direction cut: when the AI records a key choice, a consequential action, or a missing verification, the pane brings that consequence forward as its own card instead of showing a step-by-step log, and offers comparing the current approach with an alternative, asking the AI to verify the result, sending feedback about the approach, and explicitly adding a requirement), following dsh-myintent@2.0.0 (2026-12-18, the renamed package's first published release), following dsh-intent-router@1.1.0 (2026-12-17, the DeepSeek Harness plugin's second cut asking to review changes before deciding, 1.0.0 published the same day), nineteen published release entries with the CLI line unchanged at v1.4.1 (2026-11-08) (the rotation re-fetch found the v0.x entries published retroactively); v1.4.1 fixed the eval transcript splitter that cut a turn in half whenever a test runner echoed the command it had just run (the persisted transcript carrying the spec was silently dropped; splits now happen only at a command line immediately followed by its exit line, and unparseable transcripts fail with their file name instead of crashing), and made `--check-docs` verify the install command across the four independently edited surfaces it is written to, following v1.4.0 (2026-10-16), which trimmed the skill description to fit a 500-character harness cap whose truncation was dropping the negative predicates that keep auto-invocation off unnecessary work, and added a DeepSeek Harness eval channel plus a cross-session contract test case.
**The GitHub API read 1,017 stars and 124 forks on 2026-10-11, 158 and 46 on 2026-10-13, 239 and 51 on 2026-10-14, 89 and 17 on 2026-11-01, and 108 and 21 on 2026-11-22: a collapse fork counts cannot take organically, a one-day climb the same kind of engagement produces, a second fall, and now a climb spread over three weeks rather than the earlier one-day refills, which reads as repeated purges of inauthentic stars with refills in between, and the nineteen-day adoption-curve claim this note published stays retracted.**
The refills do not hold, so the social signal still reads as an engagement war the steward keeps losing, and the 3.2.0 plugin now solicits the star itself with a one-time thank-you card on first load; the independent footprint is still empty: a Hacker News search returns no thread about it as of 2026-12-28 (the eight hits are unrelated projects sharing the words).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=angel291592/dsh-myintent&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=angel291592/dsh-myintent&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=angel291592/dsh-myintent&type=date&legend=top-left" />
</picture>

## Strengths

- The delivery check is the part most spec tools skip: checking built work against the spec it came from, one constraint at a time, is where spec drift actually gets caught.
- It respects the reader before the writer: probing the repo, tickets, and docs first means the human sees one question instead of an interview.
- The cross-session YAML artifact with evidence pointers makes intent durable across agents and teammates without a platform.
- Zero install surface beyond a skill: no workflow to adopt, no daemon, no IDE, and it runs prompt-only at its L0 backend.

## Cautions

- The evidence is self-published and small: the delivery report of 2026-09-24 compares 5 bare runs against 3 skill runs (mean 5.0 versus 6.0 of 6) in one harness on one model, and the report discloses that the bare arm needed the skill explicitly denied because an installer test had left a copy in user-level skills.
- Three weeks old with a solo maintainer: the IntentSpec format and the four-state model can still move under you.
- The star story inverted twice: the 1,017 stars of 2026-10-11 fell to 158 by 2026-10-13, climbed back to 239 by 2026-10-14, and fell again to 89 by 2026-11-01, in what now reads as repeated purge-and-refill cycles of inauthentic engagement, with the count back at 108 by 2026-11-22 through a three-week climb, so the social signal is now evidence against the project, and there is no independent replication of the delivery numbers.
- It is upstream of typed decision models (Jev, Laya), so teams already running those need to decide which layer owns the clarification step.

## Pricing

Does not apply: MIT, free, no paid tier recorded as of 2026-10-10.

## Compared to

- [GitHub Spec Kit](../spec-kit/index.md): the full constitution-plus-workflow ceremony; choose Spec Kit when the whole team adopts the process, Intent-Router when you want the contract without the ceremony.
- [cc-sdd](../cc-sdd/index.md): a 17-skill SDD workflow installed per agent; cc-sdd covers the full spec-design-tasks pipeline, Intent-Router covers only the front door and the delivery check.
- [Superpowers](../superpowers/index.md): the mandatory skill suite with brainstorming from session start; Superpowers enforces a method, Intent-Router is opt-in per request.

## Bottom line

**Recommended for agent users whose requests arrive vague and whose follow-up sessions start from zero: the typed artifact plus the delivery check is a cheap upgrade to any harness.**
Not for teams needing enforced process (that is Superpowers), and not for anyone who requires third-party-validated numbers before adopting a three-week-old skill.

## Changes

- 2026-10-10 - Created from the spec-driven-development resolution pass, choosing this category over task management because the artifact is a spec contract with a delivery check, not a task record.
- 2026-10-13 - Recorded the engagement collapse (1,017 stars and 124 forks on 2026-10-11 to 158 and 46 on 2026-10-13, a drop forks cannot take organically), retracted the nineteen-day adoption-curve claim, and moved the caution from momentum to deflation.
- 2026-10-14 - Recorded the re-inflation (158 to 239 stars and 46 to 51 forks in one day, fresh-account engagement continuing), extending the 10-13 collapse reading from a one-time purge to a purge-then-refill pattern.
- 2026-10-17 - Recorded the v1.4.0 release (2026-10-16: the description trimmed to fit a 500-character harness cap whose truncation was dropping the skill's negative predicates, a DeepSeek Harness eval channel, and a cross-session contract test case).

- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart light-source markup (the light source carried the dark-theme parameter; it now points at the default chart).
- 2026-11-01 - Rotation re-verification of every cited source (all alive, the delivery report's numbers intact): recorded the second deflation (239 and 51 on 2026-10-14 to 89 and 17 on 2026-11-01), the release list grown to ten published entries with v1.4.0 still newest, and the footprint check re-run empty.
- 2026-11-12 - Rotation re-verification of every cited source (all alive, the delivery report's numbers intact, the footprint check re-run with all eight hits unrelated projects sharing the words): recorded the v1.4.1 release (2026-11-08: the eval transcript splitter no longer cuts a turn when a test runner echoes its command, `--check-docs` verifies the install command across its four surfaces, and unparseable transcripts fail with their file name).
- 2026-11-22 - Rotation re-verification of every cited source (all alive, the delivery report's numbers intact, the footprint check re-run with the same eight unrelated hits): recorded the count climbing back to 108 stars and 21 forks on 2026-11-22, a three-week pace unlike the earlier one-day refills.
- 2026-12-08 - Volatile refresh: pushed_at 2026-12-07 from a Dependabot actions branch with main still at its 2026-11-24 CI maintenance commit, the release train unchanged at v1.4.1 (2026-11-08).
- 2026-12-12 - Rotation re-verification of every cited source (all alive, the dark-theme chart URL answering 200 on solo retry after the batched 403, the release train unchanged at v1.4.1 with the repository still pushed 2026-12-09, and the footprint check re-run with all eight Algolia hits still unrelated projects sharing the words); star and fork figures untouched by convention.
- 2026-12-15 - Volatile refresh: pushed_at 2026-12-15 with main carrying an evals commit adding a per-run evidence table and a raw transcript manifest, release v1.4.1 (2026-11-08) still the newest.
- 2026-12-17 - Volatile refresh: pushed_at 2026-12-17 with main carrying a commit adding an Intent-Router DSH plugin, release v1.4.1 (2026-11-08) still the newest.
- 2026-12-18 - Recorded the dsh-intent-router@1.0.0 and @1.1.0 releases (both 2026-12-17, the DeepSeek Harness plugin's first two cuts, 1.1.0 asking to review changes before deciding and correcting more easily), the release train's newest entry moving from the CLI's v1.4.1 to the plugin's 1.1.0 (thirteen published entries) with the CLI line unchanged; volatile refresh: pushed_at 2026-12-18 with main carrying the UI guidance-state fixes and the publish-as-dsh-myintent commit (npm answering Not Found for that name on the 12-18 read, dsh-intent-router 1.1.0 listed).
- 2026-12-19 - Recorded the dsh-myintent@2.0.0 release (2026-12-18 12:55, the renamed package's publish landing after the 12-18 read found that name Not Found on npm), the release train's newest entry moving from dsh-intent-router@1.1.0 to dsh-myintent@2.0.0 (fourteen published entries).
- 2026-12-22 - Recorded the dsh-myintent@3.0.0 release (2026-12-21 08:55, the direction cut: a key choice, a consequential action, or a missing verification comes forward as its own card instead of a step-by-step log, with compare-approach, verify-result, approach feedback, and explicit requirement additions), the release train's newest entry moving from dsh-myintent@2.0.0 (fifteen published entries), and refreshed the status date (pushed_at 2026-12-21).
- 2026-12-25 - Recorded the dsh-myintent@3.1.0 release (2026-12-24: a self-retiring conditional reminder added to the ordinary DSH system prompt while a root session has no goal yet, asking the model to read the current intent and propose its first draft before other tool calls, hidden for subagents and unavailable scopes, beside the waiting message no longer promising the understanding within minutes), the release train's newest entry moving from dsh-myintent@3.0.0 (sixteen published entries), and refreshed the status date (pushed_at 2026-12-24).
- 2026-12-28 - Rotation re-verification of every cited source (all alive) with the repository's rename from angel291592/Intent-Router to angel291592/dsh-myintent confirmed by GitHub's redirect and the chart and reference links re-pointed; recorded the dsh-myintent@3.2.0 and @3.3.0 releases (both 2026-12-27: DeepSeek Harness 0.4.0-rc.1 support with a one-time star-request thank-you card on first load, and built-in automatic updates checking every 6 hours with background installs), the release train's newest entry moving to @3.3.0 (eighteen published entries), and refreshed the status date (pushed_at 2026-12-27).
- 2026-12-31 - Recorded the dsh-myintent@3.4.0 release (2026-12-30 16:32, the opt-in correction-alerts cut: a Try correction alerts setting with a Try change and failure alerts switch, off by default, that when enabled watches for a changed request or a reported tool failure and may show one short reminder), the release train's newest entry moving from @3.3.0 (nineteen published entries), and refreshed the status date (pushed_at 2026-12-30).

## See also

- [GitHub Spec Kit](../spec-kit/index.md) - the full-workflow contrast on the same shelf
- [Superpowers](../superpowers/index.md) - the mandatory-workflow skill suite this is the opt-in opposite of
- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category comparison this note joins
- [Jev](../../hybrid-execution/jev/index.md) - the typed decision layer this positions itself upstream of

## References

- https://github.com/angel291592/dsh-myintent - repository: README, pipeline, comparison table, license (the repository renamed from angel291592/Intent-Router, redirect confirmed 2026-12-28)
- https://api.github.com/repos/angel291592/dsh-myintent - stars, forks, issues, creation and push dates, the 1,017-to-158-to-239-to-89-to-108 readings, as of 2026-11-22 (read at the pre-rename angel291592/Intent-Router slug)
- https://api.github.com/repos/angel291592/dsh-myintent/releases - the release train through v1.4.1 (2026-11-08), fetched 2026-11-12; re-read 2026-12-28 through dsh-myintent@3.3.0 (2026-12-27, the automatic-updates cut), eighteen published entries
- https://raw.githubusercontent.com/angel291592/dsh-myintent/main/README.md - the convergence design, artifact model, and prior-art comparison
- https://raw.githubusercontent.com/angel291592/dsh-myintent/main/evals/reports/2026-09-24-delivery-opencode.md - the self-published delivery report behind the numbers and the contamination check
- https://hn.algolia.com/api/v1/search?query=Intent-Router&hitsPerPage=5 - the no-thread community-footprint check, re-run 2026-12-28
