---
title: multi
created: 2026-10-16
updated: 2026-12-05
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, code-review, multi-model, open-source, developer-tools]
readability: 3
audience_notes: >
  Developers who already pay for several coding models and want their disagreement
  used as a review signal, and who can weigh a three-month-old solo project with no
  independent quality replication.
---

multi is an MIT-licensed CLI and Claude Code/Codex plugin from a solo maintainer that runs one review through several model backends in parallel over a frozen snapshot, then merges their findings into a single report sorted by how many model families corroborated each one.

## What it is

**The bet is that the most informative output of several reviewers is where they disagree, so the report buckets findings instead of flattening them.**
Every backend in your profile reads the same snapshot of the change (not the live tree), in parallel, and the merged report marks each finding corroborated (two model families saw it), single-source (one saw it, checked against the code), disagreed (the part the README tells you to read), or dropped with a reason.
Backends are Claude Code on your own subscription (`claude`), Codex, OpenCode, Kilo Code, Gemini, the Google Antigravity CLI (`agy`), the Devin CLI (`devin`, SWE-2 models, added v1.22.0), or headless Claude Code pointed at any Anthropic-compatible endpoint (OpenRouter, z.ai, DeepSeek, local routers), composed in a TOML profile, with a depth knob (lite, normal, ultra) separate from who reviews.
It ships as a plugin for seven harnesses (Claude Code, Codex, agy, OpenCode, omp, Devin, and Gemini, each with a one-line install command in the README as of 2026-12-04), reviews a diff, branch, files, a function, or a whole repository, and a documented `solo` profile runs a single backend when one opinion through the same plumbing is enough.
The command surface has widened past review: `ask` puts one question to several models side by side with no judge, `skill` runs a skill through them, `check-if-done` demands executed proof that a task is done, and `adhd` does divergent planning on several models.
The only mode that edits your tree is the opt-in loop (fix, re-review, repeat until clean or three rounds); everything else is read-only over the snapshot.
It is Shell and Python from szarkans, first published July 5, 2026, with 35 tagged releases (v1.25.0 the newest tag, November 18, 2026, its release page still unpublished on 2026-12-04) and an untagged 1.26.0 commit on main since December 3.

## Status

**Active, small, and solo: 23 stars and 2 forks as of 2026-10-16, pushed December 3, 2026.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=szarkans/multi&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=szarkans/multi&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=szarkans/multi&type=date&legend=top-left" />
</picture>

Independent coverage exists but is thin, and I state that as a finding: OpenAgentSkill, a third-party skill registry, published a review of it on August 28, 2026 ("disagreement as signal", conclusion: track it, it is unproven), removed the post from its blog (the URL 404ed from 2026-10-22 through 2026-10-30), then restored it (the URL served the same August 28 post again on 2026-11-13, conclusion unchanged).
The registry then paused: its homepage says browsing and search run from a catalog recorded on 2026-11-21 while automatic updates, AI, accounts, and payments are paused, the review post's URL answered 503 (This feature is temporarily unavailable, with some archive pages not available yet) on 2026-11-24, and its audit page for multi, still served from that frozen catalog, no longer carries the block on auto-install pending source review, only a source record reading AI review on file with no additional notes recorded.
A Hacker News search re-run on 2026-12-05 still returns zero threads.
The repo was renamed from szarkans/multi-code-review to szarkans/multi (the old URL redirects), so third-party citations under either name resolve to one project.
The October 22 v1.20.x pair widened the review and closed a leak: v1.20.0 puts the ponytail lens's defect findings through the same code check instead of filing them all under the simplicity section, adds load-scale bugs (check-then-write races, lists that only grow, a query per item) to what reviewers hunt, and makes single-reviewer findings state what stays broken if unfixed, and v1.20.1 gives each reviewer CLI only its own key, where before every reviewer's environment carried every key in providers.env, printable with `env`.
The November 2 v1.21.x train made the plugin installable beyond Claude Code and Codex (v1.21.0: omp and OpenCode install multi as a native plugin, one skills list driving all four harnesses), fixed harness detection when one CLI starts inside another (v1.21.1), and fixed the agy backend on version-manager installs (v1.21.2), that last one found by a live three-model review of the two prior releases, the tool reviewing its own output.
The November 17 to 18 v1.22.0 to v1.25.0 train added the Devin CLI as a reviewer backend (v1.22.0: SWE-2 model ids, at most one per backend, the reviewed repo's own `.devin/` config unable to reopen the plugin's forced read-only config), closed a family of agy read-only-gate bypasses that reached `.env` files through shell globs, brace alternation, recursive-grep long-option prefixes, and git blob arguments while making backend failure markers state plainly what killed them (v1.23.0), started a run journal under `$MULTI_HOME/journal` that survives the seven-day `/tmp` cleanup, with one index row per run recording the exact prompt and each backend's model, status, token usage, and training verdict (v1.24.0), and tagged a `claude` backend riding the user's own subscription (v1.25.0, tagged November 18 with its release page not yet published).
The December 3 commit on main (315efeb, titled 1.26.0) is the next release waiting for its tag: per its own message it adds agy and Devin host detection, `opencode plugin add`, and one-line installs for every harness, then folds fixes from an audit of eleven days of run journal (268 runs, re-checked by a separate model), among them a journal regex that had cut paths to one letter in 110 of 1,012 findings, an API Error in the first bytes of a backend's output now counted as the backend dying rather than answering (121 archived ok runs were error pages), Devin retries on rate limits and empty responses, OpenCode isolation that now holds (an empty config directory and a disabled Claude Code import, after the audit measured user plugins, skills, and instructions loading into reviewers), and a per-model timeout documented across fallback chains; the commit is Devin-generated and closes with a four-model self-review that found eight bugs in its own fixes.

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

Does not apply: multi is free under MIT and bills nothing itself; costs are your own model subscriptions and API keys (the author's table puts a normal-depth review at about $3.50 of Claude usage per case plus cents for the external backends).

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

## See also

- [roborev](../roborev/index.md) - the other review-with-your-own-models tool, daemon versus on-demand
- [OpenQodex](../openqodex/index.md) - the other local pre-merge gate, scanner-plus-one-reviewer versus many reviewers
- [Greptile](../greptile/index.md) - the hosted agent-swarm rival whose reviews multi deliberately does not learn from
- [OpenSwarm](../openswarm/index.md) - the single-reviewer gate that wraps one provider in a fix-and-re-review loop, where multi reads several model families in parallel
- [Code Review Feature Matrix](../code-review-feature-matrix/index.md) - where multi now sits among the category's members
- [Rethinking Code Review in the Age of LLMs](../../../rethinking-code-review-in-the-age-of-llms/index.md) - the corpus essay on what review means when agents write the code

## References

- https://github.com/szarkans/multi - repo facts: 23 stars, 2 forks, MIT, created 2026-07-05, renamed from multi-code-review (GitHub API, as of 2026-10-16, re-queried 2026-10-22, 2026-10-30, 2026-11-05, 2026-11-13, 2026-11-18, 2026-11-24: pushed 2026-11-18, 2026-12-04: pushed 2026-12-03, and 2026-12-05: pushed 2026-12-03)
- https://raw.githubusercontent.com/szarkans/multi/main/README.md - the bucketed report, backends, profiles, depth knob, loop mode, and the training-use table, re-fetched 2026-10-30; re-fetched 2026-11-13 (content unchanged in substance, with Russian and Chinese translation links added at the top); re-fetched 2026-11-18 (material change: the eval headline now says 16 cases, the backend type list grew devin, the command table added ask, skill, check-if-done, and adhd, and the single-model refusal wording is gone); re-fetched 2026-11-24 (unchanged); re-fetched 2026-12-04 (one-line install commands now listed for seven harnesses: Claude Code, Codex, agy, OpenCode, omp, Devin, and Gemini); re-fetched 2026-12-05 (unchanged, the file's last commit still the December 3 commit)
- https://raw.githubusercontent.com/szarkans/multi/main/evals/RESULTS.md - the eval protocol: red-green bug corpus, blind majority grading, the fix-revert exam discarded as broken, and the limitations list, re-fetched 2026-10-30 (unchanged, last update still 2026-09-24); re-fetched 2026-11-13, unchanged; re-fetched 2026-11-18, unchanged (last update still 2026-09-24, the 16-bug 29-versus-14 table standing); re-fetched 2026-11-24, unchanged; re-fetched 2026-12-05, unchanged (the file's last commit still 2026-09-24)
- https://raw.githubusercontent.com/szarkans/multi/main/config.example.toml - the backend and profile configuration surface, re-fetched 2026-10-30 and 2026-11-13 (unchanged); re-fetched 2026-11-18 (now documents eight backend types including devin, the avoid time-window option, and a documented `solo` one-backend profile); re-fetched 2026-11-24 (unchanged); re-fetched 2026-12-05 (unchanged, last commit 2026-11-18)
- https://raw.githubusercontent.com/szarkans/multi/main/INSTALL.md - the non-marketplace install path for other hosts, re-fetched 2026-10-30 (unchanged), 2026-11-13 (unchanged), 2026-11-24 (unchanged), and 2026-12-05 (unchanged, its last commit the December 3 commit)
- https://api.github.com/repos/szarkans/multi/tags - 35 tagged releases, v1.25.0 the newest tag (GitHub API, as of 2026-10-16 with 24 tags, re-fetched 2026-10-22 with 26, 2026-10-30 with 28, 2026-11-05 and 2026-11-13 with 31, 2026-11-18 with 35, v1.22.0 through v1.25.0 added, 2026-11-24 with 35, 2026-12-04 with 35, and 2026-12-05 with 35, v1.25.0 still the newest tag)
- https://api.github.com/repos/szarkans/multi/releases?per_page=3 - the release notes behind v1.20.0 (ponytail-5 triage, load-scale review scope, cost-of-not-fixing lines), v1.20.1 (per-reviewer key isolation), the November 2, 2026 v1.21.x train (native omp and OpenCode install hosts, harness-detection fix, agy version-manager fix), and the November 17 to 18, 2026 v1.22.0 to v1.24.0 train (the Devin CLI backend, the agy gate bypass fixes and plainly-stated backend-death markers, the run journal), fetched 2026-10-30, re-fetched 2026-11-05 and 2026-11-13, and re-fetched 2026-11-18 (v1.24.0 the newest published release; v1.25.0 tagged on main the same day with no release page yet); re-fetched 2026-11-24, 2026-12-04, and 2026-12-05 (v1.24.0 still the newest published release, v1.25.0 still without a release page)
- https://www.openagentskill.com/blog/introducing-szarkans-multi-code-review - the August 28, 2026 review: disagreement as signal, track-don't-adopt conclusion, fetched 2026-10-16; the post was removed from the registry's blog (404, re-checked 2026-10-22 and 2026-10-30) and restored by 2026-11-13 (the 2026-11-13 re-fetch serves the same August 28, 2026 post with its conclusion unchanged); on 2026-11-24 the URL answered 503 (This feature is temporarily unavailable, some archive pages are not available yet) after the registry paused its services, and 503 again on 2026-12-04 and 2026-12-05 <!-- preflight-allow: https://www.openagentskill.com/blog/introducing-szarkans-multi-code-review -->
- https://www.openagentskill.com/skills/szarkans-multi-code-review - the registry's audit page: shell and credential surface flagged, low-adoption signals stated, fetched 2026-10-16, re-fetched 2026-10-22 (now also blocking auto-install pending source review); the 2026-10-30 re-fetch returned 503 and the 2026-11-13 re-fetch found the audit live again, still blocking auto-install pending source review; the 2026-11-24 re-fetch found the registry paused (catalog recorded 2026-11-21) and the page's source record reading AI review on file with no additional notes recorded, the auto-install block wording gone; the 2026-12-05 re-fetch found the same frozen page (catalog captured 2026-11-21, the source record still reading AI review on file)
- https://www.openagentskill.com/ - the registry's homepage as of 2026-11-24: browsing and search open from a catalog recorded on 2026-11-21, automatic updates, AI, accounts, and payments paused, fetched 2026-11-24 and re-fetched 2026-12-05 (still paused)
- https://api.github.com/repos/szarkans/multi/commits/315efeb - the December 3, 2026 commit on main titled 1.26.0 (agy and Devin host detection, `opencode plugin add`, one-line installs, and the journal-audit fixes), Devin-generated, untagged, fetched 2026-12-04 through the authenticated API and re-fetched 2026-12-05, still main's newest commit
- https://hn.algolia.com/api/v1/search?query=szarkans%20multi&tags=story - the coverage search that returned zero threads (queried 2026-10-16, re-queried 2026-10-22, 2026-10-30, 2026-11-13, 2026-11-24, and 2026-12-05, still zero)
