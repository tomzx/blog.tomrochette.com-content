---
title: Funes
created: 2026-10-16
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, memory, agent-memory, session-memory, local-first, mcp, hugging-face]
readability: 3
audience_notes: >
  Engineers running several coding agents who want recall of what past sessions actually
  said, without an LLM rewriting it into facts.
  Assumes you know what embeddings, BM25, and MCP are.
---

Funes is Hugging Face's Apache-2.0 Rust binary that indexes past sessions from Claude Code, Codex, pi, and Hermes into one local Lance dataset of verbatim chunks, and serves them back through pull-only recall where every hit carries exact session-and-turn provenance.

**Its bet is that memory should defer to the reader: nothing is distilled at write time, recall happens only when asked, and the actual passage, not a summary, is what comes back.**

## What it is

A single binary from Hugging Face, built and mostly written by David Corvoysier (dacorvo): indexing is a deterministic pipeline (parse, chunk, embed with a pinned local model, write to a Lance dataset), so no model summarizes or extracts facts on the way in.
Each memory fixes one embedding model (an English or a multilingual one, chosen at first index); recall fuses vector and BM25 search, reranks a deep pool with a local cross-encoder, and reweights hits by recency.
`funes add` wires an agent in one command: the read tools, per-turn indexing hooks, and, with a memory bound, publication at session boundaries to a Hugging Face dataset repo you own, private by default.
Beyond the four maintained integrations the surfaces are a read-only MCP server (recall, get, status), a JSONL turns format any producer can write, and community integrations for OpenCode and jcode maintained by their authors.

## Status

**Active, young, and moving fast, with adoption that is still mostly repository stars.**
569 stars, 55 forks, and 5 open issues and pull requests on a repository created 2026-06-18 and pushed 2027-01-01 (side branches; the v1.16.0 release commit stays the newest default-branch commit, zero commits past the tag), Apache-2.0, stars as of 2026-11-25 (GitHub API, push date re-checked 2027-01-01); the star figure keeps its dated baseline).
The release train runs weekly: v1.7.0 memories compaction (2026-10-07), v1.8.0 multilingual embedder (2026-10-08), v1.9.0 GPU indexing and host binding (2026-10-14), v1.9.1 (2026-10-20) a small maintenance release, v1.10.0 (2026-11-01), v1.11.0 (2026-11-05), v1.12.0 (2026-11-10), v1.13.0 (2026-11-26), v1.14.0 (2026-12-01), and v1.15.0 (2026-12-09), with dacorvo holding 948 of the 1,007 recorded contributions across thirteen contributors.
v1.10.0 ships the previously pending work and replaces the legacy BGE reranker with GTE modernbert: the reranker now runs whenever the pool is larger than the requested hits, which under the defaults (k 8, candidates 30) means always, and a memory's prompt language is detected at indexing time, stored, and used as a hint for query language on recall, with no reindex needed but a roughly 600 MB reranker download on first recall.
Post-release fixes (2026-11-01 and 02) align Hub token discovery with hf-hub's rules (including a blank disable value), keep a first push owed when a memory was emptied since, and read remote row counts off the manifest for status.
v1.11.0 (November 5) sharpens vector search with Lance's index refine, repairs an index refresh that left rows out, and bumps rmcp to 3.8.0 for MCP protocol compliance, Lance to 13.0.0, and hf-hub to 1.0.0.
v1.12.0 (November 10) changes what a recall reply carries: instead of snippets of the surrounding chunks, it returns the user and assistant prose that starts and ends the matched exchange, which on the project's own funes-recall benchmark puts the answer in the reply for 185 of 242 questions against 145 for the passages alone, at about 6.5k characters (roughly 1.5k tokens) and 0.25 seconds of added median latency; `funes recall --neighbors` is dropped and `--oneline` is added, and the pending post-release work gives each block type an equal share of the recall pool; the pending work extended on 2026-11-12 with equal-score rank stabilization and the search score column left to the dataset.
The pending work extended on 2026-11-13: a stored block keeps the pieces it was first stored with, and a block's tool name is redacted along with its text.

The pending work shipped as v1.13.0 (November 26): secret redaction moves from `funes index` to `funes push`, so indexing runs faster and the local memory keeps credentials as written while `funes push` publishes redacted blocks, recall gives each block type an equal share of the reranked pool, equal-score ranks are stabilized, a block's tool name is redacted along with its text, and a command that finds the memory busy exits 75 instead of 1; no reindex is needed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=huggingface/funes&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=huggingface/funes&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=huggingface/funes&type=date&legend=top-left" />
</picture>

The November 30 pending batch and the December 1 bind work shipped as v1.14.0 (December 1, no reindex): funes runs natively on Windows 10 and 11 (x86-64) with the Claude Code, Codex, and pi integrations installing there, `funes mcp` releases the embedder and the reranker after 15 idle minutes instead of holding about 1 GB per agent session (the next recall loads them again in under a second), `funes bind` checks a memory before binding the host to it so a typo or an unreadable repository no longer moves every agent, and on a bound host `funes add <agent> <memory>` refuses any memory but the bound one, with `funes bind <memory>` the one command that changes it; Metal weights are kept once in a GPU buffer and a failed integration setup says how to recover.

v1.15.0 (December 9) shipped the December 7-to-8 pending batch with `funes export` writing a memory's sessions as ATIF v1.7 trajectory files, one file per session, and v1.16.0 (December 30, published after the December 29 rotation read the train at v1.15.0, the lead moved) runs the embedder and the reranker on an NVIDIA GPU on Linux when it finds the driver and cuBLAS, on the CPU otherwise or when `CUDA_VISIBLE_DEVICES=` is set empty (#334); zero commits sit past the v1.16.0 tag.

The default branch moved on again (December 3 to 4, no release after v1.14.0): the recall-eval benchmarks drop `score_recall`, `sweep_rerank`, and `ranked_hits`, pull requests must state a use case, the integrations badge shows in the README and add.md, the supported-agent list is no longer repeated (agy joins the maintained agents, with a nightly run against it), and the UI slices session id prefixes by character in recall headers.
The default branch moved on after it (December 2, unreleased): Hub requests carry the operating system in the User-Agent (the os tag dropped under `DO_NOT_TRACK`, the README listing the tags in the order funes sends them), and `funes mcp` asks the agent to recall the user's guidelines before a new action.

The September 3 announcement drew two small Hacker News threads (11 and 6 points, one comment each) and little else, and as of 2026-10-16 the category's own Awesome-Agent-Memory list does not carry it, so the footprint is the repository, the published demo dataset (102,407 chunks, 1,370 downloads last month, updated 2026-11-16), and one adversarial measurement.
The sharpest critical material is partly the project's own: RATIONALE.md reports that a batch of recall-quality enhancements (abstention thresholds, MMR diversity, near-duplicate collapse, semantic expansion, deeper pools) moved recall not at all against its labeled anchor, and that the shipped cross-encoder scored no better than the fused order at seconds per recall.
The README discloses that every Hub request carries an anonymous install id (opt out with `DO_NOT_TRACK=1` or `FUNES_NO_TELEMETRY=1`), and the installer's checksum shares the bucket it verifies, so it does not authenticate the source.
In the announcement comments, deja's author measured funes 1.3.0 on 19,195 sessions: hit@1 9 of 100 with defaults at 6.3 seconds per query after a 2h03m index, against plain-BM25 deja at 18 of 100 in 24 milliseconds, and the maintainer's reply concedes BM25 matches on lookup-style corpora, arguing funes pays off when the answer is hard to find.

## Strengths

- **Verbatim memory with provenance**: every hit is the passage as written, citing its session and turn, and `get` reassembles the full turn, so nothing depends on an extraction model's fidelity.
- One memory spans four harnesses and any MCP client, and every hit names the agent it came from, so switching agents loses nothing.
- **The Hub layer is the category's novel move**: your memory publishes as a dataset repo you own (private by default), which gives cross-machine and team recall through storage you control instead of a memory service account.
- Publishing fails closed: credentials are redacted by `funes push` since v1.13.0 (at index time before it, so the local memory now keeps credentials as written), an always-on TruffleHog-backed gate withholds any chunk still holding a secret, and `funes scrub` cleans rows already stored.

## Cautions

- **The project's own A/B runs found its retrieval extras buy cost, not recall**: the cross-encoder scored no better than the fused order at seconds per recall, and the outside measurement put queries at 6.3 seconds against plain BM25's 24 milliseconds.
- The default 30-day recency half-life halved rank-1 on history older than a month in that measurement, and most of a long-lived corpus is older than a month.
- Pull-only recall means the agent must choose to ask: nothing resurfaces a past failure unprompted, which is the behavior injection-style memory exists to provide.
- **The push gate cannot unpublish**: a secret that reached a remote memory persists in dataset history until you rotate the credential, scrub, delete the repo, and repush, per SECURITY.md.
- A memory binds one embedding model, so changing models means rebuilding (the memory is a disposable derived artifact, and the transcripts remain the source of truth), and the community OpenCode and jcode integrations are author-maintained with no review from Hugging Face.
- Recalling from someone else's published memory is untrusted input: SECURITY.md itself warns a malicious memory could carry prompt injection, and advises per-call reads over binding.

## Pricing

Pricing does not apply: the binary is free and Apache-2.0 with no hosted tier.
Embedding and reranking run on your hardware, and the optional Hub layer stores the dataset in your own account under ordinary Hub limits and your own token scopes.

## Compared to

- [PLUR](../plur/index.md): the opposite contract on timing, where PLUR injects shared engrams automatically and funes never volunteers anything, answering only when called; sharing rides your own Hub dataset repo rather than git remotes.
- [claude-mem](../claude-mem/index.md): the capture-and-compress school, per harness, with your tokens doing the distilling; funes spans four harnesses on one verbatim index and spends no tokens at ingest.
- [deja](../deja/index.md): the other no-LLM local recall engine, retroactive over forty-plus agents' transcripts where funes hooks four harnesses live, with a documented head-to-head in the announcement comments that deja's plain BM25 won on speed and hit@1 for lookup questions.

## Bottom line

**Recommended for engineers running Claude Code, Codex, pi, or Hermes (or any MCP client) across several machines who want auditable recall of what was actually said, and a team or public memory living in a Hub dataset they own.**
Not for workflows that need memory surfaced without being asked, for users who need sub-second recall over large corpora today, or for anyone unwilling to opt out of the install-id telemetry (or to skip publishing sessions that might hold an unredacted secret).

## Changes

- 2026-10-16 - Created from the 2026-10-16 cross-category resolution (the HermesGate small-but-distinct precedent), with twelve fetched sources and the negative self-run A/B results, the deja author's adversarial measurement, and the missing independent coverage recorded as the critical angle.
- 2026-10-24 - Recorded v1.9.1 (October 20), a small maintenance release on the weekly train (recall now ends with what to try when hits miss, a `--repo` flag, and bind and refresh fixes).
- 2026-10-27 - Rotation re-verification: every cited URL re-fetched live (all twelve reachable), no release after v1.9.1, the repository snapshot refreshed (pushed 2026-10-22, 51 forks, 11 open issues), and the contribution snapshot refreshed to dacorvo's 873 of 927 recorded contributions across twelve contributors.
- 2026-10-30 - Recorded the pending-release main-branch work since v1.9.1 (October 27 and 29): per-memory language counts surfaced in status, push, and miss lines, and reranking extended to any pool larger than the hits with a bench pool-size sweep.
- 2026-11-03 - Recorded v1.10.0 (November 1): the pending work shipped, the legacy BGE reranker replaced by GTE modernbert (always active under the default k 8 and candidates 30), and prompt language detected at index time and used as a recall hint, no reindex required; the repository snapshot refreshed (pushed 2026-11-03).
- 2026-11-07 - Recorded v1.11.0 (November 5): vector search sharpened with Lance's index refine, an index-refresh fix for refreshes that left rows out, and rmcp 3.8.0, Lance 13.0.0, and hf-hub 1.0.0 bumps; the push date refreshed to 2026-11-06.
- 2026-11-11 - Recorded v1.12.0 (November 10): recall replies now carry the bounding exchange prose instead of chunk snippets (185 of 242 benchmark questions answered in the reply versus 145, at about 1.5k tokens and 0.25 seconds added median latency), `--neighbors` dropped and `--oneline` added, and the pending recall-pool equal-share work recorded; the push date refreshed to 2026-11-10.
- 2026-11-13 - Volatile re-verification: the pending work extended (November 12, equal-score rank stabilization and the review score column left to the dataset); no release after v1.12.0, and the push date refreshed to 2026-11-12.
- 2026-11-19 - Rotation re-verification: every cited URL re-fetched live (all twelve reachable, the HF pages through the fetch tool), no facts reversed; the pending work extended on 2026-11-13 (stored blocks keep the pieces they were first stored with, and block tool names redacted along with their text), the repository snapshot refreshed (default branch pushed 2026-11-13 with the 2026-11-18 pushed_at movement a side branch, 55 forks, 5 open issues and PRs), the contribution snapshot refreshed to dacorvo's 948 of 1,007 recorded contributions across thirteen contributors, and the demo dataset refreshed (102,407 chunks, 1,370 downloads last month, updated 2026-11-16).
- 2026-11-25 - Volatile re-verification: the two default-branch commits since November 13 are chores (a rust-cache dependency bump, and a Show HN draft committed by mistake and removed); v1.12.0 stays the latest release, and the push date refreshed to 2026-11-24.
- 2026-11-27 - Recorded v1.13.0 (November 26): secret redaction moved from `funes index` to `funes push` (faster indexing, the local memory keeps credentials as written), each block type's equal share of the reranked recall pool, equal-score rank stabilization, tool-name redaction, and exit 75 on a busy memory; no reindex.
- 2026-12-01 - Volatile re-verification: no release after v1.13.0; recorded the pending November 30 default-branch batch (MCP models released after 15 idle minutes, the shared model cache moved out of recall, Metal weights kept once in a GPU buffer); the push date refreshed to 2026-11-30.
- 2026-12-03 - Recorded v1.14.0 (2026-12-01): native Windows 10 and 11 support with the Claude Code, Codex, and pi integrations installing there, `funes mcp` releasing the embedder and reranker after 15 idle minutes, `funes bind` checking a memory before binding, and `funes add` on a bound host refusing any memory but the bound one (no reindex); the November 30 pending batch is marked shipped; recorded the pending December 2 default-branch batch (the operating system in the Hub User-Agent, dropped under `DO_NOT_TRACK`, and the MCP server asking the agent to recall the user's guidelines before a new action); the push date refreshed to 2026-12-02.
- 2026-12-05 - Volatile re-verification: no release after v1.14.0; recorded the pending December 3-to-4 default-branch batch (recall-eval benchmark refactors, a use case required in pull requests, agy among the maintained agents with a nightly run, and the recall header fix); the push date refreshed to 2026-12-04.
- 2026-12-09 - Volatile re-verification: no release after v1.14.0; recorded the pending December 7-to-8 default-branch batch (`funes export` reconstructing sessions into ATIF v1.7 trajectories with one agent step per response, `scan_chunks` and `chunk::unrender`, the working directory stored in chunks.lance beside tool_use_id and the model and is_error turn fields, and `--repo` matching a session's every turn); the push date refreshed to 2026-12-08.
- 2026-12-11 - Recorded v1.15.0 (December 9): the December 7-to-8 pending batch shipped (`funes export` writing a memory's sessions as ATIF v1.7 trajectory files with one agent step per response, `scan_chunks` and `chunk::unrender`, the working directory stored in chunks.lance beside tool_use_id and the model and is_error turn fields, and `--repo` matching a session's every turn) with two post-release commits (each dependency built as one codegen unit, and a re-logged turn's copies kept apart when rebuilding blocks); the push date refreshed to 2026-12-10.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live (the blog post, the memory dataset, the raw README, SECURITY, RATIONALE, and add docs, the integrations community file, and the HN footprint search), with the repository and releases endpoints re-read through authenticated gh api where the anonymous fetch answered 403; no facts changed (v1.15.0 stays the latest release and the repository's push stands at 2026-12-11); the push date refreshed to 2026-12-11.
- 2026-12-15 - Volatile re-verification: no release after v1.15.0; the pending batch extended from two to 11 commits past the tag (the build dropping protoc, the English stop words pinned to NLTK's list, a text-index rebuild that leaves its stop words to lance with the note reworded before the rebuild, the multilingual stop words pinned to lance 13's list, and the review comments trimmed with their reasons moved inline); the push date refreshed to 2026-12-14.
- 2026-12-16 - Rotation re-verification: every cited URL re-fetched live (the repository, releases, and contributors API endpoints, the raw README, RATIONALE, add.md, and SECURITY, the Hub dataset page and blog post, the integrations community file, and the HN searches), no release after v1.15.0; the pending batch extended to 24 commits past the tag (December 15-to-16: the CUDA train running the embedder and the reranker on NVIDIA GPUs with the GPU freed when the models release, a scored cuda bench, and the review cycle pinning stop words to NLTK's English list and lance 13's multilingual list around text-index rebuilds, lance bumped to 15.0.0, recall probing every partition of the vector index, and the AWS-runner CI fixes); the push date refreshed to 2026-12-16.
- 2026-12-18 - Volatile re-verification: no release after v1.15.0 and no default-branch commit past the recorded December 15-to-16 batch (the pushed_at movement to 2026-12-18 sits outside the default branch); no facts changed.
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched live (the repository, the contributors and releases endpoints, and the chart endpoints), no facts changed (no release after v1.15.0, the repository quiet since 2026-12-18); the push date re-check refreshed to 2026-12-22.
- 2026-12-26 - Volatile re-verification: no release after v1.15.0 and no default-branch commit past the recorded 24 (its newest commit stays the December 16 CI-runner review, with the pushed_at movement to 2026-12-25 sitting outside the default branch); no facts changed.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched live (all twelve reachable); no fact the note records moved (v1.15.0 (December 9) still the newest tagged release and the pushed_at movement to 2026-12-25 still sitting outside the default branch).
- 2026-12-31 - Volatile re-verification: recorded v1.16.0 (December 30, published after the December 29 rotation read the train at v1.15.0, the lead moved, zero commits past the tag): the embedder and the reranker running on an NVIDIA GPU on Linux when the driver and cuBLAS are found, on the CPU otherwise or when `CUDA_VISIBLE_DEVICES=` is set empty (#334); the Status paragraph for the v1.15.0 record of December 11 landed beside it (extends the 2026-12-05 zep line); the push date refreshed to 2026-12-31.
- 2027-01-01 - Volatile re-verification: no release after v1.16.0 and zero commits past the tag (the pushed_at movement to 2027-01-01 sits outside the default branch); no facts changed.

## See also

- [Memory Feature Matrix](../memory-feature-matrix/index.md) - the category comparison this note joins
- [PLUR](../plur/index.md) - the injection counterpart to the pull-only contract
- [claude-mem](../claude-mem/index.md) - the capture-and-compress school this design refuses
- [deja](../deja/index.md) - the retroactive no-LLM recall engine whose author measured funes
- [agentmemory](../agentmemory/index.md) - the other local cross-harness memory server

## References

- https://api.github.com/repos/huggingface/funes - repository metadata: 569 stars, 48 forks, 12 open issues, created 2026-06-18, pushed 2026-10-16, Apache-2.0, Rust, as of 2026-10-16
- https://raw.githubusercontent.com/huggingface/funes/main/README.md - architecture, installer and its checksum caveat, commands, install-id telemetry disclosure, Hub publication, and the turns format
- https://api.github.com/repos/huggingface/funes/releases - the release train: v1.7.0 (2026-10-07), v1.8.0 (2026-10-08), v1.9.0 (2026-10-14), v1.9.1 (2026-10-20), re-fetched 2026-11-03 through v1.10.0 (2026-11-01)
- https://api.github.com/repos/huggingface/funes/contributors - dacorvo's 841 of 891 recorded contributions
- https://raw.githubusercontent.com/huggingface/funes/main/docs/RATIONALE.md - the four design choices, the provider-field critique, and the negative A/B results on recall enhancements and the cross-encoder
- https://raw.githubusercontent.com/huggingface/funes/main/docs/add.md - the four supported agents, memory binding, private-by-default repos, the TruffleHog fail-closed push gate, and the read-only MCP server
- https://raw.githubusercontent.com/huggingface/funes/main/SECURITY.md - the three-layer secrets defense, the cannot-unpublish caveat, scrub, and the third-party-memory prompt-injection warning
- https://raw.githubusercontent.com/huggingface/funes-integrations/main/COMMUNITY.md - the four maintained integrations and the community OpenCode and jcode listings
- https://huggingface.co/datasets/huggingface/funes-memory - the published demo memory: 71,648 chunks, BAAI/bge-small-en-v1.5, 168 MB, 865 downloads last month, as of 2026-10-16
- https://huggingface.co/blog/funes - the 2026-09-03 announcement by David Corvoysier, the handoff-versus-recall benchmark, and the comment thread carrying deja's adversarial measurement and the maintainer's reply
- https://hn.algolia.com/api/v1/search?query=funes%20huggingface&tags=story - the footprint scan: two small threads (11 and 6 points, one comment each), September only, as of 2026-10-16
- https://raw.githubusercontent.com/TeleAI-UAGI/Awesome-Agent-Memory/main/README.md - the category's mapped source list, which does not carry funes as of 2026-10-16
