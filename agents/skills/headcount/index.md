---
title: Headcount
created: 2026-09-27
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, skills, claude-code, agent-organization, plugin-marketplace, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers structuring a multi-agent Claude Code or ChatGPT setup who want departments and ownership boundaries instead of one flat pile of prompts.
  Assumes familiarity with SKILL.md files and Claude Code plugin marketplaces.
---

Headcount is an MIT-licensed plugin marketplace, installable into Claude Code, ChatGPT and Codex, GitHub Copilot CLI, Cursor, and Gemini CLI, that organizes 173 skills into 16 corporate departments under a chief executive, each department independently installable and addressed as `department:skill`.

**The real discipline is not the org chart, it is the exclusive-write-surface rule underneath it: agents split by which paths they own rather than by topic, and CI enforces one owner per path.**

## What it is

A Markdown-only repository built by Chris Brock, packaged as sixteen plugins, one combined plugin for the Claude plugin directory (added by pull request #66 on 2026-12-19, not yet named in the README's install sections), and a searchable org chart page on GitHub Pages. Since 2026-11-30 it also publishes a generated skill directory (a page per skill with the steps to add it to each tool) and ships an eval harness whose first full run, on 2026-11-30, loaded the right skill in 179 of 179 trigger requests on claude-opus-5-5, its same-day rerun on claude-sonnet-5-5 also at 179 of 179 (177 exact).
Skills load on request match (`security:threat-modeling`, `finance:unit-economics`) or by direct invocation (`/finance:financial-modeling`), so a project installs only the departments it needs.
Security and Legal & Risk are reviewer-class: their blocking findings cannot be overruled by the department under review, which is why they report to the chief executive.
The README's install sections now cover Claude Code (`/plugin install security@headcount`), ChatGPT and Codex (each department its own plugin in the ChatGPT plugin directory, two listed and fourteen packaged but not yet listed, with the repository usable as a marketplace meanwhile), GitHub Copilot CLI (`copilot plugin marketplace add cbrock84/headcount`), Cursor (the repository as a plugin marketplace), and Gemini CLI (one skill at a time by path), with the Copilot, Cursor, and Gemini steps following each tool's published format and, by the README's own account, not run end to end.
Skills that answer questions an outside authority settles cite those authorities, 184 sources so far, each annotated with what you may legally do with it (125 of the 184 are quotable).
Each department also ships an agent charter in `.claude/agents/`, so a department can be delegated to as a subagent with its own write surface.

## Status

**Dead.**
Last seen pushed 2026-12-31 (five pull requests merged that morning), before the account's third deletion later that day, the account-deletion signature.
PRs were still landing at the last reading, the latest #74; 3 open issues by the search API as of 2026-12-28.
No releases until the final morning's sources pack 1.2.1 (2026-12-31), the repository's first version number.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=cbrock84/headcount&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=cbrock84/headcount&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=cbrock84/headcount&type=date&legend=top-left" />
</picture>

## Strengths

- **The write-surface split is checkable in a way topic splits are not: `docs/AGENT-SURFACES.md` maps every path to one owner and `scripts/check-all.sh` fails the change when the map drifts.**
- Per-department installation keeps the context small, which is the standard failure mode of every mega-repo of prompts.
- Department namespacing kills skill-name collisions outright, without needing a registry.
- The sources catalog states usage rights per authority, which most citation lists never bother to record.
- Documentation discipline is unusual for the genre: decision log, worked use cases, generated README, weekly link checks.

## Cautions

- **Reviewer-class is prompt engineering, not enforcement: nothing in the repository can actually stop a model from writing a file, and the Zentor review reads the blocking findings correctly as strong defaults rather than controls.**
- The counted numbers drift between the GitHub description (15+ departments, 125+ skills), the badges (16 and 172), and third-party counts, so quote the README tables, not the description.
- The value is unproven without the boring test: run a task with and without a department installed and diff the transcripts; several skills may restate what the model already does.
- Installing all sixteen departments rebuilds the context bloat the per-department design was meant to avoid.
- Single maintainer, no releases, and the only motion in the month to 2026-10-18 was a GitHub Sponsors and further-reading links commit, so treat it as a snapshot, not a product.
- **The account and repository have vanished from public view three times now (2026-11-08 to the 2026-11-28 return, again from 2026-12-22 to the 2026-12-28 return with the Pages serving through it, and a third time on 2026-12-31 hours after its most active merge morning, the Pages dying too), each time without a note in the repository, so a marketplace you depend on can disappear with its author's account: pin a fork.**

## Pricing

Free.
MIT licensed, no paid tier, no account; you still pay for the Claude Code or ChatGPT subscription the skills run inside, as of 2026-09-27.
A pull request the maintainer opened on 2026-10-18 (#50, unmerged as of 2026-11-29) would add a Compliance Pro paid add-on section to the README, so the no-paid-tier reading holds for the default branch only.

## Compared to

- Agent-Native: Builder.io's pack sells a vendor app stack with workflow doctrine on the side; headcount sells a neutral corporate taxonomy with no product behind it.
- Anthropic Agent Skills: the format and marketplace mechanism headcount packages itself for.
- skills.sh: discovery and ranking for the open skills ecosystem; headcount is a curated org inside that ecosystem, findable there rather than competing with it.

## Bottom line

Recommended as a cherry-pick source: take the write-surface rule and the reviewer-class pattern even if you never install a department.
Worth installing whole if you run a one-person company through Claude Code and want territory-based routing with cited authorities.
Not for teams that need actual enforcement, audit trails, or versioned releases, because none exist here.
My disagreeable claim: the sixteen-department metaphor is mostly packaging, the two reviewer-class departments and the surface map are the parts that would survive, and the other fourteen are a well-edited prompt library wearing a reporting line.

## Changes

- 2026-09-27 - Created when the owner's GitHub-stars candidates were processed.
- 2026-10-07 - Added the cbrock84/headcount star history chart to the Status section.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched live, all claims held (README still 16 departments, 172 skills, 184 sources with 125 quotable, the Zentor critical review still live and updated 2026-09-24, the repo still pushed 2026-09-17); no figures moved.
- 2026-10-20 - Volatile refresh: the repo pushed again 2026-10-18 after a month quiet, the commit being GitHub Sponsors and further-reading links only (no skill, source, or department changes); the snapshot caution updated.
- 2026-10-26 - Rotation re-verification: every cited URL re-fetched live (the README still claiming 16 departments, 172 skills, and 184 cited sources with the repo still pushed 2026-10-18, the Zentor review and org chart page up, the Enterprise DNA writeup resolving on a trailing-slash redirect, the HN search still returning only unrelated layoff stories); no figures moved.
- 2026-11-02 - Rotation re-verification: every cited URL re-fetched live (the README still claiming 16 departments and 172 skills with the generated source catalog still 184 sources and 125 of them quotable, the repo still pushed 2026-10-18, the Zentor review and org chart page up, the Enterprise DNA writeup resolving on its redirect, the HN search still returning only unrelated layoff stories); no figures moved.
- 2026-11-08 - Rotation re-verification found the project dead: the GitHub API returns 404 for the repository and for the whole cbrock84 account (queried twice against an API serving other calls fine in the same window), the raw README serves nothing, and the cbrock84.github.io org-chart page 404s, the account-deletion signature (renames redirect), so the Status moved from active to dead with the last verified reading kept; the Zentor review and the Enterprise DNA writeup remain live.
- 2026-11-15 - Rotation re-verification: every cited URL re-fetched, all claims held (the repo, the cbrock84 account, the raw README, and the org-chart page all still 404, so the death state stands, the Zentor review still live with its page stamp now reading updated 2026-10-21 and its critical readings unchanged, the Enterprise DNA writeup still 200 on its trailing-slash redirect, the HN search re-run with only unrelated layoff stories); no claims moved.
- 2026-11-22 - Rotation re-verification: the death state re-confirmed a third time (the repo, the cbrock84 account, the raw README, and the org-chart page all still 404), the Zentor review still live, the Enterprise DNA writeup still 200 on its trailing-slash redirect, and the HN search re-run with only unrelated stories; no claims moved.
- 2026-11-29 - Out-of-rotation re-verification on the work list's pushed signal: the cbrock84 account and repository are back, the GitHub API, the account endpoint, the raw README, and the org-chart page all answering 200 where 2026-11-08, 11-15, and 11-22 read 404, with the events feed blank from 2026-11-04 to 2026-11-28 and the maintainer's pull request #52 (vertical emit defects and ChatGPT listings, unmerged) the only change, so the Status moves from dead to restored and dormant (main unchanged since 2026-10-18, no releases or tags); Pricing notes the maintainer's open #50 (a Compliance Pro paid add-on README section, unmerged since 2026-10-18); the README's 16 departments, 172 skills, and 184 sources with 125 quotable re-verified, the Zentor review and the Enterprise DNA writeup still 200, and the HN search re-run with only unrelated stories.
- 2026-12-02 - Volatile refresh on the work list's pushed signal: the project is active again, main taking 25 commits on 2026-11-29 and 11-30 after holding at 2026-10-18 (every skill given the company it answers for, all sixteen departments listed in the ChatGPT directory as 1.1.0, calculators and templates added to eleven skills, the first full eval run recorded at 179 of 179 right-skill loads on claude-opus-5-5, install paths added for Cursor, GitHub Copilot CLI, and Gemini CLI, a generated skill directory site, and industry packs published to their own repositories on release), the README at 173 skills, and no releases or tags yet; the matrix's Runtimes, Kind, and Distribution cells and the index one-liner moved with it.
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched live (the repo, account, raw README, org-chart page, skill directory, Zentor review, and Enterprise DNA writeup all 200, the HN search still returning only unrelated stories), the README's 173 skills, 16 departments, 184 cited sources, and 179-of-179 badge re-verified, main unchanged since its 2026-11-30 merges with no releases or tags, and two facts corrected: pull request #52 merged on 2026-11-29 (the Status had it open and unmerged), and the eval table's same-day rerun on claude-sonnet-5-5 recorded at 179 of 179 (177 exact); the open-issue figure now read through the search API (3 issues as of 2026-12-03, against the open_issues_count reading of 7 on 2026-12-02, which counts pull requests too).
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched live and all claims held (the repo, the raw README, the org-chart page, the skill directory, the EVALS report, the Zentor review, and the Enterprise DNA writeup all 200, the README's 173 skills, 16 departments, and 184 cited sources re-verified, main unchanged since its 2026-11-30 merges with no releases or tags, the HN search still returning only unrelated layoff stories); forks re-read at 434 as of 2026-12-11 (427 on 2026-12-03).
- 2026-12-17 - Rotation re-verification: every cited URL re-fetched live and all claims held (the repo, the raw README, the org-chart page, the skill directory, the EVALS report, the Zentor review, and the Enterprise DNA writeup all 200, the README's 173 skills, 16 departments, and 184 cited sources re-verified, the eval table's two 179-of-179 rows re-read, main unchanged since its 2026-11-30 merges with no releases or tags, forks re-read at 437 as of 2026-12-17, 3 issues by the search API and 8 by open_issues_count, the HN search still returning only unrelated layoff stories); no claims moved.
- 2026-12-20 - Volatile refresh on the work list's pushed signal: pull request #66 (merged 2026-12-19) built one combined plugin for the Claude plugin directory (claude-directory/headcount with its own .claude-plugin manifest, 100 files), the first new install surface since the 11-30 batch, with the README's install sections not yet naming it; the README's 173 skills, 16 departments, and 184 cited sources re-verified, forks re-read at 438, 3 issues by the search API against open_issues_count 10, and the matrix Distribution cell and the index one-liner moved with the new surface.
- 2026-12-22 - Volatile refresh on the work list's pushed signal found the project dead a second time: the repository, the cbrock84 account endpoint, the events feed, the raw README, and the github.com page all answer 404 (queried twice against an API serving sibling calls fine in the same window), the account-deletion signature, with the worklist pass hours earlier still reading pushed_at 2026-12-21 and the two GitHub Pages sites still serving that day, unlike the first deletion when the Pages died too, so the Status moves from active to dead with the 2026-12-20 readings kept; the matrix Kind cell and the index one-liner moved with it.
- 2026-12-25 - Volatile refresh on the pushed signal: the second disappearance held, the repository, the cbrock84 account, and the raw README still 404 with both GitHub Pages deployments (the org chart and the skill directory) still serving; no claims moved.
- 2026-12-28 - Volatile refresh on the pushed signal found the second disappearance over: the repository, the cbrock84 account, and the raw README answer 200 again (404 from 2026-12-22 through the 2026-12-25 check, both Pages deployments serving the whole window), and main is active again, pull request #72 (merged 2026-12-27, 44 files) fixing the dead links and the 511 answers the weekly source check flagged across the sources catalogs; the README's 16 departments, 173 skills, and 184 sources with 125 quotable re-verified, 3 issues by the search API with open_issues_count at 9 and forks at 438 as of 2026-12-28; the Status moves from dead to active.
- 2026-12-31 - Volatile refresh on the pushed signal found the project dead a third time: the worklist pass read the repository at pushed_at 2026-12-31T07:15Z with main carrying its most active morning (five merges: #63 a headcount connector with a named address, OpenAI's domain check, and a manual deploy workflow, #74 the sources catalogs refreshed and released as 1.2.1, the repository's first version number, #73 an external audit-must-fix batch, #47 a full-a reviewer added to OpenSiRO, and #62 README pack links), then the repository (queried twice), the cbrock84 account, the events feed, the raw README, and the github.com page all answer 404 against sibling calls served fine, with both Pages deployments dead too this time, matching the first deletion's signature, so the Status moves from active to dead with the 2026-12-31 readings kept; the matrix Kind cell and the index one-liner moved with it.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
## See also

- [Agent-Native](../agent-native/index.md) - the other curated pack in this category, vendor funnel versus neutral org chart
- [Anthropic Agent Skills](../anthropic-agent-skills/index.md) - the SKILL.md format and marketplace mechanism headcount is built from
- [skills.sh](../skills-sh/index.md) - the registry layer where packs like this are discovered and ranked
- [Agent Skills open standard](../agent-skills-open-standard/index.md) - the packaging spec the department skills follow
- [Claude Code](../../harnesses/claude-code/index.md) - the primary harness the marketplace installs into

## References

- https://api.github.com/repos/cbrock84/headcount - the repository API: pushed_at 2026-12-31T07:15Z with five pull requests merged that morning, then 404 with the account endpoint hours later, the third deletion under the account-deletion signature (2026-11-08, 2026-12-22, 2026-12-31), both Pages deployments 404 too this time, 3 open issues by the search API and no releases or tags through the last 200 reading
- https://raw.githubusercontent.com/cbrock84/headcount/main/README.md - 16 departments, 173 skills, 184 cited sources, reviewer-class rules, CI checks (404 under the third deletion, 2026-12-31)
- https://zentor.ai/blog/headcount-claude-code - third-party review (updated October 21, 2026) with critical readings of reviewer-class and star counts
- https://cbrock84.github.io/headcount/org-chart.html - the searchable org chart page, generated from the repo tree (404 on 2026-12-31, the Pages dying with the third deletion)
- https://cbrock84.github.io/headcount/skills/ - the generated skill directory, a page per skill with the steps to add it to each tool (404 on 2026-12-31)
- https://raw.githubusercontent.com/cbrock84/headcount/main/docs/EVALS.md - the eval harness report: 179 trigger requests and 16 output requests, claude-opus-5-5 at 179 of 179 and claude-sonnet-5-5 at 179 of 179 (177 exact), both dated 2026-11-30
- https://enterprisedna.co/resources/ai-pulse/ai-pulse-2026-08-31-an-entire-agent-company-org-chart-shipped-as-a-claude-code-p - press writeup (August 31, 2026, 146 skills) that calls the early attention unproven
