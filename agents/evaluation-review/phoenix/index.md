---
title: Phoenix
created: 2026-08-30
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, evaluation, observability, opentelemetry, tracing, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who need to see and evaluate what their LLM applications and agents did in production-like detail.
  Assumes you know what OpenTelemetry tracing and a span are.
---

Phoenix is Arize AI's open-source AI observability and evaluation platform: OpenTelemetry-native tracing, LLM and code evals, versioned datasets and experiments, a prompt playground, and a built-in AI engineering agent, self-hostable or running on the Arize AX cloud.

**Phoenix is the observability column of this category, and its defining trade is the ELv2 license: everything is inspectable and self-hostable, but you cannot offer Phoenix itself as a service, and Arize keeps the production-grade monitoring surface in the paid platform.**

## What it is

A Python platform (`pip install arize-phoenix`, web UI on localhost:6006) built on OpenTelemetry with instrumentation from the companion OpenInference project: dozens of auto-instrumentors for OpenAI, Anthropic, LangChain, LlamaIndex, CrewAI, the Vercel AI SDK, and MCP.
Traces flow over OTLP, evals attach to spans (LLM judges, code evaluators, human annotations, with documented interop for Ragas and deepeval), datasets and experiments version prompts, and span replay re-runs a captured step.
A remote MCP server lets coding agents query the traces, and the PXI agent works inside the UI.
Docker, Helm, and one-click deploys cover laptop through Kubernetes; TypeScript client packages ship alongside.
Core platform under Elastic License 2.0 with the client and OTel packages Apache-2.0; made by Arize AI ($70M Series C, February 2025).

## Status

**Active.**
Pushed 2026-12-31, with the default branch's latest commits its 2026-12-30 evening batch.
1,142 open issues and PRs as of 2026-10-13, with PRs still landing (the latest #19297, 2026-12-30).
Latest release arize-phoenix 23.5.0, published 2026-12-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Arize-ai/phoenix&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Arize-ai/phoenix&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Arize-ai/phoenix&type=date&legend=top-left" />
</picture>

## Strengths

- OTel-native end to end: the same OTLP traces feed Phoenix and Arize AX, and OpenLIT and OpenLLMetry data convert in.
- Covers the full loop, tracing, evals, datasets, experiments, prompt versioning, replay, not just trace storage.
- Runs anywhere data must stay, from laptop to air-gapped clusters.
- Modern DX including one-command coding-agent instrumentation and an MCP endpoint.

## Cautions

- Not truly open source: ELv2 bars offering Phoenix as a managed service, and a community issue calls the license overly restrictive for OSS compatibility.
- Production monitoring (dashboards, alerting, issue grouping) lives in Arize AX, not the OSS project.
- The Azure quick-deploy template serves plain HTTP and the Google Cloud button builds from source, per the README's own notes.
- 1,142 open issues and PRs is a large queue even for a project this size.

## Pricing

Phoenix OSS is free and self-hosted with no paywalled features inside the product.
Arize AX: Free (25k spans/month), Pro $50/month, Enterprise custom with SSO, SOC 2, HIPAA, SLAs, and self-hosting.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-09 | Arize AX | Baseline: Phoenix OSS free and self-hosted; AX Free (25k spans/mo), Pro $50/mo, Enterprise custom. | [arize.com/pricing](https://arize.com/pricing/) |

## Compared to

- [deepeval](../deepeval/index.md): eval-first, pytest-style, no trace store; choose deepeval to gate CI, Phoenix when traces and a UI matter, and note they interoperate.
- [Langfuse](../langfuse/index.md): the closest feature peer, with a permissive MIT core (under ClickHouse ownership since January 2026) where Phoenix's is ELv2; choose Langfuse when license terms dominate, Phoenix for OpenInference breadth and the AX upgrade path.
- Plain OTel backends (Jaeger, Tempo, Datadog): excellent generic span storage with no LLM semantics; choose Phoenix when AI-specific observability is the point.

## Bottom line

**Recommended for teams that need production-grade AI tracing and evaluation under their own infrastructure, accepting ELv2 and the AX upsell gravity.**
Not for anyone resampling hosted observability on top of it, or strictly open-source shops whose policy excludes Elastic-licensed cores.

## Changes

- 2026-08-30 - Created in the Evaluation category, recording Arize's OTel observability platform with an ELv2 license caution.
- 2026-09-16 - Recorded the arize-phoenix 20.12.0 release and refreshed repository counts.
- 2026-09-16 - Langfuse mention linked and expanded into a Compared-to entry.
- 2026-09-18 - Recorded the arize-phoenix 20.14.0 release and refreshed repository counts.
- 2026-09-20 - Added the Price history section tracking price changes in a table, per the new owner rule.
- 2026-09-20 - Corrected the monthly PyPI download figure to about 840,000 per the pypistats source and refreshed repository counts.
- 2026-09-25 - Recorded the arize-phoenix 20.16.0 release and refreshed repository counts.
- 2026-09-25 - Re-measured the monthly PyPI figure at about 650,000 for the trailing 30 days ending 2026-09-25, after readings of about 840,000 (2026-09-20) and 770,000 (2026-09-21) on the same source.
- 2026-10-03 - Refreshed repository counts and corrected the Status open-issues figure, which had drifted from the Cautions line (both now the same 1,091 count as of 2026-10-03).
- 2026-10-07 - Added the Arize-ai/phoenix star history chart to the Status section.
- 2026-10-09 - Recorded the arize-phoenix 20.20.0 release (2026-10-09) and refreshed repository counts.
- 2026-10-13 - Recorded the arize-phoenix 20.21.1 release (2026-10-12), which superseded the 20.20.0-still-newest claim.
- 2026-10-13 - Recorded the arize-phoenix 20.21.2 release (2026-10-13), a day after 20.21.1, and refreshed repository counts.
- 2026-10-16 - Recorded the arize-phoenix 20.23.0 release (2026-10-16) and refreshed the activity line.
- 2026-10-23 - Recorded the arize-phoenix 20.24.0 (2026-10-21) and 20.25.0 (2026-10-23) releases and refreshed the activity line.
- 2026-10-25 - Recorded the arize-phoenix 20.26.0 release (2026-10-23) and refreshed the activity line.
- 2026-10-26 - Recorded the arize-phoenix 20.26.1 release (2026-10-25) and refreshed the activity line.
- 2026-10-30 - Recorded the arize-phoenix 20.27.0 (2026-10-29) and 21.0.0 (2026-10-30) releases, the first major bump, whose headline changes are the migration guide and auth enabled by default, and refreshed the activity line.
- 2026-11-05 - Refreshed the activity line: the default branch moved 2026-11-05 with the arize-phoenix-client 3.7.0 release while the platform holds at 21.0.0 (PyPI re-confirmed).
- 2026-11-08 - Refreshed the activity line: the client train moved to arize-phoenix-otel 0.17.3 (2026-11-06) and @arizeai/phoenix-client 7.18.2 and the CLI 1.20.1 (both 2026-11-07) while the platform holds at 21.0.0.
- 2026-11-11 - Refreshed the activity line: the client train jumped major versions on 2026-11-11 (arize-phoenix-otel 3.0.0, @arizeai/phoenix-client 8.0.0, the CLI 1.22.0, after arize-phoenix-evals 3.10.0 on 2026-11-10) while the platform holds at 21.0.0 (PyPI re-confirmed).
- 2026-11-13 - Recorded the arize-phoenix 21.1.0 release (2026-11-13), ending the platform's hold at 21.0.0, and refreshed the activity line.
- 2026-11-18 - Recorded the arize-phoenix 21.2.0 release (2026-11-18, the CLI prompt tag command, the extended-thinking Anthropic evaluator fix, and batched retention-trace deletion) and refreshed the activity line.
- 2026-11-20 - Recorded the arize-phoenix 21.2.1 (2026-11-19), 21.3.0 (2026-11-20, CLI dataset label assignment commands and refreshed built-in model prices), and 22.0.0 (2026-11-20, the second major bump of the fall: cost-tracking extended to decision and embedding spans with generative-model types carried through the cost manifest and GraphQL, plus a v21-to-v22 migration guide) releases and refreshed the activity line.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched and live (repository, docs, the Phoenix-versus-AX FAQ, AX pricing, PyPI with 22.0.0 still newest and the Elastic-2.0 license, and the ELv2 community issue, still closed), pushed date moved to 2026-11-21.
- 2026-11-22 - Recorded the arize-phoenix 22.0.1 release (2026-11-21, a server fix stopping cancelled loader batches from freezing the server).
- 2026-11-27 - Recorded the arize-phoenix 22.1.0 release (2026-11-26: a single-span REST endpoint, the `px project create` and `px setup doctor` CLI commands, permanent deletion of dataset examples, the phoenix-evals skill split, and the nan and inf code-evaluator fix) and refreshed the activity line (the default branch's latest commit 2026-11-26).
- 2026-12-01 - License provenance: the root LICENSE re-read (Elastic License 2.0), resolving the pre-flight's unknown-license finding.
- 2026-12-01 - Refreshed the activity line: pushed moved to 2026-12-01 with the default branch's 2026-11-30 playground fix syncing built-in model prices and model lists (PR 18303); arize-phoenix 22.1.0 re-confirmed newest on PyPI.
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched and live (repository, root LICENSE still Elastic License 2.0, docs, the Phoenix-versus-AX FAQ, AX pricing with the Free 25k-span and Pro $50 tiers unchanged, PyPI at 22.1.0 with the Elastic-2.0 license, and the ELv2 community issue, still closed), and refreshed the activity line: pushed moved to 2026-12-03 with the default branch's 12-02 and 12-03 commits; no new platform or client release.
- 2026-12-05 - Refreshed the activity line: pushed moved to 2026-12-04 with the default branch's evaluator additions (multiple choices marked breaking, a Sentiment Evaluator, language detection) and the 12-03 `px prompt create` and arize-phoenix-evals 3.10.0 dependency commits, the repository-level 2026-12-05 push landing off main; 22.1.0 still the newest platform release.
- 2026-12-09 - Recorded the arize-phoenix 22.2.0 platform release (2026-12-08) with the @arizeai/phoenix-cli 1.27.0 and @arizeai/phoenix-evals 2.9.0 client releases beside it (both 2026-12-08), and refreshed the activity line: pushed moved to 2026-12-09 with the route-loader dataset filter (PR 18482).
- 2026-12-10 - Recorded the arize-phoenix-client 4.0.0 release (2026-12-10, breaking: multiple choices in evaluators, PR 17947, with the single-span GET endpoint, atomic tagged prompt-version creation, and NumPy scalar results from experiment evaluators accepted) and refreshed the activity line: pushed moved to 2026-12-10 on docs-cleanup commits (sitemap, docs-page banners, cookbook-page removals).
- 2026-12-12 - Recorded the arize-phoenix-evals 4.0.0 and platform 22.3.0 releases (both 2026-12-09), the arize-phoenix 23.0.0 platform release (2026-12-11, breaking: online project evals), and the arize-phoenix-client 5.0.0 release (2026-12-11, breaking: online project evals, nonpositive AsyncExecutor concurrency rejected) and refreshed the activity line: pushed moved to 2026-12-12 on docs and animated-diagram commits.
- 2026-12-13 - Recorded the arize-phoenix-evals 5.0.0 release (2026-12-12, breaking: online project evals, PR 13989) and the default branch's 12-12 batch it landed in.
- 2026-12-16 - Refreshed the activity line: pushed moved to 2026-12-16 with the shared Playground and PXI model catalog expansion and the docs screenshot refresh; arize-phoenix 23.0.0 still the newest platform release.
- 2026-12-17 - Recorded the arize-phoenix-evals 5.0.1 and 5.1.0 releases (both 2026-12-16; 5.1.0 supporting the Google Gemini Decisions API, gemini-decision-1, PR 17989, beside the max_retries override in the OpenAI, Azure, and Anthropic LLM factories, PR 18597) and refreshed the activity line: pushed moved to 2026-12-17.
- 2026-12-19 - Recorded the arize-phoenix 23.1.0, 23.1.1, and 23.2.0 releases (2026-12-18 and 12-19) and refreshed the activity line: pushed moved to 2026-12-19 with the template-variable rendering fix (PR 18945).
- 2026-12-20 - Refreshed the activity line: pushed moved to 2026-12-20 with the default branch's 12-19 external-skills update (PR 18979) and product-selector alignment (PR 18972); arize-phoenix 23.2.0 still the newest release.
- 2026-12-23 - Refreshed the activity line: pushed moved to 2026-12-23 with the default branch's 12-22 and 12-23 batch (the real-LLM PXI Playwright e2e suite removed, PR 19108, decision-model evaluations reported as the DECISION annotator kind, PR 19059, and the docs pages merged into code-backed pages, PRs 18974 through 18976); no new platform release after 23.2.0.
- 2026-12-25 - Refreshed the activity line: the default branch moved 2026-12-24 with the built-in token-price update (PR 19140) and score_names on evaluators (PR 19120), and the release train moved to arize-phoenix 23.3.0 (2026-12-23, the Evaluations tab on project evaluator detail).
- 2026-12-27 - Refreshed the activity line: pushed moved to 2026-12-26 with the default branch's 12-25 and 12-26 token-price and external-skills pairs (PRs 19196, 19197, 19206, and 19207), and arize-phoenix 23.3.0 re-confirmed the newest platform release.
- 2026-12-28 - Refreshed the activity line: pushed moved to 2026-12-28 on a repository-level side-branch push with the default branch unchanged at its 12-25 and 12-26 pairs; arize-phoenix 23.3.0 still the newest platform release.
- 2026-12-29 - Refreshed the activity line: pushed moved to 2026-12-29 with the default branch's 12-28 and 12-29 batch (the evals docs link fix, PR 19056, the docs gap audit, PR 19250, project evaluator annotations linked to their evaluator trace, PR 18806, the kustomize and helm manifests at phoenix 23.3.0, PR 19134, and the arize-phoenix-otel 0.17.5 release, PR 19239); arize-phoenix 23.3.0 still the newest platform release.
- 2026-12-30 - Refreshed the activity line: pushed moved to 2026-12-30 with the General-settings instance view, the evals 5.2.0 dependency update (PR 19272), and the experiment metric bars (PR 18937), recorded the arize-phoenix 23.4.0 (2026-12-28) and 23.5.0 (2026-12-29) platform releases, and recorded the arize-phoenix-evals 5.2.0 release (2026-12-29, score_names on evaluators).
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star figures, the PyPI download figure, and the release-train narrative, keeping the star-history chart, and trimmed the References to match.

## See also

- [Evaluation and Review Feature Matrix](../evaluation-review-feature-matrix/index.md) - the category comparison this note joins
- [deepeval](../deepeval/index.md) - the eval-first alternative that interops with Phoenix
- [Workshop](../workshop/index.md) - the local debugger in the same category
- [agentsview](../../session-analytics/agentsview/index.md) - session analytics for coding agents, the local-first cousin

## References

- https://github.com/Arize-ai/phoenix - repository: README, license, and the activity figures cited in Status; the root LICENSE re-read 2026-12-01: Elastic License 2.0, which GitHub reports as NOASSERTION <!-- preflight-license: unknown -->
- https://arize.com/docs/phoenix - the OTel and OpenInference basis, features
- https://arize.com/docs/phoenix/resources/frequently-asked-questions/what-is-the-difference-between-phoenix-and-arize - the Phoenix versus AX split
- https://arize.com/pricing/ - the AX tiers for the pricing rows
- https://pypi.org/project/arize-phoenix/ - current version and license as published
- https://github.com/Arize-ai/phoenix/issues/9890 - the community pushback on ELv2, the critical source
