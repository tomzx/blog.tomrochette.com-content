---
title: Matt Pocock
created: 2026-09-24
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, people, publications, developer, education, ai-coding]
readability: 3
audience_notes: >
  Engineers who want a structured, installable curriculum for AI-assisted coding rather than a daily feed, from TypeScript depth to agent skills and workflows.
  Assumes you write code daily, run at least one coding agent, and want tested practices over hot takes.
---

Matt Pocock is a full-time developer educator who built Total TypeScript and now runs AI Hero, where the same exercise-driven teaching is aimed at coding with AI agents.

**He is the clearest working model of the educator-turned-AI-workflow-teacher: the value is not news or model gossip but a curated, installable set of practices, and the boundary is that the free practices funnel into his own paid courses.**

## What it is

Total TypeScript is the original business: five professional workshops (Pro Essentials, Type Transformations, Generics, Advanced Patterns, Advanced React with TypeScript) taught exercise-first, plus free tutorials, a book, tips, and articles, run by an ex-XState core team member and ex-Vercel developer advocate.
AI Hero is the newer property: posts, a skills catalogue, an AI Coding Dictionary, workshops, cohorts, and events, concentrated on Claude Code, MCP, evals, and the Vercel AI SDK.
On GitHub (62.1k followers as of 2026-12-29) the flagship is the skills repo, "Skills for Real Engineers", MIT-licensed, at 277.3k stars as of 2026-10-06, alongside sandcastle (sandboxed coding agents in TypeScript, 8.3k stars), dictionary-of-ai-coding (4.9k stars), and ts-reset (8.6k stars).
The skills are deliberately small, composable, and forkable: grill-me, grill-with-docs, wayfinder, to-spec, to-tickets, tdd, code-review, and a setup skill at the core, organized around four failure modes of agentic coding, and the September 2026 batch graduated implement-spec, pr, and retro into the engineering set while renaming the shared-language convention from CONTEXT.md to GLOSSARY.md.

## Status

Active and at the center of the agent-skills wave.
The AI Hero discovery index lists well over a hundred public items, including roughly two dozen documented skills with per-skill pages and a changelog, and the skills repo shows about 628 commits as of 2026-12-29 and roughly 287,000 stars as of 2026-10-12.
Development continues: the commit history runs through 2026-12-28 (December wayfinder resolved-decisions work, the switch to AGENTS.md as the instructions file dropping the CLAUDE.md symlink, a tdd mock-drift anti-pattern entry, domain-modeling ADR work, a GitLab glab MR-template commit, and December docs commits adding internal aihero.dev links to skill docs, per the commit history fetched this run), a new chief-of-staff skill keeping memory in a dated commit-cited wiki landed 2026-10-19, and the patch release v1.3.2 shipped 2026-10-29 (ask-matt now reads a skill's SKILL.md before stating what it does or recommending a step be skipped, per the repo's releases fetched this run) with nothing tagged after it, while the site's own skills changelog still lists v1.3 as its newest entry as of 2026-12-20.
The repo merged its release/v1.3 branch on 2026-09-29, capping the September 24 batch that graduated implement-spec, pr, and retro to the engineering set and renamed the CONTEXT.md convention to GLOSSARY.md, and shipped that work as tagged releases v1.3.0 and v1.3.1 on 2026-10-04 (per the repo's releases), with the site's own skills changelog catching up on 2026-10-06 to list v1.3 as its newest entry.
His /grill-me skill went viral by his own account (his post on it was last updated 2026-03-23), and an Ask HN thread from 2026-09-08 names it as the one skill a respondent "found gets regular mileage".
Scale is real: in a May 2026 video he said his AI-coding cohort starting June 1 had around 4,000 to 4,500 students, his most subscribed course ever.
The trajectory is complete: TypeScript education is now the on-ramp, AI Hero and the skills repo are the main event.

## Strengths

- The skills encode engineering discipline (grilling for alignment, tracer bullets, red-green-refactor) rather than vibes, and ship as text you can read in two minutes.
- Exercise-driven pedagogy carries over from TypeScript: you practice against real failure modes instead of watching walkthroughs.
- Ecosystem validation is measurable: multiple third-party Show HN projects are built around his workflow, his skills, or specific skills like grill-me and wayfinder.
- He publishes criticism of vendor output inside his own catalogue (for example a post titled "Why the Anthropic Ralph plugin sucks (use a bash loop instead)"), which keeps the catalogue from being pure marketing.

## Cautions

- The commercial engine is large: free posts and skills lead to paid workshops and cohorts, and the cohort numbers above drew a goldrush reading on HN ("during a goldrush, sell shovels"), a fair warning that popularity is not evaluated effectiveness.
- Coverage is vendor-weighted toward Claude Code and the Vercel AI SDK, so planning around other harnesses means translating his examples.
- There is no model research, benchmarking, or neutral evaluation here; he teaches practice, he does not test claims about models.
- At 4,000-plus students per cohort, the feedback loop between his material and any individual team's context is thin by construction.

## Pricing

The teaching funnels from free content to paid products: Total TypeScript workshops and AI Hero courses, workshops, and cohorts. The free layer is substantial (posts, the skills catalogue, the AI Coding Dictionary), and no numeric prices are published on the public pages fetched for this note.

## Compared to

- [Simon Willison](../simon-willison/index.md): the daily raw chronicle versus the structured curriculum; Willison for what changed today, Pocock for what to practice this month.
- [Addy Osmani](../addy-osmani/index.md): Osmani writes enterprise-scale agentic engineering from inside Anthropic and Google, Pocock arms individual practitioners with installable skills.
- [AI Jason](../ai-jason/index.md): the video counterpart; Jason's workflows are something you watch, Pocock's are repo artifacts you install and modify.

## Bottom line

**Recommended for working engineers who want an opinionated, installable set of agent workflows and are comfortable with a TypeScript- and Claude Code-weighted lens.**
Not for anyone seeking model research, benchmarks, or vendor-neutral evaluation of agent tooling.

## Top 5 recommended reading

- [My "Grill Me" Skill Went Viral](https://www.aihero.dev/my-grill-me-skill-has-gone-viral) - The intro to his most popular skill, a two-minute read showing his method of encoding engineering discipline as installable text.
- [Skills for Real Engineers](https://github.com/mattpocock/skills) - The MIT-licensed skills repo behind the agent-skills wave, each skill small, composable, and forkable.
- [5 Agent Skills I Use Every Day](https://www.aihero.dev/5-agent-skills-i-use-every-day) - His daily-driver workflows in his own words, the practical companion to the skills catalogue.
- [A Complete Guide To AGENTS.md](https://www.aihero.dev/a-complete-guide-to-agents-md) - His deepest single practical guide, the reference piece for the file that structures agent work.
- [Total TypeScript](https://www.totaltypescript.com/) - The exercise-driven TypeScript curriculum where his teaching method was built, the foundation under everything at AI Hero.

## Changes

- 2026-09-24 - Created.
- 2026-09-24 - Added the Top 5 recommended reading section.
- 2026-10-04 - Window audit: added the skills repo's release/v1.3 merge (2026-09-29) and the September 24 graduation of implement-spec, pr, and retro with the CONTEXT.md-to-GLOSSARY.md rename; commit count refreshed to 493 and skills stars to 275.6k as of 2026-10-04.
- 2026-10-05 - Window check: the v1.3 work shipped as tagged releases v1.3.0 and v1.3.1 on 2026-10-04 while the site's skills changelog still lists v1.2 as newest; commits refreshed to 499 and skills stars to 276.4k as of 2026-10-05.
- 2026-10-06 - The site's skills changelog caught up and now lists v1.3 as its newest entry, closing the repo-versus-site lag recorded yesterday; commits refreshed to 503 and skills stars to 277.3k as of 2026-10-06.
- 2026-10-12 - Commits refreshed to about 545 and skills stars to about 287k as of 2026-10-12, with the repo scale now stated in the Status sentence itself.
- 2026-10-28 - Rotation re-verification: development continues through 2026-10-27 (the chief-of-staff skill landed 2026-10-19, repo maintenance on the 27th) with no tagged release after v1.3.1 and the site changelog still listing v1.3 as newest; GitHub followers moved to 52.6k as of 2026-10-28; the as-of star figure keeps its 2026-10-12 date (per the stars-never-refreshed rule), and every cited URL re-fetched live.
- 2026-10-29 - Added the Pricing section the note format mandates; no other claim moved.
- 2026-11-08 - Rotation re-verification, every cited URL re-fetched live: v1.3.2 (released 2026-10-29, the ask-matt SKILL.md fix, per the repo's releases fetched this run) added to Status, commit activity through 2026-10-31, and the site changelog still listing v1.3 as newest.
- 2026-11-29 - Rotation re-verification, every cited URL re-fetched (GitHub facts via the API, as in earlier runs): commit activity through 2026-11-29 with the late-November to-tickets and domain-modeling work and no tagged release after v1.3.2, commits refreshed to about 570, GitHub followers moved to 57.7k (both as of 2026-11-29), and the site changelog still listing v1.3 as newest; the 2026-10-12 star figure keeps its date per the stars-never-refreshed rule.
- 2026-12-12 - Rotation re-verification, every cited URL re-fetched (GitHub facts via the API, as in earlier runs): commit activity through 2026-12-12 with the wayfinder resolved-decisions, AGENTS.md-instructions, mock-drift, and ADR work and no tagged release after v1.3.2, commits refreshed to about 605, GitHub followers moved to 59.4k (both as of 2026-12-12), and the site changelog still listing v1.3 as newest; the 2026-10-12 star figure keeps its date per the stars-never-refreshed rule.
- 2026-12-20 - Rotation re-verification, every cited URL re-fetched (GitHub facts via the API, as in earlier runs): commit activity through 2026-12-19 (the GitLab glab MR-template commit) with no tagged release after v1.3.2, commits refreshed to about 620, GitHub followers moved to 60.9k (both as of 2026-12-20), and the site changelog still listing v1.3 as newest; the 2026-10-12 star figure keeps its date per the stars-never-refreshed rule.
- 2026-12-29 - Rotation re-verification, every cited URL re-fetched (GitHub facts via the API, as in earlier runs): commit activity through 2026-12-28 (the skill-docs internal-link commits) with no tagged release after v1.3.2, commits refreshed to about 628, GitHub followers moved to 62.1k (both as of 2026-12-29), and the site changelog still listing v1.3 as newest; the 2026-10-12 star figure keeps its date per the stars-never-refreshed rule.

## See also

- [Simon Willison](../simon-willison/index.md) - the daily firehose his curriculum distills into practices
- [Addy Osmani](../addy-osmani/index.md) - the enterprise-scale counterpart on holding agent output to a production bar
- [Skills and plugins for OpenCode](../../skills/opencode-skills-and-plugins/index.md) - the packaging format his skills repo helped popularize
- [Context management patterns](../../context-management-patterns/index.md) - the practice his shared-language, handoff, and GLOSSARY.md skills operationalize

## References

- https://www.totaltypescript.com/ - the TypeScript business: five workshops, exercise-driven format, his bio (ex-XState core team, ex-Vercel)
- https://www.aihero.dev/sitemap.md - the AI Hero public content inventory: posts, skills pages, AI Coding Dictionary, cohorts, events
- https://www.aihero.dev/skills.md - the skills catalogue and changelog, grounding the v1.2 (2026-08-05) top entry and the installer instructions
- https://www.aihero.dev/my-grill-me-skill-has-gone-viral.md - the grill-me skill text, its design, and his viral-reach claim
- https://github.com/mattpocock - profile and pinned repos (62.1k followers as of 2026-12-29, via the GitHub API this run; skills, sandcastle, dictionary-of-ai-coding, ts-reset)
- https://github.com/mattpocock/skills - the skills repo: MIT license, four failure modes, full skill list, ~60,000-person newsletter claim
- https://github.com/mattpocock/skills/commits/main/ - the commit history grounding the release/v1.3 merge (2026-09-29), the September 24 graduation of implement-spec, pr, and retro, the chief-of-staff skill (2026-10-19), and continued development through 2026-12-28 (December wayfinder, AGENTS.md, mock-drift, ADR, GitLab-template, and skill-docs work, via the GitHub API this run)
- https://github.com/mattpocock/skills/releases - the tagged release history grounding v1.3.0 and v1.3.1 (both 2026-10-04) and the patch v1.3.2 (2026-10-29), verified via the GitHub API this run
- https://news.ycombinator.com/item?id=48321838 - the skeptical HN thread quoting his own cohort-size and revenue numbers
- https://hn.algolia.com/api/v1/search?query=%22matt+pocock%22&tags=story - the third-party build evidence: multiple Show HNs around his workflow and skills, including the September 2026 grill-me Ask HN
