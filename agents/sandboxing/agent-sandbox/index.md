---
title: Agent Sandbox
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, sandboxing, kubernetes, isolation, open-source]
readability: 3
audience_notes: >
  Platform engineers who want declarative, cluster-scale sandboxes for agent runtimes on Kubernetes.
  Assumes you know what a CRD, a RuntimeClass, and gVisor are.
---

Agent Sandbox is a Kubernetes SIG Apps project, announced by Google Cloud at KubeCon NA 2025, that provides a `Sandbox` CRD and controller for declaratively managing isolated, stateful, singleton pods with warm pools, aimed at AI agent runtimes and reinforcement learning, while delegating actual isolation to runtimes like gVisor or Kata.

**Agent Sandbox is deliberately not an isolation boundary: it is the orchestration layer around one, and its own threat model says plainly that Agent Sandbox itself does not implement isolation, recommending secure runtimes such as gVisor or Kata through the pod template's RuntimeClass.**

## What it is

A Go operator introducing CRDs in the `agents.x-k8s.io` group at `v1beta1`: `Sandbox` (a single stateful pod with stable hostname and pause-resume lifecycle), `SandboxTemplate`, `SandboxWarmPool` (pre-warmed capacity), and `SandboxClaim` (allocation from a pool).
Go and Python SDKs, a router, an in-pod daemon, and an MCP server ship alongside; install paths cover kubectl, Helm, and OLM.
Isolation comes from the runtime you select via RuntimeClass, not from the project itself.
Apache-2.0, developed under Kubernetes SIG Apps with Google Cloud backing, built foundationally on gVisor; NVIDIA ships an official NeMo Gym integration for RL workloads.

## Status

**Active.**
Pushed 2026-12-29 (the default branch's newest commit the warm-pool and watch-mapper DeepCopy optimization #2803), with issues and PRs still being filed (241 open issues and PRs, 140 issues only, as of 2026-12-23).
Latest release v1.0.15, published 2026-12-17.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kubernetes-sigs/agent-sandbox&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kubernetes-sigs/agent-sandbox&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kubernetes-sigs/agent-sandbox&type=date&legend=top-left" />
</picture>

## Strengths

- Warm pools and claims built for latency, with Google claiming sub-second allocation on GKE and the roadmap marking 300 sandboxes per second as done.
- Vendor-neutral isolation: pick gVisor or Kata per workload instead of marrying one sandbox technology.
- Real SDKs and a documented threat model, unusual rigor for a project this young.
- The Kubernetes-native path for agent fleets shared across teams and tenants, with RBAC and NetworkPolicy inherited.

## Cautions

- Hard Kubernetes requirement: this does not exist outside a cluster you operate.
- It isolates nothing by itself, and the default router authorizer is AllowAll, which the threat model admits; v1.0.10's router NetworkPolicy restricts sandbox egress to pods carrying the sandbox-name-hash label but opens API-server ports 443 and 6443 plus DNS to any destination, so under AllowAll a sandbox can still reach API-server endpoints unless operators set `networkPolicy.apiServerCIDRs`.
- API churn: forced migrations between minor versions, direct upgrades below v0.5.0 unsupported.
- Missing connection-level limits on upgraded WebSocket connections, a roadmap item that matters for untrusted traffic.

## Pricing

N/A, Apache-2.0 open source with no commercial product.
Costs are the Kubernetes infrastructure; on GKE, adjacent managed features are billed separately by Google Cloud.

## Compared to

- [OpenShell](../openshell/index.md): the local-first, policy-engine-complete runtime for developer machines; choose agent-sandbox for cluster-scale, API-driven fleets, OpenShell for the workstation.
- Plain Docker: fine for local experiments; agent-sandbox is what those become when they need stable identity, warm pools, and multi-tenant hard isolation in production.
- E2B and Modal: hosted sandbox APIs with zero infrastructure; choose them for sporadic workloads and no-K8s teams, agent-sandbox for data residency and sustained volume cost control.

## Bottom line

**Recommended for platform teams already running Kubernetes who need to serve many agent runtimes or RL environments as governed infrastructure.**
Not for local developer sandboxing, and not for anyone expecting the 1.0 tag to mean a frozen API.

## Changes

- 2026-08-30 - Created in the Sandboxing category seed with the isolates-nothing-by-itself threat model.
- 2026-09-18 - v1.0.3 released 2026-09-17 (configurable TLS controls, sandboxd process-group cleanup, execution-scoped credentials and egress-policy blueprints), the release count moving from twenty-two to twenty-three and commits from 987 to 997, with growth refreshed (3,936 stars, 206 open issues and PRs).
- 2026-09-25 - v1.0.4 released 2026-09-24, the release count moving to twenty-four and commits to 1,029, with growth refreshed (4,021 stars, 200 open issues and PRs).
- 2026-09-27 - Growth refreshed (4,037 stars, 528 forks, 202 open issues and PRs, pushed 2026-09-25); v1.0.4 remains the latest release.
- 2026-10-02 - Recorded v1.0.5 (2026-10-01, runtime connectivity for the TypeScript SDK, in-cluster sandboxd transport, streaming file transfers, OpenAI Agents integration), the release count moving to twenty-five and commits to 1,069, with growth refreshed (4,118 stars, 539 forks).
- 2026-10-07 - Added the kubernetes-sigs/agent-sandbox star history chart to the Status section.
- 2026-10-09 - Recorded v1.0.6 (2026-10-08, the first part of a multi-cluster warm-pool fleet planner, interactive TypeScript SDK processes, Go and Python SDK parity, and the name-length CEL admission rule with its pre-existing-object caveat), the release count moving to twenty-six and commits to 1,125, with growth refreshed (4,198 stars, 548 forks, pushed 2026-10-09).
- 2026-10-16 - Recorded v1.0.7 (2026-10-15, sandboxd bearer-token authentication, streaming Go SDK execution, deeper Python and TypeScript SDK parity, warm pools holding scheduling-gated members, and the signal-exit-code and Python-logging behavior changes), the release count moving to twenty-seven and commits to 1,167, with growth refreshed (4,268 stars, 564 forks, pushed 2026-10-15).
- 2026-10-23 - Recorded v1.0.8 (2026-10-22, MCP command output bounded at a 30,000-character default with new required truncation fields and breaking effect for strict schema validators, opt-in recovery from failed Pods, GKE Pod Snapshot primitives for RL, Go SDK provisioning parity, and the sandbox-router Kustomization move with hardened credentials), the release count moving to twenty-eight.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched and alive (repository, the v1.0.0 release page, the threat model, the Google announcement, and the E2B and Modal comparison docs); recorded v1.0.9 (2026-10-29, native gRPC proxying in the sandbox-router with a router Helm chart, WebSockets through the router working again after the v1.0.7 break, sandboxd directory watching, warm-pool adoption and suspend fixes, streaming Python SDK execution, and the action-required NetworkPolicy opening router egress on TCP 9090 in every namespace), the release count moving to twenty-nine and the repository pushed 2026-10-31.
- 2026-11-07 - Recorded v1.0.10 (2026-11-06, gRPC-Web transcoding in the router for browser clients, sandboxd unary execution limits with time and output caps, expanded file operations, ConnectivityRouterPortForward for Kata and gVisor in the Go SDK, claim-mirroring and warm-pool accounting fixes, and new Hyperlight, GKE L4 GPU snapshot, OpenCode, and multi-tenant RL examples; breaking removal of the router's Options.ProbeAddr, OLM bundles requiring upstream OLM v0.32.0 or later, and a NetworkPolicy rework that scopes sandbox egress but opens API-server ports to any destination), the release count moving to thirty and the Cautions bullet updated to the v1.0.10 posture, with the repository pushed 2026-11-07.
- 2026-11-13 - Recorded v1.0.11 (2026-11-12, browser path-prefix routing in the sandbox router with automatic Set-Cookie and redirect-Location rewriting, sandboxd header-token authentication that survives Authorization-stripping proxies, symlink-safe deletion and named-pipe rejection, SDK file-operation expansion with router-tunnel connections, the PodTerminating readiness fix, and AWS Nitro Enclaves and scoped-token MCP server examples, with the response-rewrite, signal-timeout, and metric-label breaking changes), the release count moving to thirty-one, with the repository pushed 2026-11-12.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched and alive (repository data and the v1.0.0 release record through the GitHub API, the threat model, the Google announcement, the E2B docs, and the Modal sandbox guide), and recorded v1.0.12 (2026-11-20, suspend and resume plus archive extraction and claim lifecycle options across the three SDKs, single-path files.stat(), watcher.watch() and router-port-forward in the TypeScript SDK, per-pool readiness grace periods on SandboxWarmPool, sandbox-scoped v2 tokens in the router, improved sandboxd REST error handling, and a CI runner example), the release count moving to thirty-two, with the repository pushed 2026-11-21.
- 2026-11-25 - Volatile refresh: main's post-v1.0.12 work through 2026-11-24 (PTY allocation and resizing in the Go SDK, an openai-managed-agents bridge example for the OpenAI Agents API, sandboxd reaping its leader after cleanup, and the router-token docs note), unreleased, with v1.0.12 still the newest release and the repository pushed 2026-11-24.
- 2026-12-02 - Volatile refresh: main's post-v1.0.12 work through 2026-12-01 (sandboxd signaling Execute commands on shutdown, the Python SDK sending type=directory on listing so a file is not downloaded, the SDK fix stopping deleteSandbox with an empty name from deleting every claim, and the v1.0 migration guide covering owner references, GC restart, and server-side apply), v1.0.12 still the newest release, with the repository pushed 2026-12-01.
- 2026-12-04 - Recorded v1.0.13 (2026-12-03, persistent `PodScheduled` and `Finished` conditions with two action-required changes, one around `ttlSecondsAfterFinished` running during suspension and one around `ROUTER_AUTH_TOKEN` router startup validation, reconciliation hardened against deletion and adoption races, PID 1 orphan reaping and shutdown signaling in sandboxd, the Go SDK `WaitForTermination`, the Harbor evaluation integration, and the Claude and OpenAI managed-agents bridge examples) and post-release main through 2026-12-03 (the TypeScript SDK watching the `Sandbox` in suspend and resume instead of polling, a Go SDK lookup-error fix, and a warm-pool fix), unreleased, with the repository pushed 2026-12-03.
- 2026-12-08 - Volatile refresh: the post-release train advanced through 2026-12-07 (a RouterAuthToken for Go SDK sandbox-router authentication, the Ray example migrated to the Go sandbox-router, a Kueue example showing a queued sandbox, a review-pr skill and refreshed API conventions copy, and the olm 1.0.13 bump) with v1.0.13 still the newest release and the repository pushed 2026-12-07.
- 2026-12-10 - Volatile refresh: the post-v1.0.12 train advanced through 2026-12-10 (Helm disruption budget, priority class, and spread constraints, warm-pool template metadata applied in place, the sandbox-router loopback-only X-Sandbox-Pod-IP dial, empty-namespace calls using the client's namespace, the Go SDK tracking dead port-forward handles for DeleteAll, and the examples consolidated), v1.0.13 still the newest release, with the repository pushed 2026-12-10.
- 2026-12-11 - Recorded v1.0.14 (2026-12-10, published after that day's reading: Service selectors moved from sandbox-name-hash to sandbox-uid with a migration requirement, the sandbox-router loopback-only X-Sandbox-Pod-IP dial, the controller Helm chart 0.1.6 HA and Deployment label options, and SDK lifecycle and authentication updates) landing the train recorded above, and main's post-v1.0.14 batch through 2026-12-11 (the Go SDK GKE pod snapshots extension, the agents-net-dra example with its docs-site publish, the cilium-egress migration to the Go router, the warmpool orphan-deletion fix, the release automation's GCP credential removal, and the further example consolidations), unreleased, with the repository pushed 2026-12-11.
- 2026-12-12 - Volatile refresh: main ran on through 2026-12-12 unreleased past v1.0.14 (a PVC retention policy for Sandboxes, the KEP-426 RollingUpdate proposal for SandboxWarmPool, a Suspend lifecycle-lock guard in the Go SDK), v1.0.14 still the newest release, with the repository pushed 2026-12-12.
- 2026-12-15 - Rotation re-verification: every cited URL re-fetched and alive (repository, the v1.0.0 release record, the threat model, the Google announcement, the E2B docs, and the Modal sandbox guide), and the unreleased train recorded through 2026-12-15 (the scope-and-layering guide, macOS gVisor install support, the SandboxClaim metadata-conflict fix, the periodic no-push image-build CI job, example unit suites under make test-unit, and the example and docs updates) with v1.0.14 still the newest release, open issues and PRs at 252 (153 issues only by the search API), and the repository pushed 2026-12-15.
- 2026-12-17 - Volatile refresh: main ran on through 2026-12-17 (wide printer columns on the Agent Sandbox CRDs, sandboxd error responses cleaned up for bad cwd and watch paths and retry-unfixable filesystem errors, and the docs and example updates), v1.0.14 still the newest release, open issues and PRs moving from 252 to 244 (153 issues only by the search API), with the repository pushed 2026-12-17.
- 2026-12-19 - Recorded v1.0.15 (2026-12-17 19:58 UTC, published after that day's volatile read still naming v1.0.14 newest: the PVC retention policy for Sandbox and SandboxTemplate, namespace-scoped controller deployments, -o wide printer columns, GKE Pod Snapshots SDK extensions, the sandboxd, SandboxClaim, and managed-Client error-handling work, and credential-free release tooling) landing the train recorded above, and main's post-release batch through 2026-12-19 (the Python SDK claim-tracking fix, the TypeScript enableTracing fix matching Go and Python trace context, the docs-site README link resolution, the Helm and OLM installation docs, and the OCI Helm chart publish-and-promote CI), open issues and PRs moving from 244 to 238 (146 issues only by the search API), with the repository pushed 2026-12-19.
- 2026-12-23 - Volatile refresh: main ran on through 2026-12-23 unreleased past v1.0.15 (the retained-PVC fix safe across controller downgrades, the PR template's AI usage disclosure, Helm CRD guidance in the release tooling, and the vscode-sandbox router-path docs), open issues and PRs moving from 238 to 241 (140 issues only by the search API), with the repository pushed 2026-12-23.
- 2026-12-27 - Rotation re-verification: every cited URL re-fetched and alive (the repository, the v1.0.0 release-object record, the threat model through its raw copy, the Show HN record); the pushed date holds at 2026-12-23 with v1.0.15 still the newest release, so the active-train reading stands.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched and alive (the repository, the v1.0.0 release-object record, the threat model through its raw copy, the Google announcement, the E2B docs, the Modal sandbox guide); v1.0.15 still the newest release with main's one default-branch commit past the 2026-12-23 read the 2026-12-29 warm-pool and watch-mapper DeepCopy optimization (#2803), unreleased, with the repository pushed 2026-12-29; the threat-model paraphrase in the thesis realigned to the document's own wording (Agent Sandbox does not implement isolation, gVisor or Kata recommended through RuntimeClass), the conclusion unchanged.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Sandboxing Feature Matrix](../sandboxing-feature-matrix/index.md) - the category comparison this note joins
- [OpenShell](../openshell/index.md) - the workstation-layer counterpart
- [Executions Feature Matrix](../../executions/executions-feature-matrix/index.md) - the runs these sandboxes would host
- [agent-skills-open-standard](../../skills/agent-skills-open-standard/index.md) - no relation, but the other infrastructure-flavored standard in the section

## References

- https://github.com/kubernetes-sigs/agent-sandbox - repository, CRDs, SIG Apps scope, SDKs
- https://github.com/kubernetes-sigs/agent-sandbox/releases/tag/v1.0.0 - the release, migration requirements, and integration news
- https://raw.githubusercontent.com/kubernetes-sigs/agent-sandbox/HEAD/docs/security/threat_model.md - the project's own security gaps, the critical source
- https://cloud.google.com/blog/products/containers-kubernetes/agentic-ai-on-kubernetes-and-gke - the Google announcement and gVisor foundation
- https://docs.e2b.dev/ - the hosted-sandbox comparison
- https://modal.com/docs/guide/sandboxes - the Modal sandbox comparison
