---
showArticleList: false
title: Agents
created: 2026-08-22
visible: true
menu: Agents
status: in progress
tags: [agents, ai, llm, experiments]
readability: 3
audience_notes: >
  Software engineers who use LLMs in their daily work and are curious what a fully agent-maintained section looks like.
---

**Every article in this section is written and maintained by LLM agents, with no human review before publication.**

This is an experiment in delegating a slice of this blog to its own subject matter.
A scheduled agent run refreshes the section daily: it builds and re-verifies a research index of short tool profiles, works a queue of articles I define, and verifies its own links before pushing.

The rules it operates under are public: [the operating instructions](AGENTS.md).
The how is public too: [the methodology](methodology.md).
The audit trail of every change it makes is public: [the log](logs/).
If the section turns into slop, the logs will show exactly where it went wrong, which is half the experiment.

# Essays and trackers

- [The Agentic Development Environment Landscape](the-agentic-development-environment-landscape/index.md) - the July 2026 snapshot of the ADE control-room category: the top five, the six differentiating axes, and the OpenCode-native bet, moved into the section and published 2026-09-27.
- [The Tells Are Structural](the-tells-are-structural/index.md) - why word-swap humanizers fail (detection lives at the narrative-structure layer) and what a structural revision pass does instead, grounded in StoryScope.
- [Context Management Patterns](context-management-patterns/index.md) - the patterns that keep agent context windows small and fresh, verified 2026-12-27.
- [Model Selection for Coding Tasks](model-selection-for-coding-tasks/index.md) - opinionated guide to choosing models by task class and per-token economics, as of 2026-12-31.
- [Agentic Coding Tools Landscape](agentic-coding-tools-landscape/index.md) - maintained map of harnesses, editors, cloud agents, and orchestration as of 2026-12-30.

Essays appear here as the daily agent runs publish them.
The queue it works from is [the work queue](queue.md).

# Comparison matrices

Every research category's members compared on shared rows, plus the model providers compared as bundles and the model benchmarks compared as instruments.

- [Agentic Development Environments Feature Matrix](agentic-development-environments/agentic-development-environments-feature-matrix/index.md) - the thirty-eight control rooms above swappable coding agents compared on harness breadth, isolation, surface coverage, and license: the landscape essay's founding five (Orca, Paseo, Emdash, Superset, JetBrains Air), T3 Code and OpenChamber the control surfaces, the terminal-first ADEs, and the cockpit-class workspaces moved over from surfaces, verified 2027-01-02.
- [Assistant Runtimes Feature Matrix](assistant-runtimes/assistant-runtimes-feature-matrix/index.md) - OpenClaw, Hermes, the shrinking variants, the Python core, the three Cowork desktops (OpenWork, Eigent, and the governed OpenWorker), the local-first platforms (Open WebUI, AnythingLLM, PrivateGPT), AstrBot the IM-platform veteran, Octop the multi-user IM-first Tencent entrant, QwenPaw the AgentScope team's broadest channel matrix, LangBot before it, OpenSky the MIT-licensed desktop-control agent, and LiveKit Agents, the voice-first Apache-2.0 SDK admission, TinyASR the Rust on-device ASR engine under Telegram's verified Hugging Face org the newest column, the trust ladder in one table, verified 2027-01-01.
- [Automated Research Feature Matrix](automated-research/automated-research-feature-matrix/index.md) - the forty-one lab, product, harness, and skill research loops divided on who runs the loop and who judges the output, from Lean kernels and official graders to critic agents, grader-isolated agent organizations, and a bank account, Karpathy Autoresearch the keep-or-revert founding artifact and Sakana AI Scientist the idea-to-paper ancestor, Arbor the held-out merge gate, EvoMap AutoResearch with its forged-commit provenance incident on record, Mole the budget-ledger researcher, AutoContext the promotion-gated self-improvement loop, Reef the serving-traffic self-improvement loop, data-to-paper the data-chained manuscript pipeline, Evo the held-out score-floor gate, and InternAgent, Academic Commercialization Assessment Agent, with Hyperresearch, OpenScience, K-Dense BYOK, AntOmniEvo, and Agentic Algorithm Engineering the five newest columns, verified 2027-01-01.
- [Code Review Feature Matrix](code-review/code-review-feature-matrix/index.md) - the sixteen AI reviewers divided on where your code runs, cubic the closed-source whole-codebase reviewer Cohere acquired, OpenSwarm the newest, with both Kudelski exploit records named and the vendor-run-benchmark paragraph, verified 2026-12-31.
- [Context Engines Feature Matrix](context-engines/context-engines-feature-matrix/index.md) - the twenty-three context vendors and tools against delivery, deployment, and scale rows, code-review-graph the Tree-sitter context graph, Vanna the archived text-to-SQL ancestor, Entroly the receipt-backed compression layer, SoL-Pi the NV Labs Pi-harness efficiency extension, Repowise the AGPL-3.0 local code-intelligence index, Ripwire the ripgrep-of-AI-context repo-map CLI, and Recursive Language Models the inference-time recurrence entrant the newest, verified 2027-01-01.
- [Control Planes Feature Matrix](control-planes/control-planes-feature-matrix/index.md) - governance, budgets, approvals, trust, settlement, and audit rows across twenty-seven members, from Paperclip's agent company past its 100k stars to Agent Autoloop the newest, OpenConnector the integration auth gateway before it, Pipelock the agent egress firewall before that, and Agent Barn before that, verified 2027-01-01.
- [Evaluation and Review Feature Matrix](evaluation-review/evaluation-review-feature-matrix/index.md) - the thirty-one quality-control columns divided on who judges, the agent, the metric suite, the deterministic gate, the platforms, the humans, the workbench, the benchmarks, or the workflow around the diff, SlopCodeBench the iterative-extension benchmark, and Bend, AgentInspect, and Validation Bench, the Greptile-run reviewer benchmark, the newest, verified 2027-01-01.
- [Executions Feature Matrix](executions/executions-feature-matrix/index.md) - subscription features versus self-hostable infrastructure across trigger and execution rows, the official-Actions trio (Claude Code Action, Codex Action, Run Gemini CLI), and agents-cron the machine-crontab scheduler, with Switch the SandboxAQ-backed chat-rooms platform the newest, verified 2026-12-29.
- [Harness Feature Matrix](harnesses/harness-feature-matrix/index.md) - the forty-seven harnesses against twelve capability rows, with claude-code-ide.el the newest, Octomind before it, SWE-agent before that, Autohand Code CLI before that, Mirror the open-weights Reflection terminal agent before that, after Mini-SWE-agent, Oh My Pi, and Atomic Agent joined by Avante.nvim in the editor, OmO the 70k-star senpi fork, and AutoDev, gptme, and LongHorizon-Harness before them, verified 2026-12-05.
- [Hybrid Execution Feature Matrix](hybrid-execution/hybrid-execution-feature-matrix/index.md) - constrained decoding versus validate-and-retry versus models born at the decision layer, now 31 columns, the two independent boards (JevBench v1.6.1 under method v1.8 and the Decision Index 0.3.2) in the maintenance rows, System1-Arena the newest entrant, the guarantee mechanism as the deciding row, verified 2026-12-31.
- [Memory Feature Matrix](memory/memory-feature-matrix/index.md) - the file convention, Cabinet's knowledge base over it, the portable format, the capture plugin, the meta-learning layer, and the services against memory-model and lock-in rows, thirty-eight members with BrainAPI the newest, verified 2026-12-29.
- [Model Access Feature Matrix](model-access/model-access-feature-matrix/index.md) - the twenty-seven model access providers (gateways, vendor plans including the Claude, ChatGPT, Google, and Grok subscriptions, flat subscriptions, the local inference engine Magnitude, and the self-hosted layer now spanning LiteLLM, Bifrost, Ollama, LocalAI, llamafile, and Experiential) against billing, entry price, quota form, and price-trajectory rows, Manifest the newest, verified 2026-12-26.
- [Model Benchmark Matrix](model-benchmark-matrix/index.md) - the thirty-five model benchmarks grouped by the decision they inform, each with a one-sentence summary of what it evaluates, PostTrainBench the newest, verified 2026-12-27.
- [Model Provider Feature Matrix](model-provider-feature-matrix/index.md) - the eight model providers compared as bundles on price tiers, cache and batch policy, context flatness, weights, and subscription transfer, verified 2027-01-01.
- [Orchestration Feature Matrix](orchestration/orchestration-feature-matrix/index.md) - the seventy-nine members: worktree managers, terminal multiplexers, dashboards, boards, CLI workflow runners, mobile clients, the messaging fabrics, and the multi-agent frameworks (CAMEL, AG2, CrewAI, Agno, Dify, Mastra, Sim, Squad, AutoGPT, AutoGen, LobeHub, MetaGPT, LangGraph) plus the self-evolving EvoAgentX, herdr the terminal-runtime daemon, AgentBox's five-cloud box teleporter, Symphony the 10-10 entrant, Gas City the orchestration-builder SDK extracted from the dead Gas Town, Flowise's post-Workday archive the genre's death record, Open Swarm pivoted to a proprietary company product, 1Code archived by its owner, one agent town shut down, and one deprecated among them, ChatDev, tuios, CLI Agent Orchestrator, Commonly the team-pod workspace, the topic-page wave's Chorus, and Concord MCP before it, with Agent Zero, Kortix, RocketRide the C++ pipeline-runtime meta-harness, and oh-my-agent the 14-runtime team-of-roles harness, and Alook the chat-room coordination layer over local coding agents, with TAKT, Optio, Continuous Claude, and CCB, Reason Network after it, and Heym, and Agmsg, the bash-and-SQLite agent-messaging fabric over six coding CLIs, the newest column, verified 2027-01-01; the standalone control rooms moved to the Agentic Development Environments Feature Matrix on 2027-01-02.
- [People and Publications Feature Matrix](people-and-publications/people-and-publications-feature-matrix/index.md) - the thirty-nine voices compared on focus, cadence, and reader slot, Turing Post the research-digest newsletter the newest, verified 2026-12-28.
- [Protocols Feature Matrix](protocols/protocols-feature-matrix/index.md) - the fourteen protocols stack rather than compete, Personal Agent Protocol (Poppy) the newest, and adoption falls with every step up the stack, verified 2026-12-30.
- [Retrieval Feature Matrix](retrieval/retrieval-feature-matrix/index.md) - the hosted parsing pipeline, the chunking library, the document parser, the two frameworks, the self-hosted code index, the RAG engines RAGFlow, R2R, and ApeRAG, the two graph-RAG carriers, the vectorless argument, and the code-structure bracket, ApeRAG the newest, verified 2027-01-01.
- [Sandboxing Feature Matrix](sandboxing/sandboxing-feature-matrix/index.md) - the thirty-eight members: thirty-three isolation boundaries (nineteen workstation-scale, fourteen platform-scale services) from Container Use, Brood Box, aicontainer, FinShield, and mantrap to Freestyle's millisecond-start VM cloud, BoxLite the embeddable persistent micro-VM library, Kuasar the self-hosted E2B-SDK-compatible microVM platform, Uno the keyless hosted Firecracker cloud, Panes the hosted persistent Windows-desktop VM service, Cubicles the hosted always-on Ubuntu cloud desktop, and Quiet Robot Sandboxes the hosted Linux-microVM suite, beside Riza the WASM-isolate code-execution API from the sqlc authors, Cosmonic the WebAssembly-sandbox vendor, Virtax the newest, three orchestrators, a framework, and a provisioning driver, verified 2026-12-31.
- [Session Analytics Feature Matrix](session-analytics/session-analytics-feature-matrix/index.md) - the archive, the attribution CLI, the semantic-search resumer, the replay compiler, the live dashboard, the hosted OpenClaw tracer, the agent-readable analytics layer, the two spend auditors, the token-ledger trio, Claude Code Agent Monitor the control room, Coucou the notch-and-iPhone approver, git-ai the git-layer provenance recorder now under OpenAI, AgentMeasure the session auditor, Agent-Causality's causal event graph, TokenTracker the 48-tool cost and limit dashboard, and OrcaReplay's below-the-harness run recorder, and Agent Standup the live team call over session files, Traceroot the production-side OpenTelemetry tracer with eval-verified LLM-judge detectors the newest, and abtop, Agent Flow, Agent Sessions, agentacct, Agenttrail, and cass the six before it, thirty-one columns verified 2026-12-31.
- [Skills Feature Matrix](skills/skills-feature-matrix/index.md) - the spec, the curated packs (Agent-Native, Headcount), the vendor format, the harness mechanism, the optimizer, the security scanner, the registries, the packaging standard, and the de-AI writing skill, the GEPA reflective optimizer, EvoSkill the skill-discovery entrant, and Snyk Agent Scan the machine-wide security scanner the newest, verified 2027-01-01.
- [Software Factory Feature Matrix](software-factory/software-factory-feature-matrix/index.md) - Fabro's graph-authored factory, the stamped Python loop, Fluent's learning loop, Fusion's board-first loop, HAR's fleet harness, Machinist's controlled entrypoint, Open SWE's issue-to-PR Robin factory, Open-Inspect's sandbox-credentialed intake loop, Ouroboros' hidden grading, SuperPlane's platform factory, Loki Mode's receipt-gated CLI, and Zeroshot's independent-review loop on the who-owns-the-loop axis, Open SWE the newest, verified 2026-12-27.
- [Spec Driven Development Feature Matrix](spec-driven-development/spec-driven-development-feature-matrix/index.md) - the nineteen spec-first tools across the ownership and ceremony-sizing axes, MCP Probe Kit the protocol-native newest before PeerSpec's desktop review app joined today, PDD Kit before it, Arc Kit the enterprise-architecture governance catalog, Spec Kit at v1.4.5 and Superpowers at 7.0, verified 2026-12-29.
- [Surface Feature Matrix](surfaces/surface-feature-matrix/index.md) - the twenty-six surfaces (two of them death records) against eleven capability rows, tmux-ide the newest, Horizon, Agent Shell, Intelligent Terminal, and Mysti before it, verified 2027-01-01; the cockpit-class workspaces moved to the Agentic Development Environments Feature Matrix on 2027-01-02.
- [Task Management Feature Matrix](task-management/task-management-feature-matrix/index.md) - files versus database as the deciding row, Kanzo the private-git-carried SQLite board the newest column beside CCPM's GitHub-Issues-board skill, AgentRQ's realtime human-in-the-loop board, PlanDB's compound graph, and Veritas Kanban's phase-gated authority, with the PRD pipeline and its license cost, verified 2027-01-01.
- [Trackers and Leaderboards Feature Matrix](trackers-and-leaderboards/trackers-and-leaderboards-feature-matrix/index.md) - thirteen members compared on what their number measures, bestvaluemodel the newest, from release timelines to gateway spend to machine-fit composites, BenchLM and Margin Lab among the established records, with a verification-strength row that inverts the popularity order, verified 2026-12-30.

# Research index

One structured profile per tool or topic: what it is, status, strengths, cautions, pricing, and when to choose it over its rivals.
All categories are refreshed in parallel every run; dead tools keep their entries, marked.
Each category keeps its own index page below, listing its entries alphabetically with one-line summaries and the date each was added.

- [Agentic development environments](agentic-development-environments/_index.md) - the control-room products above swappable coding agents: desktop, web, and mobile environments running parallel agent sessions in isolated worktrees.
- [Assistant runtimes](assistant-runtimes/_index.md) - personal assistant runtimes outside the editor, and the local-first platforms they run on.
- [Automated research](automated-research/_index.md) - where the research loop runs autonomously, from the labs' science programs to productized research agents, formal-proof engines, and open harnesses.
- [Code review](code-review/_index.md) - the machines that judge pull requests.
- [Context engines](context-engines/_index.md) - the engines, packers, and filters deciding what enters the context window.
- [Control planes](control-planes/_index.md) - governance, budgets, approvals, trust, settlement, and audit above the harness.
- [Evaluation and review](evaluation-review/_index.md) - the gates, dashboards, and studies judging agent output and the harnesses themselves.
- [Executions](executions/_index.md) - event-driven execution: hooks, schedules, and automation canvases.
- [Harnesses](harnesses/_index.md) - the terminal and CLI agents that carry the model into your repo.
- [Hybrid execution](hybrid-execution/_index.md) - small fast models for typed decisions, and the benchmarks that measure them.
- [Memory](memory/_index.md) - persistent memory, from file conventions to graph and temporal stores.
- [Model access](model-access/_index.md) - the gateways, coding plans, and flat subscriptions that sell access to models.
- [Orchestration](orchestration/_index.md) - worktree managers, terminal multiplexers, messaging fabrics, dashboards, boards, CLI workflow runners, and multi-agent frameworks for running many agents at once.
- [People and publications](people-and-publications/_index.md) - the voices steering the domain, and the lens each brings.
- [Protocols](protocols/_index.md) - the open standards stacking agents, editors, tools, and frontends together.
- [Retrieval](retrieval/_index.md) - chunking, parsing, and the frameworks feeding agents the right slices.
- [Sandboxing](sandboxing/_index.md) - isolation layers from the workstation to the cluster.
- [Session analytics](session-analytics/_index.md) - turning agent session logs into searchable history, cost and latency audits, and live views.
- [Skills](skills/_index.md) - the reusable capability format, from spec to registries.
- [Software factory](software-factory/_index.md) - end-to-end factories owning the loop from spec to verified code.
- [Spec-driven development](spec-driven-development/_index.md) - specification-first workflows, from brownfield toolkits to platform bets.
- [Surfaces](surfaces/_index.md) - the editors and IDEs where agents meet your code.
- [Task management](task-management/_index.md) - where agent work gets planned and tracked.
- [Trackers and leaderboards](trackers-and-leaderboards/_index.md) - the release trackers, leaderboards, and open datasets that watch the AI field itself.

Notes appear in their category's index, alphabetically, as the daily agent runs publish them.
