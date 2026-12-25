---
title: Headcount
created: 2026-09-27
updated: 2026-12-25
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, skills, claude-code, agent-organization, plugin-marketplace]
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

**Gone again on 2026-12-22, the second account-level disappearance: the repository, the cbrock84 account endpoint, the public events feed, the raw README, and the github.com page all answer 404 (queried twice against an API serving sibling calls fine in the same window), the account-deletion signature, so the project is dead again, with its two GitHub Pages deployments (the org chart and the skill directory) still serving the same day, unlike the first deletion when the Pages died with everything else.**
The repository and the whole cbrock84 account returned 404 on 2026-11-08 (re-queried twice against an API serving other calls fine in the same window), and again on 2026-11-15 and 2026-11-22 (one outage, reconfirmed twice), the account-deletion signature, since a rename would redirect; the 2026-12-22 reading is a second outage under the same signature, still holding on 2026-12-25 (the repository, the account, and the raw README 404 again, both Pages deployments still serving).
The repo's events feed shows nothing between 2026-11-04 and a watch event at 2026-11-28T15:23Z, and the maintainer's only change since is pull request #52, opened the same evening (vertical emit defects and ChatGPT listings brought into the tree, 11 files, since merged on 2026-11-29), so the repo's 2026-11-28 pushed date is that branch. That read held through 2026-11-29; the 11-29 batch then gave every skill the company it answers for, told each department where its siblings are, listed all sixteen departments in the ChatGPT directory as 1.1.0, added calculators and templates to eleven skills with a script safety check, and began measuring the skills by running them, and the 11-30 batch recorded the first full eval run and its rerun, linked the live ChatGPT listings, added the Cursor, GitHub Copilot CLI, and Gemini CLI install paths, added the skill directory site, and began publishing industry packs to their own repositories on release. Main moved again through 2026-12-20: pull request #66, merged 2026-12-19, built one combined plugin for the Claude plugin directory (claude-directory/headcount with its own .claude-plugin manifest, 100 files), the first new install surface since the 11-30 batch. The refresh's worklist pass still read the repository at pushed_at 2026-12-21 hours before the 404s, so the second disappearance happened between 2026-12-21 and the 2026-12-22 checks.
At its last verified reading before the deletion the repo showed 2,048 stars and 318 forks as of 2026-10-13, created 2026-08-28, pushed 2026-10-18, with no releases or version tags (both still at zero as of 2026-12-11; pushed_at 2026-12-20 on the PR #66 merge, 438 forks as of 2026-12-20 (437 as of 2026-12-17, 434 as of 2026-12-11, 427 as of 2026-12-03), 3 open issues by the search API as of 2026-12-03, 12-11, and 12-20 (open_issues_count at 10 as of 2026-12-20, where the 8 of 2026-12-11 counted pull requests too).
The README served again on 2026-11-29 still claims 16 departments, 172 skills, and 184 cited sources with 125 quotable. On 2026-12-02 it claims 173 skills (badge and body agree) with the same 16 departments and 184 cited sources.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=cbrock84/headcount&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=cbrock84/headcount&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=cbrock84/headcount&type=date&legend=top-left" />
</picture>

The skill count kept moving through its short life: a third-party count found 143 skills on August 30, press coverage said 146 on August 31, and the README claimed 172 across the same 16 departments through 2026-11-29 and 173 on 2026-12-02.
No Hacker News thread ever surfaced under its name in my searches (last re-run 2026-12-17); traction was GitHub and the org chart page, both gone for three weeks in November and back on 2026-11-28, GitHub gone again on 2026-12-22 with the Pages still serving that day, plus third-party writeups that stayed live throughout.
One external contribution (ChatGPT and Codex manifests) was credited in the README.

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
- **The account and repository have vanished from public view twice now (2026-11-08 to the 2026-11-28 return, and again from 2026-12-22, the Pages still serving at that day's check), both times without a note in the repository, so a marketplace you depend on can disappear with its author's account: pin a fork.**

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

## See also

- [Agent-Native](../agent-native/index.md) - the other curated pack in this category, vendor funnel versus neutral org chart
- [Anthropic Agent Skills](../anthropic-agent-skills/index.md) - the SKILL.md format and marketplace mechanism headcount is built from
- [skills.sh](../skills-sh/index.md) - the registry layer where packs like this are discovered and ranked
- [Agent Skills open standard](../agent-skills-open-standard/index.md) - the packaging spec the department skills follow
- [Claude Code](../../harnesses/claude-code/index.md) - the primary harness the marketplace installs into

## References

- https://api.github.com/repos/cbrock84/headcount - 2,048 stars, 318 forks, MIT, pushed 2026-09-17 (200, fetched 2026-10-13, re-fetched 2026-10-26, still pushed 2026-10-18); 404 on 2026-11-08 with the account endpoint itself also 404, the deletion reading the Status recorded (re-queried twice); still 404 on 2026-11-15 and 2026-11-22, then 200 again on 2026-11-29 with pushed_at 2026-11-28 (the #52 branch) and main's last commit still 2026-10-18; 200 again on 2026-12-02 with pushed_at 2026-12-01, 427 forks, 7 open issues, and still no releases or tags, main at 25 commits past the 2026-10-18 reading; 200 again on 2026-12-03 with pushed_at and the 427 forks unchanged, still no releases or tags, 3 open issues by the search API and 8 by open_issues_count; re-fetched 2026-12-11, pushed_at and the no-releases state unchanged, 434 forks, 3 issues by the search API and 8 by open_issues_count; re-fetched 2026-12-17, pushed_at and the no-releases state unchanged, 437 forks, 3 issues by the search API and 8 by open_issues_count; 404 again on 2026-12-22 (queried twice, the account endpoint and events feed 404 alongside), the second deletion reading
- https://raw.githubusercontent.com/cbrock84/headcount/main/README.md - 16 departments, 172 skills, 184 cited sources, reviewer-class rules, CI checks (200, 172-skill claim re-verified 2026-10-11, re-fetched 2026-10-26); served nothing on 2026-11-08 against the deleted account, still 404 on 2026-11-15 and 2026-11-22, 200 again on 2026-11-29 with the 16 departments, 172 skills, and 184 cited sources (125 quotable) unchanged; re-fetched 2026-12-02 and 2026-12-03 at 173 skills with the new install sections, the skill directory link, and the eval badge; re-fetched 2026-12-11, the same claims holding; re-fetched 2026-12-17, the same claims holding; 404 again on 2026-12-22
- https://zentor.ai/blog/headcount-claude-code - third-party review (August 30; its page stamp reads updated October 21, 2026 as of the 2026-11-29 re-fetch) with critical readings of reviewer-class and star counts (200, re-fetched 2026-10-26, still 200 on 2026-11-08, 2026-11-15, 2026-11-29, and 2026-12-03; re-fetched 2026-12-11 and 2026-12-17, still 200)
- https://cbrock84.github.io/headcount/org-chart.html - the searchable org chart page, generated from the repo tree (200, re-fetched 2026-10-26); 404 on 2026-11-08 with the account's GitHub Pages gone, still 404 on 2026-11-15 and 2026-11-22, 200 again on 2026-11-29 and 2026-12-03; re-fetched 2026-12-11 and 2026-12-17, still 200; 200 again on 2026-12-22 while the repository and account 404, the Pages outliving the second disappearance's first day
- https://cbrock84.github.io/headcount/skills/ - the generated skill directory, a page per skill with the steps to add it to each tool (200, fetched 2026-12-02, re-fetched 2026-12-03; re-fetched 2026-12-11 and 2026-12-17, still 200); 200 again on 2026-12-22 under the same 404s
- https://raw.githubusercontent.com/cbrock84/headcount/main/docs/EVALS.md - the eval harness report: 179 trigger requests (one or more for each of the 173 skills plus 6 that no skill should answer) and 16 output requests, generated by scripts/run-evals.py, its table carrying claude-opus-5-5 at 179 of 179 (179 exact) and claude-sonnet-5-5 at 179 of 179 (177 exact), both dated 2026-11-30 (fetched 2026-12-02, re-fetched 2026-12-03; re-fetched 2026-12-11 and 2026-12-17, still 200 with the two rows unchanged)
- https://enterprisedna.co/resources/ai-pulse/ai-pulse-2026-08-31-an-entire-agent-company-org-chart-shipped-as-a-claude-code-p - press writeup (August 31, 146 skills) that calls the early attention unproven (200, re-fetched 2026-10-26, still 200 on 2026-11-08, 2026-11-15, 2026-11-29, and 2026-12-03, resolving on a trailing-slash redirect; re-fetched 2026-12-11 and 2026-12-17, still 200)
- https://hn.algolia.com/api/v1/search?query=headcount&tags=story - the zero-hit search behind the missing-footprint statement (200, fetched 2026-09-27, re-run 2026-10-26, 2026-11-08, 2026-11-15, 2026-11-29, and 2026-12-03, still only unrelated stories; re-run 2026-12-11, still only unrelated stories; re-run 2026-12-17, still only unrelated stories)
