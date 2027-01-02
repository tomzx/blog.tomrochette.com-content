---
title: "HAR"
created: 2026-08-29
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=big-pickle, llm=glm-5.3-flash, llm=glm-5.4, software-factory, harness, multi-agent, worktrees]
readability: 3
audience_notes: >
  Engineers who run fleets of coding agents on one repo and want deterministic verification and proof of what ran.
  Assumes you know what a worktree, a harness, and an MCP server are.
---

HAR, the open agent harness from os-factory, is a CLI and MCP server that turns a repository into isolated per-agent worktrees with deterministic launch, verify, and teardown stages, so a fleet of coding agents can work concurrently and reviewers trust the output.

## What it is

**HAR is os-factory's Apache-2.0 command-line tool and MCP server that turns a repository into one shared contract for how coding agents build, test, and verify work on it.**
Each agent task gets an isolated environment of its own, so a fleet can work concurrently without colliding, and a deterministic verify stage runs the project's own checks and records the evidence of what ran per commit instead of trusting the agent's word.
It works with the coding-agent harnesses you already use, runs free and self-hosted with a local dashboard, and a hosted team edition, Kerno Run, is sold separately by the same maker.

## Status

**Active.**
Pushed 2026-12-30 (GitHub API, as of 2026-12-31).
PRs still landing, the latest #877 (2026-12-30).
Last release v2.49.0 (2026-12-30), npm `latest` at 2.49.0.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=os-factory/har&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=os-factory/har&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=os-factory/har&type=date&legend=top-left" />
</picture>

## Strengths

- **One repo contract replaces the scattered run knowledge**: a README, CLAUDE.md, Cursor rules, and CI yaml become one `.har/` that any agent reads the same way.
- **Real concurrency**: each slot gets its own worktree, ports, and database, so agents no longer collide on shared dev servers or git state.
- **Proof, not self-report**: every task runs the same deterministic verify and leaves an evidence trail, because verification passes are tied to the exact code that was checked.
- **Portable away from vendor lock-in**: because the contract lives in the repo as an open standard, switching coding agents does not mean rebuilding the verification setup.

## Cautions

- **It runs alongside a coding agent rather than replacing it**: HAR coordinates and verifies a fleet, but the agents themselves are the harnesses you already pay for, so it is a layer, not a factory that owns the whole loop like Fluent.
- **Young at about 120 stars**, though releases through v2.49.0 signal momentum, not abandonment.
- **The deterministic verify is only as strong as your contract**: a `.har/` that ships placeholder checks is theater, the same trap as the placeholder gates elsewhere in this category.
- **It depends on the ecosystem staying open**: its value rests on a portable contract and MCP support holding across vendors in a landscape that keeps consolidating.

## Pricing

Apache-2.0, free, installable from npm with no license cost.
You bring the coding agents and their subscriptions, and Mission Control runs locally on your machine.
The core is free and Apache-2.0.
**The hosted team layer is now branded Kerno Run and it no longer sells the per-seat Team plan (as of 2026-12-04): harhq.com describes Kerno Run as the team edition built on the same Apache-2.0 core, with the harness, gates, and contract identical and org workspaces, cost attribution, analytics, roles, alerts, and SSO added, priced pay as you go on credits at $1.00 a credit, where each verification run uses 0.2 credits and data ingestion uses 0.6 credits per million events kept for 12 months; Kerno Pro starts with a 14-day free trial with 100 credits, and Enterprise is billed by contract, with deployments in your own cloud account or VPC.**
The page no longer names HAR HQ or the Team and Enterprise figures this note recorded from 2026-09-18 through 2026-11-21, and it does not date the change or name the SAML, SCIM, and SLA terms the earlier tiers listed.
harhq.com stopped resolving on 2026-12-31 (an NXDOMAIN outage recorded in the 2026-12-31 Changes entry), so the hosted figures above stand on their last reads until the page answers again.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09-18 | HAR HQ Team | First published pricing: Team $400/mo for up to 50 users with $100 monthly cloud credits, Enterprise custom; the core stays Apache-2.0 free. | [harhq.com](https://harhq.com) |
| 2026-11-25 | Kerno Run (the team layer formerly HAR HQ) | Team $400/mo with $100 monthly cloud credits no longer offered; pay as you go at $1.00 a credit (0.2 credits per verification run, 0.6 credits per million ingested events), Kerno Pro opening with a 14-day free trial of 100 credits, Enterprise billed by contract; first read 2026-11-25, the change itself undated on the page. | [harhq.com](https://harhq.com) |

## Compared to

- [Super Simple Software Factory](../super-simple-software-factory/index.md) stamps a Python loop into the repo and owns phases and gates in code; HAR is harness-side, isolating and verifying a fleet around a repo contract rather than stamping a single loop.
- [Fluent](../fluent/index.md) adds a deterministic final Tester and a self-improvement learning loop on top of worktree isolation; HAR provides the isolation and verification but delegates the reviewing and learning to its agents.
- [Harnesses](../../harnesses/harness-feature-matrix/index.md) are the single coding agents (Claude Code, Codex) that HAR coordinates; this category is the fleet-and-factory layer above them.

## Bottom line

Recommended for teams running several coding agents on one repository who want concurrent work, deterministic verification, and an evidence trail without rewriting their agent setup.
Not for a solo developer doing one agent at a time, where the harness alone is simpler than the fleet machinery.

## Changes

- 2026-08-29 - Created in the software factory alternatives scan as the harness-style member.
- 2026-09-12 - Recorded HAR HQ, a hosted team layer with no published pricing, replacing the earlier no-cloud claim.
- 2026-09-13 - Recorded HAR HQ's first published pricing (Team $400 per month up to 50 users, Enterprise custom), replacing the no-pricing note.
- 2026-09-16 - Recorded the v1.14.2 release (2026-09-14) and re-verified HAR HQ pricing unchanged.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-25 - Recorded the v1.14.3 release (2026-09-24) and re-verified HAR HQ pricing unchanged.
- 2026-09-27 - Recorded the v1.15.0 release (2026-09-26) and re-verified HAR HQ pricing unchanged.
- 2026-09-29 - Recorded the v1.15.1 release (2026-09-28) and refreshed counts (96 stars, pushed 2026-09-28); HAR HQ pricing re-verified unchanged.
- 2026-10-07 - Added the os-factory/har star history chart to the Status section.
- 2026-10-07 - Recorded the v1.16.0 release (2026-10-07, Cypress plugin); HAR HQ pricing re-verified unchanged.
- 2026-10-17 - Rotation re-verification: repository, releases (v1.16.0 still newest, no push since 2026-10-07), the docs site (plugin marketplace and iOS profile now advertised), the Kerno sponsorship (Kerno v1 live), the demo video, and HAR HQ pricing (Team $400 unchanged) all re-fetched; no material change.
- 2026-10-23 - Rotation re-verification: repository, releases (v1.16.0 still newest, no push since 2026-10-07), the docs site (marketplace now listing seven plugins), the demo video, the Kerno sponsorship (Kerno v1), and HAR HQ pricing (Team $400 with $100 monthly cloud credits, Enterprise custom, unchanged) all re-fetched; no material change.
- 2026-10-28 - Rotation re-verification: repository, releases (v1.16.0 still newest, no push since 2026-10-07), the docs site (marketplace still listing seven plugins), the demo video, the Kerno sponsorship (Kerno v1 live), and HAR HQ pricing (Team $400 with $100 monthly cloud credits, Enterprise custom, unchanged) all re-fetched; no material change.
- 2026-11-07 - Recorded the v1.16.1 release (2026-11-03, Playwright pinned at 1.64.1 for browser tests) and the rotation re-verification: repository, releases, the docs site (marketplace still listing seven plugins), the demo video, the Kerno sponsorship, and HAR HQ pricing (Team $400 with $100 monthly cloud credits, Enterprise custom, unchanged) all re-fetched; no other material change.
- 2026-11-13 - Recorded the v1.16.2-through-v1.22.0 burst (eight releases, 2026-11-09 to 2026-11-13): per-slot Claude usage and cost telemetry through Mission Control attribution, native-metric hook spans, and a per-request evidence timeline (v1.20.0 to v1.22.0, ADR 0003), occupied-slot triage guidance (v1.17.0), AGENTS.md read directly instead of scaffolding CLAUDE.md (v1.19.0), and the HQ portal's move onto Kerno's endpoints (v1.16.2, v1.18.0); HAR HQ pricing re-verified unchanged.
- 2026-11-14 - Recorded the burst reaching v1.25.1 (twelve releases, 2026-11-09 to 2026-11-13): the attribution line extended to the portal, with one org connection at a time (v1.23.0), evidence-timeline attribution shared with the portal (v1.24.0), Mission Control's attributed usage shipped to the portal (v1.25.0), and the out-of-order slot-evidence claim fix plus Claude Opus 5.5 pricing through genai-prices 0.2.3 (v1.25.1); HAR HQ pricing re-verified unchanged.
- 2026-11-21 - Recorded the v1.25.2-through-v1.30.0 run (nine releases, 2026-11-15 to 2026-11-20): usage invariants with a check-usage sync gate and usage-integrity line (v1.27.0, otel-hook 0.5.0 and 0.6.0), work-unit binding or change on a running slot (v1.28.0), an onboarding telemetry-level choice showing what HQ receives (v1.29.0), and a personal worktree on/off setting honoring HARNESS_USE_WORKTREE (v1.30.0); pushed date refreshed and HAR HQ pricing re-verified unchanged (Team $400 with $100 monthly cloud credits, Enterprise custom).
- 2026-11-25 - Recorded the v1.31.0-through-v1.32.1 run (2026-11-23 to 2026-11-25): pm2 bundled and run directly instead of through npx (v1.31.0), a pinned Node that satisfies the harness engines with `doctor` reporting mismatches (v1.32.0), and HQ sync requests kept under the portal's size limit (v1.32.1); pushed date refreshed to 2026-11-25.
- 2026-11-25 - Recorded the hosted team layer's rename to Kerno Run and its repricing on harhq.com: the Team plan at $400 per month with $100 monthly cloud credits is no longer offered, replaced by pay as you go at $1.00 a credit (0.2 credits per verification run, 0.6 credits per million ingested events), a Kerno Pro 14-day free trial of 100 credits, and Enterprise billed by contract; the Price history table gained its row.
- 2026-11-29 - Recorded the v1.33.0-through-v1.37.0 run (2026-11-25 to 2026-11-26): factory lines with recorded line gate runs synced to the portal, a Kerno portal API key as the HQ connection, and @AGENTS.md no longer written into CLAUDE.md, beside the v2.0.0-next prerelease track (Mission Control v2, an ingest v2 receiver, otel-hook as the only Claude Code source) with npm `latest` still at 1.31.0; Kerno Run's credit pricing re-read on harhq.com unchanged; pushed date refreshed to 2026-11-27.
- 2026-12-02 - Rotation re-verification: every cited URL re-fetched (repository via the API, README, the releases API, npm dist-tags, harhq.com, the docs site, the sponsor, and the demo) with no dead source; recorded the v1.38.0-through-v1.42.0 run (five releases on 2026-11-30: a gitignored stage overlay for personal lines, personal lines resolved from the main checkout inside worktree slots, `har line promote` to team scope, line scope shown and filterable, `har line require`) and the v2.0.0-next.8-through-next.11 ingest hardening (consent-bound hosted receiver data, telemetry stopped on an HQ disconnect, the 1.x cloud upload dropped, otel-hook 0.14.1, acceptance-run fixes) with npm `latest` still at 1.31.0 and `next` at 2.0.0-next.11; Kerno Run's credit pricing re-read on harhq.com unchanged; pushed date refreshed to 2026-12-02.
- 2026-12-04 - Rotation re-verification: every cited URL re-fetched (repository via the API, README, the releases API, npm dist-tags, harhq.com, the docs site, the sponsor, and the demo) with no dead source; recorded v1.43.0 (2026-12-03, CLI and MCP errors reported to Sentry) and the v2.0.0-next.12-through-next.22 run (2026-12-02 to 2026-12-04: proofs across patch-identical rebases, the git factory under ~/.har, factory lines and failed runs' evidence sent to HAR HQ, Factory Commits proofs strictly opt-in, and onboarding asking before the commit gate, proofs, and telemetry turn on) with npm `latest` still at 1.31.0 and `next` at 2.0.0-next.22; Kerno Run's credit pricing re-read on harhq.com unchanged; pushed date refreshed to 2026-12-04, a push landing off main (main's newest commit the 2026-12-03 release commit).
- 2026-12-05 - Recorded v2.0.0, v2.0.1, and v2.1.0 landing as full releases on 2026-12-04, ending the prerelease-only reading of the v2 track: the 2.0.0 breaking change to standard OpenTelemetry and Factory Commits proofs (otel-hook as the only Claude Code source, the CLI on ingest v2 only, one destination list, the trace id derived from the factory run, proofs across patch-identical rebases), proofs kept strictly opt-in with onboarding and a first run asking before the commit gate, telemetry, or agent settings change, stages timing out and failing on a signal, the skill-install prompt dropped in v2.0.1, and verification plugins detected at onboarding in v2.1.0; npm `latest` read 1.31.0 the day before and 2.1.0 now, with next.23 on `next`; the Status train line and the young-project caution moved to v2.1.0, the matrix Acceptance cell gained the opt-in proofs, an npm registry Reference added, and main's newest commit is now the 2026-12-04 v2.1.0 release commit.
- 2026-12-07 - Recorded v2.2.0 (2026-12-06), which draws har onboard as a git graph with telemetry and proof previews (#664); forks refreshed to 17, pushed 2026-12-06 with main's newest commit the v2.2.0 release commit, and next.23 (2026-12-04) still the newest prerelease; no change to the cautions.
- 2026-12-09 - Volatile re-verification: recorded the v2.2.1-through-v2.6.1 run (ten releases across 2026-12-07 and 2026-12-08): commits and records kept out of an uncommitted harness's slot (v2.2.1), env maintain keeping init choices and recording only on --finalize (v2.2.2), low-noise `har env maintain` upgrades through a three-way template merge with a running-slot upgrade warning (v2.3.0), the ticket-review plugin checking a change against its ticket's acceptance criteria (v2.4.0), commit gate hooks installed when the gate is recorded but the clone has none (v2.4.1), quieter Sentry and clearer --line errors (v2.4.2), the work unit outcome carried in the ingest v2 WorkUnit record (v2.4.3), a SonarQube Cloud plugin (v2.5.0), har hq renamed to har kerno (v2.6.0), and onboarding agreeing on commit-before-launch and Mission Control (v2.6.1); forks refreshed to 19, npm `latest` read 2.6.1 with next.23 still on `next`, pushed 2026-12-09 with main's newest commit the v2.6.1 release commit, and the young-project caution's train moved to v2.6.1.
- 2026-12-11 - Recorded v2.7.0 (2026-12-09, the line engine with `har env verify` running the verify line, BE-3851 through BE-3858, #670) and v2.8.0 (2026-12-11, `har env status --watch`, #696); npm `latest` moved to 2.8.0, pushed date refreshed to 2026-12-11 with main's newest commit the v2.8.0 release commit, and the young-project caution's train moved to v2.8.0.
- 2026-12-12 - Recorded the v2.9.0-through-v2.11.0 run (three releases on 2026-12-11): each team line's required policy sent to Kerno (v2.9.0, BE-3925, #701), `har tui`, a k9s-style terminal UI over every HAR project (v2.10.0, #703), and a Hadolint plugin beside layer boundaries enforced by lint and tests grouped into folders (v2.11.0, #697, #705, #706); npm `latest` moved to 2.11.0 with next.23 still on `next`, pushed date refreshed to 2026-12-12 with main's newest commit still the v2.11.0 release commit, and the young-project caution's train moved to v2.11.0.
- 2026-12-13 - Recorded the v2.12.0-through-v2.13.1 run (three releases on 2026-12-12): slot actions launched from har tui (v2.12.0, #707), the OWASP ZAP plugin with a styled har kerno connect login confirmation page (BE-3895) and the teardown fix freeing the worktree status sees (v2.13.0, #708, #692, #694), and the kerno default portal URL dropping /har with the zap plugin scanning only its slot's app (v2.13.1, #516, #709); npm `latest` moved to 2.13.1 with next.23 still on `next`, main's newest commit is now the 2026-12-12 dependency-chore commits (#710, #711), and the young-project caution's train moved to v2.13.1.
- 2026-12-15 - Volatile re-verification: recorded v2.14.0 (2026-12-14, worktree work contexts and automatic attempts for orchestrating sessions, #691) and v2.15.0 (2026-12-15, the plugin-ready factory line for bundled plugins, #718); npm `latest` moved to 2.15.0 with next.23 still on `next`, pushed date refreshed to 2026-12-15 with main's newest commit the v2.15.0 release commit, and the young-project caution's train moved to v2.15.0.
- 2026-12-16 - Volatile re-verification: recorded the same-day v2.15.1 (har kerno connect goes to production and stops offering the dev portal, #719) and v2.16.0 (proofs publish without pushing refs by hand and CI waits for them, #731) after the rotation's v2.15.0 read; npm `latest` moved to 2.16.0 with next.23 still on `next`; pushed date refreshed to 2026-12-16 with main's newest commit the v2.16.0 release commit, and the young-project caution's train moved to v2.16.0.
- 2026-12-17 - Rotation re-verification with the train caught up: every cited URL re-fetched (repository, releases list, npm registry, harhq.com, harproject.dev, kerno.io, and the star-history chart) with no dead source and Kerno Run's credit pricing re-read on harhq.com unchanged; recorded v2.17.0 (2026-12-16, the HAR 2.1 vocabulary rename with factory lines replacing verification pipelines, #700, beside `har onboard --kerno` as the CLI side of the portal's new onboarding, #728) and v2.17.1 (2026-12-16, the verify pipeline's program hashed into the har-verify-full policy digest, BE-3963, #741), with the v2.16.0 date corrected to 2026-12-15 in its notes header (published 2026-12-16); npm `latest` moved to 2.17.1 with next.23 still on `next`, pushed date refreshed to 2026-12-16 with main's newest commit the v2.17.1 release commit, and the young-project caution's train moved to v2.17.1.
- 2026-12-19 - Volatile re-verification: recorded the 2026-12-18 four-release run, v2.18.0 renaming the HAR 2.1 vocabulary back (its section titled "Factory lines are now verification pipelines", `har line` becoming `har pipeline` with the old names kept working on stderr and nothing in `.har/` migrating) and v2.19.0 renaming the MCP tools with Mission Control saying verification pipelines (BE-3974, #746), then v2.20.0 looking proofs up in Kerno when the git notes lack one (#761), v2.20.1 retrying a ZAP proxy bind failure with an immediate report (#742), and v2.21.0 attributing each Claude Code subagent like its own session beside one-org-per-repository Kerno logins (#722, #768); npm `latest` moved to 2.21.0 with next.23 still on `next`, pushed date refreshed to 2026-12-18 with main's newest commit the v2.21.0 release commit, and the young-project caution's train moved to v2.21.0.
- 2026-12-22 - Volatile re-verification: recorded the seven-release run (v2.22.0 through v2.27.0 all on 2026-12-21, v2.28.0 on 2026-12-22) rebuilding the plugin roster: every commit made past the commit gate recorded (v2.22.0), the Qodo local review and CodeRabbit code review plugins added (v2.23.0, v2.24.0), five security scanners added (Bandit, Checkov, CodeQL, Grype, and Nuclei, v2.25.0), the Kerno Validate plugin removed (v2.26.0), the actionlint plugin's GitHub Actions workflow checks added (v2.27.0), and the Brakeman Rails security scan added (v2.28.0); npm `latest` moved to 2.28.0 with next.23 still on `next`, pushed date refreshed to 2026-12-22 with main's newest commit the v2.28.0 release commit, and the young-project caution's train moved to v2.28.0.
- 2026-12-23 - Volatile re-verification: recorded v2.29.0 and v2.30.0 (both 2026-12-22, published after the 2026-12-22 read), the OpenGrep plugin running a code scan with the repository's own rules (#784) and plugins declaring their own settings and docs page so adding one edits no shared file (#785); npm `latest` moved to 2.30.0 with next.23 still on `next`, pushed date refreshed to 2026-12-23 with main's newest commit the plugin-ready CI change (#810), and the young-project caution's train moved to v2.30.0.
- 2026-12-25 - Volatile re-verification: recorded the 2026-12-23 nine-patch run v2.30.1 through v2.30.9 (sampled notes: the plugin-ready sample case env's ${WORK_DIR} expansion #792, Checkov reporting external Terraform modules an offline scan skips #823, the Nuclei guide dropping the shipped templates list when CI picks none #839) and v2.31.0 (2026-12-23, published after the 2026-12-23 read) naming pushed commits that have no proof (#808) and the files that differ from the last passing verify (#800) in its hooks beside the verify fix running slot stages with the slot's own harness.env (#803); npm `latest` moved to 2.31.0 with next.23 still on `next`, pushed date holding at 2026-12-23 with main's newest commit the v2.31.0 release commit, and the young-project caution's train moved to v2.31.0.
- 2026-12-27 - Volatile re-verification: recorded the 2026-12-26 seven-release plugin wave v2.32.0 through v2.38.0 (Conftest #840, buf #841, oasdiff #842, Kubescape #843, TFLint #844, Squawk #845, and ast-grep #846); npm `latest` moved to 2.38.0 with next.23 still on `next`, pushed date refreshed to 2026-12-26 with main's newest commit the v2.38.0 release commit, and the young-project caution's train moved to v2.38.0.
- 2026-12-28 - Volatile re-verification: recorded the three-release scanner run past the 2026-12-26 wave, v2.39.0 (2026-12-27, SonarQube Server support with Maven and Gradle and the sonarqube name, #847), v2.40.0 (2026-12-27, the JaCoCo plugin, #848), and v2.41.0 (2026-12-28, the SpotBugs plugin, #850); npm `latest` moved to 2.41.0 with next.23 still on `next`, pushed date refreshed to 2026-12-28 with main's newest commit the v2.41.0 release commit, and the young-project caution's train moved to v2.41.0.
- 2026-12-29 - Volatile re-verification: recorded the three releases published after the 2026-12-28 read, v2.42.0 (the Kyverno plugin, #852), v2.43.0 (the OWASP Dependency-Check plugin, #853), and v2.44.0 (the Selenium plugin, #854), all 2026-12-28; npm `latest` moved to 2.44.0 with next.23 still on `next`, pushed date holding at 2026-12-28 with main's newest commit the v2.44.0 release commit, and the young-project caution's train moved to v2.44.0.
- 2026-12-30 - Volatile re-verification: recorded the three releases past v2.44.0, v2.45.0 (2026-12-29, the Bombadil plugin, #855), v2.46.0 (2026-12-29, `har env stop-services` stopping a repository's shared services, #797, closing #795, beside fixes), and v2.46.1 (2026-12-30, an expired Kerno login renewed with upload refusals named, #817, and fixture runs kept out of the developer's HAR settings, #788); npm `latest` moved to 2.46.1 with next.23 still on `next`, pushed date refreshed to 2026-12-30 with main's newest commit the 2026-12-30 Postman plugin commit (#876) after the v2.46.1 release commit, and the young-project caution's train moved to v2.46.1.
- 2026-12-31 - Volatile re-verification: recorded the three releases past v2.46.1, all published 2026-12-30 after the day's earlier read, v2.47.0 (the Postman plugin, #876), v2.48.0 (the WebdriverIO plugin, #877), and v2.49.0 (the Kerno portal work: a portal saying where its API is #866, expired logins renewed on every portal #873, uploads counted sent only on an ingest reply #869, and upload failures reported #874); npm `latest` moved to 2.49.0 with next.23 still on `next`, pushed date holding at 2026-12-30 with main's newest commit the v2.49.0 release commit and the day's last push off main, and the young-project caution's train moved to v2.49.0; recorded the dated outage read, harhq.com and kerno.io both NXDOMAIN while the network answered, both domains' name servers refusing queries, so the hosted-tier pricing figures stand on the reads through 2026-12-17 with both citations kept behind preflight-allow markers.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and fork figures and the release-train narrative, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install command, the slot inventory, and the named-harness list.

## See also

- [Super Simple Software Factory](../super-simple-software-factory/index.md) - the founding member this harness-style factory is read against
- [Fluent](../fluent/index.md) - the self-improving factory that also owns the full loop
- [Software Factory Feature Matrix](../software-factory-feature-matrix/index.md) - the category matrix HAR now fills a column in
- [Harness Feature Matrix](../../harnesses/harness-feature-matrix/index.md) - the single coding agents a HAR fleet coordinates
- [Code Factories: Wow](../../../code-factories-wow/index.md) - the corpus metaphor this category scales toward

## References

- https://github.com/os-factory/har - the repo, the `.har/` contract, and the verify-and-evidence model
- https://harproject.dev - the documentation covering concepts, verification, MCP tools, and Mission Control
- https://youtu.be/XKl4ZzWy7mQ - the introductory demo of the harness
- https://github.com/os-factory/har/releases - the release train at v2.49.0 (2026-12-30), the last release, as of 2026-12-31
- https://registry.npmjs.org/@osfactory%2Fhar - the npm package and dist-tags, 2.49.0 `latest` as of 2026-12-31
- https://harhq.com - the hosted team layer's site, now titled Kerno Run, grounding the credit pricing read 2026-11-25; NXDOMAIN on 2026-12-31, kept as a dated outage behind this marker <!-- preflight-allow: https://harhq.com -->
