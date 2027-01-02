---
title: Mycelium
created: 2026-10-16
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, product-discovery, claude-code-plugin, llm=glm-5.4, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers building agent-built products who want discovery enforced in the harness,
  not suggested in a prompt.
  Assumes you know what a Claude Code plugin and a spec contract are.
---

Mycelium is a MIT Claude Code plugin that structurally gates implementation on a discovery contract: the agent cannot create a new source file until four questions (what is the problem, who has it, what are you assuming, what would show you wrong) are answered into YAML the repo keeps.

**The gate is hooks, not prose: it holds the agent's first source file until the brief exists, and the brief grades its own evidence (`validated: false`, `strength: speculation`), so the spec records how much is known, not only what is planned.**

## What it is

A plugin installed through Claude Code's marketplace (`/plugin marketplace add haabe/mycelium`) from Håvard Bartnes (haabe), with the files and skills documented as porting to OpenCode, Codex, and Cursor.
`/mycelium:start` sets up the `.claude/` state and asks the four questions once per repo, writing `.claude/canvas/purpose.yml` and `jobs-to-be-done.yml`, a decision log at `.claude/harness/decision-log.md`, and delivery diamonds at `.claude/diamonds/active.yml`.
Sixty-three optional skills carry the method above the gate, grouped across six layers from purpose (L0) to market (L5) and named for their theories: Jobs To Be Done, Wardley maps, Cynefin, DORA, Opportunity Solution Trees.
The standing cost is about six thousand tokens of context per session, always on.

## Status

**Active.**
Pushed 2026-12-29 (as of 2026-12-30), with work items still landing, the latest #322 (2026-12-15).
Latest release v0.339.12, published 2026-12-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=haabe/mycelium&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=haabe/mycelium&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=haabe/mycelium&type=date&legend=top-left" />
</picture>

## Strengths

- **The gate is structural**: harness hooks hold the agent's first new source file until the brief exists, which no advisory prompt convention can promise, and a repo that already has a dozen source files is asked once, ever.
- **The artifact grades its own evidence**: `validated` and `strength` fields, with the public vibe-rant canvas marking its own idea at 0.15 confidence, give the spec an epistemic state the other members' artifacts lack.
- The steward publishes his failures: the killed macOS file-viewer receipt, and the stated falsifier that you should uninstall it and say so if the brief never once changes what you build across three projects.
- Leaving is clean: uninstall leaves the canvas as plain YAML that reads without the plugin, skip acks exist for untracked work, and the agent cannot write either without asking.

## Cautions

- The four questions run once per repo, by the author's own admission: nothing brings you back in November to check the assumptions you wrote in August, so it buys one good discovery pass unless you supply the loop.
- **Zero independent coverage**: one self-published Show HN thread, no write-ups anywhere, and an adoption record that is nearly all the steward's own, the profile that has kept thinner records out of other categories.
- The gate leaks by design: scaffolder and clone commands still write files past it, hand-committed code is unchecked unless setup adds the git check, and code declared prototype is free.
- Pre-1.0 churn is explicit, Claude Code turns auto-update on only for its own marketplaces by default, and the always-on token cost shows up on long sessions.

## Pricing

Does not apply: MIT, free, no paid tier.
The author states that if a business case exists underneath all this it is still worth giving away, and that he is not looking hard for one.

## Compared to

- [Intent-Router](../intent-router/index.md): the nearest gate-kind member, and the difference is the scope of the contract; Intent-Router compiles one request into a typed spec and checks the delivery against it, Mycelium compiles the product's purpose into an evidence-graded brief and holds the first file on it, so choose Intent-Router for per-request clarification and Mycelium for repo-level discovery discipline.
- [OpenSpec](../openspec/index.md): the brownfield spec-writing member; OpenSpec's delta proposals govern change to code that exists, Mycelium's canvas governs whether the thing should exist at all.
- [BMad Method](../bmad-method/index.md): the sized-ceremony method; BMad runs a team process with roles and retrospectives, Mycelium is one solo founder's gate with 63 skills you may never invoke.

## Bottom line

**Recommended for solo builders starting agent-built products who want the discovery questions structurally in the agent's way, at the price of ten minutes up front and about six thousand tokens a session.**
Not for teams needing a stable interface (pre-1.0, schema moves between minors), throughput work with the decision already made (the author routes you elsewhere himself), or anyone who requires independent validation before adopting.

## Changes

- 2026-10-16 - Created from the awesome-claude-code addition the cross-category scanner flagged, admitted under the Intent-Router gate-kind precedent (a spec contract is spec-driven even when tracker-adjacent), with the zero-coverage record as the critical angle.
- 2026-10-21 - Recorded the v0.328.1 and v0.328.2 releases (both 2026-10-20): the OpenCode 2.x plugin port now guards `write` as well as `edit`, extending the structural gate past Claude Code.
- 2026-10-23 - Recorded the v0.328.3 through v0.328.5 releases (2026-10-21 to 23): a Mistral Vibe page after the Vibe port measured as loading nothing, diamond skills that stop for the person's own judgment before showing analysis, and a session-start hook naming the next canvas-health advisory.
- 2026-10-25 - Recorded the v0.329.x and v0.330.x releases (2026-10-23 to 24): review cadences became data with an adaptive corrections-audit cadence, and the canvas gate now refuses a subagent's writes to the canvas and diamonds files on Claude Code, closing the enforcement gap the founder's own audit found.
- 2026-10-31 - Recorded the v0.331.0 release (2026-10-28: the release and scale-lock gates read each safety skill's own assessment record, so a Privacy, Service Quality, or Explainability pass without every principle judged with evidence refuses the next release).
- 2026-11-01 - Recorded the v0.332.0 release (2026-10-31: a native Agent Plugins 1.0 manifest, so the Mistral Vibe port loads the plugin as shipped and the gates run there for the first time; Vibe binds no hooks a plugin ships, so the earlier workaround loaded the skills only).
- 2026-11-07 - Recorded the v0.333.0 through v0.334.1 releases (all 2026-11-06: scored keys moved into dated notes with the reading checks fixed, the `scenario_gap` field declared and counted, and the eighth xai-check measuring 0.311.0's citation requirement at 284 of 284 Next lines alongside the first blind-prediction faithfulness audit).
- 2026-11-12 - Recorded the v0.335.0 release (2026-11-12: the hooks run on the Python 3.9 a stock Mac ships, where 3.11-only forms had seven modules failing import with the fire logs discarding their errors and the gates silently not running, now checked in CI by importing all 68 hook modules under an older Python, beside atomic session-check writes and shell-safety rules that read commands instead of quoted text).
- 2026-11-13 - Recorded the v0.336.0 and v0.337.0 releases (both 2026-11-12: the second and third upstream-candidate triage releases shipped together, with Monitor-command changes compared at turn end and the gate's own preflight no longer spending background checks, then the twenty design rulings from the maintainer's interview built as changes, including a team-only exposure its own L3 trial, a default blind second view after wardley-map that can only raise concerns, and handoff take-away files).
- 2026-11-14 - Recorded the v0.337.1 release (2026-11-13: a self-audit of the plugin and the dogfood project whose correction counters in session start, session end, and reflexion reconciliation now count entries the way the prompt line does, a dated-heading or dated-bullet correction now answers a reflexion with the ledger naming its counter baseline, and the stale pages fixed, the 45-skills claim against 63 among them).
- 2026-11-29 - Rotation re-verification of every cited source (all alive: the repository API, the README, get-started, the skills docs, the releases feed, the vibe-rant and minilisp canvases, the awesome-claude-code listing, and both HN searches): recorded the v0.337.2 through v0.337.5 releases (2026-11-25 to 27, the four blind-read-found fixes to the commit and push secret scan).
- 2026-12-04 - Recorded the v0.337.6 through v0.337.8 releases (2026-12-02: the threat-model page's stale secret-leakage section corrected, the secret scanner's stop message reworded with the guard unchanged, and the system card and hooks page now stating that an undated delivery-skip ack lifts the build and release gates for 14 days from a date file an agent can reset).
- 2026-12-05 - Recorded the v0.337.9 release (2026-12-05: every hook reaches Mycelium's own Python environment when the `python3` on `PATH` cannot import yaml, session start says `CANVAS NOT READ` instead of reporting a canvas it could not read as never assessed, and the contract's first part names that interpreter for the agent, no gate deciding differently).
- 2026-12-08 - Recorded the v0.337.10 release (2026-12-06: a landed closing-path input is said at the write through a `--landed` mode of `derive_closing_path.py` and one post-write hook line, and `/mycelium:log-evidence` reads the task's `on_close` stamp; advisory, no gate decides differently).
- 2026-12-09 - Recorded the v0.337.11 release (2026-12-08: three pages corrected so the scope hold's row says it holds no write under `.claude/` except the diamonds-file write, after a third-party check against the published plugin found the old unconditional sentence untrue; docs-only, no gate decides differently).
- 2026-12-14 - Rotation re-verification of every cited source (the repo API reference read through the authenticated API after its 403 in the batch, all others alive): recorded the releases through v0.338.0 (2026-12-09: the intake format making the interview skippable, v0.337.12 reconciling the two files that rated the same evidence differently).
- 2026-12-16 - Recorded the v0.338.1 and v0.338.2 releases (both 2026-12-15: parking a diamond keeps the cover of work that is live and opencode gets the scripts its skills run; ICE compares totals only inside a confidence group and arriving with a solution is no longer called the failure), the train's head moving from v0.338.0, and refreshed the status date (pushed 2026-12-15).
- 2026-12-17 - Recorded the v0.339.0 and v0.339.1 releases (both 2026-12-17: the founder-decided wrong-point rule, the idea bank taking untested ideas, the L3-verdict lock, and the SECURITY.md local-only corrections in v0.339.0; then the wording-only README and PRIVACY.md corrections in v0.339.1 after Anthropic's plugin directory refused v0.339.0 and v0.338.7 over local-only statements), the train's head moving from v0.338.2, and refreshed the status date (pushed 2026-12-17).
- 2026-12-22 - Recorded the v0.339.2 and v0.339.3 releases (both 2026-12-21, wording-only with no hook or script changes: v0.339.2's NN/g sludge pass over one harness page and seven skills, then v0.339.3's six-reading-pass sweep correcting about 150 untrue, stale, or contradicted statements across 39 skill files and 33 other pages), the train's head moving from v0.339.1, and refreshed the status date (pushed 2026-12-21).
- 2026-12-26 - Rotation re-verification of every cited source (all alive, the footprint check still returning only the steward's own Show HN beside unrelated same-name projects) and recorded the v0.339.4 and v0.339.5 releases (both 2026-12-25: session start no longer waiting on the YAML parser, the scripts a hook runs moved onto one helper with a crashing check refusing, then every YAML read in the plugin going through that helper), the train's head moving from v0.339.3, and refreshed the status date (pushed 2026-12-25).
- 2026-12-27 - Recorded the v0.339.6 through v0.339.9 releases (all 2026-12-26: session start's inline hook Python gathered into one tested file with the hooks naming the files they could not read, the turn-end check surviving an unparseable diamonds file, the last fourteen hooks and three shell libraries moved off inline Python so no hook carries any, and the three largest scripts divided into modules with their names and command lines kept) and refreshed the status date (pushed 2026-12-26).
- 2026-12-28 - Recorded the v0.339.10 and v0.339.11 releases (both 2026-12-27: next_item.py no longer waiting without end on a still-open input, and git started in one place with the git-safe overrides no longer written into the process environment) and refreshed the status date (pushed 2026-12-27).
- 2026-12-30 - Recorded the v0.339.12 release (2026-12-29: three fix-shaped findings from the open list fixed and the manifest naming the hosts the plugin reaches, with setup installing jsonschema and referencing in a second step so a failed step leaves the gates' PyYAML in place, the security review asking about data rules and spend, and the trust document dropping the tag-wrapping claim), the train's head moving from v0.339.11, and refreshed the status date (pushed 2026-12-29).
- 2026-12-31 - Repaired a paren nesting defect in the Status chain (the v0.337.10 description's closing parenthesis had no opener, leaving the section one paren short); no facts changed.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Intent-Router](../intent-router/index.md) - the nearest gate-kind member, request-scoped where Mycelium is product-scoped
- [OpenSpec](../openspec/index.md) - the brownfield spec ledger, change-scoped where Mycelium is existence-scoped
- [BMad Method](../bmad-method/index.md) - the team-sized method this solo gate contrasts with
- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category comparison this note joins
- [HermesGate](../../evaluation-review/hermes-gate/index.md) - the 3-star gate whose admission precedent this note rides

## References

- https://api.github.com/repos/haabe/mycelium - repository API: MIT, created 2026-04-07, pushed 2026-12-29
- https://raw.githubusercontent.com/haabe/mycelium/main/README.md - the gate design, artifact model, token cost, falsifier, six layers, porting, and when-to-use-something-else routing
- https://raw.githubusercontent.com/haabe/mycelium/main/docs/get-started.md - install, the four questions, artifact paths, gate behavior, and the skip-ack files
- https://raw.githubusercontent.com/haabe/mycelium/main/docs/skills/README.md - the 63-skill index, layer model, and theory attributions
- https://api.github.com/repos/haabe/mycelium/releases - the release train through v0.339.12 (2026-12-29), the newest
- https://github.com/haabe/vibe-rant - the steward's public canvas repository (0 stars, 1 commit)
- https://raw.githubusercontent.com/haabe/vibe-rant/main/.claude/canvas/purpose.yml - the evidence fields (`validated: false`, `strength: speculation`) in the published artifact
- https://raw.githubusercontent.com/dagfinndybvig/minilisp/main/.claude/canvas/gist.yml - the one stranger's public canvas, grounding the third-party-use record
- https://raw.githubusercontent.com/hesreallyhim/awesome-claude-code/main/README.md - the listing entry naming the steward and the four-question gate
- https://hn.algolia.com/api/v1/search?query=mycelium%20claude&hitsPerPage=8 - the footprint check: only the maintainer's Show HN at 1 point and 0 comments, the zero-coverage record
- https://github.com/haabe/mycelium/releases/tag/v0.337.9 - the v0.337.9 release notes, fetched 2026-12-05
