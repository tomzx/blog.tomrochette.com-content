---
title: Memanto
created: 2026-10-11
updated: 2026-12-31
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, memory-agent, typed-memory, mcp, open-source]
readability: 3
audience_notes: >
  Engineers running several agents who want memory managed for them, profiled against
  the engines that only store and serve. Assumes you know what vector search and MCP are.
---

Memanto is an Apache-2.0-licensed memory agent from Moorcheh AI (MIT until v0.3.2 on 2026-11-26): a second agent that runs beside your fleet and manages its shared memory, deciding what to keep, what conflicts, what expires, and what each agent is briefed with before it acts.

**Its bet is that storage is solved and management is not: consolidation, contradiction handling, and forgetting should run as an agent on a schedule, not as code you write against a memory API.**

## What it is

A CLI-first system (pip install memanto, Python 3.10+) with Python, TypeScript, and Go SDKs, a local REST API, a browser dashboard, and MCP.
Memory falls into 13 typed categories (instruction, fact, decision, goal, commitment, preference, relationship, context, event, learning, observation, artifact, error), so recall filters by type instead of ranking one undifferentiated blob.
Two backends: fully local (Docker plus Ollama, no account, no outbound calls) or Moorcheh Cloud (free API key, 100,000 free operations), switchable with one command.
The whole estate exports as Open Knowledge Format markdown (memanto memory export --okf), and memanto migrate imports from Mem0, Letta, Supermemory, Zep, and Hindsight.
memanto connect wires capture and recall into 13 coding CLIs (Claude Code, Codex, Cursor, Devin Desktop, Antigravity, Cline, Continue, OpenCode, Goose, GitHub Copilot, Augment, Kimi Code, and Pi, as of 2026-12-05).
Made by Moorcheh AI, with the April 2026 paper (arXiv 2604.22085) behind the retrieval engine.

## Status

**Active, young, and vendor-led.**
2,326 stars and 741 forks as of 2026-11-25, created 2026-03-23, pushed 2026-12-18 (v0.3.4 of December 10 the latest product release with PyPI in sync at 0.3.4, the integrations/vapi/v0.2.0 object beside it), Apache-2.0 since v0.3.2 (MIT before) (GitHub API, re-checked 2026-12-22).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=moorcheh-ai/memanto&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=moorcheh-ai/memanto&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=moorcheh-ai/memanto&type=date&legend=top-left" />
</picture>

PyPI is at 0.2.32 with about 41 releases since spring, and npm is in sync at 0.2.32 under the scoped @moorcheh-ai/memanto package; v0.2.30 (October 23) made `memanto connect` set up the project's MCP server in Claude Code, Codex, Cursor, and GitHub Copilot with the memory tools pre-approved, and v0.2.31 (October 29) unified caller attribution around `--source` across the CLI, REST, and SDKs (a breaking change: `recall` and `answer` replace `--tool`), fixed `memanto connect` instruction and skill paths and frontmatter across agents, and fixed session-cache and OKF import edge cases.
v0.2.32 (November 18) shipped the pending work as the release: Kimi Code became a supported coding agent across memanto connect, MCP setup, client attribution, and the Web UI (the README's connect table names fifteen coding CLIs, with the standalone kimicode wrapper riding beside it), Memanto custom tools shipped for Composio in the TypeScript SDK, memanto-mcp installs in Claude Desktop through an MCPB bundle, the eve integration was updated for eve 1.0, and OKF imports keep their original dates; it is a breaking release on recall defaults, without an explicit setting recall now returns up to 50 results (was 10) and drops matches scoring below 0.1 similarity (was unfiltered).
v0.3.0 (November 20, PyPI and npm both in sync at 0.3.0) is the hosted turn: Memanto Cloud joins as a first-class backend with browser sign-in (`memanto login`, or an `mk_` key for CI), a one-command move of local memories up to the cloud (`memanto migrate to-cloud`, expired memories included on request), and `memanto use cloud | moorcheh | on-prem` replacing `memanto config backend`, with every tool following the selected backend through one shared client factory; the same release ships a desktop widget, an interactive `memanto connect`, per-project tags, per-tool writer attribution recorded by Cloud, and a catch-up at each new session, breaking session handling by replacing auto-renew and auto-recreate with one auto-activate switch that defaults off (with it off, sessions end at their six-hour expiry and long-running CrewAI and Pydantic AI apps need the switch on).
v0.3.1 (November 24, PyPI in sync at 0.3.1 as of 2026-11-25) brings Memanto Cloud to `memanto serve`: the local REST server stores memories on a Memanto Cloud account with the local response formats, sessions stay local, there is no fallback to a Moorcheh key, a rejected key answers 502 so clients stop re-activating in a loop, and the CLI now defaults to `https://api.memanto.ai` (the endpoint answered 404 at the 2026-12-14 rotation check and no longer resolves as of 2026-12-22; the record is the v0.3.1 release's); <!-- preflight-allow: https://api.memanto.ai --> auto-activate no longer loses the active agent on installs upgraded from before v0.3.0.

v0.3.2 (November 26) moves the LangGraph, Langfuse, and CrewAI integrations onto Memanto Cloud, with the Moorcheh local and on-prem keys kept as a fallback, and relicenses Memanto under Apache License 2.0.

v0.3.3 (December 3) ships that batch as the release: the Python, TypeScript, and Go SDKs talk to Memanto Cloud directly, with no local `uvx memanto serve` process needed (an `mk_` key or `MEMANTO_API_KEY`, the Python client also following an active `memanto login`, and the Moorcheh and on-prem keys kept as local fallbacks; deleting an agent on Cloud requires `deleteMemories: true`), and `memanto-mcp` 0.1.6 and `claudecode-memanto` 0.1.3 follow, the MCP server listing the hosted `https://mcp.memanto.ai/mcp` endpoint in `server.json` with `delete_memories` on its delete-agent admin tool.
v0.3.4 (December 10, PyPI in sync at 0.3.4) brings the Kimi Code, Hermes Agents, and Pydantic AI integrations onto Memanto Cloud: kimicode-memanto 0.1.1 works out of the box with `memanto login` or `MEMANTO_API_KEY` and ships the downloadable Kimi Code plugin bundle while keeping Moorcheh and on-prem for local setups, hermes-memanto 0.1.2 fixes plugin README packaging on install, and memanto-pydantic-ai v0.1.1 follows, with the three integration packages relicensed under Apache-2.0.
The same day's commits add the hosted streamable-http remote to the MCP Registry `server.json` and a README and license cleanup (#2166), the license staying Apache-2.0. The README's `memanto connect` row names those thirteen targets as of 2026-12-05 (beside `connect multi`), where the November 18 read had counted fifteen, and its Coding agents row names fifteen, adding VS Code and Grok Build; PyPI reads 0.3.3 and npm 0.3.3 as of 2026-12-05. The README's headline now claims 38 integrations (the 2026-12-28 re-read), a broader count than the thirteen `memanto connect` targets the picker comment still names, so the connect-target record stands.
The default branch moved on after it (December 1 and 2, since shipped as v0.3.3): the Python, TypeScript, and Go SDKs (#2162) and the MCP server, bumped to 0.1.6 (#2161), now target hosted Memanto.
The Claude Code integration followed on 2026-10-27 (claudecode-memanto v0.1.2): it is MCP-first now, bundling memanto-mcp so the install registers the memanto MCP server in `.mcp.json` or `~/.claude.json` with the memory tools pre-approved, matching `memanto connect`'s `--project-dir` and `--agent-id` flags; the same days added an MCP Dockerfile and llms-install.md for registry listings and connect fixes verifying agent instruction and skill paths.
The paper claims 89.8 percent on LongMemEval and 87.1 percent on LoCoMo through Moorcheh's Information Theoretic Search engine, with datasets and a harness published on Hugging Face.
The Hacker News record is modest: a 14-point thread in June 2026 (11 comments) and a 3-point Mem0-migration story in September.
**The fork-to-star ratio (about one fork per three stars as of 2026-10-11) is far above every peer in this category, which makes the raw engagement numbers harder to read than the star count suggests.**

## Strengths

- **It manages rather than stores**: nightly consolidation, contradiction surfacing for review, policy-driven expiry with restore, and pre-task briefing are scheduled behaviors, which most members here leave to your application code.
- The README's benchmark caveat is the category's most self-critical: it says cross-project scores are not comparable and to treat every number, including its own, as directional.
- Estate portability is first-class: OKF markdown export, one-command migration in from five named rivals, and a working format the README calls deliberately implementable by competitors.
- The fully local path runs Docker plus Ollama with no account, scoped per-agent namespaces, and confidence plus provenance stamps on every belief.

## Cautions

- **The headline numbers are the vendor's own paper**: no independent run exists, and the README's own caveat concedes the configuration decides the score.
- The free cloud key is a Moorcheh account funnel (100,000 operations), and no paid tier is published in the fetched surfaces, so the hosted economics are unknown.
- A 0.2.x project with the team concentrated at one vendor, so bus factor and roadmap risk come with the age.
- The fork-to-star anomaly (734 forks on 2,311 stars) deserves a second look before citing adoption.

## Pricing

Local mode is free under the Apache-2.0 license (Docker plus Ollama, no account).
The Moorcheh Cloud backend has a free key tier with 100,000 operations per the docs.
No paid tier is published in the fetched surfaces, as of 2026-10-11.

## Compared to

- [Hindsight](../hindsight/index.md): both consolidate and learn rather than pile up rows; Hindsight serves memory as an API you call, Memanto runs as an agent above whichever stores you already have.
- [mem0](../mem0/index.md): the adoption leader's SDK is the pipeline Memanto positions itself above, and the migrate command imports Mem0 estates directly.
- [Memoryfields](../memoryfields/index.md): both make plain markdown the portable truth; Memoryfields is a spec with minimal tooling, Memanto is a running manager that emits OKF markdown.

## Bottom line

Recommended for engineers running three or more agents across CLIs who want contradictions and expiry handled on a schedule and will accept a young vendor-led dependency.
Not for anyone needing independent benchmark evidence, a published commercial ladder, or a multi-tenant hosted service.
My disagreeable claim: the management layer, not the store, is where memory products will actually compete, and Memanto is the clearest early bet on that position.

## Changes
- 2026-10-11 - Created from the 2026-10-11 Awesome-Agent-Memory entrant scan, with seven fetched sources and the self-published-benchmark-plus-fork-ratio profile recorded as the critical angle.
- 2026-10-24 - Rotation re-verification: every cited URL re-fetched live (repository API, README with the self-critical benchmark caveat still present, docs, arXiv paper, PyPI, Hacker News search), and recorded v0.2.30 (October 23): `memanto connect` now sets up the project's MCP server for Claude Code, Codex, Cursor, and GitHub Copilot with pre-approved tools, and MCP remember calls require type, confidence, and provenance; PyPI in sync at 0.2.30, npm lagging at 0.2.29.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart markup: the light-theme source carried the dark-theme parameter; it now points at the default chart.
- 2026-10-28 - Recorded the MCP-first Claude Code integration (claudecode-memanto v0.1.2, 2026-10-27): the install now registers the memanto MCP server with pre-approved tools, matching the connect command's project-dir and agent-id flags, plus registry packaging and connect path fixes; the push date refreshed to 2026-10-27.
- 2026-10-30 - Recorded v0.2.31 (October 29, PyPI and npm both in sync): caller attribution unified around `--source` (breaking: `--tool` removed from recall and answer), connect instruction and skill path fixes across agents, and session-cache plus OKF import edge-case fixes.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched live (repository API and README, docs, arXiv paper, PyPI, the HN search, the entrant source), PyPI still at 0.2.31 with about 44 releases, the HN record unchanged (14-point June 2026 thread, 3-point September migration story), and the post-October default-branch work is minor: Composio custom tools, a filterable agent dropdown in the connect modal, and an MCPB manifest so memanto-mcp installs in Claude Desktop; the push date refreshed to 2026-11-05.
- 2026-11-11 - Volatile re-verification: the push date refreshed to 2026-11-09 on two default-branch commits (memory formatting deferred until after filtering, and a contributor credit); nothing material.
- 2026-11-13 - Volatile re-verification: the pending Kimi Code connect integration and the OKF unquoted-YAML-date import fix recorded (November 12); nothing released, PyPI still at 0.2.31, and the push date refreshed to 2026-11-13.
- 2026-11-17 - Volatile re-verification: the Kimi Code connect integration shipped as integrations/kimicode/v0.1.0 (2026-11-13, published after the prior run's fetch), the README's connect table now names fifteen coding CLIs, and the pending November 16 eve fix recorded (recall using supported eve 1.0 events); nothing else released, PyPI re-verified at 0.2.31, and the push date refreshed to 2026-11-16.
- 2026-11-19 - Recorded v0.2.32 (November 18, PyPI and npm both in sync): Kimi Code across connect, MCP setup, attribution, and the Web UI, Composio custom tools in the TypeScript SDK, the Claude Desktop MCPB bundle, the eve 1.0 update, OKF date preservation, and the breaking recall defaults (limit 50, similarity floor 0.1); the push date refreshed to 2026-11-18.
- 2026-11-20 - Recorded v0.3.0 (November 20, PyPI and npm both in sync): Memanto Cloud as a first-class hosted backend with browser sign-in and one-command local-to-cloud moves, `memanto use` replacing `memanto config backend` (breaking), a desktop widget, interactive connect, per-project tags, per-tool writer attribution in Cloud, and the session catch-up, with session auto-renew and auto-recreate replaced by the off-by-default auto-activate switch (breaking); the push date refreshed to 2026-11-20.
- 2026-11-25 - Recorded v0.3.1 (November 24, PyPI in sync at 0.3.1): `memanto serve` on Memanto Cloud (local response formats, local sessions, no Moorcheh fallback, 502 on a rejected key), the CLI defaulting to api.memanto.ai, and the auto-activate upgrade fix; the push date refreshed to 2026-11-24.
- 2026-11-27 - Recorded v0.3.2 (November 26): the LangGraph, Langfuse, and CrewAI integrations on Memanto Cloud with the local fallback kept, and the relicensing from MIT to Apache-2.0 (definition, Status, and Pricing corrected); the push date refreshed to 2026-11-27.
- 2026-12-01 - Volatile re-verification: no release after v0.3.2 and no default-branch commit since the November 26 release (the pushed_at movement to 2026-11-30 is side branches); the push date refreshed.
- 2026-12-03 - Volatile re-verification: no release after v0.3.2; recorded the pending December 1-to-2 default-branch batch (the Python, TypeScript, and Go SDKs and the MCP server at 0.1.6 moved to hosted Memanto); the push date refreshed to 2026-12-02.
- 2026-12-05 - Recorded v0.3.3 (December 3): the Python, TypeScript, and Go SDKs on Memanto Cloud with the local fallbacks kept, and `memanto-mcp` 0.1.6 and `claudecode-memanto` 0.1.3 following with the hosted MCP endpoint listed in `server.json`; the definition's named CLI list refreshed to the README's current thirteen connect targets (the count unchanged, Gemini CLI and Roo out, Devin Desktop, Kimi Code, and Pi in); the license re-read as Apache-2.0 after the README and license cleanup (#2166); the push date refreshed to 2026-12-04.
- 2026-12-09 - Volatile re-verification: no release after v0.3.3; the December 7 default-branch batch is docs-only (a security policy and a DolphinBench note) beside a prior-contributor credit; the push date refreshed to 2026-12-08.
- 2026-12-11 - Recorded v0.3.4 (December 10, PyPI in sync at 0.3.4): the Kimi Code, Hermes Agents, and Pydantic AI integrations joined Memanto Cloud (kimicode-memanto 0.1.1 working out of the box with `memanto login` or `MEMANTO_API_KEY` and shipping the downloadable Kimi Code plugin bundle while keeping Moorcheh and on-prem for local setups, hermes-memanto 0.1.2 fixing plugin README packaging on install, and memanto-pydantic-ai v0.1.1), with the three integration packages relicensed under Apache-2.0; the push date refreshed to 2026-12-10.
- 2026-12-14 - Rotation re-verification: every cited URL re-fetched live (the repository, raw README, docs, the arXiv paper, PyPI, the HN search, the TeleAI source, the chart endpoints) with one dead source handled: api.memanto.ai, cited as the v0.3.1 release's CLI default, answers 404, so the prose carries the dated reading with the release record standing; the README's connect count re-read at thirteen targets as of 2026-12-14 (the claim unchanged); no release after v0.3.4.
- 2026-12-17 - Volatile re-verification: no release after v0.3.4; the December 16 default-branch addition is docs-only (an @origenstech prior-contributor credit); the push date refreshed to 2026-12-16.
- 2026-12-18 - Volatile re-verification: no core release after v0.3.4 (PyPI in sync at 0.3.4); the integrations/vapi/v0.2.0 tag (December 17) joined the integration-tag train, memanto-vapi running on Memanto Cloud with a single API key (extraction on Cloud's server, no LLM key to manage) and shipping the caller-scope isolation fix from #2094 that memanto-vapi 0.1.0 on PyPI lacks; the push date refreshed to 2026-12-17.
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched live (the repository, raw README, docs, the arXiv paper, PyPI, the HN search, the TeleAI source, and the chart endpoints) with the dead-source reading extended (api.memanto.ai no longer resolves at all, where it answered 404 at the 2026-12-14 check, and the preflight-allow marker added to its line; mcp.memanto.ai answers 401 unauthenticated as its auth gate); recorded the integrations/vapi/v0.2.0 release object (December 17, published after the December 17 pass, the memanto-vapi integration running on Memanto Cloud behind a single Memanto API key) beside v0.3.4, still the latest product release with PyPI in sync at 0.3.4; the push date re-check refreshed to 2026-12-18.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live (the repository, raw README, docs, the arXiv paper, PyPI, the HN search, and the chart endpoints; mcp.memanto.ai answering 401 unauthenticated is its auth gate, already recorded, and api.memanto.ai is still gone with its preflight-allow marker standing), PyPI re-verified in sync at 0.3.4 with no release after integrations/vapi/v0.2.0, and the README's headline re-read at its new 38-integrations claim beside the unchanged thirteen connect targets; no facts changed.

- 2026-12-31 - Rotation re-verification: every cited URL re-fetched live (the repository, raw README, docs, the arXiv paper, PyPI, the HN search, and the chart endpoints), with the dead-source readings standing (api.memanto.ai still gone with its preflight-allow marker, mcp.memanto.ai 401 unauthenticated as its auth gate); no facts changed (no release after integrations/vapi/v0.2.0, the repository quiet since 2026-12-18); the push date re-check refreshed to 2026-12-18.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [Hindsight](../hindsight/index.md) - the API-serving consolidation engine Memanto wraps a manager around
- [mem0](../mem0/index.md) - the hosted pipeline it positions above and imports from
- [Memoryfields](../memoryfields/index.md) - the portable-format sibling of the OKF export
- [File-based agent memory](../file-based-agent-memory/index.md) - the convention whose rot-without-pruning problem the expiry policies automate

## References

- https://github.com/moorcheh-ai/memanto - repository, MIT, 2,311 stars, 734 forks, created 2026-03-23, pushed 2026-10-09, verified through the GitHub API as of 2026-10-11
- https://raw.githubusercontent.com/moorcheh-ai/memanto/main/README.md - the memory-agent model, the six behaviors, 13 memory types, OKF export, the migrate command, local mode, and the benchmark caveat
- https://docs.memanto.ai - the two backends (Moorcheh Cloud free key, on-prem Docker plus Ollama), install paths, and SDK references
- https://arxiv.org/abs/2604.22085 - the paper (April 2026): typed semantic memory, information-theoretic retrieval, and the 89.8/87.1 claims
- https://pypi.org/pypi/memanto/json - memanto 0.2.31 (2026-10-29), about 44 releases (re-verified 2026-11-07)
- https://github.com/moorcheh-ai/memanto/releases/tag/v0.3.1 - `memanto serve` on Memanto Cloud, the default API address, and the auto-activate fix (2026-11-24)
- https://hn.algolia.com/api/v1/search?query=memanto&tags=story - the discussion record (14-point June 2026 thread, 3-point September migration story)
- https://github.com/TeleAI-UAGI/Awesome-Agent-Memory - the entrant source that surfaced it, as of 2026-10-11
