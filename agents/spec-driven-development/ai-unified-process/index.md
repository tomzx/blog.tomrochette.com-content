---
title: AI Unified Process
created: 2026-10-17
updated: 2026-12-25
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, use-cases, methodology, rup, open-source, llm=glm-5.4]
readability: 3
audience_notes: >
  Engineers and analysts choosing a whole-method spec-driven workflow and wondering what the Rational Unified Process looks like when coding agents do the consistency work.
  Assumes you know what a use case and a review gate are.
---

AI Unified Process (AIUP) is Simon Martinelli's requirements-first, Apache-2.0 methodology that keeps use cases as the living source of truth, generates code and tests from them with coding agents, and audits the result back against the spec, distributed as agent plugins and skills for Claude Code, Codex, Cursor, Copilot, Gemini CLI, and OpenCode.

**AIUP is this category's clearest inversion: where every other column treats the spec as input to code, it declares the code the current implementation of the spec, and it arrives with the category's first published textbook (the steward's own Apress book on the method) and a Rational Unified Process lineage.**

## What it is

An open-source plugin set (`aiup-core` plus eight layer plugins) installed per agent from its marketplace or as manual skill files, the Tessl registry path dropped in v3.27.0.
`aiup-core` owns the stack-independent path: `/requirements` builds the catalog from `docs/vision.md`, then `/entity-model`, `/use-case-diagram`, `/use-case-spec` (which asks up to five questions whose answers change the spec before writing), `/business-process`, `/test-case`, `/spec-review`, and `/reverse-engineer` for existing codebases.
Construction continues with layer plugins (Flyway, jOOQ, JPA, Spring Boot, Vaadin, Angular, Playwright, Shadleaf), one per technical layer, combined per project and recorded by `/stack`; the two original combined stack plugins (Vaadin/jOOQ, Angular/JPA) are deprecated and leave with `aiup-core` 4.0.0, while Blazor/.NET and NestJS/Next.js remain combined.
Artifacts carry stable identifiers (FR-\*, UC-\*, BR-\*, TC-\*) referenced downstream once, with code markers such as `// UC-005 BR-003: ...` and test annotations tying every business rule to its implementation.
Coverage moved into core with the layer model: `/use-case-coverage` judges implementation and tests together, and the read-only `uc-coverage` sub-agent survives in the two deprecated combined plugins until 4.0.0 removes them.

## Status

Active and authored: 146 stars, 26 forks, and 4 open issues as of 2026-10-31, Apache-2.0, created 2026-02-28 (star and fork counts unchanged from the 2026-10-17 baseline); as of 2026-12-20, pushed 2026-12-19 with aiup-core v3.31.0 (2026-12-19: a calmer /spec-review, fewer warnings, no extra rounds, and one Next line) the newest release, on top of the fourteenth release wave on 2026-12-12 to 13 (aiup-core v3.30.0 shipping the spec-review-round-reduction work as fewer /spec-review and /use-case-spec rounds per use case and naming /coverage-check for aiup-blazor-dotnet projects beside the layer catalog's npx-skills install note, v3.30.1 carrying the harness audit's leaner coverage auditor, contract check, and sweep and /entity-model and /use-case-spec triggering on the kind of request, aiup-blazor-dotnet v0.13.0 giving the plugin its own /coverage-check audit with the uc-coverage agent that moves a use case to Tested and dropping Tessl for the npx-skills install, v0.13.1 enforcing the actor's role in the page and the handler and routing external calls through a port with a fake for the tests, and a six-plugin patch wave, vaadin v3.7.4, vaadin-jooq v2.25.10, shadleaf v0.2.1 adding hx:post confirmation dialogs and typed form controls to page tests, playwright v3.5.4, nestjs-nextjs v0.10.5, and angular-jpa v0.12.10, each naming a test case journey after the journey it tests, the default branch carrying the Werkstatt eval work (fixture projects and hidden tests, sessions recording their effort level, and generate runs defaulting to claude-opus-5-5 like the Werkstatt) past the release) on top of the thirteenth release wave on 2026-12-10 (aiup-core v3.29.0 listing aiup-shadleaf in the layer catalog and its combinations, and aiup-shadleaf v0.2.0 adding /shadleaf-ui, /shadleaf-ui-test, and /shadleaf-e2e-test for Shadleaf on Spring MVC and Thymeleaf) on top of aiup-core v3.28.0 (2026-12-08: any in-process UI can sit on the persistence layer, and `/release-notes` without a tag always offers the first-release choice) and v3.27.1 (2026-12-07: an architecture decision hand-off quotes the user's reason and the eval setup restores Git history) on top of the twelfth release wave on 2026-12-06 to 08 (aiup-core v3.24.0 linking only testable NFRs to a use case and showing the ADRs of system-wide requirements in the coverage, v3.25.0 naming what changed in a use case and auditing only that, v3.26.0 having `/next` lead to an answered question before the tests, performance NFRs system-wide, and the entity model follow the requirements, and v3.27.0 running the semantic review of `/spec-review` in a read-only sub-agent and dropping Tessl, the other agents installing through npx skills; beside aiup-flyway v3.6.0 writing one migration script per change, aiup-vaadin v3.7.3 and aiup-playwright v3.5.3 treating a seeded test account as test data, aiup-nestjs-nextjs v0.10.4 treating performance NFRs as system-wide, aiup-blazor-dotnet v0.12.6 handing off to /use-case-spec after an answered question, aiup-vaadin-jooq v2.25.8 and aiup-angular-jpa v0.12.8 whose coverage agents no longer call a linked system-wide NFR wrongly linked, and aiup-jpa and aiup-jooq v3.5.3 naming the UI, not a Vaadin Flow view, as the repository rule without a service layer and dropping Tessl; the default branch then carrying the #88 and #93 wording merges) on top of two aiup-core patches on 2026-12-02 and 2026-12-04 (v3.23.1 loading sibling scripts from a fixed path, never by glob, and v3.23.2 running sibling skill scripts the same way, no layer plugin released beside them) on top of the eleventh release wave on 2026-12-01 (aiup-core v3.23.0 suggesting a status after a spec change and reminding to commit one, and renaming its spec-lint messages for SUBBULLET_FLATTENED, NUMBERING, and RULE_NUMBERING so projects with a lint baseline run `spec_lint.py --update-baseline` once, beside layer-plugin patches moving use-case traceability annotations into test sources and keeping eval scenarios outside the plugin folders: aiup-vaadin v3.7.2, aiup-vaadin-jooq v2.25.7, aiup-blazor-dotnet v0.12.5, and aiup-angular-jpa v0.12.7) following the tenth release wave on 2026-11-25 to 26 (aiup-core v3.22.0 adding an optional Assigned to line and keeping groups of entities under second-level headings, beside a layer-plugin fix wave on 2026-11-25: aiup-spring-boot v3.7.2 handing off to the UI test skill above the service integration layer, and aiup-jpa, aiup-jooq, and aiup-drizzle v3.5.2 naming the Integration layer row a use case is tested in as Next) following the ninth release wave on 2026-11-22 to 24 (aiup-core v3.21.0 leaving a reviewed use case waiting for the product owner's approval instead of another review, v3.21.1 reporting the outcomes the requirements leave open instead of deciding them, v3.21.2 accounting for every use case in a proposal and saying why one is left out, v3.21.3 naming the event that resumes a waiting process and the record it carries, and v3.21.4 writing each layer's Handover block into the reply, with evals that run without Tessl and judge each criterion on the right file merged to the default branch on 2026-11-25 and named in no aiup-core release note since) following the eighth release wave on 2026-11-16 to 17 (aiup-core v3.19.1 matching actors whose name carries a note in parentheses during spec review, v3.20.0 warning when a use case's diagram color no longer matches its status, and v3.20.1 ignoring deeper relative links after a move into a module folder) following the seventh release wave on 2026-11-14 (aiup-core v3.19.0: /use-case-coverage and /test-case-coverage save the audit as an HTML page) following the sixth release wave on 2026-11-12 (aiup-core v3.17.1 and v3.18.0: open questions render one field per line, `/next` names `/stack` right after the entity model, use-case specs write only business-realistic alternative flows, and one session per skill run, with layer-plugin patches beside) following the fifth coordinated wave on 2026-11-10 to 11 (aiup-core v3.16.0 and v3.16.1: `/test-case` now updates an existing test case, `/architecture-decision` links an ADR to a requirement, the test orchestrators check the specification's status first, the legacy German GR-NNN business-rule prefix is dropped, and the use-case diagram draws each use case in the color of its status, with `run-local.sh` running the Werkstatt on your own machine and patch waves to the layer plugins) on top of the waves that rebuilt the plugin model, deprecated the two combined stack plugins, and shipped contract-first REST construction (2026-10-27 to 28: Vaadin v3.4.0, Spring Boot v3.4.1, Playwright v3.2.1).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=AI-Unified-Process/marketplace&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=AI-Unified-Process/marketplace&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=AI-Unified-Process/marketplace&type=date&legend=top-left" />
</picture>

**The adoption case rests on named field use rather than stars: reference customers (WBS GRUPPE, Zooey GmbH, centeractive), community-contributed stack plugins (aiup-shadleaf the newest), an independent endorsement in the Ask HN spec-driven thread (2026-09-09), and a public third-party field report (a 13-use-case case-management build whose coverage audit caught three gaps the agent then closed).**
It has no Hacker News thread of its own, and the name collides with an unrelated `aiup.dev` story, so searching for coverage takes care.
Martinelli self-places it at "spec-anchored, not spec-first", the middle level of Birgitta Böckeler's three-level framing of spec-driven development.

## Strengths

- The code-serves-the-spec inversion is carried by machinery, not prose: `spec_lint.py` fails CI on broken identifiers, requirement status is derived from the use cases with a drift warning, and `/coverage-check` maps every use-case unit onto the code and tests that realize it.
- Traceability is bidirectional by design: references are written downstream once and the reverse direction is computed, so "why does this exist" is one command (`spec_lint --trace --only FR-014`).
- Brownfield is a first-class workflow: `/reverse-engineer` recovers entity and use-case baselines from an existing codebase.
- Steward credibility: a Java Champion training teams on exactly this method, with named reference teams, a tutorial, videos, and a book behind it.

## Cautions

- 146 stars is among the smallest adoption figures in this category, and the visible adoption sits inside the German-speaking Java and Vaadin consulting orbit the stack plugins encode.
- The full artifact chain (vision, catalog, entity model, diagram, use cases, processes, test cases) is heavyweight, nothing sizes it down for small changes, and the field report is blunt that in production work the review time must actually be spent.
- The coverage audit just changed homes: layer-plugin projects get `/use-case-coverage` in core, but projects on the deprecated combined plugins must migrate before core 4.0.0 removes their `uc-coverage` agent.
- Solo steward with paid training and a private-beta Studio around the method, and Apache-2.0 with NOTICE and trademark terms on derived works, unlike this category's MIT norm.

## Pricing

The plugins and the Navigator IDE plugin are free and open source under Apache-2.0.
Training is the paid surface: an in-house workshop at CHF 4,400 per day for up to 10 people, and online sessions from $290 (as of 2026-10-17).
AI Unified Studio, the web workspace for non-developer stakeholders, is private beta by invitation with no published price, and the Apress book is sold separately; the Leanpub use-case guide is free.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-17 | All | Baseline at creation: plugins and Navigator free (Apache-2.0), in-house workshop CHF 4,400 per day up to 10 people, online sessions from $290, Studio unpriced in private beta. | [unifiedprocess.ai](https://unifiedprocess.ai/) |

## Compared to

- [BMad Method](../bmad-method/index.md): the other whole-method column; BMad right-sizes the ceremony and stays code-first, AIUP runs a fixed requirements-to-construction chain with the spec on top.
- [GitHub Spec Kit](../spec-kit/index.md): scaffolds conventions per change and leaves the spec behind; AIUP keeps the spec anchored for the system's life and reconciles code to it.
- [OpenSpec](../openspec/index.md): versions the spec as change deltas; AIUP versions behavior as use cases and treats code as the derivative.

## Bottom line

**Recommended for analyst-plus-developer teams on the supported stacks, especially modernizing business applications where the requirements should outlive the framework.**
Not for solo or small-change work, and not for stacks without a plugin, where the method ends at documented specifications.
The disagreeable claim I will defend: spec-kit taught the industry to write specs before code, but AIUP's direction, code as the current implementation of a living spec, is where this category's survivors are heading, and the book-plus-audit combination is the first serious attempt to make that teachable.

## Changes

- 2026-10-17 - Created from the Engineering4AI awesome-list entrant scan, profiling AI-Unified-Process/marketplace as the category's requirements-centric, RUP-lineage column.
- 2026-10-25 - Recorded the 2026-10-24 release wave: the plugin model rebuilt from four combined stack plugins to seven layer plugins combined per project (`/stack` records the combination), `aiup-core` v3.1.0 (per-module reverse-engineering, coverage evidence from NFR and constraint ids), and the Vaadin/jOOQ and Angular/JPA combined plugins deprecated ahead of removal in core 4.0.0, with `/use-case-coverage` moving the coverage audit into core.
- 2026-10-31 - Rotation re-verification of every cited source (all alive, the field report and footprint unchanged, pricing unchanged on the site): recorded the third release wave (2026-10-27 to 28: Vaadin v3.4.0, Spring Boot v3.4.1, Playwright v3.2.1, contract-first REST construction from OpenAPI contracts, mockup-driven UI layouts) and refreshed the repository facts.
- 2026-11-07 - Recorded the fourth release wave (2026-11-04: aiup-core v3.13.0 with a spec-review warning when a use case changed after its status was set, Vaadin v3.5.0, and patches to the deprecated combined plugins) and refreshed the status date.
- 2026-11-12 - Recorded the fifth release wave (2026-11-10 to 11: aiup-core v3.16.0 and v3.16.1 with test-case updates, ADR-to-requirement links, status-first checks in the test orchestrators, the German GR-NNN business-rule prefix dropped, status-colored use-case diagrams, and the run-local.sh local Werkstatt runner, with layer-plugin patches beside) and refreshed the status date.
- 2026-11-13 - Recorded the sixth release wave (2026-11-12: aiup-core v3.17.1 rendering open questions one field per line and v3.18.0 naming /stack right after the entity model, writing only business-realistic alternative flows in use-case specs, and running one session per skill run, with layer-plugin patches beside) and refreshed the status date.
- 2026-11-15 - Recorded the seventh release wave (2026-11-14: aiup-core v3.19.0 saving the /use-case-coverage and /test-case-coverage audits as an HTML page) and refreshed the status date.
- 2026-11-21 - Recorded the eighth release wave (2026-11-16 to 17: aiup-core v3.19.1 matching parenthesized actor names, v3.20.0 warning on use-case diagram colors that no longer match their status, and v3.20.1 ignoring deeper relative links after a module-folder move) with the default branch's unreleased open-questions and PlantUML-diagram work beside, and refreshed the status date.
- 2026-11-25 - Rotation re-verification of every cited source (all alive, the site's pricing unchanged at CHF 4,400 per in-house day and online sessions from $290, the HN footprint unchanged): recorded the ninth release wave (2026-11-22 to 24: aiup-core v3.21.0 leaving a reviewed use case waiting for the product owner's approval instead of another review, v3.21.1 reporting the outcomes the requirements leave open, v3.21.2 accounting for every use case in a proposal, v3.21.3 naming the event that resumes a waiting process, and v3.21.4 writing each layer's Handover block into the reply) and refreshed the status date.
- 2026-11-29 - Recorded the tenth release wave (2026-11-25 to 26: aiup-core v3.22.0's optional Assigned to line and entity groups kept under second-level headings, and the layer plugins' 2026-11-25 fixes on the UI-test handoff and the Integration layer row naming).
- 2026-12-02 - Recorded the eleventh release wave (2026-12-01: aiup-core v3.23.0 suggesting a status after a spec change and reminding to commit one, with renamed spec-lint messages asking for one `spec_lint.py --update-baseline` run, and the layer plugins' traceability annotations moved into test sources with eval scenarios kept outside the plugin folders) and reworded the evals clause to what the commit history shows (merged to the default branch 2026-11-25, in no aiup-core release note since).
- 2026-12-04 - Recorded the aiup-core v3.23.1 and v3.23.2 patches (2026-12-02 and 04: sibling skill scripts loaded and run from a fixed path, never by glob) with no layer-plugin release beside them.
- 2026-12-08 - Recorded the twelfth release wave (2026-12-06 to 08: aiup-core v3.24.0 through v3.28.0 on testable NFRs linked to use cases, change-scoped use case audits, `/next` answering a question before the tests, a read-only sub-agent running the `/spec-review` semantic review, the in-process UI on the persistence layer, and `/release-notes` offering the first-release choice; aiup-core v3.27.0 and the jpa and jooq v3.5.3 plugins dropping Tessl, the other agents installing through npx skills; and the flyway, vaadin, playwright, nestjs-nextjs, blazor-dotnet, vaadin-jooq, and angular-jpa plugins beside them).
- 2026-12-11 - Rotation re-verification of every cited source (all alive: the chart URLs live on solo retry, the README read through its raw file, the footprint check re-run with the same one-point aiup.dev collision and no thread of its own, and the release API re-read with per_page=100): recorded the thirteenth release wave (2026-12-10: aiup-core v3.29.0 listing aiup-shadleaf in the layer catalog and its combinations, and aiup-shadleaf v0.2.0 adding /shadleaf-ui, /shadleaf-ui-test, and /shadleaf-e2e-test for Shadleaf on Spring MVC and Thymeleaf), moved the plugin count to eight layer plugins, retired the Tessl-registry install path from What it is, and refreshed the status date.

- 2026-12-14 - Recorded the fourteenth release wave (2026-12-12 to 13: aiup-core v3.30.0 shipping the spec-review round reduction as fewer review rounds and naming /coverage-check, v3.30.1 with the harness audit's leaner coverage auditor and request-kind triggers, aiup-blazor-dotnet v0.13.0 and v0.13.1 adding the /coverage-check audit with the uc-coverage agent and a role-enforcing implement through a port, and a six-plugin patch wave), the Werkstatt eval work and the claude-opus-5-5 default still unreleased on main.
- 2026-12-19 - Rotation re-verification of every cited source (all alive, the release API's head still the 2026-12-13 patch wave at aiup-vaadin v3.7.4 with the repository still pushed 2026-12-13, the HN footprint unchanged); no facts changed.
- 2026-12-20 - Recorded the aiup-core v3.31.0 release (2026-12-19: a calmer /spec-review, fewer warnings, no extra rounds, and one Next line) and refreshed the status date (pushed 2026-12-19).
- 2026-12-25 - Rotation re-verification of every cited source (all alive, the release head unchanged at aiup-core v3.31.0 with the repository still pushed 2026-12-19, the pricing site still reading CHF 4,400 per in-house day and online sessions from $290, the footprint search returning the same collision story and endorsement comment); no facts changed.

## See also

- [BMad Method](../bmad-method/index.md) - the other whole-method column, the agile one where AIUP is the RUP one
- [GitHub Spec Kit](../spec-kit/index.md) - the movement root whose spec-first level AIUP positions itself above
- [Tessl](../tessl/index.md) - the platform whose registry distributes AIUP's plugins
- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/AI-Unified-Process/marketplace - repository, README: plugins, workflow, install surfaces, license (146 stars as of 2026-10-17)
- https://raw.githubusercontent.com/AI-Unified-Process/marketplace/main/docs/workflow.md - the artifact flow, traceability identifiers, spec-review lint, and coverage-check internals
- https://unifiedprocess.ai/ - the methodology site: positioning, testimonials, pricing, the book, and Studio
- https://martinelli.ch/spec-driven-development-with-ai-a-new-approach-and-a-journey-into-the-past/ - the steward's origin post grounding the RUP lineage and the requirements-as-source-of-truth thesis
- https://korhan.org/blog/eine-einfache-fallverwaltung-nach-dem-ai-unified-process/ - the independent field report (2026-10-06), the critical source: coverage findings, the review-time warning, and the spec-gap admissions
- https://api.github.com/repos/AI-Unified-Process/marketplace/releases - the plugin release waves through the aiup-core v3.31.0 head (2026-12-19), re-read 2026-12-25
- https://hn.algolia.com/api/v1/search?query=%22AI+Unified+Process%22&hitsPerPage=8 - the footprint check: one independent endorsement comment, no thread of its own, and the aiup.dev name collision
