---
title: Swarm Orchestrator
created: 2026-10-24
updated: 2026-12-27
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.4, llm=glm-5.3-flash, orchestration, coding-agent, evidence, git-worktrees]
readability: 3
audience_notes: >
  Engineers who want an autonomous coding agent whose success claims carry tamper-evident
  receipts rather than model narration, and who accept solo-maintainer tooling and a
  command-line surface. Assumes you know what a git worktree and a test gate are.
---

Swarm Orchestrator is a free, ISC-licensed npm CLI (Node 22.13+) that runs coding-agent loops whose every claim must resolve to machine-captured evidence: edits stay inside a declared file set behind one recording chokepoint, the project's own checks run as sealed gates, retries face a numeric ratchet that forbids trading away tests, and each run exports a signed, hash-chained bundle whose dependency-free verifier anyone can execute offline.

**Its thesis is that a green verdict belongs to the harness, not the model: narrative always renders as unverified prose, and a passing check that cannot be shown able to fail is caught, not counted.**

## What it is

A TypeScript CLI from a solo author, distributed as swarm-orchestrator on npm, that takes a task and a git workspace, plans, declares the files it intends to touch, edits through the chokepoint, and runs your gates.
It drives Anthropic, OpenAI, Google, or local models through Ollama and other OpenAI-compatible servers, with on-machine probing and calibration (swarm select, swarm calibrate) that measures candidate models and a router that picks from the results.
swarm parallel gives each task its own worktree and a merge queue, tries tasks several ways under --redundancy with the winner chosen from measured numbers, and can decompose a --goal into a dependency-checked task graph; workers coordinate by reading each other's ledgers, never by message passing or model text.
The evidence machinery is the product: an append-only, hash-chained ledger under ~/.swarm/sessions, gates whose criteria are sealed before the first model call, bonds that hand each passing gate a file it must refuse, and bundles signed from the OS keychain (the fallback recorded in the manifest) that carry verify.mjs and rederive.mjs so verdicts recompute anywhere.
The verification half now also ships standalone as swarm-verify, with its own release train beside the agent's, reusable against changes from other sources.
The package name has carried four products: Copilot CLI session orchestration, the v11 and v12 pull-request cheat auditor, the v13 coding agent, and now the agent plus verifier split, and the README itself warns that anything below 13 is a different program.

## Status

Active and fast-moving under one maintainer: the repository was created 2026-01-22, held 112 stars, 5 forks, and 5 open issues as of 2026-10-24, was pushed 2026-11-26 (GitHub API, as of 2026-11-07), and its 1,586 commits all belong to one contributor.
As of 2026-12-01 the default branch's latest commit is 2026-11-27 and the GitHub release line reads v17.1.0 and v17.1.1 (both published 2026-11-27) once the overhaul branch landed, with npm matching at 17.1.1 across 24 published versions (GitHub API and npm registry).
The GitHub release line moved to v15.0.0 on 2026-10-30, the verifier-first rebuild (ADR 0014) that superseded the unreleased 14.5.0 work and turned `swarm run` into a single-bash-tool loop through the chokepoint, with the standalone verifier rebuilt as swarm-verify 2.0.0 alongside it; the package drew 1,526 downloads in the trailing month to 2026-11-29 (npm downloads API, as of 2026-12-01, after 1,204 in the month to 2026-11-17 and 540 in the month ending 2026-10-29).
As of 2026-12-11 the trailing month reads 689 downloads (npm downloads API, month to 2026-12-09).
As of 2026-12-26 the trailing month reads 841 downloads (npm downloads API, month to 2026-12-25).
That overhaul cut the repository down to the agent-plus-verifier pair (commit a37496b, "Cut the repository down to the verifier and archive the research"): docs/claims.md, the claim-to-artifact table and forbidden-claims list this note once cited, was deleted with its 125 lines, and neither the README nor docs/results.md, docs/history.md, or docs/DECISIONS.md carries a replacement (as of 2026-12-01).

As of 2026-12-19 the default branch's latest commit is 2026-12-16 with v17.1.1 (2026-11-27) still the latest release (GitHub API).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=moonrunnerkc/swarm-orchestrator&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=moonrunnerkc/swarm-orchestrator&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=moonrunnerkc/swarm-orchestrator&type=date&legend=top-left" />
</picture>

No independent coverage exists: the only HN sighting is the author's own 1-point Show HN from 2026-03-12 for the pull-request-auditor era, and nothing third-party discusses the current agent.

## Strengths

- Requirements are checked with tests the coding model did not write, and a separate package (swarm-verify) judges every result, so the verdict does not rest on the worker's own report (README, as of 2026-12-01).
- Every verification is signed, so a changed patch or report no longer matches its record, and the model's commands run in a container that keeps them away from the home directory, credentials, and network (README, as of 2026-12-01).
- The evidence boundary is stated in the README itself: its "What the evidence shows, and what it does not" section says a signature makes a record tamper-evident and no more, and that the container is not a defense against a compromised docker daemon or host.

## Cautions

- Zero independent coverage and small adoption: 1,526 npm downloads in the trailing month to 2026-11-29, 112 stars, one contributor (as of 2026-12-01).
- Four products have shared the package name, so tutorials, issues, and habits from below v13 describe a different program.
- The v17 cut-down thinned the documented surface: the parallel mode, the retry ratchet, the bonds, and the local-model calibration reports this note recorded through v15 are no longer described in the README, and docs/claims.md was deleted with no replacement, so the claims discipline is no longer inspectable.
- Its own evidence section draws the boundary: a signature proves tamper-evidence, not correctness or thoroughness, and `--host` mode applies only a command-text filter.
- Solo-maintainer risk on a fast-churning surface, with breaking majors as the release habit.

## Pricing

Free and open source under ISC; you bring your own model keys or run local models.
No hosted tier and no paid plan found (as of 2026-10-24).

## Compared to

- [YYLO](../yylo/index.md): both trade in bounded tasks and receipts, but YYLO delegates to the CLIs you already run while Swarm Orchestrator brings its own agent loop and models.
- [The Perfect Orchestrator](../the-perfect-orchestrator/index.md): both refuse to trust worker self-reports, through adversarial worker-versus-worker refutation there and through harness-computed predicates and bonds here.
- [Bernstein](../bernstein/index.md): both sell replayable, offline-auditable runs; Bernstein removes the LLM from coordination entirely, while Swarm Orchestrator keeps the model in the loop but fences its verdicts.

## Bottom line

Recommended for engineers who want an unattended agent whose green claims arrive with tamper-evident receipts, especially over local models, and who accept solo-maintainer churn.
Not for teams wanting a GUI or supervision of Claude Code and friends, and not for anyone who needs a tool with outside scrutiny.

## Changes


- 2026-10-24 - Created.
- 2026-10-31 - Re-verified in rotation: every cited URL re-fetched, one citation repaired (docs/claims.md moved from the v13-main branch to main in the rebuild); recorded v15.0.0 (2026-10-30, the verifier-first rebuild with swarm-verify 2.0.0) on the GitHub release line while npm still serves 14.4.0, and the download month easing to 540.
- 2026-11-04 - Status refresh: the push date refreshed to 2026-11-04; v15.0.0 still the latest release.
- 2026-11-13 - Rotation re-verification (every cited URL re-fetched live); no factual drift.
- 2026-11-19 - Rotation re-verification (every cited URL re-fetched live: repo API, README, the claims doc, npm registry and downloads, releases, contributors, HN search); recorded the npm train moving past the release page to 16.0.4 with trailing-month downloads of 1,204 to 2026-11-17, the GitHub release line still topping at v15.0.0.
- 2026-11-27 - Volatile refresh: the push date refreshed to 2026-11-26, v15.0.0 still the latest published release; main's unreleased batch recorded (an overhaul branch and a release/17.0.0 branch merged into main with no published 17.0.0 release yet).
- 2026-12-01 - Out-of-rotation re-verification on the preflight's dead-URL finding: docs/claims.md was deleted in the cut-down to the verifier (commit a37496b, landed with the overhaul merge), so Strengths and Cautions were rewritten against the v17 README and the claims reference replaced by the removing commit; the GitHub release line recorded at v17.1.1 (2026-11-27) with npm matching at 17.1.1 and 1,526 downloads in the trailing month to 2026-11-29.
- 2026-12-11 - Rotation re-verification: every cited URL re-fetched live (the api.github.com citations behind the shared unauthenticated limit, their facts re-grounded through the authenticated API); the npm trailing month restated at 689 (to 2026-12-09) after 1,526 (to 2026-11-29), the release line still topping at v17.1.1.
- 2026-12-20 - Rotation re-verified: every cited URL re-fetched and live; the default branch's latest commit stays 2026-12-16 with v17.1.1 (2026-11-27) still the latest release (GitHub API).

- 2026-12-27 - Rotation re-verified: every cited URL re-fetched live (api.github.com citations re-read through `gh api`); claims hold, v17.1.1 (2026-11-27) still the latest release, pushed 2026-12-16 unchanged.

## See also

- [Orchestration Feature Matrix](../orchestration-feature-matrix/index.md) - the category comparison this note joins
- [YYLO](../yylo/index.md) - the delegate-to-CLIs counterpart with the same receipts instinct
- [The Perfect Orchestrator](../the-perfect-orchestrator/index.md) - the adversarial alternative to evidence gating
- [Bernstein](../bernstein/index.md) - the no-LLM deterministic-scheduler sibling

## References

- https://api.github.com/repos/moonrunnerkc/swarm-orchestrator - repository, license, counts, and dates (as of 2026-10-24)
- https://raw.githubusercontent.com/moonrunnerkc/swarm-orchestrator/main/README.md - the task loop, parallel mode, evidence model, and the v12 boundary
- https://api.github.com/repos/moonrunnerkc/swarm-orchestrator/commits/a37496b - the commit that removed docs/claims.md (125 lines) in the cut-down to the verifier (as of 2026-12-01)
- https://registry.npmjs.org/swarm-orchestrator - the version train, dist-tags, and dates
- https://api.npmjs.org/downloads/point/last-month/swarm-orchestrator - the 1,526-download month ending 2026-11-29 (after 1,204 to 2026-11-17 and 540 to 2026-10-29)
- https://api.github.com/repos/moonrunnerkc/swarm-orchestrator/releases - the 14.4.0 train, the swarm-verify split, the v15.0.0 verifier-first rebuild (2026-10-30), and the v17.1.0 and v17.1.1 releases (2026-11-27)
- https://api.github.com/repos/moonrunnerkc/swarm-orchestrator/contributors - the single-contributor record
- https://hn.algolia.com/api/v1/search?query=swarm-orchestrator&tags=story - the absent footprint and the 1-point Show HN
