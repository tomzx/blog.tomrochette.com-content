---
title: Pad
created: 2026-10-11
updated: 2026-12-14
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, task-management, project-management, local-first, mcp, open-source]
readability: 3
audience_notes: >
  Developers who want a tracker with a browser UI that their agents operate as first-class users, and who want the rules the agents follow stored as data.
  Assumes you know what an MCP server is and what a TTL lease means.
---

Pad is an Apache-2.0, single-binary project tracker with a CLI, an embedded web UI, and a versioned MCP server, built so agents read and write the same items, plans, conventions, and playbooks that humans manage in the browser.

**Conventions and playbooks as tracked items are the differentiator: the rules the agents follow are rows in the same database as the work, versioned and attributable, not prose scattered through config files.**

## What it is

A Go binary (Cobra CLI, chi REST API, embedded SvelteKit UI) over SQLite with FTS5, installed by Homebrew, Docker, or Nix, with Postgres plus Redis for multi-instance deployments and Pad Cloud as the hosted option.
Work lives in typed collections: tasks, ideas, plans, docs, plus two agent-facing ones, conventions (trigger-based rules such as "run tests before marking a task done") and playbooks (multi-step workflows invocable as `/pad ship PLAN-42`).
Agents get the `/pad` skill, a Claude Code plugin with typed shortcuts, live item notifications, and a side panel, plus installs for Cursor, Windsurf, Codex, OpenCode, Copilot, Amazon Q, and JetBrains Junie, and an MCP server whose catalog is versioned (`tool_surface_version` 0.140 as of 2026-12-05, twelve resource-action tools plus `pad_set_workspace`).
Coordination is built in: `pad item claim` takes an atomic lease with a TTL where a 409 names the live holder, named agents (`PAD_AGENT`, `pad session register`) put the agent's name on its writes, and consent-gated `pad push` injects direction into a running Claude Code session only after that session opts in.
Perpetual Software LLC maintains it; every change is versioned per item with the actor recorded, person or named agent.

## Status

Active and pre-1.0.
As of 2026-12-14: 193 stars (as of 2026-10-14), 27 forks, 10 open issues and pull requests (10 issues by the search API), created 2026-03-26, pushed 2026-12-14, on a roughly weekly release cadence with v0.23.1 (2026-12-06) the newest stable tag after v0.23.0 (2026-12-06), v0.22.0 (2026-11-30), v0.21.1 (2026-11-18), and v0.20.0 (2026-11-11), and the changelog delegated to signed GitHub Releases carrying SBOMs and SLSA provenance.
v0.18.1 is a three-fix patch: the Stripe billing portal reachable again, account exports stopping at their deadline instead of running past it, and refused MCP calls naming their cause on both the stdio and HTTP transports.
The v0.18.0 stable ship is the largest single release so far: `pad item patch` edits part of an item body with the change landing live in anyone's open editor plus an undo, conventions and playbooks track their library upstream with a diff-and-update review, the Claude Code plugin gained a `/pad-pane` side panel, collections can be marked reference instead of work, and agent writes gained idempotency keys and version checking.
The v0.19.0 release-candidate train began on 2026-10-29 (rc.1, rc.2 the next day, rc.3 on 2026-10-31 pinning account settings to the signed-in account after a race let a settings action's result, including a 2FA setup secret, recovery codes, or a new token's secret, surface under the wrong account) with a breaking token rule, a workspace-pinned API token refused outside its workspace and on account-wide routes, alongside security updates (Go toolchain 1.26.10, x/net 0.62.0, and the user read path no longer decrypting the TOTP secret), in-app attachment previews including a sandboxed PDF viewer, a read-only `pad project catch-up` CLI and MCP action, an `awaits_human` collection setting, the cross-workspace needs-you inbox with importance and simplicity scoring, and chat and push-notification features landing across the CLI, MCP, and web surfaces.
v0.19.1 shipped that train as stable, moving the pinned-token rule and the security updates onto every install, and v0.19.2 added one fix with a behavior change: a task ref resolves only through its own collection prefix or an item's move history, so a stale or mistyped ref such as a wiki link can no longer fall through to an unrelated item.
v0.20.0 (2026-11-11) added scheduling and calendar surfaces: an Agenda day view of today's scheduled occurrences and dated items across workspaces with done, skip, snooze, and move controls, calendar views rendering any collection with a date field on a month grid, `pad remind` promoted to a top-level command for schedules and deadlines (`--every`, a hard `--deadline` that must not be missed, renegotiate, snooze, move), and the same scheduling handed to agents as new `pad_item` MCP actions (schedule, schedule-edit, schedule-delete, schedule-resolve, schedule-renegotiate, agenda).
v0.21.0 (2026-11-18) grew the Agenda into week and month views with a this-week-and-outstanding rail, added undo for the latest resolution, an acknowledge that silences a fired occurrence's alerts, private ICS calendar feed URLs, commitments on the item page, time links and gates tying one item's dates to another's with a move preview past a bound, and hand-set forecast markers, and v0.21.1 the same day was a security fix for the OAuth endpoints: form bodies capped at 64 KiB and JWT client assertions refused before parsing, closing an unauthenticated crash reachable on any network-exposed instance.
v0.22.0 (2026-11-30) put agents on Home: an Agents panel showing, per agent role across the workspaces, what is being worked on now, what just finished, and what is queued next with its park line, Needs you rows that can be marked Not mine or handed to someone else (also on the CLI as `pad needs list|not-mine|restore` and in MCP as `pad_needs`), and needs-you decided by explicit signals (an @mention, an assignment in an asks collection or a waiting status, a due reminder), with a create or update that leaves an ask with nobody to answer it returning an `unrouted_ask` warning.
The same release added a park line per agent role (`pad role park|unpark`, MCP `pad_role` park/unpark; parked items leave suggestions and claiming one is refused with `409 item_parked`), a start playbook per workspace that runs or is offered at the beginning of each agent session (`start` set to `run` or `offer`, owners only), a day-start time so a bare date lands at the start of your own day (`pad auth day-start 07:30`), moving this and future occurrences of a series, milestone children, a one-step end and dismiss of a last occurrence, ranked search across workspaces with `pad_search` gaining `all_workspaces`, workspace renames that keep old slugs resolving, streaming exports with version history optional, device-code login chosen automatically over SSH, `pad token edit` for an API key's name and scopes, and owner-only permissions on new SQLite databases, data directories, and `pad db backup` files.
v0.23.0 (2026-12-06) shipped the fixes and the redaction block the next two sentences record as unreleased, and added restore for deleted attachments within the restore window (the attachment grace period less 15 minutes, 30 days less 15 by default) from the web app, `pad attachment restore` on the CLI, and `delete`, `restore`, and `list --deleted` on MCP, plus agent signup (an agent creating a trial account for itself).
v0.23.1 (2026-12-06) patched agent signup and claiming (a person whose email is not yet verified can claim an agent's workspace) and attachment labels, with upgrade notes for OAuth clients and multi-instance Redis deployments.
Main carries unreleased work since v0.23.1 as of 2026-12-14 (387 commits past the tag, up from 295 at the last read): the earlier fixes (a new commitment schedule on a closed item refused with a 409 item_closed across store, server, MCP, and CLI, a stale crash draft reconciled against the live body on restore, collection filters kept when a pane rename heals the URL, the Chat composer focused when a conversation opens), the JSON-output push (every CLI command's --format json output declared and pinned with tests, empty results printing [] instead of null, JSON results for MCP-dispatched and admin writes), verdict chips on acceptance criteria in the item editor, a per-row possibly_stale judgment, a relative PAD_DATA_DIR or PAD_DB_PATH refused at startup (the MCP catalog still at version 0.140), joined by an open-in-app banner on item pages, Needs-you mentions linked to their comment with your own @mentions highlighted, the viewer's @mentions marked in version previews, a catch-up's commented line linking to its comment, and the push resolution carrying its comment id, joined by a 2026-12-10 and 2026-12-11 wave: recently viewed items synced with the server (TASK-5110: a server API and account-export field, the web palette reading one snapshot with a Clear button, a stale tab's request refused by naming its user), account export carrying starred items and workspace tabs (TASK-5120), billing guards (a Stripe plan write refused with no revision, a stale plan write answering the revision held, a message for a failed portal session check), an account export refused once its deadline passed before the body (BUG-3895), textguard byte-budget cuts no longer splitting a UTF-8 rune (TASK-4023), and the Go toolchain at 1.27.5 with golang.org/x/net 0.64.0 scanned against an accepted advisory list (TASK-5124), joined by a 2026-12-12 wave: concurrent workspace imports limited, whitespace-only JSON strings acting as empty in every field, the image viewer's zoom kept fully still under reduced motion, and a slow pane close no longer leaving the pane open, joined by a 2026-12-13 wave: support access managed in Members and shown throughout the workspace, workspace actions read-only in a support view, support views kept out of browser storage and cleared on exit, admin console access and email-verification rules enforced, comment and reply editing limited to their authors, resends waiting on the original sender, admin temp-password and unverified-email bypasses blocked on Cloud, the admin workspace owner backfill moved out of DB open, and recently-viewed sync gated behind the recent_items_sync setting, joined by a 2026-12-14 wave: paused reminders reported on closed items with the CLI and web surfacing them and the close warning documented, a tab becoming a support view stopping its saves at once, saved workspace copies written one at a time on the admin's page load, and time.Local pinned in TestMain.
The fixes main carried as unreleased on 2026-12-04, shipped in v0.23.0: a view with no edit no longer writes a collab snapshot, template seeding stops at the items_per_workspace limit, and raw crash drafts and raw saves take their base from the server-received row.
The redaction block main had grown by 2026-12-05 (47 commits since 2026-12-04), shipped in v0.23.0 as well: an owner-only, audited item redaction on the server that covers item text, stored history, comments, and app projections, a human-only redaction command with a preview, and `pad attachment list --deleted` listing deleted attachments on the CLI and over MCP, with the MCP catalog at version 0.140.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=PerpetualSoftware/pad&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=PerpetualSoftware/pad&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=PerpetualSoftware/pad&type=date&legend=top-left" />
</picture>

An HN search for the project returns zero story hits as of 2026-10-14; the community gathers on the project's own r/getpad subreddit instead, so adoption evidence is the repository curve and the dogfooded workspace the site shows (3,205 items, with 40 pull requests merged in one September day all traced to items).

## Strengths

- Conventions and playbooks make agent behavior project data: trigger rules and workflows are items every session can load, not per-agent prompting to maintain by hand.
- The claim lease and agent naming give multi-agent attribution out of the box, and the activity feed shows which named agent changed what.
- Three surfaces over one store (CLI, browser, MCP) with live updates between them, so a task an agent creates in the terminal appears in the browser as it happens.
- Upgrade discipline is serious for pre-1.0: forward-only migrations, a schema-ahead guard that refuses downgraded binaries, and automatic pre-migration SQLite snapshots.

## Cautions

- 190 stars and a weekly release train mean churn; the recovery path for a bad upgrade is reinstall-forward, not rollback.
- The optional decision provider sends item content (title, field values, body up to 16,000 characters, the last ten comments) to a third-party model API when enabled; it is off by default, but it is a data boundary worth knowing in a local-first pitch.
- Pad Cloud is the visible business, and its free tier (10 workspaces, 1,000 items per workspace, 3 collaborators, 500 MB) sketches where the walls will go; paid prices are unlisted.
- No HN footprint and a young subreddit leave adoption uncorroborated by independent discussion.

## Pricing

Self-hosted: free under Apache-2.0, with no feature gates between the binary and the cloud product.
Pad Cloud: free tier with 10 workspaces, 1,000 items per workspace, 3 collaborators, and 500 MB of storage; a paid plan lifts the limits, with no listed price as of 2026-10-14.

## Compared to

- [It's a Plan](../its-a-plan/index.md): both are full tracker platforms; It's a Plan is AGPL-3.0 self-hosted team software built around agents as assignees, Pad is local-first single-binary with an opt-in cloud.
- [Operon](../operon/index.md): both make the agent write through the human's system; Operon's store is the Obsidian vault with receipted plans, Pad's is its own SQLite with claim leases and conventions.
- [kanban-md](../kanban-md/index.md): the files-first counterpoint; kanban-md's board lives in your repository as markdown, Pad's lives in its database.

## Bottom line

**Recommended for solo developers and small teams who want a browser-grade tracker that agents operate as first-class users, and who accept a pre-1.0 weekly-churn dependency.**
Not for repo-native workflows where the board must be diffable files, or teams that need a mature vendor behind the tool.
My disagreeable claim: conventions-as-items is a bigger idea than the task board it ships inside, and every other member of this matrix would be better with it.

## Changes

- 2026-10-11 - Created after the topic search surfaced the conventions-and-playbooks design.
- 2026-10-11 - Added the star history chart.
- 2026-10-18 - Recorded the v0.18.0 stable release (2026-10-17, after eleven release candidates: pad item patch with live-editor landing and undo, library-upstream tracking for conventions and playbooks, the Claude Code /pad-pane side panel, reference collections, and idempotency keys plus version checking on agent writes) and refreshed counts (pushed 2026-10-18).
- 2026-10-21 - Recorded the v0.18.1 patch (2026-10-18: the Stripe billing portal reachable again, account exports stopping at their deadline, and refused MCP calls naming their cause on both transports) and refreshed counts (pushed 2026-10-21).
- 2026-10-25 - Refreshed counts (25 forks, pushed 2026-10-25); v0.18.1 still the newest tag.
- 2026-10-28 - Refreshed counts (26 forks, pushed 2026-10-28); v0.18.1 still the newest tag.
- 2026-10-31 - Recorded the v0.19.0 release-candidate train (rc.1 2026-10-29 and rc.2 2026-10-30: the workspace-pinned-token behavior change, Go and x/net security updates with the TOTP secret kept out of the user read path, in-app attachment previews with a sandboxed PDF viewer, pad project catch-up, the awaits_human collection setting, the needs-you inbox, and the chat and push features) and refreshed counts (pushed 2026-10-31); v0.18.1 still the newest stable tag.
- 2026-11-01 - Recorded v0.19.0-rc.3 (2026-10-31: account settings pinned to the signed-in account, closing a race where a settings action's result, including a 2FA setup secret, recovery codes, or a new token's secret, could surface under the wrong account) and refreshed counts (pushed 2026-11-01); v0.18.1 still the newest stable tag.
- 2026-11-08 - Recorded the release-candidate train shipping stable (v0.19.1 on 2026-11-07 with the v0.19.0 tag cut but unpublished for a broken release build, so the workspace-pinned-token rule and the Go, x/net, and TOTP security updates are now live in every install, then v0.19.2 on 2026-11-08 with refs resolving only through their own collection prefix) and refreshed counts (pushed 2026-11-08).
- 2026-11-12 - Recorded v0.20.0 (2026-11-11: the Agenda day view, calendar views for date-field collections, pad remind as a top-level scheduling command with hard deadlines and renegotiation, and agent-side scheduling through new pad_item MCP actions) and refreshed counts (10 open issues and pull requests, pushed 2026-11-12).
- 2026-11-13 - Refreshed counts (20 open issues and pull requests, pushed 2026-11-13); v0.20.0 still the newest release.
- 2026-11-14 - Refreshed counts (22 open issues and pull requests, pushed 2026-11-14); v0.20.0 still the newest release.
- 2026-11-15 - Refreshed counts (22 open issues and pull requests, pushed 2026-11-15); v0.20.0 still the newest release.
- 2026-11-21 - Recorded v0.21.0 (2026-11-18: Agenda week and month views with the outstanding rail, resolution undo, occurrence acknowledge, private ICS calendar feeds, item-page commitments, linked time gates with a move preview, and forecast markers) and v0.21.1 (the OAuth form-body cap and the JWT client-assertion refusal, an unauthenticated crash fix) and refreshed counts (18 open issues and pull requests, pushed 2026-11-21); v0.21.1 now the newest release.
- 2026-11-22 - Refreshed counts (17 open issues and pull requests, pushed 2026-11-22); v0.21.1 still the newest release.
- 2026-11-25 - Recorded main's unreleased work since 2026-11-22 (pad_search's all_workspaces mode, an ended schedule dismissed from the item page, a local password reset refusing browser requests, exports written to a temp file that keep the existing destination on failure, and companion schemas held to the collection rules on app install) and refreshed counts (27 forks, 23 open issues and pull requests, pushed 2026-11-25); v0.21.1 still the newest release.
- 2026-12-02 - Rotation re-verification (the first for this note) with every cited URL re-fetched live (repository, README, the site and its changelog policy, API, releases, the HN search still at zero story hits, the chart): recorded v0.22.0 (2026-11-30: Home's Agents panel per agent role, Needs you rows marked Not mine or handed over, needs-you from explicit signals with an unrouted_ask warning, a park line per agent role, a start playbook per workspace, day-start times and series-wide moves, ranked search across workspaces, workspace renames keeping old slugs, streaming exports, device-code login, and owner-only permissions on new databases and backups) and refreshed counts (28 forks, 16 open issues and pull requests, pushed 2026-12-02); v0.22.0 now the newest release.
- 2026-12-04 - Recorded main's unreleased fixes since v0.22.0 (a view with no edit no longer writes a collab snapshot, template seeding stops at the items_per_workspace limit, raw crash drafts and raw saves take their base from the server-received row) and refreshed counts (28 forks, 14 open issues and pull requests, pushed 2026-12-03, `tool_surface_version` still 0.139); v0.22.0 still the newest stable tag.
- 2026-12-05 - Recorded main's unreleased redaction block since v0.22.0 (an owner-only, audited item redaction across server, store, and CLI with a human-only redaction command and a preview, `pad attachment list --deleted` on the CLI and MCP, and the MCP catalog at version 0.140) and refreshed counts (28 forks, 15 open issues and pull requests, pushed 2026-12-05).
- 2026-12-08 - Recorded v0.23.0 and v0.23.1 (2026-12-06: the unreleased fixes and the owner-only redaction block shipped, with restore for deleted attachments from the web app, CLI, and MCP, and agent signup with its patch) and main's unreleased fixes since (a closed item refusing a new commitment schedule with 409 item_closed, crash-draft reconciliation on restore, filters kept through a pane rename, composer focus); refreshed counts (28 forks, 19 open issues and pull requests, pushed 2026-12-08).
- 2026-12-09 - Handoff from the 2026-12-08 gap: refreshed main's unreleased work since v0.23.1 through the compare API (128 commits past the tag, the JSON-output push across CLI commands with [] instead of null, verdict chips on acceptance criteria, the relative PAD_DATA_DIR refusal, the MCP catalog still 0.140) and refreshed counts (28 forks, 13 open issues and pull requests, 13 issues by the search API, pushed 2026-12-09); v0.23.1 still the newest stable tag.
- 2026-12-10 - Refreshed main's unreleased work since v0.23.1 through the compare API (188 commits past the tag, joining the open-in-app banner, Needs-you mentions linked to their comments with own-@mention highlighting in version previews and catch-up links, and the push resolution carrying its comment id) and refreshed counts (pushed 2026-12-10); v0.23.1 still the newest stable tag.
- 2026-12-11 - Raised the unreleased count past v0.23.1 to 245 commits (recently viewed items, billing guards, export additions).
- 2026-12-12 - Raised the unreleased count past v0.23.1 to 295 commits (the 2026-12-12 wave: concurrent workspace imports limited, whitespace-only JSON strings as empty, image-viewer zoom stillness under reduced motion, the slow pane close fix) and refreshed counts (12 open issues and pull requests, 12 issues by the search API, pushed 2026-12-12); v0.23.1 still the newest stable tag.
- 2026-12-14 - Raised the unreleased count past v0.23.1 to 387 commits (the 2026-12-13 support-access wave and the 2026-12-14 paused-reminder and saved-copy wave joined) and refreshed counts (27 forks, 10 open issues and pull requests, 10 issues by the search API, pushed 2026-12-14); v0.23.1 still the newest stable tag.

## See also

- [It's a Plan](../its-a-plan/index.md) - the self-hosted platform counterpart
- [Operon](../operon/index.md) - the knowledge-vault counterpart for agent-write contracts
- [kanban-md](../kanban-md/index.md) - the markdown-files counterpoint
- [Task Management Feature Matrix](../task-management-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/PerpetualSoftware/pad - README: architecture, CLI, MCP catalog, claims and leases, session pushes, upgrade model (fetched 2026-10-11)
- https://getpad.dev - the site: the three-surface pitch, conventions and playbooks, the dogfooded workspace figures, Pad Cloud tiers
- https://getpad.dev/changelog - the changelog policy: signed GitHub Releases as the source of truth
- https://api.github.com/repos/PerpetualSoftware/pad - stars, forks, dates, Apache-2.0 as of 2026-12-14
- https://api.github.com/repos/PerpetualSoftware/pad/releases - v0.23.1 (2026-12-06) and v0.23.0 (2026-12-06) newest, re-fetched 2026-12-10, after v0.22.0 (2026-11-30) and v0.19.2 (2026-11-08) stable and the v0.19.0-rc.1 (2026-10-29), rc.2 (2026-10-30), and rc.3 (2026-10-31) notes, with v0.18.1 (2026-10-18) and the v0.18.0 stable of 2026-10-17 before them
- https://hn.algolia.com/api/v1/search?query=%22pad%22%20%22getpad%22&tags=story - zero story hits as of 2026-10-14, the missing HN footprint
