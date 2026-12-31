---
title: Agent-Causality
created: 2026-10-28
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, session-analytics, run-recording, replay, causal-analysis, open-source]
readability: 3
audience_notes: >
  Engineers debugging branching multi-agent failures who want the causal structure captured while the run happens, not guessed afterward.
  Assumes you know what an event graph, a SQLite file, and counterfactual replay are.
---

Agent-Causality is an AGPL-3.0 Python SDK and CLI that records OpenCode and LangGraph agent runs as causal event graphs with declared parents, slices a failing event to the recorded events it structurally depends on, and replays registered decisions with changed inputs to test which ones flip the outcome.

**Agent-Causality's bet is that causality belongs in the capture, not the post-mortem: every event carries the parents its recorder declared, so slices, provenance, and counterfactual replay are queries over facts the run wrote down, and the project's own benchmark reports where that stops working.**

## What it is

Two packages are required, and the README says so plainly: `agent-causality` on PyPI (the SDK, CLI, an ingest receiver for OpenCode events, and the Visual DAG Explorer web UI) and `@psionic-labs/opencode-agent-causality` on npm (an OpenCode plugin, telemetry capture only, forwarding the global event stream plus tool, permission, and message hooks).
Events persist to one SQLite file per run, with secrets redacted before persistence; capture is fail-open and never interrupts the agent.
LangGraph runs record through a callback handler that converts parent_run_id containment into explicit causal edges, dropping unknown parents rather than inventing them.
The Explorer renders the causal graph and a per-agent timeline and ships analysis tabs (chain, provenance, interaction, evidence, metrics), no API key needed; an optional explain extra adds LLM-grounded analysis through OpenRouter, kept in its own labeled block.
Made by Vasant Kumar Mogia (Psionics) under AGPL-3.0-only, with an in-repository research paper on declared dependency tracing and counterfactual sensitivity analysis; since 2026-11-26 the repository carries a LICENSING.md offering a commercial license by quote.

## Status

Young and active but essentially unadopted: 6 stars (the dated baseline), 2 forks, 2 open issues, created 2026-08-15, pushed 2026-12-15, newest release v0.3.2 (2026-11-30: the PyPI guide gains runnable CLI and SDK examples, an illustrated Explorer tour, and OpenCode, LangGraph, PostgreSQL, and OpenRouter instructions, and the Python package metadata now declares AGPL-3.0-only, matching the npm plugin) after v0.3.1 and plugin-v0.1.8 (both 2026-11-16), as of 2026-12-23.
The registries confirm the thinness: PyPI served 0.3.1 at the 2026-11-18 reading and serves 0.3.2 as of 2026-12-07, and the OpenCode plugin 0.1.8 at the 2026-11-18 reading with 0.1.9 shipped to npm on 2026-11-30 without a GitHub release tag, with 45 PyPI downloads in the week to 2026-12-23 (after the 20 the week to 2026-12-18 and the 151 the week to 2026-11-18) and 395 npm downloads in the month to 2026-12-23 after 389 to 12-18 and 773 to 11-18 (the spikes land on release days).
The v0.3.0 release tightened the capture contract (capture_tool now requires a provenance recorder when field sources are declared, and unattributed tool retries are rejected) and rebuilt the Explorer's failure story: the failure column shows the failure's visible declared ancestors, hidden stretches render as marked gaps, and selecting a node lights only its causal ancestors.
The v0.3.1 and plugin-v0.1.8 releases (2026-11-16) are presentation-only: the Explorer is restyled as a night desk with a Daylight switch, the README now leads with a walkthrough of the explorer replaying the documented July 2025 Replit incident as 22 events, and the plugin release republishes that README with its runtime unchanged.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Psionic-labs/Agent-Causality&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Psionic-labs/Agent-Causality&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Psionic-labs/Agent-Causality&type=date&legend=top-left" />
</picture>

The critical source is the project's own benchmark, and it is unusually frank: live OpenCode runs captured at micro/macro-average 1.0, but a cause recall of 0.3 over explicit-evidence edges and a joint ancestry of 0.0, with the README conceding that genuine causal interaction is unsupported from live traces.
I found no independent discussion: the Hacker News story search returns zero hits, and the README's evidence is its own benchmark results.
**A solo research-grade tool with a paper, frankly negative self-benchmarks, and no community verdict yet, so read the benchmark results before believing the causal claims.**

## Strengths

- Declared, not inferred, causal edges: every parent link is recorded at capture time by the recorder that saw the dependency happen.
- The self-benchmark names its failures (cause recall 0.3, joint ancestry 0.0 on live traces), which is more falsifiable than the category's usual claims.
- Both surfaces a debugging session needs are included: a queryable SQLite graph and a no-key Explorer with graph, timeline, and metrics views.
- Counterfactual replay re-runs registered merge decisions with changed inputs and reports which flips change the outcome.
- Capture never blocks the agent, and secrets are redacted before anything persists.

## Cautions

- 6 stars, 2 forks, and zero independent coverage: every claim here is the project's own evidence.
- The tool's own live-trace results limit it to structural slices over explicit edges, not true causal interaction, which is the whole promise.
- AGPL-3.0-only complicates embedding in commercial tooling (a commercial license has been offered by quote since 2026-11-26, with no published price), and the two-package install means either half alone is incomplete.
- v0.3.0 carries breaking capture-contract changes (recorders must return an EventLog, unprovenanced tool retries rejected), an early-project smell in itself after the 0.2.x line's version lag resolved on 2026-10-30.
- One maintainer, pre-1.0, and a schema surface (SQLite event graphs) with no compatibility guarantees yet.

## Pricing

Free and open source under AGPL-3.0-only, and everything runs locally.
Since 2026-11-26 the repository's LICENSING.md offers a commercial license by quote (scope and price by email) for teams that need to embed it in a closed product, ship it as part of a larger work, or avoid the section 13 source offer, covering the SDK, the Explorer, and the capture plugin together or separately; no price is published, the AGPL terms are unchanged for everyone else, and new contributions must also permit a commercial license of the whole work.

## Compared to

- [NovaFabric](../novafabric/index.md): the replay-and-evidence sibling from the same source list; NovaFabric preserves and diffs whole runs for audit, Agent-Causality slices recorded runs for cause.
- [agentsview](../agentsview/index.md): the archive that answers history and cost questions; Agent-Causality answers only why this run failed, from a capture it had to be present for.
- [ClawTrace](../clawtrace/index.md): the hosted tracing platform with an AI analyst; ClawTrace sees live OpenClaw payloads in the cloud, Agent-Causality keeps declared causal graphs in a local SQLite file.

## Bottom line

**Recommended for engineers running branching LangGraph or OpenCode systems who want failure diagnosis grounded in capture-time facts, and who will read the benchmark before trusting the slice.**
Not for cost reporting, transcript search, live dashboards, or anyone who needs an independently verified dependency.

## Changes

- 2026-10-28 - Created from the coordinator's entrant handoff, admitted on the declared-causal-parent capture mechanism, the self-critical live-trace benchmark with its named negative results, and nine fetched sources.
- 2026-10-31 - Volatile re-verification recorded v0.3.0 and plugin 0.1.7 (both 2026-10-30): PyPI now serves 0.3.0, so the version-drift caution moved to a breaking-capture-contract caution, the Status gained the release's failure-column and capture-contract changes, and downloads refreshed (PyPI week 154 to 136, npm month 243 to 253); repository counts unchanged.
- 2026-11-08 - Rotation re-verification: every cited URL re-fetched and live; the repository quiet since 2026-10-30 with no default-branch commit since the v0.3.0 release, the README and benchmarks.md unchanged (capture 1.0, cause recall 0.3, joint ancestry 0.0), and the registries unchanged (PyPI 0.3.0, plugin 0.1.7); downloads refreshed (PyPI week 136 to 51, npm month 253 to 539), and forks and open issues unchanged at 2 and 3.
- 2026-11-18 - Rotation re-verification: every cited URL re-fetched and live; recorded v0.3.1 and plugin-v0.1.8 (both 2026-11-16, the night-desk Explorer restyle with a Daylight switch and a README walkthrough of the Replit incident replay, the plugin a README republish with its runtime unchanged), the repository's default branch active again on 2026-11-16 and 11-17 (the restyle, the README tour, and PyPI and npm badges), the registries refreshed (PyPI 0.3.1, plugin 0.1.8), downloads refreshed (PyPI week 51 to 151, npm month 539 to 773, both release-day spikes), the benchmark file unchanged (capture 1.0, cause recall 0.3, joint ancestry 0.0), and the Hacker News footprint still zero hits.
- 2026-11-29 - Recorded the 2026-11-26 LICENSING.md: the declarations aligned to AGPL-3.0-only and a commercial license offered by quote for closed embedding or avoiding the section 13 source offer (Pricing rewritten, the Caution extended, no published price), with no release after v0.3.1 and plugin-v0.1.8 and the 2026-11-21 and 11-26 default-branch commits limited to that file, README mascot and prose cleanup, and an agentbom CI gate; repository counts re-verified (forks 2, open issues 3, pushed 2026-11-26), triggered out of rotation by the licensing commit.
- 2026-12-03 - Recorded v0.3.2 (2026-11-30: runnable CLI and SDK examples, an illustrated Explorer tour, and OpenCode, LangGraph, PostgreSQL, and OpenRouter instructions in the PyPI guide, with the Python package metadata declaring AGPL-3.0-only like the npm plugin); open issues 3 to 2 and the pushed date moved to 2026-11-30.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com lines answered 403 to the unauthenticated batch and were read through the authenticated API); no release after v0.3.2 and no push after 2026-11-30; PyPI recorded at 0.3.2 beside the 2026-11-18 reading of 0.3.1; forks and open issues unchanged at 2 and 2.
- 2026-12-08 - Rotation depth: the README's two-package contract, Night desk and Daylight switch, and 22-event Replit replay, the benchmark file's capture 1.0, cause recall 0.3, and joint ancestry 0.0 with its not-causal-interaction caveat, LICENSING.md's section 13 reading, quote-based commercial license, and contribution terms, PyPI at 0.3.2 for Python 3.11 or newer, and the zero-story Hacker News search re-read as stated.
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.3.2 and no push after 2026-11-30; forks 2 to 3, open issues unchanged at 2.
- 2026-12-16 - Volatile re-verification: a paper-PDF update landing 2026-12-15 on the project site (agentic_causality_paper.pdf replaced, no README, release, or registry change); forks 3 to 2, the pushed date moved to 2026-12-15.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched and live; no release after v0.3.2 (read from the per_page=100 releases feed) and no default-branch commit after 2026-11-30, the 2026-12-15 push still the paper-PDF site update; recorded the OpenCode plugin shipping 0.1.9 to npm on 2026-11-30 without a GitHub release tag, caught by the rotation's registry re-read; downloads refreshed (PyPI week 151 to 20, npm month 773 to 389); forks and open issues unchanged at 2 and 2.
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (44 checked across the rotation slice, all answering 200); no release after v0.3.2 and no default-branch commit after 2026-11-30, the pushed date unchanged at 2026-12-15; PyPI still 0.3.2 and the npm plugin still 0.1.9; downloads refreshed (PyPI week 20 to 45, npm month 389 to 395, window 2026-11-24 to 2026-12-23); forks and open issues unchanged at 2 and 2.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched and live (56 checked across the rotation slice, the orcareplay stargazers line the only non-200 and preflight-allowed there); no release after v0.3.2 (read from the per_page=100 releases feed) and no default-branch commit after the 2026-12-15 paper-PDF site update, the pushed date unchanged; PyPI still 0.3.2 and the npm plugin still 0.1.9; downloads refreshed (PyPI week 45 to 51, npm month 395 to 421, window 2026-11-29 to 2026-12-28); forks and open issues unchanged at 2 and 2.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched and live (53 across the rotation slice, the api.github.com lines answering 403 to the unauthenticated batch and read through the authenticated API); no release after v0.3.2 (read from the per_page=100 releases feed) and no default-branch commit after the 2026-12-15 paper-PDF site update, the pushed date unchanged; PyPI still 0.3.2 and the npm plugin still 0.1.9; downloads refreshed (PyPI week 51 to 31, npm month 421 to 433, window 2026-11-30 to 2026-12-30); forks and open issues unchanged at 2 and 2.

## See also

- [NovaFabric](../novafabric/index.md) - the run-recording and evidence sibling this note joined with
- [agentsview](../agentsview/index.md) - the retrospective archive for everything except why a run failed
- [ClawTrace](../clawtrace/index.md) - the hosted tracing alternative with full payloads
- [Session Analytics Feature Matrix](../session-analytics-feature-matrix/index.md) - the category comparison this note joins

## References

- https://api.github.com/repos/Psionic-labs/Agent-Causality - 6 stars (the dated baseline), 2 forks, AGPL-3.0, created 2026-08-15, pushed 2026-11-26, as of 2026-11-29
- https://raw.githubusercontent.com/Psionic-labs/Agent-Causality/main/LICENSING.md - the AGPL-3.0-only declaration, the section 13 reading, the commercial license by quote, and the contribution terms (landed 2026-11-26, fetched 2026-11-29)
- https://raw.githubusercontent.com/Psionic-labs/Agent-Causality/main/README.md - the two-package contract, capture hooks, SQLite storage, Explorer views, benchmark summary, and the paper link (re-fetched 2026-11-18; the night-desk explorer tour and the Replit incident walkthrough are the v0.3.1 additions)
- https://api.github.com/repos/Psionic-labs/Agent-Causality/releases - v0.3.1 and plugin-v0.1.8 (both 2026-11-16), v0.3.0 and plugin-v0.1.7 (both 2026-10-30), v0.2.1 (2026-10-22), v0.2.0 (2026-10-18), v0.1.4 (2026-10-14) (re-fetched 2026-11-29)
- https://pypi.org/pypi/agent-causality/json - PyPI package, version 0.3.1, Python 3.11 or newer (re-fetched 2026-11-18)
- https://registry.npmjs.org/@psionic-labs/opencode-agent-causality - the OpenCode plugin, latest 0.1.9 (published 2026-11-30 to npm without a GitHub release tag) after 0.1.8 (2026-11-16) (re-fetched 2026-12-18)
- https://pypistats.org/api/packages/agent-causality/recent - 51 downloads in the week to 2026-12-28, behind the adoption claim (re-fetched 2026-12-28; 45 in the week to 2026-12-23, 20 in the week to 2026-12-18, 151 in the week to 2026-11-18)
- https://api.npmjs.org/downloads/range/2026-11-29:2026-12-28/@psionic-labs/opencode-agent-causality - 421 downloads in the month to 2026-12-28 (fetched 2026-12-28)
- https://api.npmjs.org/downloads/range/2026-10-19:2026-11-18/@psionic-labs/opencode-agent-causality - 773 downloads in the month to 2026-11-18 (fetched 2026-11-18)
- https://api.npmjs.org/downloads/range/2026-11-19:2026-12-18/@psionic-labs/opencode-agent-causality - 389 downloads in the month to 2026-12-18 (fetched 2026-12-18)
- https://psionic-labs.github.io/Agent-Causality/opencode.html - the OpenCode integration guide (re-fetched 2026-11-18)
- https://raw.githubusercontent.com/Psionic-labs/Agent-Causality/main/docs/benchmarks.md - the full benchmark results behind the negative-results claim (re-fetched 2026-11-18)
- https://hn.algolia.com/api/v1/search?query=Agent-Causality&tags=story - zero stories, the empty independent footprint this note states (re-fetched 2026-11-18)
