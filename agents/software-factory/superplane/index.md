---
title: SuperPlane
created: 2026-10-07
updated: 2026-12-10
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, software-factory, orchestration, self-hosted]
readability: 3
audience_notes: >
  Engineers comparing end-to-end factories that turn backlog issues into verified pull requests.
  Assumes you know what a work item, a pipeline stage, and a human review gate are.
---

SuperPlane is an open-source software factory that turns high-confidence backlog issues into verified, review-ready pull requests by coordinating coding agents, source control, CI, review, and approvals in one visible system.

## What it is

**A self-hosted factory platform from the Semaphore CI cofounder's team, where a task moves through defined stages and automations instead of an agent freelancing through it.**
SuperPlaneHQ builds it as a Go engine with a React surface (the repository's `go` and `react` topics): a factory holds tasks that move through stages you define, an automation starts agents in a sandbox from a prompt, Bash commands, or both and carries the approval points, and the whole factory is versioned as code in `.superplane/main.yml`, reviewed in a pull request and applied with the CLI, per the docs overview as of 2026-12-05.
**SuperPlane picks the harness itself from the model provider (OpenCode, Claude Code, or Codex) and calls itself model and vendor agnostic**: a workspace draws its models from one source, SuperPlane's own models, your Anthropic, OpenAI, or OpenRouter API key, or members' ChatGPT subscriptions for Codex, and each automation picks its model and thinking level from that list, per the docs agents and model-sources pages as of 2026-12-07; the any-agent-CLI-as-a-node line this note's matrix cell once carried from the pre-rewrite README appears nowhere in the current docs.
Every automation run, artifact, pull request, and its cost stays on the task, and the factory continuously evaluates which backlog issues agents can handle with high confidence while ambiguous work stays with the team.
The core is Apache-2.0, the website's logo row names OpenAI, Claude, GitHub, GitLab, AWS, Google Cloud, Azure, Daytona, CircleCI, Harness, Datadog, and Sentry, and the incident and chat tools this note once listed among the integrations are gone from the README and the website; an /ee directory ships under a separate Enterprise Edition license.

## Status

Active: 7,709 stars as of 2026-10-14, 742 forks and 398 open issues and pull requests (232 issues by the search API) as of 2026-12-10, pushed 2026-12-10 (main's newest commit the 2026-12-10 onboarding and column-color fixes), with v1.1.0 released 2026-12-02 as the second stable platform tag and v1.1.1 (2026-12-08) a one-commit backport release on the v1.1 branch, cli/v1.1.0 a new CLI component tag beside runner v0.2.1 and fleet-manager v0.1.7, and 96 commits on main unreleased past the platform tags, per the GitHub API as of 2026-12-10.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=superplanehq/superplane&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=superplanehq/superplane&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=superplanehq/superplane&type=date&legend=top-left" />
</picture>

**The positioning pivoted and the release story closed its loop: the January 2026 Show HN launched it as an open source DevOps control plane (21 points), the component train began as prereleases on 2026-10-13 and 2026-10-14 and moved past RC to stable runner tags at v0.2.1 beside fleet-manager v0.1.2 through v0.1.6, all published as container images, and v1.0.0 shipped 2026-10-27 as the first stable release, after an RC train that ran from v1.0.0-rc1 (2026-10-16) through rc9 in eleven days with a first CLI component at cli/v1.0.0-rc1 (2026-10-19).**
**v1.1.0 (2026-12-02), the second stable platform tag, lands the formerly unreleased batch as shipped features: Factory as Code with workspace stages and automations held as YAML under `.superplane/`, edited on the board or exported, planned, and applied through the CLI and GitHub sync with automation IDs, run history, and schedules kept; custom automations with no organization opt-in that run manually, on a schedule, from webhooks (intake now generally available), or from task, workspace, or mixed triggers; custom board stages with inline rename and auto-advance; multi-repository tasks by default across GitHub and Bitbucket; a personal ChatGPT subscription for Codex runs with quota windows and remaining monthly credits shown in Settings; organization single sign-on through one OpenID Connect connection with SCIM 2.0 provisioning under an SSO license grant; and GitHub Enterprise Cloud on ghe.com with licensed Enterprise features granted per organization.**
Its notes frame the loop this note reads it under: a task starts in Backlog, Implement runs the agent, Verify addresses pull request comments and status checks and re-runs failed checks with agent feedback, and the task reaches Done when the pull request merges.
The unreleased batch after v1.1.0 (commits of 2026-12-02 and 2026-12-03, no release past the tag) builds on it: an Update docs stage for Codex moved after Verify, Codex assignment with reusable rotation, automation runs shown inline in the task popup and on factory stages, fleet selection for automations, YAML-managed factory settings read-only with owners and connections kept out of workspace YAML, GPT-6.2 offered for Codex subscriptions, and MCP credentials revoked on a password change, per the commit history.
**The unreleased batch's 2026-12-09 and 2026-12-10 additions build on it: a JavaScript SDK carrying automation steps and organization integrations (#9865, #9897), a Daytona provider for Fleet Manager (#9924), Cursor connected from account settings (#9882), a workspace export manifest path (#9893), pull-request openings filtered by GitHub membership with Verify PR imports restricted to organization members (#9911, #9920), GitHub Enterprise Cloud hidden during onboarding (#9910), and the teal and purple column colors restored (#9938), per the commit history.**
The repository carries the software-factory topic, the README opens with "Open source factory for one-shot engineering", and the website and docs now sell "Build your software factory" on an open source automation engine with built-in runners for coding agents, which is the frame this note reads it under (as of 2026-12-05).

## Strengths

- **The task is a durable operational record**: every automation run, artifact, pull request, and its cost stays on the task, and a failed check goes back to the agent with its output for a fix and another automation run.
- **Confidence-gated intake**: it evaluates which issues agents can handle and leaves ambiguous work with humans, the boundary most factory pitches skip.
- **Uniform guardrails**: the same workflow-level rules apply to every run rather than living in per-agent prompts.
- **It meets the team where work already lives**: source control, CI, cloud, and observability names sit in the website's integration row, and your factory keeps its stages when you switch models, sandboxes, or CI providers.

## Cautions

- **The stable platform train is two releases old and still runs behind main**: v1.0.0 (2026-10-27) and v1.1.0 (2026-12-02) bracket five weeks of daily main pushes, so tag-tracking self-hosters still take weeks of main in one jump (the 2026-12-02 Codex-owner workspace sync fix is already unreleased past v1.1.0), and the stable train's own track record is two releases; the component train holds at runner v0.2.1 and fleet-manager v0.1.7 beside the new cli/v1.1.0 tag.
- **Open-core split**: the /ee directory sits under a separate Enterprise Edition license, and GitHub cannot classify the result.
- **Young platform surface**: a January 2026 launch as a DevOps control plane and a docs overview that now speaks of tasks, stages, and automation runs where the repository once described work orders, automation lines, and Runs mean the vocabulary is still settling.
- **It is broader than a factory**: the site still calls it an automation engine and pitches security-patch rollouts and preview checks beyond pull requests, which puts it in workflow-platform territory and dilutes the factory comparison.

## Pricing

The engine is open source and free to self-host with community support.
The website's plans (repriced between 2026-10-10 and 2026-11-13, as fetched 2026-12-05): Pay-as-you-go at $0 per month plus usage with 10 seats and up to 5 tasks in parallel, Starter at $20 per organization per month for up to 10 seats plus usage with unlimited parallel tasks, Team at $50 per user per month plus usage with up to 50 seats and bring-your-own API keys, and Enterprise custom with enterprise integrations, access controls, and priority support.
The former Business plan at $199 per organization per month with $50 shared monthly usage and the free OSS Projects tier no longer appear on the page.
Usage bills through prepaid credits: provider rate plus 10 percent on SuperPlane-provided tokens, with no markup when you connect your own subscriptions or API keys.

## Price history

| Date | Plan | Change | Source |
| ---- | ---- | ------ | ------ |
| 2026-10-10 | Business | First published pricing: Business $199 per organization per month with $50 shared monthly usage and unlimited team members, OSS Projects free, Enterprise custom. | [superplane.com/pricing](https://superplane.com/pricing/) |
| 2026-11-13 | All plans | Business $199 per organization per month replaced by Pay-as-you-go ($0 plus usage, 10 seats, 5 parallel tasks), Starter ($20 per organization per month), and Team ($50 per user per month, up to 50 seats, BYO keys); the OSS Projects free tier no longer appears; usage bills at provider rate plus 10 percent on SuperPlane-provided tokens, no markup on your own keys. | [superplane.com/pricing](https://superplane.com/pricing/) |

## Compared to

- [HAR](../har/index.md) isolates a fleet around a repo contract you already own; SuperPlane is a platform that owns the intake-to-PR line and the policies around it.
- [Fluent](../fluent/index.md) is a single-author binary whose loop learns from accepted work; SuperPlane is a company-backed platform whose loop is configured, not learned.
- [Ouroboros](../ouroboros/index.md) verifies locally with grading hidden from the worker; SuperPlane verifies at the workflow level and hands humans the review decision.

## Bottom line

**Recommended for teams that want backlog issues turned into review-ready pull requests under uniform guardrails, with the run history and cost of every step on record.**
Not for local-first, single-repo loops, and not for anyone who needs a stable release with a track record: v1.0.0 shipped on 2026-10-27.

## Changes

- 2026-10-07 - Created from the category's entrant scan as the largest member.
- 2026-10-10 - Recorded the website's first published pricing (Business $199 per organization per month with $50 shared monthly usage, OSS Projects free, Enterprise custom, machine and model usage rates), adding the Price history section; counts refreshed.
- 2026-10-13 - Recorded the first releases since the July stable tag: a component prerelease train (runner v0.1.0-rc.1 through rc.4, fleet-manager v0.1.0-rc.4 and rc.5, published as container images) on 2026-10-13 and 2026-10-14, which softens the release-lag caution while v0.30.0 remains the newest stable tag; counts refreshed.
- 2026-10-16 - Recorded the component train advancing past prerelease: runner v0.2.0 (the first stable runner tag) and fleet-manager v0.1.2 through v0.1.4 (2026-10-15), while v0.30.0 remains the newest stable platform tag.
- 2026-10-17 - Recorded the platform's first release candidate since July, v1.0.0-rc1 (2026-10-16, container image); v0.30.0 remains the newest stable tag; pushed date refreshed.
- 2026-10-21 - Recorded the RC train advancing to v1.0.0-rc2 (2026-10-19) and v1.0.0-rc3 (2026-10-20) and the first CLI component tag, cli/v1.0.0-rc1 (2026-10-19); v0.30.0 remains the newest stable platform tag; pushed date refreshed.
- 2026-10-23 - Recorded the RC train advancing to v1.0.0-rc4 (2026-10-22) and v1.0.0-rc5 (2026-10-23) and the component tags moving to runner v0.2.1 (2026-10-23) and fleet-manager v0.1.5 (2026-10-22); v0.30.0 remains the newest stable platform tag; pushed date refreshed.
- 2026-10-25 - Recorded the RC train advancing to v1.0.0-rc6 (2026-10-23) and v1.0.0-rc7 (2026-10-24) and fleet-manager reaching v0.1.6 (2026-10-24); v0.30.0 remains the newest stable platform tag; pushed date refreshed.
- 2026-10-28 - Recorded the v1.0.0 stable release (2026-10-27, the first stable platform tag, after rc8 and rc9 the same morning closed the rc1-through-rc9 train) and its Backlog-Implement-Verify-Done framing from the release notes, ending the stable-tags-lag-main caution; pushed date refreshed.
- 2026-10-31 - Recorded fleet-manager v0.1.7 (2026-10-28, a container image and chart digest bump with no feature notes) advancing the component train; pushed date refreshed.
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched (repository and releases via the API, the site, the docs overview, the LICENSE files, the pricing page, the Show HN thread, and the founder profile) and all claims confirmed except pricing; recorded the repricing (Business $199 per organization per month replaced by Pay-as-you-go $0 plus usage, Starter $20 per organization per month, and Team $50 per user per month, the OSS Projects free tier gone, usage at provider rate plus 10 percent on SuperPlane-provided tokens), with the Price history row appended; pushed and counts refreshed, no release past fleet-manager v0.1.7.
- 2026-11-14 - Volatile re-verification: pushed date and open-issue count refreshed, the newest main commit now a merge-confidence running check (2026-11-13, unreleased), and no release past fleet-manager v0.1.7; no material change.
- 2026-11-21 - Volatile re-verification: pushed date and counts refreshed (712 forks, 296 open issues), the newest main commit now the 2026-11-20 subscription-models fix for custom automations (unreleased), no release past fleet-manager v0.1.7, and the pricing page re-fetched unchanged (Pay-as-you-go, Starter $20, Team $50, Enterprise custom); no material change.
- 2026-11-29 - Volatile re-verification: pushed date and counts refreshed (721 forks, 327 open issues), main's newest commit the 2026-11-27 custom-automation restoration, and the unreleased 2026-11-25 to 2026-11-27 batch recorded (factory configuration as code, workspace webhooks and webhook intake, custom automations and stages, runners moving tasks between stages, an implementation-correctness check before merge, manual factory PR merging removed); no release past fleet-manager v0.1.7 and the pricing page re-read unchanged (Pay-as-you-go, Starter $20, Team $50, Enterprise custom).
- 2026-12-02 - Recorded v1.1.0 (2026-12-02), the second stable platform tag: Factory as Code with workspace stages and automations as YAML under `.superplane/` applied through the CLI or GitHub sync, custom automations and custom board stages, generally available webhook intake, multi-repository tasks by default, personal ChatGPT subscriptions for Codex runs, OIDC plus SCIM single sign-on under an SSO license grant, and GitHub Enterprise Cloud support with per-organization Enterprise licensing; the only-stable-tag caution rewritten around the two-tag train with cli/v1.1.0 the newest component tag; resolved the preflight's unknown-license finding by reading the LICENSE file (Apache-2.0 with the `/ee` directory under the SuperPlane Enterprise Edition License) and marking its Reference line; counts refreshed (726 forks, 411 open issues), pushed date 2026-12-02, and the pricing page re-read unchanged (Pay-as-you-go, Starter $20, Team $50 per user, Enterprise custom).
- 2026-12-04 - Volatile re-verification: pushed date and counts refreshed (727 forks, 450 open issues), main's newest commit the 2026-12-03 fix hiding pull request feedback from stage active runs (#9797), and the unreleased batch after v1.1.0 recorded (an Update docs stage and reusable-rotation assignment for Codex, automation runs on factory stages and in the task popup, read-only YAML-managed factory settings, fleet selection for automations, GPT-6.2 for Codex subscriptions, MCP credentials revoked on password change); no release past v1.1.0; the pricing page re-fetched unchanged (Starter $20 per organization per month up to 10 seats, Team $50 per user per month, Enterprise custom).
- 2026-12-05 - Volatile re-verification: pushed date and counts refreshed (729 forks, 418 open issues and pull requests, 256 issues by the search API), main's newest commit the 2026-12-04 Elastic alert payload extraction (#9779) with the 2026-12-05 pushed_at a push landing off main, and the unreleased batch after v1.1.0 extended (a PR-opened workspace trigger, new pull requests imported into Codex, Bitbucket Cloud factory YAML sync, the stage board redesign made standard, finished run summaries revealed once, and the task outcome removed from stage run history); no release past v1.1.0; the pricing page re-fetched unchanged (Pay-as-you-go, Starter $20 per organization per month up to 10 seats, Team $50 per user per month, Enterprise custom).
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched (the repository, the site, the docs overview, the LICENSE file, the pricing page, the Show HN thread, the founder profile, and the releases API) and the What-it-is, Strengths, Cautions, and Compared-to claims re-read against them; recorded the docs and site moving from work orders, automation lines, and Runs to tasks, stages, and automation runs (one record per task), the site's "Build your software factory" positioning replacing one-shot routine engineering while the README keeps "Open source factory for one-shot engineering", and the integration row without incident or chat tools; Starter's 10-seat cap added to Pricing, prices unchanged.
- 2026-12-07 - Corrected the harness claim the matrix's Coding agent cell still carried from the pre-rewrite README (Claude, Cursor, OpenAI, OpenRouter, Perplexity via integrations): the docs agents, models, and model-sources pages read 2026-12-07 have SuperPlane pick the harness from the model provider (OpenCode, Claude Code, or Codex), model and vendor agnostic, each automation choosing its model and thinking level from a workspace source of SuperPlane's models, your Anthropic, OpenAI, or OpenRouter key, or members' ChatGPT subscriptions for Codex, recorded in What it is with three Reference lines; volatile re-verification: pushed date and counts refreshed (732 forks, 430 open issues and pull requests, 257 issues by the search API), main's newest commit unchanged, no release past v1.1.0, and the pricing page re-fetched unchanged (Pay-as-you-go, Starter $20 per organization per month up to 10 seats, Team $50 per user per month, Enterprise custom).
- 2026-12-09 - Volatile re-verification: recorded v1.1.1 (2026-12-08), a one-commit backport release carrying fixes and refactors onto the v1.1 branch; counts refreshed (738 forks, 384 open issues and pull requests, 226 issues by the search API); pushed date refreshed to 2026-12-09 (main's newest commit the 2026-12-08 Review Docs stage removal, #9895, the 2026-12-09 pushed_at a push landing off main) with the unreleased batch after v1.1.0 extended by the 81 commits past v1.1.1 (AWS, GCP, and Azure runner system log exports, organization fleets in Fleet Manager with macOS release archives, Factory inputs and GitHub pull request tools in custom automations, portable model IDs and portable factory model overrides in Factory and Automation YAML, Merge confidence review rules, gated personal Cursor sign-in, new organizations starting on Pay-as-you-go, Codex intake automations and the Review Docs stage removed, factory YAML sync restored, the README clarifying what SuperPlane does, and unused-seat plan prices synced from Polar); no pricing change.
- 2026-12-10 - Extended the unreleased batch past v1.1.1 with the 2026-12-09 and 2026-12-10 additions (a JavaScript SDK with automation steps and organization integrations, a Daytona Fleet Manager provider, Cursor connected from account settings, a workspace export manifest path, pull-request openings filtered by GitHub membership with Verify PR imports restricted to organization members, GitHub Enterprise Cloud hidden during onboarding, column colors restored); counts refreshed (742 forks, 398 open issues and pull requests, 232 issues by the search API, 96 commits past v1.1.0); pushed date refreshed to 2026-12-10.

## See also

- [HAR](../har/index.md) - the fleet-harness alternative that keeps your repo as the contract
- [Fluent](../fluent/index.md) - the self-improving factory comparison
- [Ouroboros](../ouroboros/index.md) - the hidden-grading verification comparison
- [Software Factory Feature Matrix](../software-factory-feature-matrix/index.md) - where the platform column sits among the factories
- [Code Factories: Wow](../../../code-factories-wow/index.md) - the corpus metaphor this platform scales toward

## References

- https://github.com/superplanehq/superplane - repository: "Open source factory for one-shot engineering", the Apache 2.0 engine line, and the topics; the work-order and automation-line model it once described is gone from the README (as of 2026-12-05)
- https://superplane.com - the "Build your software factory" positioning: an open source automation engine with built-in runners for coding agents, verification loops, factory as code, and the integration row (as of 2026-12-05)
- https://docs.superplane.com/get-started/overview - the docs overview as of 2026-12-05: tasks, stages, automations, verification loops, and factory as code in .superplane/main.yml
- https://docs.superplane.com/concepts/agents/ - the agents concept page as of 2026-12-07: a coding agent run in a sandbox per automation run, SuperPlane picking the harness (OpenCode, Claude Code, or Codex) from the model provider, and the agent settings every automation run shares
- https://docs.superplane.com/billing/models/ - the models page (last updated 2026-12-03), read 2026-12-07: the workspace's allowed models and each automation's model and thinking level
- https://docs.superplane.com/billing/model-sources/ - the model sources page as of 2026-12-07: one source per workspace (SuperPlane-provided models at provider rate plus 10 percent, your Anthropic, OpenAI, or OpenRouter key on Team and Enterprise, or members' ChatGPT subscriptions for Codex), sandbox time on SuperPlane credits with every source
- https://github.com/superplanehq/superplane/blob/main/LICENSE - Apache-2.0 core with the /ee Enterprise Edition license, read 2026-12-02 and re-read 2026-12-05 from the file itself (an Apache 2.0 grant headed by the /ee carve-out) <!-- preflight-license: unknown -->
- https://news.ycombinator.com/item?id=46793814 - the January 2026 Show HN as an open source DevOps control plane, 21 points
- https://api.github.com/repos/superplanehq/superplane/releases - the release train: v1.0.0 (2026-10-27) the first stable platform tag and v1.1.0 (2026-12-02) the second with its Factory as Code, custom automation, multi-repository, Codex subscription, SSO, and GitHub Enterprise Cloud notes, cli/v1.1.0 the newest component tag beside fleet-manager v0.1.7 (2026-10-28) and runner v0.2.1, after the rc1-through-rc9 train and the v0.30.0 July tag (as of 2026-12-10, v1.1.1 the newest platform tag)
- https://github.com/markoa - Marko Anastasov, SuperPlaneHQ and Semaphore cofounder
