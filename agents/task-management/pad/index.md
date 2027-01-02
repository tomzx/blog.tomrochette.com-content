---
title: Pad
created: 2026-10-11
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, task-management, project-management, local-first, mcp, open-source, llm=deepseek-v4.1-flash]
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

**Active.**
Pushed 2027-01-01 on main (GitHub API, as of 2027-01-01).
10 open issues and pull requests (8 issues and 2 pull requests by the search API) as of 2027-01-01.
Latest release v0.31.0, published 2026-12-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=PerpetualSoftware/pad&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=PerpetualSoftware/pad&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=PerpetualSoftware/pad&type=date&legend=top-left" />
</picture>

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
- 2026-12-15 - Recorded v0.24.0 (2026-12-14: owner-granted time-boxed support access, the exposed-API-key revocation endpoint, search filters in the query palette, recently-viewed sync on self-hosted, and spreadsheet previews) with the 387-commit unreleased paragraph reframed as shipped, refreshed the unreleased claim (31 commits since the tag: the iOS phone-editor caret and popup fixes, embeds loading after play, and the in-app policy-notice feature with its admin section), and refreshed counts (27 forks, 15 open issues and pull requests, 10 issues by the search API, pushed 2026-12-15); v0.24.0 now the newest stable tag.
- 2026-12-16 - Recorded v0.25.0 (2026-12-15: the 31-commit unreleased block shipped, led by the in-app policy notices, press-play embeds, and the iPhone editor fixes), refreshed the unreleased claim (6 commits since the tag: the block-menu placement, the guest reach notice, the marketplace following), and refreshed counts (10 open issues and pull requests, 10 issues by the search API, pushed 2026-12-15); v0.25.0 now the newest stable tag.
- 2026-12-17 - Raised the unreleased count past v0.25.0 to 43 commits (the 2026-12-16 and 12-17 wave: item history arrows with per-tab workspace recents behind a Navigation preference, Claude sign-in, linking, and visibility controls gated on Pad Cloud, unverified-provider-email OAuth binding, the ASCII provider-email check, the membership-answer wait on admin history writes, and the faster touch-field test scan) and refreshed counts (pushed 2026-12-17); v0.25.0 still the newest stable tag.
- 2026-12-18 - Recorded v0.26.0 (2026-12-17: the 43-commit unreleased block shipped, led by item history with Back and Forward arrows and per-workspace recent items behind the Navigation preference, joined by the Pad Cloud-gated Claude sign-in and linking, the unverified-provider-email OAuth binding, the GitHub secret-scanning endpoint and owner-visible security log, and the phone block-menu, guest-reach, and list-return fixes) with main sitting level with it; refreshed counts (10 open issues and pull requests, 10 issues by the search API, pushed 2026-12-17); v0.26.0 now the newest stable tag.
- 2026-12-19 - Recorded v0.27.0 (2026-12-18: the agent-presence lease in chat, the account security log, and the stale-heartbeat and sign-in fixes) and refreshed counts (10 open issues and pull requests, pushed 2026-12-19), with main carrying 28 commits dated 2026-12-18 and 12-19 past the tag; v0.27.0 now the newest stable tag.
- 2026-12-20 - Raised main's unreleased count past v0.27.0 to 67 commits dated 2026-12-18 through 12-20 (items with attachments uploaded, attached, and inserted into the body with PDF links clipped to the page, the docked item side pane shared across console routes, six-digit two-factor codes submitting once complete, board and list move undo and redo, and the phone workspace-sheet, switcher, unread-count, and quick-capture work); refreshed counts (pushed 2026-12-20); v0.27.0 still the newest stable tag.
- 2026-12-22 - Recorded the v0.28.0 and v0.29.0 same-day pair (both 2026-12-21: the 67-commit block shipped as the attachments-and-PDF wave led by Files where you are working, then collections choosing where new items land top or bottom across web, CLI, API, and MCP) with main carrying 49 commits dated 2026-12-21 and 12-22 past the tag on the remappable-keyboard-shortcut, phone text-scale, and named-credential-profile work; refreshed counts (13 open issues and pull requests, 10 issues and 3 pull requests by the search API, pushed 2026-12-22); v0.29.0 now the newest stable tag.
- 2026-12-23 - Re-derived the unreleased count past v0.29.0 to 93 commits dated 2026-12-21 to 12-23 (the earlier 49 had missed the same days' later landings) and recorded the joined work (the TASK-5255 credential profiles completed, the breaking TASK-5221 unguarded body-write refusal with the tool surface docs at v0.143, the TASK-5286 and 5287 Escape-closes wave, TASK-5281's ChatGPT version naming, TASK-5282's item-picker empty states, the es-toolkit GHSA-mc5p-3gj7-h877 bump, and the phone account sheet and store fixes) and refreshed counts (10 open issues and pull requests, 10 issues by the search API so no open pull requests, pushed 2026-12-23); v0.29.0 still the newest stable tag.
- 2026-12-26 - Recorded v0.30.0 (2026-12-26: the 93-commit block shipped, led by the breaking rule that an agent replacing an item's whole body must name the version it read, the write refused with 428 and nothing saved otherwise, across the pad command, MCP, and ChatGPT) with main carrying 11 commits past it with the newest dated 2026-12-26 (the marketplace plugin following v0.30.0, HTML-table links kept and escaped, long unresolved-link text loading fast, and embedded-image alt text editable as literal text); refreshed counts (27 forks, 9 open issues and pull requests, 9 issues by the search API so no open pull requests, pushed 2026-12-26); v0.30.0 now the newest stable tag.
- 2026-12-27 - Raised main's unreleased count past v0.30.0 to 32 commits dated 2026-12-26 to 12-27 (the billing page opened from the payment-failure email, no access form offered when a member's access failed to load, an edit with no replacement text refused instead of deleting, the Extract and editor pickers no longer deleting text outside their own range, a failed session check no longer read as a sign-out, an email-verification link opened while signed out keeping its token, and a Go test-suite pruning pass) and refreshed counts (7 open issues and pull requests, 6 issues and 1 pull request by the search API, pushed 2026-12-27 on main); v0.30.0 still the newest stable tag.
- 2026-12-28 - Raised main's unreleased count past v0.30.0 to 66 commits dated 2026-12-26 to 12-28 (the earlier 32 joined by the patch-outcome hint naming what is known when the server cannot say, redaction reaching the stored answers of patch and push records, a patch recorded before it reaches an open editor, the mobile + menu keeping its place under a concurrent edit, a failed index load no longer retried in a loop, and a comment event no longer cancelling an item refresh) and refreshed counts (27 forks, 7 open issues and pull requests, 6 issues and 1 pull request by the search API, pushed 2026-12-28 on main); v0.30.0 still the newest stable tag.
- 2026-12-29 - Recorded v0.31.0 (2026-12-29: the 66-commit block shipped, led by the release notes' highlights of Markdown checklists opening correctly again with the two limits named, edits counted saved only once the server stored them, a patch retried with the same key no longer applying twice, Extract, the slash menu, and the link picker no longer deleting outside the selection, redaction also clearing the server's retry copies, HTML tables keeping their links, and a failed session check no longer signing out the tab) with main carrying 9 commits dated 2026-12-29 past v0.31.0 (the redaction reaching unresolved-patch records among the earlier joins); refreshed counts (11 open issues and pull requests, 6 issues and 5 pull requests by the search API, pushed 2026-12-29 on main); v0.31.0 now the newest stable tag.
- 2026-12-30 - Raised main's unreleased count past v0.31.0 to 60 commits dated 2026-12-29 and 12-30 (the earlier nine joined by the workspace bundles keeping item numbers and status history, the PostgreSQL migration carrying attachment records, account deletion cancelling the Stripe customer link, item moves warning which field values they would lose, Extract keeping links, formatting, and lists, stored tables keeping their cells whatever their columns, and the workspace-settings and saved-context fixes) and refreshed counts (10 open issues and pull requests, 7 issues and 3 pull requests by the search API, pushed 2026-12-30 on main); v0.31.0 still the newest stable tag.
- 2026-12-31 - Raised main's unreleased count past v0.31.0 to 110 commits dated 2026-12-29 to 12-31 (re-derived from the compare) and refreshed counts (11 open issues and pull requests, 7 issues and 4 pull requests by the search API, pushed 2026-12-31 on main); v0.31.0 still the newest stable tag.
- 2027-01-01 - Raised main's unreleased count past v0.31.0 to 161 commits dated 2026-12-29 to 2027-01-01 (the earlier 110 joined by the new year's bug-fix wave: an unfinished comment kept when the item is expanded or left, a bundle import recovered when the server did not live to finish, and webhook filters matching comma-separated stored lists, among them) and refreshed counts (10 open issues and pull requests, 8 issues and 2 pull requests by the search API, pushed 2027-01-01 on main); v0.31.0 still the newest stable tag.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [It's a Plan](../its-a-plan/index.md) - the self-hosted platform counterpart
- [Operon](../operon/index.md) - the knowledge-vault counterpart for agent-write contracts
- [kanban-md](../kanban-md/index.md) - the markdown-files counterpoint
- [Task Management Feature Matrix](../task-management-feature-matrix/index.md) - the category comparison this note joins

## References

- https://github.com/PerpetualSoftware/pad - README: architecture, CLI, MCP catalog, claims and leases, session pushes, upgrade model (fetched 2026-10-11)
- https://www.getpad.dev - the site: the three-surface pitch, conventions and playbooks, Pad Cloud tiers
- https://api.github.com/repos/PerpetualSoftware/pad - repository dates, Apache-2.0
- https://api.github.com/repos/PerpetualSoftware/pad/releases - v0.31.0 (2026-12-29), the newest release
- https://hn.algolia.com/api/v1/search?query=%22pad%22%20%22getpad%22&tags=story - zero story hits as of 2026-10-14, the missing HN footprint
