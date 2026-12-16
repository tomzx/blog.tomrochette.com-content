---
title: Centaur
created: 2026-11-06
updated: 2026-12-16
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, executions, slack, self-hosted, durable-execution]
readability: 3
audience_notes: >
  Teams that want one shared agent their whole company can tag in Slack, run by a platform owner who can operate Kubernetes, Postgres, and a secrets vault.
  Assumes you know what a Kubernetes pod, a NetworkPolicy, and a reverse proxy do.
---

Centaur is a self-hosted agent platform from Paradigm and Tempo where a Slack mention or API call starts an isolated Kubernetes sandbox session running the coding harness of your choice, with credentials injected by a per-sandbox proxy so the agent never holds the raw values.

**It is the team-scale version of this category's message-thread trigger: one Slack thread is one sandboxed agent session, and its credential boundary is architecture, placeholders in the sandbox and injection at the network edge, the same stack Airut runs on a single operator's VM.**

## What it is

You tag @centaur in a Slack thread (or POST to its session API), and the platform assigns the thread its own Kubernetes pod with a shell, git, Python, Node.js, and Bun, running a CLI harness of your choice.
The README names Amp, Claude Code, and Codex, and the docs carry one harness page each for Hermes, Pi, and OMP as of 2026-12-05, the OMP page still flagged under construction in the docs navigation.
A Rust control plane (api-rs) owns session lifecycle, durable transcripts in Postgres, tools, workflows, and auth, and every outbound request from a sandbox routes through its own iron-proxy pod, which swaps placeholder strings for the actual credentials only on requests to the hosts and header or query positions each secret is bound to.
On 2026-11-23 the chart stopped running Rails, with api-rs taking over the Console's schema, the initial-admin bootstrap, and the Slack channel catalog, and the Rails app was deleted from the tree the same night (pull requests 2337 and 2342). The v2026.12.4 snapshot (2026-12-04) is the first cut to carry that removal, with the Console's public URL now a required setting.
Teams have also contributed ingress integrations for Linear, GitHub, Discord, and Microsoft Teams beside Slack, and the README quickstart now carries the Teams app credentials as an optional local boot.
Teams extend it by dropping Python tool plugins, SKILL.md skills, and Python workflow files into the repo, or by layering an organization overlay on top of the kernel.
Workflows are durable, Absurd-inspired Python functions that checkpoint every step to Postgres, can sleep for hours, wait on external events, run child agents, and fire on cron.
It is built by Paradigm with Tempo, open-sourced on 2026-05-21 after running in production at both companies since January 2026, and licensed under Apache-2.0 or MIT at your option.

## Status

**Active and institutionally backed, on a fast release line.**
1,422 stars as of 2026-11-06, 312 forks and 138 open issues and pull requests as of 2026-12-16 (GitHub API), created 2026-05-18 and pushed 2026-12-16, with the default branch's head a Slack fix that includes group DMs in the channel catalog (#2529), above the Chrome for Testing upgrade fixing CVE-2026-153100 (#2527) and the proxy-sync token-email fix (#2528), both committed 2026-12-16, and the chart 0.1.247 release bump (#2526) committed 2026-12-15, above the Microsoft Teams SDK upgrade fixing CVE-2026-139933 (#2496) and the connectors commit that chunks Granola transcripts and adds a file export (#2502), both committed 2026-12-12.
The 2.0 rewrite landed on 2026-08-10: a smaller Rust control plane exposing four operations, permissions derived from the conversation's context (a direct message uses your connected accounts, a shared channel gets the team's grants), MCP support so local agents can call Centaur's tools, and Slack, Granola, Google Drive, Google Calendar, Linear, and Attio as indexed context sources.
The release train is dense (several cuts per day from November into December) and it now runs on two tag lines: the centaur-0.1.x cuts, at 0.1.247 (2026-12-15, the Helm-chart cut, published a minute after the same-titled release-bump commit) above 0.1.246 (2026-12-14) and 0.1.245 (2026-12-12, the Helm-chart cut) above 0.1.244 (2026-12-08), 0.1.243, 0.1.242, and 0.1.241 (all 2026-12-07), 0.1.240 (2026-12-03) above 0.1.239 and 0.1.238 (both 2026-12-02), 0.1.237, 0.1.236, 0.1.235, and 0.1.234 (all 2026-12-01), and 0.1.231 (2026-11-29), and date-based calendar snapshots that the release notes describe as immutable points to pin and roll back to; all five so far (v2026.11.6, v2026.11.13, v2026.11.20, v2026.12.4 of 2026-12-04, and v2026.12.11 of 2026-12-11, whose notes carry Chrome for Testing and Node.js security updates beside the feature highlights) were passed by the 0.1.x cuts within days, Paradigm is hiring engineers to work on it full time, and both backers run it in production.
The independent footprint is two self-posted, zero-comment Show HN threads (1 and 2 points) as of 2026-11-07, no launch discussion, no third-party deployment write-ups, and the vendor figures (more than 80% of sessions in shared channels, over 99% of daily sessions completing) are Paradigm's own.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=paradigmxyz/centaur&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=paradigmxyz/centaur&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=paradigmxyz/centaur&type=date&legend=top-left" />
</picture>

## Strengths

- **The trigger is the team's existing collaboration surface, and the session is durable**: a thread keeps its sandbox, transcript, and results across restarts and deploys, and teammates see what the agent did without asking its owner.
- The credential boundary is architecture, not configuration: sandboxes hold placeholders bound to specific hosts and header positions, the per-sandbox proxy injects values in flight, a default-deny NetworkPolicy isolates pods, and the proxy logs every outbound request, so the audit trail is built in.
- Bring your own harness: one harness interface covers Amp, Claude Code, Codex, and others, so a team is not locked to one vendor's CLI.
- Tools and skills are organization-wide by default: add a Python tool or a SKILL.md once and every conversation inherits it, and MCP exposes the same tools to agents outside Centaur.

## Cautions

- **Self-hosting is heavy**: Kubernetes (a k3s host is the documented minimum), Helm, Postgres, a Slack app, and a 1Password vault for secrets add up to an operations burden a platform owner carries, not a laptop user.
- An opt-in `centaur-brain` mode, listed among the v2026.12.4 snapshot's highlights (2026-12-04), runs `nanocode` turns in Slack outside the per-session sandboxes on a shared Code Mode executor behind a tenancy iron-proxy, so the per-thread isolation described here is the default path and not the only one.
- The default egress allowlist is open (the wildcard domain), a deliberate onboarding choice the docs call out themselves, so the credential boundary only buys full containment after an operator writes the allowlist.
- Every headline number is the vendor's own, and no independent coverage or deployment report exists as of 2026-11-07.
- The platform moves fast and has rewritten its core mid-life (the FastAPI 1.0 to Rust 2.0 migration has its own guide), and the README quickstart still carries a developer's local checkout path, a rough edge worth reading as churn.
- Provenance is crypto-native: Paradigm is a crypto venture firm and Tempo is its blockchain, so the roadmap follows those backers' workflows even though nothing in the project is token-tied.

## Pricing

Free, self-hosted, under Apache-2.0 or MIT.
There is no hosted tier; your costs are the Kubernetes cluster and Postgres you run, model inference for whichever harness you connect, and the secrets store (1Password in the reference setup).

## Compared to

- [Airut](../airut/index.md): the same message-thread-to-sandbox pattern with the same placeholder-credential proxy; Airut is a single operator's email-and-Slack gateway on one VM running Claude Code only, Centaur is team-shared, Slack-first, harness-agnostic, and Kubernetes-native.
- [Rivet Agents](../rivet-agents/index.md): both keep work alive across restarts; Rivet runs one durable process per agent key inside your backend code, Centaur runs one isolated sandbox per Slack thread under a platform you operate.
- [n8n](../n8n/index.md): the general webhook-and-SaaS automation canvas; Centaur is a purpose-built agent runtime where the collaboration thread is the trigger and harnesses, skills, and tools replace nodes.

## Bottom line

**Recommended for teams that want one shared agent in Slack, can operate Kubernetes and Postgres, and will write the egress allowlist on day one.**
Not for solo use (Airut is far lighter), not for anyone needing a hosted product, and not for teams unwilling to adopt a platform that has already rewritten its core once.
My disagreeable claim: Centaur and Airut are this category's two architecture-first guardrails, and Centaur's version adds per-principal grants and a default-deny network policy between sandboxes, which makes the pair worth studying before buying anything else here.

## Changes

- 2026-11-06 - Created from the 2026-11-05 cross-category handoff routed to executions on the Airut Slack-to-sandbox precedent.
- 2026-11-07 - Verified out of rotation with every cited URL re-fetched: the repo counters refreshed (284 forks, 120 open issues and pull requests, default-branch head confirming the 2026-11-06 push), the release train moved to calendar versioning with v2026.11.6 (2026-11-06) above centaur-0.1.205, and the contributed Teams, GitHub, Discord, and Linear ingress integrations recorded from the 2.0 announcement and the README's optional Teams boot; the README architecture claims, the dual license, both Paradigm posts, the security page, and the two zero-comment Show HN threads all re-confirmed.
- 2026-11-11 - Corrected the release-train record: the calendar-versioning switch did not stick, and the train returned to the centaur-0.1.x line (0.1.213 published 2026-11-11 atop several cuts per day); the counters refreshed (284 to 289 forks, pushed 2026-11-11, 120 open issues and pull requests unchanged).
- 2026-11-13 - Refreshed the repository counters after the 2026-11-13 push (289 to 291 forks, 120 to 119 open issues and pull requests); the release train re-confirmed unchanged (centaur-0.1.213 still the newest release).
- 2026-11-14 - Recorded the calendar-versioning cut's return: v2026.11.13 (2026-11-13) now tops the train above centaur-0.1.214 (2026-11-13), a second calendar cut after the 2026-11-06 one that did not stick; the counters refreshed (291 to 292 forks, 119 to 121 open issues and pull requests).
- 2026-11-15 - Refreshed the repository counters after the 2026-11-15 push (292 to 293 forks, 121 to 123 open issues and pull requests); the release train re-confirmed unchanged (v2026.11.13 above centaur-0.1.214, both still 2026-11-13).
- 2026-11-20 - Refreshed the release-train record: both calendar-versioning cuts have fallen off the top, and centaur-0.1.x is back at centaur-0.1.221 (2026-11-19, four cuts that day) above 0.1.220, 0.1.219, and 0.1.218; the counters refreshed after the 2026-11-20 push (293 to 296 forks, 123 to 120 open issues and pull requests).
- 2026-11-22 - Refreshed the release train after a third calendar cut: v2026.11.20 (2026-11-20) also failed to hold the top, and centaur-0.1.x is at 0.1.224 (2026-11-21) above 0.1.223 (the same day), 0.1.222, and 0.1.221; the counters refreshed after the 2026-11-22 push (296 to 297 forks, 120 to 121 open issues and pull requests, the default branch's head dated the same day).
- 2026-11-24 - Fully re-verified in rotation with every cited URL re-fetched: the README architecture and harness claims, the dual license, the security page (default-deny NetworkPolicy, the open default allowlist the docs call their own deliberate choice), both Paradigm posts (the 2026-05-21 open-sourcing, the 2026-08-10 2.0 rewrite with the 80% and 99% session figures and the hiring note), and the two zero-comment HN threads (1 and 2 points) all re-confirmed; recorded that the chart stopped running Rails on 2026-11-23 with api-rs taking over the Console (pull requests 2337 and 2342, the Rails app deleted the same night), refreshed the release train to centaur-0.1.227 (2026-11-24) above 0.1.226 and 0.1.225 (both 2026-11-23), and refreshed the counters after the 2026-11-24 push (297 forks unchanged, 121 to 126 open issues and pull requests).
- 2026-11-29 - Volatile re-verification after the 2026-11-29 push: the release train refreshed to centaur-0.1.231 (2026-11-29) above 0.1.230 (2026-11-25), and the counters refreshed (297 to 299 forks, 128 to 131 open issues and pull requests, the default branch's head a durability test fix dated the same day); the note's other claims hold from the 2026-11-24 full re-verification.
- 2026-12-02 - Settled the preflight license finding against the repository's LICENSE file: the dual Apache-2.0 or MIT grant the note already states, which GitHub reports as NOASSERTION; the release line recorded at 0.1.237 (2026-12-01) and the counters refreshed (301 forks, 130 open issues and pull requests, pushed 2026-12-02).
- 2026-12-05 - Fully re-verified in rotation with every cited URL re-fetched: the README harness list (Amp, Claude Code, Codex), the dual license, the security page (default-deny NetworkPolicy, the open default allowlist), both Paradigm posts (the 80% and 99% session figures, the hiring note), the two merged Rails-removal pull requests, and the two zero-comment HN footprint queries all re-confirmed; recorded the fourth calendar cut, v2026.12.4 (2026-12-04), now topping the train above centaur-0.1.240 with notes describing date-based tags as immutable snapshots to pin and roll back to, its required Console public URL, and its opt-in centaur-brain mode running nanocode turns outside the per-session sandboxes (added to Cautions); the counters refreshed (303 to 305 forks, 136 to 129 open issues and pull requests, pushed 2026-12-05).
- 2026-12-05 - Grounded the harness clause earlier revisions carried without a citation: the docs site has one harness page each for Hermes, Pi, and OMP under its extend section (fetched 2026-12-05, the OMP page still marked under construction in the navigation), now cited in References.
- 2026-12-08 - Re-verified in rotation with every cited URL re-fetched: the README harness list (Amp, Claude Code, Codex), the security page's default-deny NetworkPolicy, and both Paradigm posts (the 80% shared-session and 99% completion figures) re-confirmed, both cited pull requests and the release-tag records re-read through the authenticated API, v2026.12.4 still the newest tag above v2026.11.20, and the counters refreshed (305 to 309 forks, 129 to 136 open issues and pull requests, pushed 2026-12-08 with the default branch's head a Postgres-trigger refactor dated the same day).
- 2026-12-09 - Volatile refresh after the 2026-12-08 and 2026-12-09 pushes: the centaur-0.1.x line passed the fourth calendar cut, 0.1.241 through 0.1.243 (2026-12-07) and 0.1.244 (2026-12-08) back on top above v2026.12.4 (2026-12-04), the pattern the first three calendar cuts set; the counters refreshed (309 to 310 forks, 136 to 133 open issues and pull requests, pushed 2026-12-09 with the default branch's head a Chrome-for-Testing CVE upgrade dated the same day).
- 2026-12-10 - Volatile refresh after the 2026-12-10 push: the default branch's head moved to a Code Mode point-in-time as_of cutoffs feature dated 2026-12-09, above a gcloud Code Mode connector (#2485) and the Chrome-for-Testing CVE upgrade (#2486); the release train re-confirmed unchanged (centaur-0.1.244 of 2026-12-08 still the newest cut), and the counters refreshed (133 to 137 open issues and pull requests, forks steady at 310, pushed 2026-12-10).
- 2026-12-11 - Volatile refresh after the 2026-12-11 push: the default branch's head moved to a Slack fix that drops the SLACK_BOT_TOKEN requirement for direct messages, above the uv 0.13.12 sandbox pin (#2491), both committed 2026-12-10; the release train re-confirmed unchanged (centaur-0.1.244 of 2026-12-08 still the newest 0.1.x cut, v2026.12.4 of 2026-12-04 still the newest calendar snapshot), and the counters refreshed (137 to 138 open issues and pull requests, forks steady at 310).
- 2026-12-12 - Volatile refresh after the 2026-12-12 push: the release train moved on both tag lines, centaur-0.1.245 (2026-12-12, the Helm-chart cut) now the newest 0.1.x cut above 0.1.244 (2026-12-08), and v2026.12.11 (2026-12-11) joining the calendar snapshots as their fifth member above v2026.12.4 (2026-12-04), its notes carrying Chrome and Node security updates; the head moved to the Granola-transcript chunking connectors commit (#2502).
- 2026-12-14 - Volatile refresh after the 2026-12-14 push: the counters refreshed (310 to 312 forks, 138 to 139 open issues and pull requests) with the default branch's head moving to the Microsoft Teams SDK upgrade fixing CVE-2026-139933 (#2496); the release train re-confirmed unchanged (centaur-0.1.245 of 2026-12-12 still the newest 0.1.x cut, v2026.12.11 of 2026-12-11 still the newest calendar snapshot).

- 2026-12-16 - Volatile refresh after the 2026-12-16 push: the release train moved on the 0.1.x line, centaur-0.1.247 (2026-12-15, the Helm-chart cut) the newest 0.1.x cut above centaur-0.1.246 (2026-12-14), with v2026.12.11 (2026-12-11) still the newest calendar snapshot; the default branch's head moved to the Slack fix that includes group DMs in the channel catalog (#2529), and the counters refreshed (139 to 138 open issues and pull requests, forks steady at 312, pushed 2026-12-16).
## See also

- [Airut](../airut/index.md) - the single-operator sibling with the same architectural sandbox and credential proxy
- [Rivet Agents](../rivet-agents/index.md) - the other durable-execution member, process-per-agent instead of sandbox-per-thread
- [n8n](../n8n/index.md) - the webhook-first canvas alternative for external triggers
- [Claude Code](../../harnesses/claude-code/index.md) - the most-named harness behind Centaur's sandbox interface
- [Sandboxing](../../sandboxing/_index.md) - the category holding the boundary tools Centaur builds in

## References

- https://api.github.com/repos/paradigmxyz/centaur - counters (1,422 stars as of 2026-11-06, 312 forks, 139 open issues and pull requests, created 2026-05-18, pushed 2026-12-14), Rust, as of 2026-12-14
- https://raw.githubusercontent.com/paradigmxyz/centaur/main/README.md - the Slack-to-sandbox model, sandbox stack, harness list, tools and workflows, the optional Teams ingress, and the security summary (fetched 2026-11-06, re-fetched 2026-11-07, 2026-11-24, and 2026-12-05)
- https://centaur.run/extend/hermes-harness - the Hermes harness page: Hermes Agent (by Nous Research) runs as a session harness beside Codex, Claude Code, and Amp, started with `--hermes`, a full gateway instead of a spawn-per-turn CLI (fetched 2026-12-05)
- https://centaur.run/extend/pi-harness - the Pi harness page: `--pi` or a Slack channel default, Slack-only for now, one `pi --mode rpc` process per thread (fetched 2026-12-05)
- https://centaur.run/extend/omp-harness - the OMP (oh-my-pi) harness page: `--omp`, Slack-only for now, one `omp --mode rpc --no-ui` process per thread; the docs navigation marks the page under construction (fetched 2026-12-05)
- https://raw.githubusercontent.com/paradigmxyz/centaur/main/LICENSE - the dual Apache-2.0/MIT license text, a short file declaring SPDX-License-Identifier: Apache-2.0 OR MIT, which GitHub reports as NOASSERTION (fetched 2026-11-06, re-fetched 2026-11-07, 2026-11-24, 2026-12-02, and 2026-12-05) <!-- preflight-license: unknown -->
- https://centaur.run - the positioning, the Paradigm and Tempo backing, and the architecture pitch (fetched 2026-11-06, re-fetched 2026-11-07, 2026-11-24, and 2026-12-05)
- https://centaur.run/security - the threat model, default-deny NetworkPolicy, iron-proxy placeholder credentials, and the docs' own caveats on the open egress default and shared secret store (critical source, fetched 2026-11-06, re-fetched 2026-11-07 and 2026-12-05)
- https://www.paradigm.xyz/writing/open-sourcing-centaur-multiplayer-self-hosted-secure-agents - the 2026-05-21 open-sourcing announcement: architecture, Absurd-inspired durable workflows, production use at Paradigm and Tempo since January 2026 (fetched 2026-11-06, re-fetched 2026-11-07, 2026-11-24, and 2026-12-05)
- https://www.paradigm.xyz/writing/centaur-2-0-permissions-context-and-mcp - the 2026-08-10 2.0 announcement: the Rust api-rs rewrite, context-derived permissions, MCP, the contributed Linear, GitHub, Discord, and Teams integrations, and the vendor session figures (fetched 2026-11-06, re-fetched 2026-11-07, 2026-11-24, and 2026-12-05)
- https://api.github.com/repos/paradigmxyz/centaur/releases?per_page=5 - the release train: centaur-0.1.x cuts through 0.1.205 (2026-11-05), the one-off calendar cut v2026.11.6 (2026-11-06), back to centaur-0.1.x through 0.1.213 (2026-11-11), the calendar cut v2026.11.13 (2026-11-13) briefly topping the train, centaur-0.1.x back on top at 0.1.221 (2026-11-19), and a third calendar cut v2026.11.20 (2026-11-20) also passed by centaur-0.1.229 (2026-11-24) above 0.1.228 and 0.1.227 (both 2026-11-24), 0.1.226 and 0.1.225 (both 2026-11-23), 0.1.224 and 0.1.223 (both 2026-11-21), and 0.1.222 newest (fetched 2026-11-06, re-fetched 2026-11-11, 2026-11-14, 2026-11-15, 2026-11-20, 2026-11-22, 2026-11-24, and 2026-11-25 against a twelve-item page, the five-item page no longer reaching the 0.1.221 cut); newest cut centaur-0.1.245 (2026-12-12, the Helm-chart cut, re-fetched 2026-12-12, and 2026-12-14, the train unchanged) above 0.1.244 (2026-12-08, re-fetched 2026-12-09 and 2026-12-10), and v2026.12.11 (2026-12-11) the fifth calendar cut above v2026.12.4 (2026-12-04, the fourth calendar cut, re-fetched 2026-12-05) above centaur-0.1.240 (2026-12-03)
- https://api.github.com/repos/paradigmxyz/centaur/releases/tags/v2026.12.4 - the v2026.12.4 snapshot's notes: date-based tags as immutable snapshots to pin and roll back to, the Console consolidated into api-rs with its public URL now required, legacy company context v1 and 16 Python tool CLIs removed in favor of Code Mode connectors, and the opt-in centaur-brain mode running nanocode turns outside per-session sandboxes (fetched via the API 2026-12-05)
- https://api.github.com/repos/paradigmxyz/centaur/releases/tags/v2026.12.11 - the v2026.12.11 snapshot's notes: the same date-based immutable-snapshot framing, a weekly release covering changes since v2026.12.4, Chrome for Testing and Node.js security updates, optional Slack bots and per-principal default bots, a new gcloud Code Mode connector, and point-in-time as_of cutoffs on nanocode sessions (fetched via the API 2026-12-12)
- https://api.github.com/repos/paradigmxyz/centaur/pulls/2337 - the pull request moving the Console schema, the initial-admin bootstrap, and the Slack channel catalog into api-rs so the chart runs no Rails process (merged 2026-11-23; fetched via the API 2026-11-24 and 2026-12-05)
- https://api.github.com/repos/paradigmxyz/centaur/pulls/2342 - the follow-up deleting the Rails Console app and its leftovers (merged 2026-11-24 UTC; fetched via the API 2026-11-24 and 2026-12-05)
- https://hn.algolia.com/api/v1/search?query=paradigm%20centaur&tags=story - the coverage search finding one self-posted 1-point link to Paradigm's own 2.0 post and no dedicated thread (fetched 2026-11-06, re-fetched 2026-11-07, 2026-11-24, and 2026-12-05)
- https://hn.algolia.com/api/v1/search?query=centaur.run&tags=story - the second coverage query finding the self-posted 2-point site thread, completing the footprint record (fetched 2026-11-06, re-fetched 2026-11-07, 2026-11-24, and 2026-12-05)
