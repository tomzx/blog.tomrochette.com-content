---
title: Open SWE
created: 2026-11-07
updated: 2026-12-16
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, software-factory, async-coding-agent, langchain, multi-agent]
readability: 3
audience_notes: >
  Engineers comparing platform factories that turn issues, Slack threads, and PR conversations into
  delivered pull requests. Assumes you know what a sandbox, a graph server, and a middleware hook are.
---

Open SWE is LangChain's MIT-licensed asynchronous coding agent, rebranded Robin, that takes work from GitHub issues and PR conversations, Slack threads, Linear issues, or a dashboard, and returns investigated, sandbox-implemented, validated pull requests.

## What it is

**A platform factory built on Deep Agents and LangGraph: the graph owns the thread loop, and a middleware backstop makes the PR step deterministic.**
A deployment is one origin: a LangGraph server running the declared graphs, a FastAPI app owning webhooks and the dashboard API, and the web dashboard, joined by Robin Desktop (macOS release downloads and a Homebrew cask) and the bundled `robin` CLI (`oswe` kept as a compatibility alias).
Each conversation thread gets a persistent Linux sandbox (LangSmith is the default sandbox and tracing provider, with Modal, Daytona, and Runloop configurable per the launch post), and follow-ups reuse the thread's context and sandbox.
Around the loop it adds on-demand or opt-in automatic PR review that learns repository-specific review preferences, `/baby-sit` monitoring that diagnoses CI failures and reruns only evidence-backed flaky jobs, and read-only PR chat for investigation, with MCP tools drawn from LangSmith Managed Tools kits (the owner's personal kit in private threads, Robin's bot kit otherwise), per the README as of 2026-12-07.
It is built by LangChain, and the README states plainly that it is under active development, not accepting issues or external contributions, and that correctness, stability, and compatibility are not guaranteed.

## Status

Active and heavily pushed: 11,177 stars since creation on 2025-05-21, pushed 2026-12-16, MIT, per the GitHub API as of 2026-12-16.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=langchain-ai/open-swe&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=langchain-ai/open-swe&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=langchain-ai/open-swe&type=date&legend=top-left" />
</picture>

**The arc runs from framework to product: the March 2026 launch post sold Open SWE as an open-source framework capturing the internal-agent patterns of Stripe's Minions, Ramp's Inspect, and Coinbase's Cloudbot, and by November 2026 the README sells Robin, a software factory, with the rebrand carried through desktop releases (Robin Desktop v0.3.28 of 2026-12-15 the newest stable desktop tag, published without release notes after v0.3.27 of 2026-12-10, the same-day v0.3.25 and v0.3.26 of 2026-12-09, and v0.3.24 of 2026-12-07, a nightly train above it), docs, and the CLI.**
**Robin Desktop v0.3.27 (2026-12-10, 40 commits past v0.3.26, published without release notes like its two predecessors and grounded through the by-tag compare) posts an approved Slack reply back to the original thread on the approver's click, delivers background completions on threads without GitHub, moves file-sharing and pull-request-screenshot rules into a pr-screenshots skill and the Dashboard UI Map from the system prompt into a built-in skill, holds prompt sections to a character budget in CI, and batches the sidebar's delegated-worker reads; main's 2026-12-10 fixes follow it (Gemini no longer drops call_tool arguments and ends runs silently, a provider decline is told to the user instead of switching models, transient sandbox boot and proxy probe failures retried), per the compare endpoint and commit history.**
**Main's 2026-12-11 to 2026-12-13 work (released in desktop-v0.3.28) adds owner-approved skill attachments in the automation editor, temporarily disables Gemini during an incident, pins FastMCP at 4.2.8 for its OAuth collections, batches the Slack turn and thread-list reads, prevents duplicate expedited review cards, falls back to the listing command when a sandbox file-API listing stalls, leaves Slack follow-ups queued behind a running turn out of the first-reply alerts, skips work-dir probes on known managed sandboxes, and carries the routine dependency bumps, per the commit history.**
**Robin Desktop v0.3.28 (2026-12-15, 155 commits past v0.3.27, published without release notes and grounded through the by-tag compare) ships the batches main carried since v0.3.27, ending at model selection for personal automations, the newest commit the compare names, per the compare endpoint and commit history.**
**Main's 2026-12-16 work (unreleased past v0.3.28, the nightly train carrying it) moves authentication to per-run agent access tokens: the runtime mints the token, a person's access is decided by minting one, Robin calls models and managed tools as the run's owner with it, and trace routing groups are read with it; commands a person runs default to Play cards, and a person's threads stay theirs after they link GitHub, per the commit history.**
**Robin Desktop v0.3.23 (2026-12-03, 106 commits past v0.3.22) adds a one-approval migration from Claude Code and Codex with an offer to import a local setup, shows a run's estimated cost while it runs, exchanges an osw_session for LangSmith credentials, requires human review for agent prompt changes, retires Corridor, and fixes stacked-pull-request conflict checks against the stack base and stale merge-queue entries, per the compare endpoint and commit history.**
The HN footprint is one launch-day story at 111 points (2025-08-08, submitted by a LangChain member) with light discussion, about five top-level comments, so the star count runs far ahead of the debate.

## Strengths

- **The loop includes what happens after the PR**: review comments, CI failures, and feedback re-enter the same thread, which most members of this category leave to humans.
- Determinism where it matters: the `open_pr_if_needed` middleware commits and opens the PR the agent forgot to, a safety net most prompt-driven loops lack.
- **The trust model is documented with unusual candor**: the installation-wide GitHub App credential model and its consequences are named in the installation guide, not buried.
- Every major component is pluggable (sandbox, model, tools, triggers, middleware), and the launch post ships a decision table against the Stripe, Ramp, and Coinbase internals it imitates.

## Cautions

- **Running it as-is requires LangSmith's Managed Deep Agents**, LangChain's own hosted harness runtime (beta as of 2026-11-07); the README's alternative is forking and adapting the code to your own runtime.
- **One deployment is one trust boundary**: coding sandboxes normally use the GitHub App's installation-wide credentials, so repository-level isolation inside a deployment does not exist, and separate trust groups need separate deployments.
- Closed to external issues and contributions, with breaking changes expected; the community relationship is fork-or-consume, not contribute.
- Acceptance is prompt-driven validation plus backstops, with no deterministic final gate.
- The deployment burden is heavy (GitHub App, Slack app, LangSmith key, model keys, secrets), closer to standing up a platform than installing a CLI.

## Pricing

The MIT code is free, and LangChain publishes no per-factory prices.
The running cost is the stack it stands on: a LangSmith account (Managed Deep Agents runs its agent, beta as of 2026-11-07), your model provider keys or the LangSmith gateway, and a sandbox provider's bill (LangSmith, Modal, Daytona, or Runloop).
There is no hosted Robin tier to buy as of 2026-11-07.

## Compared to

- [SuperPlane](../superplane/index.md) is the neutral-infrastructure peer: both own the intake-to-PR line as a platform, but SuperPlane runs on your own Go engine with confidence-gated intake, while Robin is LangChain's opinionated stack that needs Managed Deep Agents.
- [Open-Inspect](../open-inspect/index.md) is the community's open replica of the same Ramp-Inspect pattern: it runs its own harness, routes your existing Claude and Codex subscriptions, and asks nothing of LangSmith.
- [Loki Mode](../loki-mode/index.md) runs locally on your keys and closes with a signed receipt you can check offline; Robin runs on a LangGraph deployment and closes with a delivered PR.

## Bottom line

**Recommended for teams already bought into LangChain's stack that want Slack, Linear, and GitHub-native async PRs with the review-and-CI loop included, and that can accept one deployment per trust boundary.**
Not for teams needing repository-level isolation inside one deployment, a deterministic final gate, or a project that accepts outside contributions.
My disagreeable claim: the closed-contribution model is the right call for a factory this opinionated, and the teams that depend on it should plan to fork rather than wait for upstream.

## Changes

- 2026-11-07 - Created from the 2026-11-06 cross-category admission ruling (routed here on the SuperPlane intake-to-PR precedent), with the Robin rebrand, the installation-wide credential trust model, and the thin-discussion footprint recorded.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched (the Robin README and the installation guide on raw content, the launch post, the releases API, the HN thread, and the Managed Deep Agents overview) and all claims confirmed; the pushed date refreshed to 2026-11-14 and the newest stable desktop tag moved to Robin Desktop v0.3.16 (2026-11-09), which the releases list buries under its nightly train (the stable tag grounds through the by-tag endpoint).
- 2026-11-15 - Volatile re-verification: pushed date refreshed to 2026-11-15 and the newest stable desktop tag moved to Robin Desktop v0.3.17 (2026-11-15), grounded through the by-tag releases endpoint while the releases list stays a nightly wall; no other material change.
- 2026-11-21 - Volatile re-verification: pushed date refreshed to 2026-11-21 and the newest stable desktop tag moved to Robin Desktop v0.3.19 (2026-11-17), grounded through the by-tag releases endpoint while the releases list stays a nightly wall; no other material change.
- 2026-11-22 - Volatile re-verification: pushed date refreshed to 2026-11-22 and the newest stable desktop tag moved to Robin Desktop v0.3.20 (2026-11-21), grounded through the by-tag releases endpoint while the releases list stays a nightly wall; no other material change.
- 2026-11-29 - Volatile re-verification: pushed date refreshed to 2026-11-29 and Robin Desktop v0.3.20 (2026-11-21) still the newest stable tag, grounded through the by-tag endpoint (no v0.3.21) while the releases list stays a nightly wall; main's 2026-11-25 to 2026-11-29 commits are Robin review-navigation and trajectory-eval work with no loop change.
- 2026-12-02 - Volatile re-verification: Robin Desktop moved twice past the v0.3.20 reading, to v0.3.21 (2026-11-30) and v0.3.22 (2026-12-01), both grounded through the by-tag endpoint (230 commits between v0.3.20 and v0.3.22, ending in the version bump, a signed run auth token compared on owner ids, and the approval panel above the tab page) while the releases list stays a nightly wall past desktop-v0.3.22-nightly; main's 2026-11-29 to 2026-12-02 commits are Robin Slack-thread and proactive check-in work, Grok 4.7 via LLM Gateway, the renamed robin Homebrew cask, and MDA native steering with no loop change; pushed date refreshed to 2026-12-02.
- 2026-12-04 - Volatile re-verification: Robin Desktop moved to v0.3.23 (2026-12-03), grounded through the by-tag endpoint (106 commits since v0.3.22: a one-approval migration from Claude Code and Codex, a run's estimated cost shown while it runs, human review required for agent prompt changes, Corridor retired, and merge-queue fixes) while the releases list stays a nightly wall; pushed date 2026-12-04; no loop change.
- 2026-12-05 - Volatile re-verification: pushed date refreshed to 2026-12-05 with the 2026-12-04 and 2026-12-05 main commits recorded (Robin review chat, ask-about-lines, and walkthrough views tracked, reviewer auto-assignment outcomes measured, a Slack thread left untouched when Slack refuses a request, squash proofs warmed before the merge queue is claimed, merge queue status in PR hover cards, a failed suite rerun after a compatible main advance, superseded validations cancelled, stacked squashes and queue prefixes validated, and the desktop version bumped to 0.3.24 on main, not yet tagged); Robin Desktop stays at v0.3.23 and the releases list a nightly wall; no loop change.
- 2026-12-07 - Rotation re-verification: every cited URL re-fetched (the Robin README and the installation guide on raw content, the launch post, the releases API and the by-tag endpoint, the HN thread, and the Managed Deep Agents overview) and the What-it-is, Status, Cautions, and Pricing claims re-read against them, all confirmed (the under-active-development and no-external-contributions lines, Managed Deep Agents as the deployment requirement and still in beta, the one-origin architecture and installation-wide credential trust model, the 111-point launch thread, and desktop-v0.3.23 still the newest stable tag with no v0.3.24); added the README's LangSmith Managed Tools kits as the source of run MCP tools; the 2026-12-07 main commits are Robin budget notices, pull requests attributed to their originating automation, a fallback-model indicator, and merge-queue squash-proof metering; pushed date refreshed to 2026-12-07; no loop change.
- 2026-12-09 - Recorded Robin Desktop v0.3.24 (2026-12-07), the same-day release the 2026-12-07 rotation's "no v0.3.24" reading just missed, grounded through the by-tag compare (102 commits since v0.3.23): the breaking Managed Deep Agents change keeping screenshots and pasted images in the sandbox rather than thread state, the LangSmith credential exchange (an osw_session exchanged for LangSmith auth credentials with IPC-exposed Bearer and backend URL, LANGSMITH_GATEWAY_API_KEY accepted locally, and Managed Tools consent and sign-in from the LangSmith-mounted UI), merge-queue hardening (stale-head entries dequeued with author notices, squash merges accepted, high-confidence flakes quarantined, superseded validations cancelled, failed suites rerun from their setup job, and squash proofs warmed before the queue is claimed), Proactive Robin check-ins weekdays 5am to midnight, the skill instructions cap raised to 100k characters, a run's estimated cost shown while it runs, reviewer auto-assignment outcomes measured, and desktop tabs shipped as a default-off experiment; the 2026-12-09 main batch recorded (a 90-second timeout replacing the five-minute wait on a stuck model call, retryable model errors retried on the same provider, the MDA browser handed back to the agent except on sites Robin reaches through its tools, merge queue rerunning only unproven suites after dequeue, and baby-sit watches kept through the merge queue); pushed date refreshed to 2026-12-09.
- 2026-12-10 - Recorded desktop-v0.3.25 and desktop-v0.3.26 (both 2026-12-09), the same-day releases the 2026-12-09 rotation's v0.3.24 newest-stable reading just missed, published without release notes (by-tag compare links only); pushed date refreshed to 2026-12-10.
- 2026-12-11 - Recorded desktop-v0.3.27 (2026-12-10, 40 commits past v0.3.26, published without release notes like its two predecessors and grounded through the by-tag compare: approved Slack replies posted back to the original thread, background completions delivered on threads without GitHub, a pr-screenshots skill and a built-in Dashboard UI Map skill, prompt sections held to a character budget in CI) and main's 2026-12-10 fixes (Gemini call_tool drops ending runs silently, provider declines surfaced instead of silent model switches, sandbox boot and proxy probe retries); pushed date refreshed to 2026-12-11.
- 2026-12-12 - Volatile re-verification: pushed date refreshed to 2026-12-12 with desktop-v0.3.27 still the newest stable desktop tag, and main's 2026-12-11 and 2026-12-12 work recorded (owner-approved skill attachments in the automation editor, Gemini temporarily disabled during an incident, FastMCP pinned at 4.2.8 for its OAuth collections, Slack turn and thread-list read batching); no release past the nightly train.
- 2026-12-13 - Volatile re-verification: pushed date refreshed to 2026-12-13 with desktop-v0.3.28 absent (v0.3.27 still the newest stable desktop tag) and main's 2026-12-13 work recorded (duplicate expedited review cards prevented, a sandbox file-API listing stall falling back to the listing command, Slack follow-ups queued behind a running turn left out of the first-reply alerts, work-dir probes skipped on known managed sandboxes, and routine dependency bumps); no release past the nightly train.
- 2026-12-14 - Volatile re-verification: pushed date refreshed to 2026-12-14 with desktop-v0.3.27 still the newest stable desktop tag and main's late-2026-12-13 and 2026-12-14 work recorded (opt-in persistent user files and CLI logins carried across private threads, client tools offered directly and never from eval, the review-page note_on_diff notes removed, walkthrough planning chunked with its noise moved to Other in one call, Robin requesting interactive terminal commands, managed MCP connections and tool definitions reused, channel runs streaming updates instead of full state, compaction applied before a call routed to a smaller context window, review scout setup cut two round trips, and the shared prompt cached through skills); no release past the nightly train.
- 2026-12-15 - Recorded desktop-v0.3.28 (2026-12-15), published without release notes and grounded through the by-tag compare (155 commits past v0.3.27), releasing the 2026-12-11 through 2026-12-14 main batches the Status carried as unreleased (owner-approved skill attachments, the Gemini incident disable and FastMCP pin, Slack read batching, the duplicate-review-card and sandbox-listing fixes, persistent user files, managed-MCP reuse, channel streaming, and compaction before smaller-context routing) up to model selection for personal automations, the newest commit the compare names; the unreleased markers on those batches closed; pushed date refreshed to 2026-12-15 with main's newest commits the 2026-12-15 Robin and MDA fixes (expedited-card diff images after Slack processing, the sandbox GitHub API budget rule in the system prompt, thread-title token recovery, repo-list cache writes kept off the DB pool, runs without memory skipping /memories/, and PRs opened as the web sender on Slack channel threads).
- 2026-12-16 - Volatile re-verification: main's 2026-12-16 additions recorded (per-run agent access tokens minted by the runtime so Robin calls models and managed tools as the run's owner, trace routing groups read with them, commands a person runs defaulting to Play cards, and a person's threads kept after they link GitHub; unreleased past v0.3.28, the nightly train carrying them); pushed date refreshed to 2026-12-16.

## See also

- [SuperPlane](../superplane/index.md) - the platform factory this note's intake-to-PR line is measured against
- [Open-Inspect](../open-inspect/index.md) - the open, subscription-routed replica of the same pattern
- [Loki Mode](../loki-mode/index.md) - the local, receipt-gated counterpoint
- [Software Factory Feature Matrix](../software-factory-feature-matrix/index.md) - where the async-platform column sits among the factories

## References

- https://github.com/langchain-ai/open-swe - the Robin README: the loop, deployment model, Deep Agents and LangGraph attribution, and the contribution policy
- https://www.langchain.com/blog/open-swe-an-open-source-framework-for-internal-coding-agents - the March 2026 launch post: the Stripe, Ramp, and Coinbase pattern table, pluggable sandboxes, and the middleware design
- https://github.com/langchain-ai/open-swe/blob/main/docs/INSTALLATION.md - the deployment guide: one-origin architecture, the Robin rebrand mechanics, and the repository trust model
- https://api.github.com/repos/langchain-ai/open-swe/releases - the release train: Robin Desktop v0.3.28 (2026-12-15, no release notes, by-tag) after v0.3.27 (2026-12-10, by-tag), the same-day v0.3.25 and v0.3.26 of 2026-12-09, and v0.3.24 of 2026-12-07, with the nightly desktop tags above
- https://api.github.com/repos/langchain-ai/open-swe/compare/desktop-v0.3.26...desktop-v0.3.27 - the by-tag compare grounding desktop-v0.3.27 (40 commits past v0.3.26), published without release notes like its two predecessors
- https://api.github.com/repos/langchain-ai/open-swe/releases/tags/desktop-v0.3.23 - the stable desktop tag the releases list buries, published 2026-12-03 and read through the by-tag endpoint (106 commits after desktop-v0.3.22: a one-approval migration from Claude Code and Codex, a run's estimated cost shown while it runs, human review required for agent prompt changes, Corridor retired)
- https://news.ycombinator.com/item?id=44838733 - the 111-point launch-day thread and its light discussion
- https://docs.langchain.com/langsmith/python/managed-deep-agents-overview - the Managed Deep Agents runtime the README names as the deployment requirement, beta as of 2026-11-07
