---
showArticleList: false
title: Control planes
created: 2026-09-24
visible: true
status: in progress
tags: [agents, control-planes]
readability: 3
---

Governance above the harness: policy, permissions, approvals, budgets, trust, settlement, and audit between agent intent and execution.

- [Agent Autoloop](agent-autoloop/index.md) - the MIT zero-dependency kernel that wakes locally installed CLI agents on cron schedules and webhook events, suspends each run at zero cost until you answer an approval card on Feishu, Slack, Discord, or the desktop, and stops agent-returned chains at 8 hops.
- [Agent Barn](agent-barn/index.md) - the Apache-2.0 self-hosted control plane that runs chat-coworker agents as pods on your own Kubernetes cluster, with per-agent cost attribution, org and per-agent access roles, and audit trails.
- [Agent Control](agent-control/index.md) - the Apache-2.0 control plane from Galileo Technologies, carried into Cisco and Splunk by the May 2026 acquisition, that turns any Python or TypeScript function into a governed decision point with a @control() decorator and remotely managed policy.
- [AgentField](agentfield/index.md) - the Apache-2.0 agent-backend control plane that turns Python, Go, and TypeScript functions into governed REST endpoints, with DID identity, tag policy, approvals, cost caps, and offline-verifiable receipts in the free build.
- [arifOS](arifos/index.md) - the AGPL-3.0 governance kernel that judges MCP agent proposals against thirteen constitutional floors before execution, answering with seven wire verdicts, recording each in a hash-chained ledger, and publishing a self-audit that names its own broken floors.
- [CC Safety Net](cc-safety-net/index.md) - the MIT pre-execution guard that parses commands across eighteen coding-agent CLIs and blocks destructive git and filesystem operations plus secret reads before they run.
- [Code Atelier Governance SDK](code-atelier-governance-sdk/index.md) - the MIT Python SDK that puts scope, budget, approval, and loop gates in front of LLM calls and writes an HMAC audit chain to your existing Postgres.
- [Cordum](cordum/index.md) - the BUSL-1.1 source-available control plane whose Go safety kernel returns ALLOW, DENY, or REQUIRE_APPROVAL before a worker runs, with a Claude Code hook firewall on the endpoint.
- [CrowdStrike Falcon Guardian](crowdstrike-falcon-guardian/index.md) - the commercial AIDR layer that discovers shadow AI agents and turns AI usage policy into endpoint-enforced controls at agent execution time.
- [Databricks Unity Gateway](databricks-unity-gateway/index.md) - the managed governance gateway inside Unity Catalog that routes every model and MCP request through permissions, guardrails, rate limits, and dollar-cost audit tables.
- [HOL Guard](hol-guard/index.md) - the Apache-2.0 consortium-built runtime guard whose published per-harness coverage contract names what it can and cannot see, with approvals, local receipts, supply-chain inspection, and a freemium cloud.
- [IBM ContextForge](ibm-contextforge/index.md) - the Apache-2.0 gateway that federates MCP, A2A, and REST/gRPC traffic behind one authenticated, rate-limited, audited endpoint, with RBAC, teams, SSO, and plugin guardrails.
- [Jamf AI Governance](jamf-ai-governance/index.md) - the Mac-native capability that turns AI usage policy into enforced vendor configurations for Claude Code, Codex, and their neighbors through Apple device management.
- [Microsoft Agent Governance Toolkit](microsoft-agent-governance-toolkit/index.md) - the MIT multi-language toolkit for deterministic policy, identity, sandboxing, SRE, and compliance, with a critical authentication writeup to read first.
- [Mission Control](mission-control/index.md) - the MIT self-hosted operations plane that dispatches tasks to OpenClaw, Claude Code, and Codex runtimes and holds completion until an Aegis review approval record exists.
- [Okto Pulse](okto-pulse/index.md) - the Elastic-2.0 local-first SDLC workbench that blocks coding-agent status transitions until spec coverage and delivery evidence are met.
- [OpenAPPA](openappa/index.md) - the MIT Rust engine that labels everything an agent reads with an audience and trust level and checks every tool call against TOML information-flow policy before it runs.
- [OpenConnector](openconnector/index.md) - the source-available auth gateway from OOMOL that keeps 1,700-plus SaaS provider credentials inside a self-hosted runtime, giving agents only scope-bound runtime tokens and action allow/block policies over MCP, HTTP, OpenAPI, an SDK, and a CLI.
- [Paperclip](paperclip/index.md) - the MIT self-hosted control plane for a company of agents, heartbeats, budgets, and governance, past 100k stars in seven months.
- [Pipelock](pipelock/index.md) - the Apache-2.0 agent egress firewall that scans mediated HTTP, WebSocket, MCP, and A2A traffic for secret leaks, prompt injection, and tool poisoning, blocks or redacts each crossing, and leaves an Ed25519-signed receipt verifiable offline.
- [SettleBridge](settlebridge/index.md) - the trust and policy gateway for agent-to-agent settlement, with escrow, reputation, and Merkle audit trails, and unresolved license metadata.
- [SIDJUA](sidjua/index.md) - the governance-first orchestrator with a five-stage pre-action pipeline, frozen since April 2026 with its announced reopening date missed.
- [Speakeasy Gram](speakeasy-gram/index.md) - the AGPL-3.0 open-source stack behind Speakeasy's hosted AI control plane: an enterprise MCP gateway provisioning access by role from your IdP with policy enforced on every prompt, response, and tool call.
- [TinyAGI](tinyagi/index.md) - the one-person-company orchestrator that stalled in March 2026, kept as the category's first consolidation record.
- [Tracekit](tracekit/index.md) - the MIT Certificate-Transparency-style signer that decides each agent tool call before it runs and exports every run as an offline-verifiable, witness-cosigned .tkb bundle.
- [Vestige](vestige/index.md) - the AGPL-3.0 fail-closed local firewall that judges coding-agent tool calls against 42 deterministic rules (27 blocking, 15 shadow) from a shadow-first PreToolUse hook, records hash-chained receipts, and sells a one-time $149 Operator tier with owner-written laws.
- [Veto](veto/index.md) - the Apache-2.0 authorization kernel that holds or blocks risky agent tool calls before execution and records offline-verifiable receipts.

Its members are compared on shared rows in the [Control Planes Feature Matrix](control-planes-feature-matrix/index.md).

## Changes

- 2026-08-27 - Added Paperclip.
- 2026-08-27 - Added TinyAGI.
- 2026-09-27 - Added Code Atelier Governance SDK.
- 2026-09-27 - Added Microsoft Agent Governance Toolkit.
- 2026-09-27 - Added Okto Pulse.
- 2026-09-27 - Added SettleBridge.
- 2026-09-27 - Added SIDJUA.
- 2026-09-27 - Added Veto.
- 2026-10-02 - Added Databricks Unity Gateway.
- 2026-10-04 - Added CrowdStrike Falcon Guardian.
- 2026-10-05 - Added Agent Control.
- 2026-10-05 - Added Jamf AI Governance.
- 2026-10-07 - Added Cordum.
- 2026-10-07 - Added OpenAPPA.
- 2026-10-07 - Added CC Safety Net.
- 2026-10-09 - Added HOL Guard.
- 2026-10-11 - Added IBM ContextForge.
- 2026-10-13 - Added AgentField.
- 2026-10-16 - Added arifOS.
- 2026-10-17 - Added Vestige.
- 2026-10-21 - Added Tracekit.
- 2026-11-01 - Added Mission Control.
- 2026-11-05 - Added Speakeasy Gram.
- 2026-11-05 - Added Agent Barn.
- 2026-11-29 - Added Pipelock.
- 2026-12-01 - Added OpenConnector.
- 2026-12-05 - Added Agent Autoloop.
