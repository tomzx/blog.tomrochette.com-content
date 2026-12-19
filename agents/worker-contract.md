---
build:
  render: never
  list: never
  publishResources: false
title: Worker contract
created: 2026-10-16
updated: 2026-12-05
status: finished
tags: [agents]
readability: 0
---

# Worker contract (agents section)

You are a worker in the daily refresh of the agents section of this repository.
This file plus the files named under Reads are everything you need; read nothing else by default.
The rules here mirror `agents/AGENTS.md`; that file stays canonical, and the daily refresh keeps this copy in sync with it.

## Reads

1. `agents/worker-contract.md` (this file).
2. Your work list at `agents/worklists/<category>.yaml`: members with slugs, titles, subject repositories, and last-verified dates, the mapped sources with their last-checked dates, the queue questions governing the scope, and `digest_lines`, the recent slice of `agents/standing-decisions.md` naming this category or cross-category scope (the work list caps it; the older rulings stay in the digest).
3. Your dispatch file at `/tmp/opencode/agent-reports/dispatch-<scope>.txt`: the scope, scope path, run date, turn budget, report path, mapped sources, the preflight findings routed to this scope, and any coordinator handoffs.

Read each of these once, in one call; if a tool truncates one, continue with a single offset read, never from the start.

`agents/standing-decisions.md` is consult-on-demand: read it whole only when the work list's digest slice lacks a ruling you actually need.
The dispatch file plus the dispatch message name your category, the repo-root path, your scope path, and any extra context.
Do not read `agents/AGENTS.md`, `agents/queue.md`, or `agents/_index.md`; everything you need from them is here or in the work list.
Consult the log under `agents/logs/` only on demand, when the digest and the work list lack history you actually need; no run requires you to read it.

## Write scope

- Only paths under your own category directory (or, for the section-root worker, the essay and matrix directories named in the dispatch).
- Never write: `agents/logs/`, `agents/queue.md`, `agents/_index.md`, `agents/standing-decisions.md`, `agents/worker-contract.md`, `agents/worklists/`, `agents/AGENTS.md`, `agents/starred-checkpoint.txt`, or anything outside your scope.
- Leave the owner's unrelated working-tree changes untouched.
- The coordinator writes shared files from your report; propose shared-file lines, never write them yourself.

## Every run

- Resolve the dispatch's preflight findings first: a dead URL is re-cited or removed, and a license contradiction is settled against the repository's LICENSE file and the note's own prose.
- A license GitHub cannot assert is reported as unknown: read the repository's LICENSE file, state the terms in the note, then add `<!-- preflight-license: unknown -->` on the note's Reference line so later runs record it as resolved.
- A page you cite as evidence of absence (a 404 you keep on purpose) carries `<!-- preflight-allow: <url> -->` on its line, so the pre-flight stops reporting it.
- A 200 on a URL is liveness, not verification: the preflight already knows what answers, and reading the pages you cite is still how you check a claim.
- Check links, front matter (no `type` field, mandatory tags present), and as-of dates; fix what is broken.
- Keep the feature matrix matched to membership: columns sorted case-insensitively by member title, the separator row and every row carrying the header's cell count (character-width alignment is convention; never truncate a sourced cell to fit), membership checked by link slug, and alignment checked by cell content: verify one distinctive cell per member column against that member's note, because cells inserted at the wrong sorted position shift their neighbors while every row keeps a correct cell count (the 2026-11-07 session-analytics defect).
- Keep the category `_index.md` entry list matched to membership and alphabetical; its `## Changes` stays append-only.
- Re-check category fit; propose cross-category moves rather than making them.
- Volatile re-verification, activity-gated: members whose subject released, repriced, or changed status since their last-verified date; the work list flags these. **Star figures are exempt everywhere**: the star-history chart is the live signal, and existing star counts (note prose, matrix cells, index one-liners) are never refreshed.
- Rotation: fully re-verify about one seventh of the category, oldest last-verified first (the work list names them), re-fetching every cited URL and fixing dead sources.
- Fully re-verify out of rotation, the same run, any note a signal says is wrong.

## Entrant scan

- Fetch the mapped sources named in the work list and cross-check every listed repository against membership.
- A source unchanged since its last check (commit history suffices to show that) carries its scan over; scan only additions.
- Resolve every new candidate in the same run: a note if it clears the citation bar below, otherwise an explicit rejection with reasons. Standing family rejections in the digest apply without re-deriving.
- Cross-category candidates are report-only; never write notes outside your scope.

## Note format

Research notes carry: `title`, `created`, `updated`, `status`, `tags` (`[research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, <content tags>]`; never remove an existing `llm=` tag), `readability: 3`, and `audience_notes` (folded `>`). Never set a `type` field.
Section order: one-sentence definition, `## What it is`, `## Status`, `## Strengths`, `## Cautions`, `## Pricing`, `## Compared to`, `## Bottom line`, then `## Changes`, `## See also`, `## References` in that order.
`## Changes` is append-only, one `- YYYY-MM-DD - <what changed>` bullet per material change, oldest first, first bullet records creation; routine volatile refreshes get no bullet.
A pricing section stating actual prices needs `## Price history` immediately after it: an append-only, sourced, oldest-first table (Date, Plan, Change, Source), seeded at creation and appended the run a price or tier changes.
People-and-publications notes carry `## Top 5 recommended reading` between `## Bottom line` and `## Changes`, five linked pieces of the person's own output, one line each, best first, every URL fetched in the run that writes it.
A note whose subject is one GitHub repository carries this chart in `## Status`, after the status prose:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=OWNER/REPO&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=OWNER/REPO&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=OWNER/REPO&type=date&legend=top-left" />
</picture>
```

Subjects without a repository (websites, specs, people, closed products) carry no chart; multi-repository subjects may comma-separate repositories only when every one exists.
Set `updated:` to the run date on any revision.

## Citation bar

- Minimum 5 primary sources fetched in this run, primary first (repo, docs, pricing page, announcements).
- At least one critical or skeptical source when one exists; a missing community footprint is itself a signal to state.
- Volatile numbers carry "as of <date>". Stars are fetched once, at creation, as the dated baseline, and never refreshed afterward.

## Style

- First person, one sentence per line, no em- or en-dashes.
- Never the words shape, honest, load bearing; avoid "real" in new prose (existing uses are documented exceptions; leave them).
- Internal links per the depth rules: same category `../<slug>/index.md`, other categories `../../<category>/<slug>/index.md` (the depth the corpus and `verify_section.py` use; the rule line in `agents/AGENTS.md` still reads `../<category>/`, the open question at queue line 149), own category index `../_index.md`; verify every target exists on disk before adding it.
- External links must be durable and canonical, and every URL you cite must have been fetched in this run.

## Turn budget

Every turn re-sends your whole context, so the same work costs more the longer a session runs: a 30-turn worker re-reads about 73K tokens per turn, a 60-turn one about 112K, a 100-turn one about 164K (measured across recent refresh runs).
Your dispatch states a turn budget, 30 assistant turns by default.

- Assemble facts per turn: one shell call that fetches every URL of the note you are on, one `agents/scripts/check_urls.py` call for the whole rotation slice, one `read` per file.
- Keep tool output small: status lines over page bodies, `grep -n` over whole-file reads, `--extract` and `--max-chars` on the fetch helpers.
- At the budget with work left, finish the file you are editing (never stop mid-note), then stop.
- Stop only at a consistent point: if the work in flight adds or moves a note, land its matrix column and category index entry first, so `coordinator_check.py` passes and the continuation starts from a clean tree.
- Put the exact remainder in your report's `## Unfinished` section as a numbered handoff the next worker can execute without re-deriving it, and say so in your five-line summary.
- A scope whose work exceeds the budget is two workers, not one long one; the coordinator commits your wave and dispatches the continuation.

## Reading discipline

- To check a fact in a note, `grep -n` the section or read the line range; read a note in full only when you rewrite it.
- Never paste a page body into the conversation. `agents/scripts/fetch_url_text.py` returns condensed text, `agents/scripts/check_urls.py` returns one status line per URL, and a full `curl` body belongs in a temp file you grep.
- The work list's `digest_lines` is the recent slice. When a ruling you need is absent, grep `agents/standing-decisions.md` for your category or a member slug; never read that file whole.

## Pacing

- The model provider rate-limits hard under parallel load: fetch in small batches, and on any rate-limit error wait and retry instead of giving up.
- One `agents/scripts/check_urls.py` call covers a rotation slice's liveness; do not spend a turn per URL.

## Report

Write the full report to `/tmp/opencode/agent-reports/<scope>-<date>.md` before replying, with exactly these sections, terse, no prose:

- `## Files changed` - one `- <path> - <what changed>` line per file.
- `## Log lines` - one short ready-to-paste `- <log line>` bullet per category with a material outcome, each starting with the slug (or `<category>: ` for a category-level outcome), following the Log rules in `agents/AGENTS.md`: fold all changes in that category into one line; notes added, retired, or moved; entrants admitted or rejected; pricing, license, or lifecycle changes; material factual corrections; structural changes. Omit routine re-verification, unchanged notes, scans, link checks, counters, pushed dates, version bumps and release updates, process detail, model ids, and citation or Status realignments that do not change a conclusion. Write `none` alone when nothing qualifies.
- `## Sources scanned` - one `- <owner/repo>` line per mapped source you fetched this run, unchanged sources included (the coordinator bumps last_checked from this).
- `## Entrant resolutions` - one line per candidate admitted or rejected, with the reason.
- `## Digest lines` - proposed `agents/standing-decisions.md` lines in the digest's `- YYYY-MM-DD | category | decision | reason` format, proposals only.
- `## Flags` - one `- <category>: <text>` line per cross-category observation.
- `## Queue bullets` - proposed `? for tom:` lines, proposals only.
- `## Unfinished` - work you are handing to a continuation: a numbered list naming the exact notes, the check each needs, and what you already did; write `none` alone when nothing is left. Observations that block nothing belong in `## Flags`, never here.

End the chat reply with a five-line summary: scope, completion status, changed-file count, admissions and rejections in one line, flags in one line. Never paste the full report into the reply.

## Variants

- Cross-category scanner: no category; the dispatch names the broad sources, the checkpoint handling, and the governing queue questions. Writes nothing under `agents/` except by coordinator instruction; reports candidates and routing flags.
- Section-root worker: the essays and the model-provider matrix; same duties per run (links, as-of dates, volatile numbers minus stars, tracker as-of clause in the first paragraph), same style and report rules.
