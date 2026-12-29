---
title: Databricks Unity Gateway
created: 2026-10-02
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, control-plane, governance, mcp, enterprise]
readability: 3
audience_notes: >
  Platform engineers who already run Databricks and need one governed door for every model call and MCP tool call their agents make.
  Assumes you know what an LLM gateway does and what Unity Catalog governs.
---

Databricks Unity Gateway is the governance layer, folded into Unity Catalog in April 2026, that routes every model and MCP service request from one control plane with permissions, guardrails, rate limits, budgets, and audit trails.

**Its bet is that agent governance should inherit data governance: the same catalog that already decides who can query a table decides which agent may call which model, MCP server, or API, under whose permissions.**

## What it is

A Databricks platform capability (AWS, Azure, and GCP docs), announced April 15, 2026, when AI Gateway became part of Unity Catalog and took its name.
Every request to a model or MCP server passes through the gateway: service policies (guardrails) run on requests and responses, rate limits apply at endpoint, user, or group level in QPM or TPM, and every call logs to Unity Catalog system tables with actual dollar costs.
MCP servers are first-class securables, with on-behalf-of execution so an MCP call runs with the requesting user's exact permissions instead of a shared service account.
Guardrails cover PII detection and redaction, content safety, prompt-injection detection, data-exfiltration prevention, and hallucination checks, each backed by an editable prompt and model (rolling out in beta), and inference tables capture full request and response payloads for debugging and audit.

## Status

Active and strategic: this is a core Databricks product line, documented across all three clouds, with the April 2026 announcement naming coding agents (Cursor, Codex, Claude Code) as governed callers and general availability following on August 4, 2026, with Databricks reporting thousands of customers including Rivian, Asana, and Edmunds.
**The gap to know is that coverage is uneven at the edges: rate limits do not apply to `ai_query` batch inference workloads (usage tracking only), guardrails evaluate only the input of embedding requests and do not apply to Agent Services, and the platform is unavailable on AWS GovCloud and Azure Government (carried from the 2026-12-05 read of the third-party guide, whose pages no longer serve those sections).**
Output guardrails now cover streaming, in Beta (service-policies reference, re-read 2026-12-28).
Streaming evaluation is the default output check on chat-style streaming requests and runs in overlapping windows with a bounded lookback, so text already released cannot be recalled after a denial or an evaluation error.
The gateway itself is generally available, and service policies were still in Beta on the docs, agent services still in Beta on their registration page (registration and permissions only, since a registered agent service cannot be called during the beta), and Smart Routing still in Beta on the GA post as of 2026-12-23; the LLM-judge guardrails and the OpenAI-compatible unified API were beta at the April announcement.
The ai_query rate-limit gap rests on a Databricks employee's accepted forum answer of 2025-10-09, still live on 2026-12-23, since the rate-limits docs page, reworked 2026-12-03, no longer carries the batch-inference limitation sentence in the text a scripted fetch returns.

## Strengths

- One policy surface for models and tools: the same permissions, audit, and tagging model your data already uses, applied to agent traffic.
- On-behalf-of execution is the right default, an agent inherits the human's permissions rather than a god-mode service account.
- Cost attribution lands in system tables with real dollar figures, sliceable by endpoint tag, request tag, identity, or model, which FinOps can query like any other Delta table.
- Inference tables give engineering full payloads for debugging failures, and security gets who-called-what audit trails from the same log.
- Fallback chains route around quota exhaustion and outages without application changes.

## Cautions

- You buy the whole Databricks platform to get it: there is no standalone gateway, so a team not already on the lakehouse is paying for far more than governance.
- The known enforcement gaps matter in production: no rate limiting on batch inference, no output check on embeddings, no policies on Agent Services, streaming checks that cannot recall released text, and beta features rolling out region by region.
- The LLM-judge guardrails are prompts plus a model, so guardrail quality tracks model quality and each check adds latency and cost to the calls it inspects.
- Governance depth is Databricks-specific: policies do not follow your agents to another cloud or runtime.
- The renamed lineage (AI Gateway, then Unity Gateway) means older tutorials and configs describe a subset of the current product.

## Pricing

No standalone price list: Unity Gateway is consumed as part of the Databricks platform, billed through its usual usage-based model rather than a separate gateway subscription.

## Compared to

- [Veto](../veto/index.md): Veto intercepts individual tool calls before execution with policy and approvals at the agent-framework layer; Unity Gateway governs the model and MCP traffic from the platform layer instead.
- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md): the toolkit ships deterministic runtime enforcement you deploy; Unity Gateway is a managed capability of a platform you already run.
- [LiteLLM](../../model-access/litellm/index.md): LiteLLM is the self-hosted proxy for model routing and budgets without the catalog, identity, or MCP governance around it.

## Bottom line

**Recommended for teams already on Databricks whose agents now touch models, MCP servers, and governed data in the same request.**
Not for multi-cloud agent fleets, for batch-inference-heavy workloads that need enforced rate limits, or for anyone wanting gateway governance without a lakehouse.

## Changes

- 2026-10-02 - Created.
- 2026-10-16 - Rotation re-verification: all seven references re-fetched live and every claim confirmed, including the announcement's Unity Catalog naming, the on-behalf-of MCP execution, and the vendor-forum confirmation on ai_query batch inference; the forum reference's fetch caveat corrected now that the page serves a browser user agent.
- 2026-10-23 - Rotation re-verification: all seven references re-fetched live, the Unity Gateway naming on the announcement and all three clouds' docs unchanged, the vendor-forum page again serving a browser user agent and still confirming the ai_query rate-limit gap, and the third-party guide live; no drift found.
- 2026-10-31 - Rotation re-verification: all seven prior references re-fetched live and every claim confirmed, the general-availability milestone added (August 4, 2026, with service policies, Smart Routing, and agent services still beta) from the GA announcement, and the ai_query rate-limit gap re-confirmed on the vendor forum; no other drift.
- 2026-11-08 - Rotation re-verification: all eight references re-fetched live, the GA and beta claims unchanged (the docs, last updated October 27 and November 6, still mark service policies Beta), the ai_query rate-limit gap re-confirmed on the vendor forum (browser user agent again), and the third-party guide's URL found redirecting to datapao.com/blog/databricks-unity-ai-gateway with its content unchanged, so the reference points at the new address; no other drift.
- 2026-11-15 - Rotation re-verification: all eight references re-fetched live (the announcement and the GA post unchanged with the August 4, 2026 general-availability date still on the GA page, the docs hub and setup and rate-limit guides serving, the Azure mirror live, the vendor forum again serving a browser user agent and still confirming the ai_query rate-limit gap, and the third-party guide live at its 2026-11-08 address); no drift.
- 2026-11-21 - Rotation re-verification: all eight references re-fetched live, the GA date (2026-08-04) and the service-policies Beta status re-confirmed on the GA post and the setup guide, the ai_query rate-limit gap re-confirmed on the solved vendor-forum thread (browser user agent again), and the announcement, docs hub, rate-limit guide, Azure mirror, and third-party guide unchanged; no drift.
- 2026-12-05 - Full rotation re-verification: all eight references re-fetched live, the GA date and the service-policies Beta status re-confirmed on the docs, Smart Routing re-confirmed in Beta on the GA post, the ai_query rate-limit gap re-grounded on the vendor-forum thread (read through a second fetcher), and the rate-limits docs page, reworked 2026-12-03, no longer carrying the batch-inference limitation sentence in the text a scripted fetch returns; the agent services beta state, the streaming and embeddings guardrail limits, and the GovCloud absence were not re-read and rest on their 2026-10-31 and earlier reads.
- 2026-12-05 - Rotation residual closed: the GovCloud absence re-confirmed on the third-party guide fetched in full, the streaming and embeddings guardrail limits re-grounded on the service-policies reference (streaming evaluation is in Beta and covers chat-style streaming requests, embeddings get input checks only, and policies do not apply to Agent Services, which replaces the earlier reading that output guardrails skipped streaming), and the agent services Beta state re-grounded on their registration page; Status and Cautions reworded and two references added.
- 2026-12-07 - Full rotation re-verification: all ten references re-fetched live (the vendor forum serving a browser user agent again) and their claims re-grounded: the April 15, 2026 announcement with on-behalf-of execution, the August 4, 2026 general availability with Smart Routing in Beta, the service-policies page (updated 2026-12-02) with streaming evaluation in Beta, embedding input checks only, and no policies on Agent Services, the agent services Beta with no runtime invocation, the rate-limits page still without the batch-inference sentence, the ai_query gap on the accepted Databricks employee answer of 2025-10-09, and the GovCloud absence on the third-party guide; no drift.
- 2026-12-11 - Full rotation re-verification: all ten references re-fetched live (the vendor forum serving this run) and every claim re-grounded: the April 15, 2026 announcement with on-behalf-of execution, the August 4, 2026 general availability with Smart Routing in Beta, the service-policies page with streaming evaluation in Beta, embedding input checks only, and no policies on Agent Services, the agent services Beta with registration only, the rate-limits page still without the batch-inference sentence, and the GovCloud absence on the third-party guide; no drift.
- 2026-12-16 - Full rotation re-verification: all ten references re-fetched live and the claims re-grounded (the service-policies page still carrying streaming evaluation in Beta, embedding input checks, and the Agent Services skip, the rate-limits page still without the batch-inference sentence in the text a scripted fetch returns, and the vendor forum serving again); no drift.
- 2026-12-23 - Full rotation re-verification: all ten references re-fetched live and the claims re-grounded: the service-policies page (updated 2026-12-10) still in Beta with the streaming and embedding-input checks re-read on the page, the agent-services page (updated 2026-12-17) still Beta with registration only, the rate-limits page (updated 2026-12-03) still without the batch-inference sentence in the text a scripted fetch returns, the GA post still carrying the August 4, 2026 date and the smart-routing line, and the GovCloud absence re-found in the third-party guide's raw HTML after the condensed fetch dropped it; the vendor forum serving again; no drift.
- 2026-12-29 - Full rotation re-verification: all ten references re-fetched live and the claims re-grounded (the service-policies page still carrying streaming evaluation in Beta, embedding input checks only, and the Agent Services skip, the agent-services page still Beta with registration only, the rate-limits page still without the batch-inference sentence in the text a scripted fetch returns, the GA post still carrying the August 4, 2026 date and the Smart Routing beta line, the announcement still carrying on-behalf-of execution, the vendor forum serving, and the third-party guide's text still without the GovCloud sections); no drift.

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [Veto](../veto/index.md) - the tool-call interception layer at the agent framework level
- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md) - the deployable runtime-governance counterpart
- [LiteLLM](../../model-access/litellm/index.md) - the standalone model gateway without platform lock-in
- [Model Context Protocol (MCP)](../../protocols/mcp/index.md) - the protocol whose servers this gateway governs

## References

- https://www.databricks.com/blog/ai-gateway-governance-layer-agentic-ai - the April 15, 2026 announcement naming Unity Gateway: MCP governance, on-behalf-of execution, beta guardrails, fallbacks, and system-table cost attribution
- https://www.databricks.com/blog/unity-ai-gateway-generally-available - the August 4, 2026 general-availability announcement: thousands of customers, budget hard caps, Smart Routing in beta, and the frontier-model single-query API
- https://docs.databricks.com/aws/en/ai-gateway/ - the AWS documentation hub for AI governance with Unity Gateway
- https://docs.databricks.com/aws/en/ai-gateway/ai-governance - the setup guide: routing, service policies, and rate limits across model and MCP services
- https://docs.databricks.com/aws/en/ai-gateway/rate-limits - the endpoint, user, and group rate-limit mechanics in QPM and TPM
- https://learn.microsoft.com/en-us/azure/databricks/ai-gateway/ - the Azure Databricks mirror confirming cross-cloud documentation
- https://community.databricks.com/t5/generative-ai/ai-query-not-affected-by-ai-gateway-s-rate-limits/td-p/134257 - the vendor-forum confirmation that ai_query batch inference gets usage tracking only, fetched 2026-10-16 with a Databricks employee's answer on record (the page 403s to plain curl but serves a full browser user agent)
- https://datapao.com/blog/databricks-unity-ai-gateway - the third-party guide whose 2026-12-26 and 2026-12-28 re-fetches no longer serve the regional-limits and GovCloud sections, so the GovCloud absence rests on its 2026-12-05 full read; the contextual service policies (moved from datapao.com/databricks-unity-ai-gateway/, which now redirects here; re-fetched 2026-11-08)
- https://docs.databricks.com/aws/en/data-governance/unity-catalog/service-policies - the service-policies reference (updated 2026-12-02, read 2026-12-07): streaming evaluation in Beta, embedding input checks only, and the services policies skip, Agent Services among them
- https://docs.databricks.com/aws/en/ai-gateway/agent-services - the agent services registration page (the page now stamps 2026-12-23; read 2026-12-28): Agent services in Beta, with registration and permissions only and no runtime invocation
