---
showArticleList: false
title: Automated research
created: 2026-09-24
visible: true
status: in progress
tags: [agents, automated-research]
readability: 3
---

Where the research loop itself runs autonomously: the labs' science programs, the productized research agent, and the community-built loops from markdown skills and idea-to-paper pipelines to multi-agent evolution, metric-judged tree search, and financial data, plus the formal-proof engines pointed at the hardest open problems.

- [Academic Commercialization Assessment Agent](academic-commercialization-agent/index.md) - Jason Chai's MIT CrewAI and FastAPI pipeline that turns a paper or topic into a cited commercialization readiness report, with code freezing the sources before six AI agents assess them and the weighted score computed by code (813 stars as of 2026-12-01)
- [Agent Laboratory](agent-laboratory/index.md) - Samuel Schmidgall's human-piloted idea-to-report framework whose own evaluation scored its papers 4 of 10 against the accepted-NeurIPS average, with AgentRxiv as the shared preprint server, dormant since 2025-08-20, 5,900 stars as of 2026-10-11.
- [Agentic Algorithm Engineering](agentic-algorithm-engineering/index.md) - Heidelberg's MIT skill for Claude Code and Codex that hands the algorithm engineering cycle to an agent, with a falsifiable hypothesis before every experiment, correctness checked after every change, one reviewable patch per accepted change, and a PDF report per session, its speedups the authors' own measurements on VieCut and KaHIP, 184 stars as of 2026-12-05.
- [Agon](agon/index.md) - the MIT Claude Code plugin running adversarial producer-critic factories from a one-line topic to experiments and a paper draft, with a candid failure-mode taxonomy.
- [AI-Researcher](ai-researcher/index.md) - HKU Data Intelligence Lab's NeurIPS 2025 idea-to-paper system with its own Scientist-Bench, the sub-family's largest community, reopened December 2026 with a MIT license and the v0.2.5 release after thirteen dormant months, 5,802 stars as of 2026-10-11.
- [AIDE ML](aide-ml/index.md) - Weco AI's MIT reference build of the AIDE tree-search agent that drafts, debugs, and benchmarks ML code toward a user metric, the mechanism's published ancestor, 1,576 stars as of 2026-10-17.
- [AiScientist](aiscientist/index.md) - AweAI's File-as-Bus research lab whose paper track reproduces published work on PaperBench and whose MLE track pushes a metric across 24-hour runs, dormant since 2026-07-21, 146 stars as of 2026-10-11.
- [AlphaProof](alphaproof/index.md) - DeepMind's Lean reinforcement-learning solver, from IMO silver in 2024 to officially graded IMO gold via Deep Think in 2025, its AlphaProof Code framework verifying the Signal protocol's reference implementation at the machine-code level since November 2026.
- [Anthropic Claude mathematical research](anthropic-claude-math/index.md) - the Claude Code subagent loop that raised the zeta zero bound to 67.2 percent and formalized Fermat's Last Theorem in 11 days, and the November 2026 Lean-checked Riemann hypothesis proof its mathematician Levent Alpöge says he discovered working with Claude.
- [AntOmniEvo](antomnievo/index.md) - the ant-research Apache-2.0 auto-evolution framework where you define the system, a 0 to 1 evaluator, the data, and a file tree of tunable artifacts, the framework runs selection and persistence, and a coding-agent proposer edits the files, its gains the authors' own Mara Chain paper results, 1,242 stars as of 2026-12-05.
- [Arbor](arbor/index.md) - the RUC NLPIR hypothesis-tree framework where a long-lived coordinator dispatches short-lived executors across git worktrees and only merges gains that clear a margin on held-out data, 1,106 stars as of 2026-10-12.
- [ARIS](aris/index.md) - wanshuiyin's MIT markdown-skill research loop where the executor drives and a reviewer from a different model family judges every artifact across eight harnesses, 17,367 stars as of 2026-10-21.
- [AutoContext](autocontext/index.md) - Grey Haven's Apache-2.0 recursive self-improvement harness whose promotion gate keeps only context and training changes that beat the incumbent on matched, replayed trials, 1,309 stars as of 2026-10-21.
- [AutoKernel](autokernel/index.md) - RightNow AI's MIT autoresearch loop for GPU kernels, porting the Karpathy keep-or-revert pattern to Triton and CUDA C++ behind a five-stage correctness gate, 1,603 stars as of 2026-10-23.
- [AutoResearchClaw](autoresearchclaw/index.md) - the aiming-lab 23-stage idea-to-paper pipeline with multi-agent debate, four-layer citation verification, and seven human-in-the-loop modes, dormant since 2026-08-19, 14,618 stars as of 2026-10-11.
- [AutoSci](autosci/index.md) - the memory-centric full-lifecycle research platform with SciMem, SciFlow, SciDAG, and SciEvolve, now a hosted research space with the MIT skill suite on the paper branch after the Codex and OpenCode previews were removed in December and their refs returned as stale ones, 1,698 stars as of 2026-10-11.
- [CORAL](coral/index.md) - the Human-Agent Society multi-agent evolution framework where a manager partitions coding agents into grader-isolated worktree islands and shares wins through persistent memory, COLM 2026, 1,063 stars as of 2026-10-11.
- [data-to-paper](data-to-paper/index.md) - Technion Kishony lab's NEJM-AI-published pipeline from an annotated dataset to a manuscript whose numbers click-trace back to the code that produced them, dormant since 2025-07-19, 829 stars as of 2026-10-15.
- [DeepAnalyze](deepanalyze/index.md) - RUC DataLab and Tsinghua's trained 8B agentic model that runs the data-science loop from raw files to analyst-grade reports with no external judge, 4,714 stars as of 2026-10-15.
- [Dexter](dexter/index.md) - Virattt's open-source autonomous financial research agent that plans, executes, and self-validates tool runs over live financial statements with a JSONL audit trail, 27,652 stars as of 2026-10-11.
- [Evo](evo/index.md) - evo-hq's Apache-2.0 autoresearch orchestrator that discovers what to measure in your codebase, then tree-searches worktree experiments against the discovered benchmark under pass-fail gates, 1,487 stars as of 2026-10-28.
- [EvoMap AutoResearch](evomap-autoresearch/index.md) - the two-stage workflow whose deliverable stops at an evidence package of runs, critic reports, and blind reviews, its launch shadowed by a forged-commit incident that briefly showed Karpathy as a contributor, 3,016 stars as of 2026-10-12.
- [FutureHouse Robin](futurehouse-robin/index.md) - the nonprofit's Nature-published wet-lab loop that proposed and validated ripasudil for dry AMD, with people at the bench and its own ablations as the critique, 733 stars as of 2026-10-11.
- [GPT Researcher](gpt-researcher/index.md) - the Apache-2.0 open deep-research agent running the plan-search-filter-write loop on any LLM since 2023, cited in 150-plus papers as the baseline, 30,102 stars as of 2026-10-15.
- [Harmonic Aristotle](harmonic-aristotle/index.md) - Harmonic's Lean-checked theorem prover with an Erdős result, since October 2026 a C and Verilog code-verification product on consumption-based pricing, judged and contested on FormalQualBench.
- [Hyperresearch](hyperresearch/index.md) - Jordan Gibbs's MIT deep-research skill for Claude Code and Codex where a cite-checker audits every citation, an independence audit collapses syndicated reprints, and four critics attack each draft before it ships, with a hosted tier whose #1 DRACO claim is the vendor's own, 5,246 stars as of 2026-12-05.
- [InternAgent](internagent/index.md) - Shanghai AI Laboratory's twelve-task autonomous science framework, from hypothesis to verified experiment including wet labs, with its MLEvolve subsystem carrying the only third-party anchor, fourth overall and first with source available on OpenAI's MLE-Bench leaderboard, 1,459 stars as of 2026-10-29.
- [K-Dense BYOK](k-dense-byok/index.md) - K-Dense's MIT desktop research assistant (Kady) that runs on your own keys or local models and keeps a lab notebook the agent writes beside a provenance log it has no tool to write, its CompBioBench and paper benchmarks the maker's own, 1,500 stars as of 2026-12-05.
- [Kapso](kapso/index.md) - Leeroo's MIT campaign framework where long-running agents optimize AI and data systems toward a declared evaluator, banking evidence-priced lessons between campaigns, with results on MLE-Bench, ALE-Bench, RelBench, and the IOAI 2026 AI Model Track, 125 stars as of 2026-10-15, its source repository public again as of 2026-12-23 after a private stretch from about 2026-11-29, at release v1.0.0 (2026-12-31) on PyPI.
- [Karpathy Autoresearch](karpathy-autoresearch/index.md) - Karpathy's three-file keep-or-revert loop where an agent edits a nanochat training script overnight and the validation curve judges every experiment, the family's founding artifact, 97,798 stars as of 2026-10-21.
- [Local Deep Research](local-deep-research/index.md) - the community's MIT local-first research agent running an agentic search loop over arXiv, PubMed, and your own encrypted document index on local models, 9,192 stars as of 2026-10-15.
- [Math Inc. Gauss](math-inc-gauss/index.md) - the autoformalization agent behind Strong PNT and the sphere-packing proof, with the comparator-audited OpenGauss harness, as of 2026-09-13.
- [Mole](mole/index.md) - Lajos Deme's Go deep-research agent with a reserve-settle budget ledger that stops runs at the ceiling you set and verbatim-quote checks that drop claims the source never said, 314 stars as of 2026-10-15.
- [NanoResearch](nanoresearch/index.md) - OpenRaiser's nine-stage idea-to-paper engine that submits experiments to local or SLURM GPU clusters and writes the paper from the logs those runs return, 1,340 stars as of 2026-10-11.
- [OpenAI Deep Research](openai-deep-research/index.md) - the productized web-research agent, the breadth-first loop with no machine judge behind it.
- [OpenAI for Science](openai-for-science/index.md) - the lab program from FrontierMath's first open-problem solve to the disputed Navier-Stokes claim, as of 2026-09-13.
- [OpenResearch](openresearch/index.md) - alphaXiv's MIT local-first workspace that turns Claude Code, Codex, OpenCode, Cursor, or Antigravity into research agents with an experiment tree and an autonomous loop, 7,234 stars as of 2026-10-21.
- [OpenScience](openscience/index.md) - Synthetic Sciences' Apache-2.0 research workbench (desktop app, browser workspace, terminal command) where one model-agnostic agent reads the literature, writes and runs code, and runs experiments with every step on the record and no judge but you, 4,474 stars as of 2026-12-05.
- [Pion](pion/index.md) - Andon Labs' closed research preview where persistent agents run a real business with payment tools, the Vending-Bench lineage made product.
- [Reef](reef/index.md) - the Human-Agent Society Apache-2.0 inference server for continual self-improvement, where every response carries a receipt that later feedback cites and accepted weight and harness updates publish into a versioned release chain, 7,627 stars as of 2026-11-25.
- [Sakana AI Scientist](sakana-ai-scientist/index.md) - the idea-to-paper ancestor whose v2 produced the first fully AI-generated paper to pass a workshop peer review, withdrawn from publication by design, its write-up published in Nature in March 2026 and its loop continued on 2026-10-11 by the Apache-2.0 coding-agent orchestrator v3, v1 and v2 waking on 2026-12-09 with the chktex shell-injection fix, 7,294 stars as of 2026-10-11.

Its members are compared on shared rows in the [Automated Research Feature Matrix](automated-research-feature-matrix/index.md).

## Changes

- 2026-09-13 - Added AlphaProof.
- 2026-09-13 - Added Anthropic Claude mathematical research.
- 2026-09-13 - Added Harmonic Aristotle.
- 2026-09-13 - Added Math Inc. Gauss.
- 2026-09-13 - Added OpenAI Deep Research.
- 2026-09-13 - Added OpenAI for Science.
- 2026-09-16 - Added Pion.
- 2026-09-27 - Added Agon.
- 2026-10-05 - Added OpenResearch.
- 2026-10-06 - Added FutureHouse Robin.
- 2026-10-07 - Added Local Deep Research.
- 2026-10-07 - Added GPT Researcher.
- 2026-10-10 - Added DeepAnalyze.
- 2026-10-10 - Added Karpathy Autoresearch.
- 2026-10-10 - Added ARIS.
- 2026-10-10 - Added AutoResearchClaw.
- 2026-10-10 - Added Dexter.
- 2026-10-11 - Added Kapso.
- 2026-10-11 - Added Sakana AI Scientist.
- 2026-10-11 - Added Agent Laboratory.
- 2026-10-11 - Added AIDE ML.
- 2026-10-11 - Added AI-Researcher.
- 2026-10-11 - Added AiScientist.
- 2026-10-11 - Added AutoSci.
- 2026-10-11 - Added CORAL.
- 2026-10-11 - Added NanoResearch.
- 2026-10-12 - Added Arbor.
- 2026-10-12 - Added EvoMap AutoResearch.
- 2026-10-12 - Added Mole.
- 2026-10-14 - Added AutoContext.
- 2026-10-15 - Added data-to-paper.
- 2026-10-23 - Added AutoKernel.
- 2026-10-28 - Added Evo.
- 2026-10-29 - Added InternAgent.
- 2026-11-25 - Added Reef.
- 2026-12-01 - Added Academic Commercialization Assessment Agent.
- 2026-12-05 - Added Hyperresearch.
- 2026-12-05 - Added OpenScience.
- 2026-12-05 - Added K-Dense BYOK.
- 2026-12-05 - Added AntOmniEvo.
- 2026-12-05 - Added Agentic Algorithm Engineering.
