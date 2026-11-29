---
title: Entroly
created: 2026-10-12
updated: 2026-11-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, context-engines, compression, receipts, open-source]
readability: 3
audience_notes: >
  Engineers choosing a compression layer for coding agents who care more about
  proving what was dropped than maximizing the headline savings. Assumes you
  know what a context window, a proxy, and an MCP server are.
---

Entroly is an Apache-2.0, local-first context layer that selects evidence within a token budget before an agent's request leaves the machine, records every omission in a receipt, and recovers the exact original bytes from a content-addressed store on demand.

**Entroly is the first member of this category whose product is the audit rather than the compression: the savings are modest and self-run, but every drop is receipted, byte-exact recoverable, and verifiable offline with one command, which is a guarantee none of the bigger compressors here offers.**

## What it is

A Python package (`pip install entroly`) carrying the full surface (CLI, SDK, localhost proxy, MCP server, dashboard), plus a Node/WASM CLI on npm, a Rust binary, a Homebrew tap, and a Docker image, all published at the same version and smoke-tested by the release workflow, by a solo maintainer (juyterman1000).
Selection is budgeted and query-conditioned: `compress`, `compress_messages`, and `optimize` return smaller payloads whose omitted spans get content hashes, and `entroly recover sha256:...` restores any of them exactly.
Delivery is wherever the request already flows: a proxy on localhost:9377 you point `ANTHROPIC_BASE_URL` or `OPENAI_BASE_URL` at, an MCP server, a reversible prompt hook for Claude Code, Codex, Cursor, Kiro, Gemini CLI, and VS Code plus a native OpenClaw context-engine plugin, and SDK calls in your own prompt assembly.
A runaway-session rescue compacts bulky tool output in flight while keeping the prompt prefix byte-stable so the provider's warm cache survives.
Two offline commands are the trust surface: `entroly verify-claims` runs twelve local checks with no API key, and `entroly simulate` measures selection on your own repo before you connect a paid key.

## Status

Young, active, and barely discovered: 476 stars as of 2026-10-18, 75 forks, created 2026-03-07, pushed 2026-11-29 on main, PyPI and npm both at 1.0.91 across 108 releases (registries re-checked 2026-11-29, GitHub figures as of 2026-11-29).
October 2026 development around the 1.0.87 release added a session journal of what a session did, returned on resume, source-bound cross-agent review in the work CLI, opt-in paired Decisions choice trials, and a rustls advisory fix.
Release 1.0.88 (2026-11-01) shipped the PAC-KV cache-aligned compression (provider page-grid quantization, an economic break-even gate, paged Merkle trees, attention-aware tail compression), the receipt-backed graph memory with hybrid retrieval that main had carried unreleased, and frontier codecs, alongside 62 customer-visible dogfood fixes, an activation report naming a degraded hook's cause, and the scaffold of an opt-in action gate.
Releases 1.0.89 and 1.0.90 (both 2026-11-14) shipped the previously unreleased 2026-11-07, 11-09, and 11-13 batches (held-out cascade-policy risk tests, STAVE and EICV calibration fixes, Claude Code host fixes, clean-room onboarding fixes, nested rename evidence, signed export-proof and verify-proof bundles, opt-in proxy header forwarding, and the pricing-catalog hardening) plus new work in the same window: the proxy keeps file reads intact and selects once per question with a usage-ledger over-claim fix, the dollars view leads with conservative net saving and prices OpenAI and Gemini, and a dogfood research round added native source retention, a 25-turn proxy replay, and usage-ledger hardening.
Main's unreleased work since the release is the 2026-11-14 batch: an agent pilot running against actual commits, with strict invoice reconciliation and safety gates, followed by the 2026-11-15 to 11-16 batch: host-authenticated Work Graph handoff decisions with traced verification evidence, granularity-promotion calibration with paired quality reporting, sequential drift diagnostics with cache-switchback evaluation, and refactor coverage repair with energy admission replay, plus the 1.0.90 Homebrew formula.
Release 1.0.91 (2026-11-21) shipped the recorded unreleased batches (the 2026-11-14 agent-pilot dogfood work, the 2026-11-15 to 11-16 Work Graph and calibration batch, and the 2026-11-17 to 11-18 governance and fix round) plus new release-window work: context now binds to its corpus and the audit record seals (#608), trial run reports state what the runs support with exact small-sample statistics (#605), and Homebrew and Scoop synced to the verified 1.0.91 artifacts (#611).
Main's unreleased work above 1.0.91 is the 2026-11-21 to 11-22 round: dedup measurement probes with regression coverage, real-commit benchmark controls with paired reporting (#610), reviewed static model prices in the cache cost estimates (#615), and the dedup threshold widened to 5, measured against templated text (#619), plus dependency bumps.
The 2026-11-22 to 11-23 round follows: simhash made operator-visible, since `limit < 42` and `limit > 42` had produced the same 64-bit fingerprint and the dedup index merged them at every threshold (#620); hard drops limited to conclusive duplicates with consolidation honoring protection (#621); superseded fragments marked instead of deleted, so a wrong grouping no longer destroys one permanently (#622); mechanism comments restated in the project's own terms and paper references then restored where they let a maintainer verify a claim (#623, #624); and an IOS diversity-mechanism fix whose admission gate ships disabled after its redundancy-reduction claim was withdrawn (#625), with PyPI and npm unchanged at 1.0.91.
The 2026-11-25 follow-up bounds and continues benchmark runs on the repository's actual history (#627), still with PyPI and npm unchanged at 1.0.91.
The 2026-11-28 to 11-29 round follows: watcher replay and handoff evidence changes integrated (#648, #649), evidence sensitivity measured with valid controls and individual scores with the control diagnostic frozen before analyzer changes (#658), evidence decisions refreshed when a successor retries handoff acceptance and ambiguous cross-agent memories kept by a runner-up margin (#651), the competitive-evaluation-gate and efficiency-factory branches merged (#636, #635), container-image pulls disclosed with the policy checked against the runtime (#654), a watcher case made reproducible without mutating the reader's checkout (#653), and read-only history paths resolved to the directory the writer chose (#652), with dependency bumps beside them; PyPI and npm are unchanged at 1.0.91.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=juyterman1000/entroly&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=juyterman1000/entroly&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=juyterman1000/entroly&type=date&legend=top-left" />
</picture>

Adoption is near zero for now: about 1,339 PyPI downloads in the trailing month (PyPIstats, re-fetched 2026-11-29; earlier readings were 1,366 on 2026-11-25 and 1,455 through 2026-11-01) and 1,259 npm downloads summed for 2026-10-30 to 2026-11-29 (one zero day in the window), and a Hacker News search returns no story about the product (re-checked 2026-11-24, every top hit unrelated entropy content).
Its one external listing is the [Awesome-Context-Engineering](https://github.com/Meirtz/Awesome-Context-Engineering) survey's Context Optimization Engines section, the same list that surfaced LLMLingua here.
The missing community footprint is itself the finding to weigh: at this size the project is one person's bet with no independent signal in either direction.

## Strengths

- **The receipt model answers LLMLingua's worst property and Headroom's open question at once**: nothing is silently dropped, recovery is byte-exact (the README ships 13-of-13 public SDK recovery probes and a 5,117-of-5,117 source-span fidelity check as repository artifacts), and `entroly verify-claims` proves the installed path works without an API key.
- The honesty markers are above the field's baseline: the README's own benchmark table shows the SQuAD 2.0 regression (80 to 72 percent) in bold, marks GSM8K as pass-through rather than a win, and prints Wilson confidence intervals with reproduction scripts.
- The proxy's session rescue keeps the prompt prefix byte-stable during in-flight compaction, which protects provider prompt-cache pricing, a detail most compression layers ignore because it never shows in a benchmark.
- Activation is checkable: `entroly activation status --json` reports whether a host hook actually ran, and MCP-only integrations are labeled advisory because the model can skip them.

## Cautions

- **Every performance number is self-run at hobby scale**: the README table runs 20 to 50 samples per row on gpt-4o-mini, a toy next to the multi-thousand-run tables Sourcegraph and Augment publish, and the vendor's own docs say savings exist only "when requests traverse an Entroly-controlled route".
- No independent evaluation, no practitioner threads, and four-digit monthly downloads mean the tool has never been fight-tested outside its author's benchmarks, as of 2026-10-12.
- The native engine is a separate install with runtime repair off by default; without it, query-conditioned selection is unavailable and the README labels reduction figures "unearned", so the out-of-box experience can be much weaker than the tables.
- Solo human maintainer (2,089 of 2,141 contributions), 104 releases in seven months, and a 20-topic keyword spread on the repository all say the bus factor and the focus are unproven.

## Pricing

Free and open source under Apache-2.0; there is no paid tier, so pricing does not apply.
The costs are your own machine for the selection pass and the tokens you fail to save.

## Compared to

- [Headroom](../headroom/index.md): the closest sibling, also a local multi-channel compressor with a retrieve path; Headroom ships more surfaces and bigger claimed savings, Entroly ships receipts, byte-exact recovery, and the verification commands.
- [LLMLingua](../llmlingua/index.md): the peer-reviewed ancestor whose deletions are permanent; Entroly's selection is the reversible counter-design, with almost none of its evidence base.
- [rtk](../rtk/index.md): compresses the shell-output channel per command; Entroly sits at the request boundary across all channels and adds the audit layer.

## Bottom line

**Recommended for teams on metered provider bills who want compression they can audit, starting with `entroly simulate` on their own repo and treating every published percentage as a hypothesis at n=20.**
Not for anyone who needs an independently validated tool, a supported product, or the largest claimed savings, because none of those exist here yet.
My disagreeable claim: this category's arms race measures the wrong thing, and a smaller saving a buyer can prove beats a bigger saving nobody can check, which would make receipts, not ratios, the feature the next generation of compressors copies.

## Changes

- 2026-10-12 - Created from the 2026-10-12 Meirtz/Awesome-Context-Engineering entrant scan (the list's Entroly entry under Context Optimization Engines), with the zero-community-footprint finding and the small-n self-run-benchmark caveat recorded as the critical angle.
- 2026-10-18 - Recorded the October 2026 additions around the 1.0.87 release (session journal returned on resume, source-bound cross-agent review in the work CLI, opt-in paired Decisions choice trials, a rustls advisory fix) and refreshed the adoption figures.
- 2026-10-26 - Full rotation re-verification: every cited URL re-fetched (repo and README, BENCHMARKS.md, PyPI, npm registry and downloads, PyPIstats, the HN search, and the VS Code marketplace listing all intact); recorded main's post-1.0.87 PAC-KV cache-aligned compression and receipt-backed MemoryGraph work with three new FastMCP tools, unreleased as of 2026-10-26, and refreshed the npm figure (681 in the month to 2026-10-22, was 724 to 2026-10-16).
- 2026-11-01 - Full rotation re-verification: every cited URL re-fetched and intact (the README and BENCHMARKS.md claims hold, the VS Code listing, the HN search, PyPIstats unchanged); recorded release 1.0.88 (2026-11-01, PyPI and npm synchronized) shipping the PAC-KV compression, the receipt-backed graph memory, and frontier codecs that main had carried unreleased, plus 62 dogfood fixes and an action-gate scaffold; recorded the README's new Gemini CLI and OpenClaw hook surfaces; refreshed the npm figure (652 for 2026-10-02 to 2026-10-31, was 681 to 2026-10-22).
- 2026-11-06 - Recorded main's unreleased post-1.0.88 fixes (2026-11-02: the proxy now passes provider request ids, rate-limit headers, and error bodies through and reports requests it enlarged in `entroly value` and `X-Entroly-Outcome`; the npm MCP server answers newline-delimited JSON so official MCP clients connect; rename previews follow Python re-exports and are rejected when the repository changed after the preview); the 2026-11-04 push resolved as non-default-branch activity.
- 2026-11-07 - Recorded main's unreleased 2026-11-07 batch (held-out cascade-policy risk tests, STAVE fact-alignment stability, EICV calibration corrections, Claude Code host fixes including an uninstall that removes the capture hooks, first-run onboarding fixes); PyPI and npm unchanged at 1.0.88.
- 2026-11-11 - Recorded main's unreleased 2026-11-09 round (nested rename evidence prioritized in context pages, empty unsaved editor overlays preserved, dependency bumps); PyPI and npm unchanged at 1.0.88, push date refreshed.
- 2026-11-14 - Recorded main's unreleased 2026-11-13 batch (merged pull requests #589 through #591: signed, offline-verifiable proof bundles via new export-proof and verify-proof commands, opt-in proxy forwarding of operator-named client headers, a malformed-pricing-catalog and nonfinite-token-limit hardening fix, and dogfood evidence documents recorded per report); PyPI and npm re-checked unchanged at 1.0.88, push date refreshed.
- 2026-11-15 - Recorded releases 1.0.89 and 1.0.90 (both 2026-11-14) shipping the previously unreleased 2026-11-07 through 11-13 batches plus new work in the release window (proxy file-read preservation with once-per-question selection and a usage-ledger over-claim fix, conservative-net-saving dollars with OpenAI and Gemini pricing, and dogfood research adding native source retention, a 25-turn proxy replay, and usage-ledger hardening); PyPI and npm re-checked at 1.0.90 across 107 releases, and main's unreleased 2026-11-14 batch (an agent pilot running against actual commits, strict invoice reconciliation, safety gates) recorded.
- 2026-11-16 - Recorded main's unreleased 2026-11-15 to 11-16 batch (host-authenticated Work Graph handoff decisions with traced verification evidence, granularity-promotion calibration and paired quality reporting, sequential drift diagnostics and cache-switchback evaluation, refactor coverage repair and energy admission replay, plus the 1.0.90 Homebrew formula); PyPI and npm re-checked unchanged at 1.0.90, push date refreshed.
- 2026-11-19 - Recorded main's unreleased 2026-11-17 to 11-18 batch (governance accounting for strict permission decisions, Windows handoff paths, large-input recovery, shell cleanup); PyPI and npm re-checked unchanged at 1.0.90, push date refreshed.
- 2026-11-22 - Recorded release 1.0.91 (2026-11-21, PyPI and npm synchronized across 108 releases) shipping the recorded unreleased batches (the 2026-11-14 agent-pilot dogfood work, the 2026-11-15 to 11-16 Work Graph and calibration batch, and the 2026-11-17 to 11-18 governance and fix round) plus the corpus binding and audit-record sealing and the small-sample trial-statistics reporting, and main's unreleased 2026-11-21 to 11-22 round (dedup measurement probes, real-commit benchmark controls with paired reporting, reviewed static model prices in cache cost estimates, the dedup threshold widened to 5 against templated text); push date refreshed.
- 2026-11-24 - Recorded main's unreleased 2026-11-22 to 11-23 round above 1.0.91 (operator-blind simhash fingerprints fixed so less-than and greater-than conditions stop merging in the dedup index, #620; hard drops limited to conclusive duplicates with consolidation honoring protection, #621; superseded fragments marked instead of deleted, #622; mechanism comments restated in the project's own terms and paper references then restored where they let a maintainer verify a claim, #623 and #624; an IOS diversity-mechanism fix shipping its gate disabled after the headline claim was withdrawn, #625); PyPI and npm re-checked unchanged at 1.0.91; push date and forks refreshed (2026-11-23 and 75); refreshed the adoption figures (1,344 PyPI downloads in the trailing month, 1,215 npm downloads summed 2026-10-25 to 2026-11-24), with the HN footprint re-checked and still empty.
- 2026-11-25 - Recorded main's 2026-11-25 follow-up bounding and continuing benchmark runs on the repository's actual history (#627), with PyPI and npm re-checked unchanged at 1.0.91; push date and the adoption figures refreshed (2026-11-25, 1,220 npm downloads summed 2026-10-26 to 2026-11-25, and 1,366 PyPI downloads in the trailing month).
- 2026-11-29 - Recorded main's unreleased 2026-11-28 to 11-29 round (watcher replay and handoff evidence integrated, evidence sensitivity measured with valid controls and the control diagnostic frozen before analyzer changes, evidence decisions refreshed on handoff-retry with ambiguous memories kept by runner-up margin, the competitive gate and efficiency factory merged, container-image pulls disclosed with runtime policy checks, a watcher repro that leaves the reader's checkout alone, and read-only history paths resolved to the writer's directory); PyPI and npm re-checked unchanged at 1.0.91; push date and the adoption figures refreshed (2026-11-29, 1,339 PyPI downloads in the trailing month, 1,259 npm downloads summed 2026-10-30 to 2026-11-29).

## See also

- [Headroom](../headroom/index.md) - the bigger, better-known compression sibling Entroly adds the audit layer to
- [LLMLingua](../llmlingua/index.md) - the destructive-pruning ancestor whose failure mode the receipts answer
- [rtk](../rtk/index.md) - the output-channel filter in the same token-bill fight
- [Context Engines Feature Matrix](../context-engines-feature-matrix/index.md) - the category comparison this note joins as the nineteenth column

## References

- https://api.github.com/repos/juyterman1000/entroly - stars, forks, created and pushed dates, Apache-2.0 license, and topics as of 2026-11-25
- https://raw.githubusercontent.com/juyterman1000/entroly/main/README.md - mechanism, install surfaces, receipt and recovery model, the README benchmark table with the disclosed SQuAD regression, and the activation-status honesty notes (re-fetched 200, 2026-11-01)
- https://raw.githubusercontent.com/juyterman1000/entroly/main/docs/BENCHMARKS.md - full benchmark protocols, sample sizes, the 24/24 versus 18/24 model-recovery holdout, and the WITNESS hallucination-detection numbers (re-fetched 200, 2026-11-01)
- https://pypi.org/pypi/entroly/json - version 1.0.91 across 108 releases (re-fetched 2026-11-29)
- https://registry.npmjs.org/entroly - the npm distribution at 1.0.91 (re-fetched 2026-11-29)
- https://api.npmjs.org/downloads/range/2026-10-30:2026-11-29/entroly - 1,259 downloads summed for 2026-10-30 to 2026-11-29, one zero day in the window (fetched 2026-11-29)
- https://pypistats.org/api/packages/entroly/recent - 1,339 downloads in the trailing month as of 2026-11-29 (1,366 on 2026-11-25, 1,455 through 2026-11-01; the endpoint answered 429 once on 2026-11-25 and the figure came from the retry)
- https://hn.algolia.com/api/v1/search?query=entroly&hitsPerPage=5 - the footprint check: no story about the product, all top hits unrelated (re-fetched 2026-11-24)
- https://marketplace.visualstudio.com/items?itemName=entroly.entroly-vscode - the VS Code extension surface (re-fetched 200, 2026-11-01)
- https://github.com/Meirtz/Awesome-Context-Engineering - the entrant source: Entroly listed under Context Optimization Engines (repository and README fetched via the GitHub API, 2026-10-12; source re-scanned 2026-11-14, no commits on main since 2026-05-28 per the commits feed, so the scan carried over)
