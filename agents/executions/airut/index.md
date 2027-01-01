---
title: Airut
created: 2026-10-11
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, executions, email, slack, claude-code, self-hosted]
readability: 3
audience_notes: >
  Engineers who want to start coding-agent tasks from their inbox or Slack and will run a small server themselves.
  Assumes you know what DMARC, rootless containers, and egress allowlists do.
---

Airut is a self-hosted MIT gateway that starts sandboxed Claude Code tasks from email or Slack messages and returns results as thread replies and pull requests, with each task running in a container behind a network allowlist.

**It is the first execution layer in this category whose trigger is your inbox, and its guardrail is architecture rather than configuration: per-task rootless containers, an egress allowlist proxy, and surrogate credentials, which is the stack every other member asks you to assemble yourself.**

## What it is

You send a message (email or Slack) describing a task; Airut authenticates the sender (DMARC for email, workspace membership for Slack, with per-repo sender authorization), provisions an isolated container with the repository cloned, runs Claude Code, pushes a pull request, and replies in the same thread.
Replying to the thread continues the session, so conversation state, not a terminal, carries the task across days; a cron scheduler runs periodic tasks (daily reviews, nightly checks) and delivers results to email, where a reply re-opens the conversation.
The gateway is Python, installed from PyPI with `uv tool install airut` onto a Linux host with rootless Podman, configured through a web dashboard with live network-activity logs.
It is built by Pyry Haulos, MIT-licensed, and developed through its own workflow: the README states all development since the first working version happened by sending instructions to Airut and reviewing the PRs.
A companion `airut-sandbox` CLI and `airutorg/sandbox-action` extend the same container and allowlist isolation to CI, covering the code an agent's PR triggers on the runner side.

## Status

**Young, active, and nearly invisible.**
84 stars as of 2026-11-05, 3 forks and 2 open issues as of 2026-12-31 (GitHub API), created 2026-02-03 and pushed 2027-01-01, with the default branch's head the commit telling users about tasks interrupted by a restart (#727, 2027-01-01) above the dependency bump across the main and proxy lock files (#726, 2026-12-31) above the preceding lock-file bump (#725, 2026-12-24) above the lock-file bump before it (#724, 2026-12-17) above the dev-dependency swap replacing orjson with meteorjson[orjson] (2026-12-11) above the OSV-query switch in the vendor security check (#721) and its OSV-endpoint allowlist (#720) and a dependency bump (#719) (all 2026-12-10), the 2026-12-09 idle-gateway SIGTERM-handling fix (#718), and the 2026-11-26 ed25519-sha256 DKIM signature verification (#716), a further hardening of the same email surface the 0.28.0 release tightened.
PyPI carries 0.29.0 (published 2026-12-11): hardware virtualization for task containers, a simpler GitHub App setup, a pinned proxy base image, and fixes that make gateway startup, shutdown, and reload more reliable, above 0.28.0 (published 2026-11-12, the first release since 0.27.1 and a security-focused one: a symlink-planting attachment fix, RFC 8601 Authentication-Results parsing, DKIM verification required by default, channel-recipient and From-header hardening, and fixes for secrets reaching the proxy log and podman's command line), with 479 downloads in the trailing month (as of 2026-12-29).
The community footprint is three self-posted Show HN threads (2, 1, and 2 points, zero comments, February through March 2026), so there is no independent coverage or adoption evidence, and that absence is itself the signal for a project with this much documentation depth.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=airutorg/airut&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=airutorg/airut&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=airutorg/airut&type=date&legend=top-left" />
</picture>

## Strengths

- **The trigger is a message thread, and reply-to-continue persistence means an agent task survives across days with no terminal, app, or workflow file in the loop.**
- Defense-in-depth is architecture: each task gets a rootless Podman container, egress restricted through an allowlisting proxy, and credential masking with surrogate keys, so the sandbox is not a permission setting someone can flip.
- Scheduled tasks deliver results into email, and replies continue the conversation, the rare scheduler in this category with a human channel built in.
- The web dashboard exposes live network-activity logs per task, making the allowlist auditable rather than documented.
- The CI sandbox action closes the gap most agent workflows leave open: your own CI running the agent's code outside the agent's sandbox.

## Cautions

- **One maintainer and no visible adoption**: 84 stars as of 2026-11-05, single-digit forks, and a self-reported community footprint of three zero-comment Show HN threads as of 2026-11-07.
- Self-hosting is the only mode, and the prerequisites (Linux, rootless Podman, a dedicated IMAP/SMTP account or Slack app per repository) put the operations burden on you.
- Claude Code only, and the autonomy pitch (a full-permission agent inside the container) presumes the boundary holds; the security-model documentation is the audit artifact you must read yourself.
- The email channel inherits email's failure modes: DMARC-verified senders plus per-repo authorization are all that stands between a stranger and an agent task on your code, though v0.28.0 hardened the surface (DKIM verification required by default, stricter header parsing, and fixes for secret leaks into logs).

## Pricing

Free and MIT-licensed, self-hosted only.
The costs are your VM, your Claude subscription or API key, and the email or Slack infrastructure the channels ride on.

## Compared to

- [n8n](../n8n/index.md): the general trigger canvas with chat nodes and 1,500+ integrations; Airut is a purpose-built coding-agent gateway where the sandbox is included rather than assembled.
- [Claude Code routines](../claude-code-routines/index.md): scheduled sessions in Anthropic's cloud with no messaging channel; Airut is self-hosted, thread-driven, and runs on your hardware.
- [Aeon](../aeon/index.md): the Actions-based unattended framework with Telegram inbound; Airut keeps execution off Actions entirely, inside containers on your own VM.

## Bottom line

**Recommended for solo engineers or small teams who want to drive Claude Code from their inbox with credible isolation and will operate a small server.**
Not for anyone needing a supported product, multi-harness execution, or evidence of adoption beyond the author.
My disagreeable claim: at 84 stars this is the least proven member of the category, and it still has the best default security architecture in it, because container, allowlist, and surrogate credentials are what every other member's guardrails row describes piecewise.

## Changes

- 2026-10-11 - Created from the 2026-10-11 entrant scan, with the thin community footprint recorded as the critical signal.
- 2026-10-18 - Fully re-verified in rotation with every cited URL re-fetched: the README architecture claims (rootless Podman, allowlist proxy, surrogate credentials, CI sandbox action, dogfooding), the airut.org site, the 0.27.0 PyPI version, the 287 trailing-month downloads, and the three-thread community footprint all re-confirmed unchanged after the 2026-10-18 push.
- 2026-10-24 - Recorded the v0.27.1 release (2026-10-24), the first since v0.27.0; the README architecture claims and the counters (84 stars, 3 forks, 1 open issue) re-verified unchanged around it.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-31 - Fully re-verified in rotation with every cited URL re-fetched: the README architecture claims (rootless Podman, allowlist proxy, surrogate credentials, scheduled tasks, dashboard, CI sandbox action, dogfooding), the airut.org site, the PyPI package (still 0.27.1), the 287 trailing-month downloads, and the three-thread community footprint (2, 1, and 2 points, zero comments) all re-confirmed unchanged after the 2026-10-31 push; the counters re-verified unchanged (84 stars, 3 forks, 1 open issue).
- 2026-11-07 - Fully re-verified in rotation with every cited URL re-fetched: the README architecture claims (rootless Podman, allowlist proxy, surrogate credentials, scheduled tasks, dashboard, CI sandbox action, dogfooding), the airut.org site, the PyPI package (still 0.27.1), the 287 trailing-month downloads, and the three-thread community footprint (2, 1, and 2 points, zero comments) all re-confirmed unchanged after the 2026-11-07 push; the counters refreshed (2 open issues, pushed 2026-11-07 with the default branch's head dated the same day).
- 2026-11-08 - Refreshed the repository counters after the 2026-11-08 push (2 to 3 open issues, pushed 2026-11-08 with the default branch's head dated the same day); the release line re-confirmed unchanged (v0.27.1 still the newest tag and still what PyPI carries).
- 2026-11-11 - Refreshed the repository counters after the 2026-11-10 push (3 open issues to 1, pushed 2026-11-10 with the default branch's head dated the same day); the tag train re-confirmed unchanged (v0.27.1 still the newest tag).
- 2026-11-13 - Refreshed the repository counters after the 2026-11-12 push (pushed 2026-11-12 with the default branch's head a dependency bump dated the same day); the counters otherwise re-confirmed unchanged (3 forks, 1 open issue, v0.27.1 still the newest tag).
- 2026-11-18 - Fully re-verified in rotation with every cited URL re-fetched: recorded the v0.28.0 release (2026-11-12, the first since 0.27.1), a security-focused cut whose release notes name a symlink-planting attachment fix, RFC 8601 Authentication-Results parsing, DKIM verification required by default, channel-recipient and From-header hardening, and secret-leak fixes (the proxy's presigned-URL logging and podman command-line environment), with the caution's email line extended to match; the PyPI package moved to 0.28.0, trailing-month downloads refreshed (287 to 378), the counters refreshed (pushed 2026-11-17 with the default branch's head a worker-pool refactor dated the same day), and the README architecture claims (rootless Podman, allowlist proxy, surrogate credentials, scheduled tasks, dashboard, CI sandbox action, dogfooding), the airut.org site, and the three-thread community footprint (2, 1, and 2 points, zero comments) all re-confirmed unchanged.
- 2026-11-20 - Refreshed the repository counters after the 2026-11-19 push (the default branch's head a dependency bump dated the same day); the release train re-confirmed unchanged (v0.28.0 still the newest release).
- 2026-11-22 - Refreshed the repository counters after the 2026-11-22 push (1 to 2 open issues, forks steady at 3), with the default branch's head still the 2026-11-19 dependency bump, the side-branch-push pattern the 2026-11-01 ruling names; the release train re-confirmed unchanged (v0.28.0 still the newest release).
- 2026-11-29 - Fully re-verified in rotation with every cited URL re-fetched: the README's channel model, sandbox architecture (rootless Podman, the allowlist proxy, credential masking), scheduled tasks, dashboard, CI sandbox action, and dogfooding claim, the airut.org site with its surrogate-credential walkthrough, the PyPI package (still 0.28.0), the three-thread community footprint (2, 1, and 2 points, zero comments), and the release train (v0.28.0 still the newest) all re-confirmed; the counters refreshed after the 2026-11-26 push (3 forks, 1 open issue, the default branch's head the ed25519-sha256 DKIM verification fix dated the same day) and trailing-month downloads refreshed (279 to 282).
- 2026-12-10 - Fully re-verified in rotation with every cited URL re-fetched: the README's channel model, defense-in-depth sandboxing (container isolation, network allowlist via proxy, credential masking), conversation persistence, scheduled tasks, web dashboard, and dogfooding claim, the airut.org site with its surrogate-credential walkthrough, the PyPI package (still 0.28.0), the three-thread community footprint (2, 1, and 2 points, zero comments), and the release train (v0.28.0 still the newest) all re-confirmed; the counters refreshed after the 2026-12-10 push (pushed 2026-12-10 with the default branch's head the #721 OSV-query switch in the vendor security check, above its #720 OSV-endpoint allowlist and #719 dependency bump the same day and the #718 SIGTERM-handling fix of 2026-12-09) and trailing-month downloads refreshed (363 to 349).
- 2026-12-11 - Volatile refresh after the 2026-12-11 release and push signals: v0.29.0 (2026-12-11) recorded above v0.28.0 (hardware virtualization for task containers, a simpler GitHub App setup, a pinned proxy base image, and fixes that make gateway startup, shutdown, and reload more reliable), with PyPI now carrying 0.29.0; the counters and push claim refreshed (pushed 2026-12-11 with the default branch's head an orjson-to-meteorjson dev-dependency swap above the #721 OSV-query switch).
- 2026-12-14 - Fully re-verified in rotation with every cited URL re-fetched: the README's channel model and container isolation, the airut.org site with its surrogate-credential walkthrough, the PyPI package (0.29.0, the version the 2026-12-11 pass recorded, now on the reference line), the three-thread community footprint (2, 1, and 2 points, zero comments, unchanged in a fresh search), and the release train (v0.29.0 still the newest, PyPI carrying it) all re-confirmed; the counters refreshed (1 to 2 open issues, forks steady at 3, pushed 2026-12-11 unchanged) and trailing-month downloads refreshed (349 to 429).
- 2026-12-17 - Refreshed the repository counters after the 2026-12-17 push (pushed 2026-12-17 with the default branch's head the #724 dependency bump across the main, proxy, and screenshots lock files, above the 2026-12-11 orjson-to-meteorjson swap); the release train re-confirmed unchanged (v0.29.0 still the newest release, PyPI carrying it).
- 2026-12-20 - Fully re-verified in rotation with every cited URL re-fetched: the README's channel model and defense-in-depth sandboxing (container isolation, network allowlist via proxy, credential masking), conversation persistence, scheduled tasks, web dashboard, and dogfooding claim, the airut.org site with its surrogate-credential walkthrough, the PyPI package (still 0.29.0), the three-thread community footprint (2, 1, and 2 points, zero comments, unchanged in a fresh search), and the release train (v0.29.0 still the newest, PyPI carrying it) all re-confirmed; the counters re-verified unchanged (3 forks, 2 open issues, pushed 2026-12-17 with the head the #724 lock-file dependency bump) and trailing-month downloads refreshed (429 to 502).
- 2026-12-25 - Fully re-verified in rotation with every cited URL re-fetched: the README's channel model and defense-in-depth sandboxing (container isolation, network allowlist via proxy, credential masking), conversation persistence, scheduled tasks, web dashboard, and dogfooding claim, the airut.org site with its surrogate-credential walkthrough, the PyPI package (still 0.29.0), the three-thread community footprint (2, 1, and 2 points, zero comments, unchanged in a fresh search), and the release train (v0.29.0 still the newest, PyPI carrying it) all re-confirmed; the counters refreshed (3 forks and 2 open issues, pushed 2026-12-24 with the default branch's head the #725 lock-file dependency bump above the #724 bump of 2026-12-17) and trailing-month downloads refreshed (502 to 474).
- 2026-12-29 - Fully re-verified in rotation with every cited URL re-fetched: the README's channel model and defense-in-depth sandboxing (container isolation, network allowlist via proxy, credential masking), conversation persistence, scheduled tasks, web dashboard, and dogfooding claim, the airut.org site with its surrogate-credential walkthrough, the PyPI package (still 0.29.0), the three-thread community footprint (2, 1, and 2 points, zero comments, unchanged in a fresh search whose other hits are fuzzy matches on airstrike and AirTag stories), and the release train (v0.29.0 still the newest, PyPI carrying it) all re-confirmed; the counters re-verified unchanged (3 forks, 2 open issues, pushed 2026-12-24 with the head the #725 lock-file dependency bump) and trailing-month downloads refreshed (474 to 479).
- 2026-12-31 - Volatile refresh after the 2026-12-31 push: the default branch's head moved to a dependency bump across the main and proxy lock files (#726), above the #725 lock-file bump of 2026-12-24; the release train re-confirmed unchanged (v0.29.0 still the newest release), and the counters re-verified unchanged (3 forks, 2 open issues, pushed 2026-12-31).
- 2027-01-01 - Volatile refresh after the 2027-01-01 push: the default branch's head moved to the commit telling users about tasks interrupted by a restart (#727), above the #726 lock-file dependency bump of 2026-12-31; the release train re-confirmed unchanged (v0.29.0 still the newest release, PyPI carrying it), and the counters re-verified unchanged (3 forks, 2 open issues).

## See also

- [Sandboxing](../../sandboxing/_index.md) - the category holding the boundary tools Airut builds in
- [n8n](../n8n/index.md) - the general trigger canvas Airut specializes against
- [Claude Code routines](../claude-code-routines/index.md) - the hosted scheduled-session alternative
- [Claude Code](../../harnesses/claude-code/index.md) - the harness every Airut task runs

## References

- https://github.com/airutorg/airut - repository, 84 stars as of 2026-10-11, MIT license, description, as of 2026-10-11 (re-fetched 2026-11-07 and 2026-12-29)
- https://api.github.com/repos/airutorg/airut - exact counters (84 stars as of 2026-11-05, 3 forks, 2 open issues, pushed 2027-01-01 with the default branch's head the task-interruption notice of pull request 727 dated the same day, created 2026-02-03; re-verified 2027-01-01)
- https://api.github.com/repos/airutorg/airut/releases?per_page=2 - the release train: v0.29.0 (2026-12-11) above v0.28.0 (2026-11-12, the security-focused cut described in its release notes) and v0.27.1 (2026-10-24), as of 2026-12-29 (re-fetched 2026-12-29)
- https://raw.githubusercontent.com/airutorg/airut/main/README.md - the channel model, sandbox architecture, scheduled tasks, dashboard, CI sandbox action, and the dogfooding claim (re-fetched 2026-11-18, 2026-12-10, 2026-12-14, 2026-12-20, 2026-12-25, and 2026-12-29)
- https://pypi.org/pypi/airut/json - the PyPI package at 0.29.0, "Sandboxed Claude Code over email and Slack" (re-fetched 2026-11-18, 2026-12-10, 2026-12-14, 2026-12-20, 2026-12-25, and 2026-12-29)
- https://pypistats.org/api/packages/airut/recent - 479 trailing-month downloads (as of 2026-12-29)
- https://airut.org - the project site: the message-to-deploy pitch and the surrogate-credential walkthrough (re-fetched 2026-11-18, 2026-12-10, 2026-12-14, 2026-12-20, 2026-12-25, and 2026-12-29)
- https://hn.algolia.com/api/v1/search?query=airut&tags=story - the three self-posted Show HN threads (2, 1, and 2 points, zero comments), the footprint record as of 2026-12-29 (re-fetched 2026-12-29)
- https://news.ycombinator.com/item?id=46947714 - the first Show HN thread, "Sandboxed Claude Code sessions over email" (2026-02-09, 2 points, zero comments, re-fetched 2026-11-18, 2026-12-20, 2026-12-25, and 2026-12-29 through the Algolia items endpoint)
