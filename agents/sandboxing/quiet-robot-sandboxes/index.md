---
title: Quiet Robot Sandboxes
created: 2026-12-27
updated: 2027-01-01
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, sandboxing, hosted, microvm]
readability: 3
audience_notes: >
  For engineers evaluating hosted sandbox services for short agent tasks, who know the
  category's incumbent (E2B) and the memory-kept resume claim made by snapshot-pause
  platforms. Assumes comfort reading a young vendor's self-published claims as claims.
---

Quiet Robot Sandboxes gives every AI agent a sealed Linux microVM that the vendor says starts and resumes in about half a second with its memory kept, wired with outbound network rules, an MCP server, and commands that can wait for a person's approval.

## What it is

The sandbox product inside Quiet Robot, a proprietary hosted suite that also sells fresh sandboxes for GitHub Actions jobs, a cloud browser for agents that is already signed in, and an Agent Playground (beta) where a person draws agent steps and approves the risky ones.
The suite advertises two unreleased helpers: Kip, an AI helper that asks before anything important, and Sithu, described as the vendor's own model deciding in twenty-one milliseconds when Kip asks first.
Developer documentation covers sandboxes, runners, and the Playground.
There is no public repository and no self-hosted option.

## Status

Young and partially shipping: sandboxes carry a live price (from $0.0315 per hour, fetched 2026-12-27), the GitHub runners and Agent Browser entries are marked new, the Playground is beta, and the two helpers are marked coming soon.
The mapped awesome list added it on 2026-12-26.
The half-second start and resume figures, the memory-kept resume, and the twenty-one-millisecond decision figure are all vendor-published, with no benchmark, audit, or independent write-up I could find, and the Hacker News search for the vendor returns only unrelated stories (searched 2026-12-27).

## Strengths

- The approval-gated command surface (commands that wait for a person's OK) builds human oversight into the sandbox API rather than leaving it to the caller.
- Memory-kept half-second resume, if it holds, would put interactive agent loops on par with snapshot-pause platforms without running them.
- Outbound network rules are part of the product surface rather than an afterthought.
- Pricing from $0.0315 per hour undercuts the hosted incumbents' published entry rates for short tasks.

## Cautions

- Every performance and isolation figure is self-published; there is no audit, benchmark, or critical coverage as of 2026-12-27.
- The suite is a bet on a roadmap: two of its headline products (Kip, Sithu) do not exist yet, and one surface is beta.
- Proprietary and repository-less, so nothing about the microVM boundary or the network rules can be inspected.
- A single-price-figure pricing page, with the tier structure not published in what the site serves, makes cost forecasting hard before committing.

## Pricing

Sandboxes start at $0.0315 per hour (the pricing page's headline figure, as of 2026-12-27); the page's tier detail beyond that figure is not published in the content it serves.
Consulting services are offered beside the product (a free call and a quote after it).

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-12-27 | Sandboxes | Baseline at recording: from $0.0315 per hour | https://www.quietrobot.ai/pricing |

## Compared to

E2B for the hosted Linux sandbox with the mature SDK ecosystem; Freestyle for full Linux VMs with cloning and hibernation on its own metal; Uno, the closest published comparison on the memory-kept instant-VM claim.
Choose Quiet Robot Sandboxes for short agent tasks where the approval gates and the sub-cent hourly floor fit, and the vendor's word on performance is acceptable.

## Bottom line

Recommended as a low-cost experiment for short, approval-sensitive agent tasks, and for watching whether the memory-kept resume claim gets independent verification.
Not for workloads that need verified isolation, an SDK beyond MCP, self-hosting, or a vendor that will predictably still be priced the same next quarter.

## Changes

- 2026-12-27 - Created.
- 2027-01-01 - Rotation re-verification: every cited URL re-fetched and alive (the landing page, the sandboxes page with the half-second claim standing, the pricing page still carrying the $0.0315-per-hour headline figure with no published tier detail, the docs index, the sandboxes docs page, the mapped source); the vendor-published figures remain unverified with no independent coverage found this run, so the young-and-partially-shipping reading stands.

## See also

- [E2B](../e2b/index.md) - the hosted incumbent whose SDK maturity is the bar a repository-less vendor has to clear.
- [Uno](../uno/index.md) - the closest published rival on the memory-kept instant-VM claim, also carrying an effectively absent community footprint.
- [Freestyle](../freestyle/index.md) - the full-Linux-VM hosted alternative when persistence means whole machines rather than microVM sessions.
- [Kuasar Sandbox](../kuasar-sandbox/index.md) - the self-hosted platform making the same pause/resume-with-memory promise on Apache-2.0 code you can read.

## References

- https://www.quietrobot.ai - the suite's landing page, the product list including the coming-soon helpers.
- https://www.quietrobot.ai/sandboxes - the sandboxes product page, the half-second start and resume claims, network rules, MCP, and approval waits.
- https://www.quietrobot.ai/pricing - the headline $0.0315-per-hour figure and the consulting offer, fetched 2026-12-27.
- https://www.quietrobot.ai/docs - the developer documentation index for sandboxes, runners, and the Playground.
- https://www.quietrobot.ai/docs/sandboxes - the sandboxes documentation page.
- https://github.com/arjan/awesome-agent-sandboxes - the mapped source whose 2026-12-26 addition surfaced the candidate, carrying the Linux-microVM description, read through the GitHub API this run.
