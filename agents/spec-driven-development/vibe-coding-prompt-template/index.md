---
title: Vibe Coding Prompt Template
created: 2026-10-07
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, spec-driven-development, prompts, workflow, open-source]
readability: 3
audience_notes: >
  Engineers and non-engineers choosing a spec-first workflow and wondering whether the discipline really needs a CLI.
  Assumes you know what a PRD and a tech design are.
---

Vibe Coding Prompt Template (KhazP) is an MIT-licensed pack of four copy-paste prompts that turns an idea into research findings, a PRD, and a tech design in any chat tool, then hands the artifacts to your coding assistant as instruction files before any code is written.

**It is the zero-install floor of the spec-driven movement: no CLI, no gates, no skills, just a sequence that makes you produce the spec artifacts anyway, and about 3.1k stars say that floor is where a large part of the audience actually lives.**

## What it is

Four self-contained markdown prompts, branded Vibe Workflow and created by Alp Yalay (the KhazP account): Part 1 drafts a research request, Part 2 interviews you into a PRD with must-have boundaries and a Handoff Context block, Part 3 produces a technical design with stack and structure, and Part 4 generates the agent instruction files (`AGENTS.md`, `MEMORY.md`, `REVIEW-CHECKLIST.md`, plus `agent_docs/` briefs) that carry the plan into Claude Code, Cursor, Gemini, ChatGPT, or VS Code.
You paste each prompt into a fresh chat, attach the previous document, and save the result under `docs/` in your project folder.
The Part 2 prompt asks you to self-select your level, vibe-coder, developer, or in between, and tunes its questions accordingly, so the intended reader is explicitly not a staff engineer.
A small npm CLI (`npx vibeworkflow`, v0.4.0) wraps the same flow for people who want it scripted, the repository also bundles optional workflow skills for coding assistants, and the README is direct that no installation is required.

## Status

Active, solo-maintained, and adopted without the front page.
As of 2026-10-14: 3,139 stars and 386 forks since creation on 2025-04-14, MIT, solo author (Alp Yalay, the KhazP account); as of 2026-12-31, pushed 2026-11-17 with release v3.2.0 (2026-11-17, The Fresh-Chat Release) still the newest of nine: Parts 1-3 now work in a fresh chat, carrying their question sets, A/B/C templates, and exact save/attach/next-step instructions so the earlier conversation is no longer needed, Part 4 bundles its AGENTS.md, MEMORY.md, REVIEW-CHECKLIST.md, and agent_docs templates with CI drift-checking them against the repository's own templates, the planning skills gained a Quick, Guided, and Deep router handing off explicitly to vibe-change, vibe-debug, and vibe-verify with one reporting format, vibe-verify can record `npx e2e run` results as behavior evidence, and the CLI ships as vibeworkflow 0.4.0 (doctor checking only the PRD and tech design's JSON metadata for unfilled placeholders).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=KhazP/vibe-coding-prompt-template&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=KhazP/vibe-coding-prompt-template&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=KhazP/vibe-coding-prompt-template&type=date&legend=top-left" />
</picture>

**Its Hacker News footprint is two tiny threads (6 points in April 2025, 2 points in January 2026), so the 3.1k stars accumulated without any front-page moment, and the npm CLI it grew into records only 524 downloads last month (the 2026-12-01 to 2026-12-30 window, re-read 2026-12-31), which says almost everyone uses the raw prompts.**
It entered this category's scan as a Specification Tools entry on the Engineering4AI awesome list.

## Strengths

- **Zero installation is the lowest adoption floor in this category: the whole workflow is four pastes in a chat window, which is why it out-stars several columns with far more machinery.**
- The Handoff Context blocks make each fresh chat inherit the prior decisions, the same durable-context idea BMad sells, implemented as prompt convention.
- The artifact spine (research, PRD, tech design, agent instruction files) is the same spec-before-code sequence the CLIs enforce, so graduating to one later is a lift, not a restart.
- Asking the reader to self-select their level inside the prompt is rare audience-awareness in a category that mostly writes for experts.

## Cautions

- **Nothing enforces anything: there are no gates, no review evidence, no convergence check beyond the model rereading the PRD, so the ceremony is only as strong as the human choosing to paste it.**
- Greenfield only: the flow starts from an idea in a fresh folder, with no path for the existing repos the delta-spec members serve.
- Solo maintainer, a pre-1.0 CLI, and self-reported showcase projects; independent coverage is absent this run, so the claims rest on its own README.
- The spec quality ceiling is the chat model's interviewing skill, unbenchmarkable and unversioned, and the workflow drifts every time the prompts change.

## Pricing

Free and open source under MIT.
Both the prompt pack and the npm CLI are open; no paid tier exists.

## Compared to

- [GitHub Spec Kit](../spec-kit/index.md): the movement root enforces the same sequence through a CLI and templates; choose Spec Kit when the ceremony must be structural, the prompt pack when you want to try spec-first with nothing installed.
- [OpenSpec](../openspec/index.md): the brownfield ledger versions specs across changes on a live repo; the prompt pack is the greenfield idea-stage counterpart.
- [BMad Method](../bmad-method/index.md): the full method packages the same planning conversation into roles and modules; the prompt pack is what remains when you strip the method to its interviews.

## Bottom line

**Recommended for solo and non-expert builders starting a new project who want the spec-before-code discipline without installing anything.**
Not for teams that need gates, review evidence, or brownfield support, and not for anyone whose workflow collapses without enforcement.
The disagreeable claim I will defend: four markdown files out-starring several engineered columns in this category is evidence that the movement's binding constraint is the blank page, not the enforcement, and the tools that win the next year may be the ones that ask the right questions rather than the ones that check the answers.

## Changes

- 2026-10-07 - Created from the awesome-list entrant scan, profiling KhazP/vibe-coding-prompt-template as the category's zero-install prompt-pack column.
- 2026-10-09 - Refreshed counts (npm CLI downloads down to 230 last month); the everyone-uses-the-raw-prompts conclusion stands.
- 2026-10-18 - Rotation re-verification of every cited source: corrected the author attribution (Alp Yalay, the KhazP account), recorded the optional bundled workflow skills beside the CLI, and refreshed the npm figure (165 last month).
- 2026-10-26 - Corrected the star-history chart light-source markup (the light source carried the dark-theme parameter; it now points at the default chart).
- 2026-11-07 - Rotation re-verification of every cited source (all alive: the README, the PRD prompt's audience self-selection and Handoff Context, and both HN threads unchanged, the repository still quiet since 2026-10-04 with v3.1.0 the newest of eight releases); the npm CLI figure moved down to 141 downloads last month and the raw-prompts conclusion stands.
- 2026-11-14 - Rotation re-verification of every cited source (all alive: the README and the PRD prompt unchanged with the audience self-selection and Handoff Context intact, the repository still pushed 2026-10-04 with v3.1.0 the newest of eight releases, both HN threads unchanged); the npm CLI figure moved to 170 downloads last month and the raw-prompts conclusion stands.
- 2026-11-21 - Recorded the v3.2.0 release (2026-11-17, The Fresh-Chat Release: Parts 1-3 working in a fresh chat with their question sets and templates carried in the prompts, Part 4 bundling its instruction-file templates with CI drift checks, a Quick/Guided/Deep router over the planning skills, e2e behavior evidence in vibe-verify, and the CLI shipping as vibeworkflow 0.4.0) and refreshed the npm figure (328 last month).
- 2026-12-02 - Rotation re-verification of every cited source (all alive: the README's Alp Yalay credit and no-install framing, the PRD prompt's audience self-selection and Handoff Context, vibeworkflow 0.4.0 on npm, both HN threads, and the awesome-list entry unchanged, the repository still pushed 2026-11-17 with v3.2.0 the newest of nine releases); the npm CLI figure moved to 316 downloads last month and the raw-prompts conclusion stands.

- 2026-12-10 - Rotation re-verification of every cited source (all alive: the README's no-install framing and four-part workflow table, the PRD prompt's fresh-chat attachment instructions, vibeworkflow 0.4.0 on npm, both HN threads, and the awesome-list entry unchanged with no commits since the 2026-12-09 scan, the repository still pushed 2026-11-17 with v3.2.0 the newest of nine releases); the npm CLI figure moved to 329 downloads last month and the raw-prompts conclusion stands.
- 2026-12-16 - Rotation re-verification of every cited source (all alive: the README's fresh-chat framing and four-part workflow, the PRD prompt, vibeworkflow 0.4.0 on npm, both HN threads, and the awesome-list entry, the repository still pushed 2026-11-17 with v3.2.0 the newest of nine releases); the npm CLI figure moved to 462 downloads last month (2026-11-15 to 2026-12-14) and the raw-prompts conclusion stands.
- 2026-12-23 - Rotation re-verification of every cited source (all alive: the README's fresh-chat framing and Alp Yalay credit, the PRD prompt's audience self-selection and Handoff Context, vibeworkflow 0.4.0 on npm, both HN threads, and the awesome-list entry unchanged, the repository still pushed 2026-11-17 with v3.2.0 the newest of nine releases); the npm CLI figure moved to 387 downloads last month (2026-11-22 to 2026-12-21) and the raw-prompts conclusion stands.
- 2026-12-28 - Rotation re-verification of every cited source (all alive: the README's fresh-chat framing and Alp Yalay credit, the PRD prompt's audience self-selection and Handoff Context, vibeworkflow 0.4.0 on npm, both HN threads, and the awesome-list entry unchanged, the repository still pushed 2026-11-17 with v3.2.0 the newest of nine releases); the npm CLI figure moved to 485 downloads last month (2026-11-28 to 2026-12-27) and the raw-prompts conclusion stands.
- 2026-12-31 - Rotation re-verification of every cited source (all alive: the README's fresh-chat framing and Alp Yalay credit, the PRD prompt's audience self-selection and Handoff Context, vibeworkflow 0.4.0 on npm, both HN threads, and the awesome-list entry unchanged, the repository still pushed 2026-11-17 with v3.2.0 the newest of nine releases); the npm CLI figure moved to 524 downloads last month (2026-12-01 to 2026-12-30) and the raw-prompts conclusion stands.

## See also

- [GitHub Spec Kit](../spec-kit/index.md) - the CLI-enforced version of the same sequence
- [OpenSpec](../openspec/index.md) - the brownfield ledger alternative
- [BMad Method](../bmad-method/index.md) - the method-heavy alternative to the same planning conversation
- [Spec Driven Development Feature Matrix](../spec-driven-development-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/KhazP/vibe-coding-prompt-template - repository: stars, forks, dates, license, releases (3,139 stars as of 2026-10-14)
- https://raw.githubusercontent.com/KhazP/vibe-coding-prompt-template/main/README.md - the five-step workflow table, artifact paths, the Alp Yalay creator credit, the optional bundled skills, and the no-install framing
- https://raw.githubusercontent.com/KhazP/vibe-coding-prompt-template/main/part2-prd-mvp.md - the PRD prompt: audience self-selection, Handoff Context, must-have boundaries
- https://registry.npmjs.org/vibeworkflow - the CLI wrapper: v0.4.0, MIT, description
- https://api.npmjs.org/downloads/point/last-month/vibeworkflow - 524 downloads last month (2026-12-01 to 2026-12-30 window), fetched 2026-12-31
- https://hn.algolia.com/api/v1/search?query=vibe-coding-prompt-template&tags=story - the thin HN footprint, re-checked 2026-12-31
- https://github.com/Engineering4AI/awesome-spec-driven-development - the curated source that surfaced the candidate
