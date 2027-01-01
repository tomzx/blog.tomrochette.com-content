---
title: Fabro
created: 2026-10-10
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, software-factory, workflow-graphs, rust]
readability: 3
audience_notes: >
  Expert teams that want their agent process version-controlled as a graph they author.
  Assumes you know what a workflow node, a human gate, and a model router are.
---

Fabro is an MIT-licensed Rust server that runs software work as version-controlled Graphviz graphs: nodes are agents, shell commands, or human approval gates, and the server owns sequencing, branching, loops, and verification.

## What it is

**The process is a diffable file: workflows are Graphviz DOT checked into version control, with a CSS-like stylesheet routing each node to a model.**
The docs position it as the open source dark software factory for small teams of expert engineers, replacing the prompt-wait-review loop with those graphs (a Dark Factory section heads the docs navigation).
Bryan Helmkamp's (QLty) project installs as a single zero-dependency binary via Homebrew, an install script, or Docker, and runs as a server with a React web UI and a REST API with SSE events.
Verification layers combine test suites, linters, type checkers, and LLM-as-judge, and failures trigger fix loops automatically.
Execution runs on your laptop or in Daytona cloud sandboxes with SSH and preview links, every stage commits code and metadata to git branches, and the durable event stream is queryable with SQL via DuckDB.

## Status

Active: 1,702 stars since creation on 2026-03-13 (as of 2026-10-13), pushed 2026-12-31 with main's newest commit the 2026-12-31 version bump to 0.464.0-nightly.0 after the 2026-12-30 merges (PR #1166's sqly-fabro-vault merge and a server-test DbPool import cleanup), after the 2026-12-29 sqly batch merges (#1179's paused-worker shutdown fix, #1164's sqly automation, #1162's sqly MCP store, and #1163's sqly environment, with legacy automations carrying NUL bytes skipped during environment backfill), per the GitHub API as of 2027-01-01.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=fabro-sh/fabro&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=fabro-sh/fabro&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=fabro-sh/fabro&type=date&legend=top-left" />
</picture>

**Every release since June 2026 is a nightly prerelease (the nightly train resumed, v0.464.0-nightly.0 of 2026-12-31 the newest past v0.463.0-nightly.0 and v0.462.0-nightly.0, as of 2027-01-01), the Homebrew tap serves fabro-nightly, and the 11 releases GitHub marks as full releases stop at v0.254.0 (2026-06-04), so no stable release exists on the current train.**
The independent footprint is two self-submitted Show HN threads at 7 and 6 points, where the author names Stripe's Minions and Factory.ai Droids as the analogs and positions Fabro as the open, own-your-toolchain alternative.

## Strengths

- **The workflow is a reviewable artifact**: DOT graphs are diffable, version-controlled, and reusable across a team, the clearest process-as-code statement in the category.
- Stylesheets route each node to a model with fallback chains, so planning runs cheap models and coding runs frontier ones.
- Human gates are graph nodes rather than afterthoughts, and steering reaches running agents mid-turn.
- Verification failures trigger fix loops automatically, and git checkpointing makes runs resumable and revertible.

## Cautions

- **Nightly-only distribution**: the newest full release is v0.254.0 (2026-06-04) and every release since is a nightly prerelease, so production users track a moving prerelease train.
- Thin independent footprint: two self-submitted single-digit threads and no third-party evaluation.
- Cloud isolation means a Daytona dependency, and local runs give it up.
- The DOT dialect is Fabro-specific, so a team's accumulated graph library is process lock-in.

## Pricing

MIT, free, and self-hosted, with a one-click Railway deploy of the same Docker image.
There is no hosted tier and no published prices.

## Compared to

- [Zeroshot](../zeroshot/index.md) ships the review loop built in; Fabro makes you author the graph, and anything can be a node, including shell commands and human gates.
- [SuperPlane](../superplane/index.md) owns the intake-to-PR line as a platform; Fabro is a workflow server you point at the process you define.
- [Fluent](../fluent/index.md) is a fixed factory loop with a deterministic final gate; Fabro provides the graph primitives to build your own loop.

## Bottom line

**Recommended for expert teams that want their agent process version-controlled and diffable, with human judgment encoded as gates in the graph.**
Not for anyone needing stable tagged releases, proven scale, or a factory that arrives with its process already decided.

## Changes

- 2026-10-10 - Created from the awesome-software-factories scan as the workflow-graph member.
- 2026-10-19 - Rotation re-verification: every cited URL re-fetched (repository, why-fabro docs, the launch thread, the releases API, the HN search, and the awesome-software-factories list) and all claims confirmed, including the nightly-only train (v0.389.0-nightly.0 still the newest tag) and the pushed date; no material change.
- 2026-10-23 - Corrected the star-history chart's light source, which wrongly carried the dark-theme parameter, and refreshed the volatile lines (pushed 2026-10-22, nightly train at v0.393.0-nightly.1); no material change.
- 2026-10-25 - Refreshed the volatile lines (pushed 2026-10-25, nightly train at v0.396.0-nightly.0); no material change.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched (repository via the API, the why-fabro docs, the launch thread, the releases API, the HN search, and the awesome-software-factories list) and all claims confirmed, including the nightly-only train (v0.400.0-nightly.0 now the newest tag) and the pushed date; no material change.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched (repository via the API, the why-fabro docs, the launch thread, the releases API, the HN search, and the awesome-software-factories list) and all claims confirmed, including the nightly-only train (v0.408.0-nightly.0 still the newest tag), the pushed date, and the two self-submitted 7 and 6 point threads; no material change.
- 2026-11-14 - Refreshed the volatile lines (pushed 2026-11-13, nightly train at v0.415.0-nightly.0 of 2026-11-12); no material change.
- 2026-11-21 - Volatile re-verification: pushed date refreshed to 2026-11-20 and the nightly train at v0.423.0-nightly.0 (2026-11-20); no material change.
- 2026-11-29 - Volatile re-verification: pushed date refreshed to 2026-11-23 (a side-branch push, main quiet since 2026-11-21) and the nightly train still at v0.423.0-nightly.0 (2026-11-20); no material change.
- 2026-12-02 - Rotation re-verification: every cited URL re-fetched (repository via the API, README, the why-fabro docs, the launch thread, the releases API, the HN search, and the awesome-software-factories list) and all claims confirmed, including the nightly-only train (v0.423.0-nightly.0 still the newest tag, main unchanged), the pushed date (2026-11-23, a side-branch push), and the two self-submitted 7 and 6 point threads; no material change.
- 2026-12-04 - Rotation re-verification: every cited URL re-fetched (repository via the API, README, the why-fabro docs, the launch thread, the releases API, the HN search, and the awesome-software-factories list) with no dead source; corrected the nightly-only claim (the releases API marks 11 releases from v0.5.0 through v0.254.0 of 2026-06-04 as full releases, with every release since a nightly prerelease, v0.423.0-nightly.0 of 2026-11-20 still the newest tag and main unchanged), with main's quiet date read as its HEAD commit's 2026-11-20 (the earlier line said 2026-11-21), the pushed date (2026-11-23, a side-branch push), and the two self-submitted 7 and 6 point threads confirmed.
- 2026-12-07 - Volatile re-verification: pushed date refreshed to 2026-12-05 with main's newest commit the 2026-12-04 merge of PR #1137 (lithos-ui, a component and token package for Fabro's web UI, with run-graph layout fixes), the first merge to main since 2026-11-20; v0.423.0-nightly.0 (2026-11-20) still the newest nightly and no release past v0.254.0.
- 2026-12-09 - Volatile re-verification: pushed date refreshed to 2026-12-09 with main's newest commit the version bump to 0.442.0-nightly.0, the nightly train resumed past v0.423.0-nightly.0 (2026-11-20), and the 2026-12-07 batch recorded (the /v2/ web UI built on @lithos/ui served from [server.web] v2_dir under /v2/, the sandbox driver v2.1 merge, long-lived cache writes carried through usage contracts, and the sonnet alias expecting Sonnet 5.5); no release past v0.254.0.
- 2026-12-11 - Volatile re-verification: pushed date refreshed to 2026-12-10 with main's newest commit the version bump to 0.442.0-nightly.1 (the nightly train's newest tag), and the 2026-12-09 batch recorded (PR #1147 embedding the v2 web UI in every build served at /v2/, removing the [server.web] v2_dir setting the 2026-12-07 delivery used, and PR #1146 making host processes opt-in with host hooks and stdio MCP servers refused unless enabled); no release past v0.254.0.
- 2026-12-12 - Refreshed the volatile lines (pushed 2026-12-12 with main's newest commit the 0.445.0-nightly.0 version bump, the nightly train at v0.444.0-nightly.0 of 2026-12-11) and recorded the 2026-12-11 merges (PR #1144's Rust 1.100.1 and Edition 2024 upgrade, PR #1150's session-cookie clear on logout, and the release build's cargo-zigbuild checksum verification); no other material change.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched (repository, README, the why-fabro docs, the launch thread, the releases API, the HN search, and the awesome-software-factories list) with no dead source and all claims confirmed, including the nightly-only train (v0.444.0-nightly.0 of 2026-12-11 still the newest nightly and main unchanged since the 2026-12-12 version bump), the 11 full releases still stopping at v0.254.0 (2026-06-04), the pushed date, and the two self-submitted 7 and 6 point threads; the README and why-fabro docs now lead with the open-source dark-software-factory positioning (a Dark Factory section heads the docs navigation), recorded as a What-it-is sentence; no other material change.
- 2026-12-15 - Volatile re-verification: pushed date refreshed to 2026-12-15 with main's newest commit the 2026-12-14 version bump to 0.447.0-nightly.0 after PR #1151's internal-dependencies update merge, and the nightly train at v0.447.0-nightly.0 of 2026-12-14; no release past v0.254.0.
- 2026-12-17 - Volatile re-verification: pushed date refreshed to 2026-12-17 with main's newest commit the 2026-12-16 version bump to 0.449.0-nightly.1 after PR #1155's sandbox-driver pin at tag v2.2, and the nightly train at v0.449.0-nightly.1 of 2026-12-16; no release past v0.254.0.
- 2026-12-19 - Volatile re-verification: pushed date refreshed to 2026-12-18 with main's newest commit the 2026-12-18 version bump to 0.451.0-nightly.1 after PR #1167's sandbox-driver pin moving to tag v2.3 and PR #1165's retryable run-sandbox cleanup, and the nightly train at v0.451.0-nightly.1 of 2026-12-18; no release past v0.254.0.
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched (repository via the API and README, the why-fabro docs, the launch thread, the releases API, the HN search, and the awesome-software-factories list) with no dead source and all claims confirmed, including the nightly-only train (v0.451.0-nightly.1 of 2026-12-18 still the newest nightly with main unchanged since its version bump, the 11 full releases still stopping at v0.254.0), the README's dark-software-factory positioning, and the two self-submitted 7 and 6 point threads; the releases Reference line's stale newest-nightly annotation moved to v0.451.0-nightly.1 as of 2026-12-22; no other material change.
- 2026-12-25 - Volatile re-verification: pushed date refreshed to 2026-12-24 with main's newest commit the 2026-12-24 version bump to 0.457.0-nightly.0 after the 2026-12-23 sqly store merges (#1160 auth, #1161 sessions), and the nightly train at v0.457.0-nightly.0 of 2026-12-24; no release past v0.254.0.
- 2026-12-27 - Volatile re-verification: pushed date refreshed to 2026-12-27 with main's newest commit unchanged (the pushes landing off main) and the nightly train still at v0.457.0-nightly.0 of 2026-12-24; no release past v0.254.0.
- 2026-12-30 - Volatile re-verification: pushed date refreshed to 2026-12-30 with main's newest commit the version bump to 0.463.0-nightly.0 after the 2026-12-29 sqly batch merges (#1179 paused-worker shutdown, #1164 sqly automation, #1162 sqly MCP store, #1163 sqly environment, with the backfill skipping legacy automations carrying NUL bytes), the nightly train moving to v0.463.0-nightly.0 of 2026-12-30 (v0.462.0-nightly.0 the day before); no release past v0.254.0.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched (repository via the API and README, the why-fabro docs, the launch thread, the releases API, the HN search, and the awesome-software-factories list) with no dead source and all claims confirmed, including the nightly-only train (v0.464.0-nightly.0 of 2026-12-31 the newest nightly, main's newest commit its same-day version bump after the 2026-12-30 merges, PR #1166's sqly-fabro-vault merge first among them), the 11 full releases still stopping at v0.254.0 (2026-06-04), the Homebrew install line and the DuckDB event-stream query claim on the why-fabro page, the docs' Dark Factory positioning, and the two self-submitted Show HN threads re-read at 7 and 6 points; pushed date refreshed to 2026-12-31; the releases Reference line's newest-nightly annotation moved to v0.464.0-nightly.0 as of 2027-01-01; no other material change.

## See also

- [Zeroshot](../zeroshot/index.md) - the built-in-review-loop alternative
- [Fluent](../fluent/index.md) - the opinionated fixed-loop comparison
- [SuperPlane](../superplane/index.md) - the platform factory alternative
- [Software Factory Feature Matrix](../software-factory-feature-matrix/index.md) - where the workflow-graph column sits among the factories

## References

- https://github.com/fabro-sh/fabro - repository, feature table, example workflow, install methods, and license
- https://docs.fabro.sh/getting-started/why-fabro - the problem framing, the DOT-graph model, and the verification layers
- https://news.ycombinator.com/item?id=47652404 - the author's launch thread, analogs, and positioning
- https://api.github.com/repos/fabro-sh/fabro/releases - the nightly-only release train since v0.254.0 (2026-06-04), v0.464.0-nightly.0 (2026-12-31) the newest nightly as of 2027-01-01
- https://hn.algolia.com/api/v1/search?query=fabro&tags=story - the thin independent-discussion footprint this note records
- https://github.com/varun1505/awesome-software-factories - the third-party curated list that surfaced this note
