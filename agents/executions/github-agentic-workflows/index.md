---
title: GitHub Agentic Workflows
created: 2026-08-24
updated: 2026-12-05
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, executions, github-actions, workflows]
readability: 3
audience_notes: >
  Maintainers who want repository chores to run without them and already live in GitHub Actions.
  Assumes familiarity with Actions triggers, permissions, and the gh CLI.
---

GitHub Agentic Workflows (gh-aw) define repository automation in Markdown with YAML frontmatter, compiled into a hardened GitHub Actions workflow that runs an AI coding agent with guardrails.

**GitHub Actions is becoming the default execution layer for code agents, and gh-aw is the mechanism that makes an untrusted LLM in CI survivable.**

## What it is

You write a Markdown file whose frontmatter declares triggers, permissions, tools, safe outputs, and an engine, and the `gh-aw` CLI extension compiles it into a `.lock.yml` Actions workflow.
Six engines are built in (Copilot as default, Claude Code, Codex, Gemini, experimental Agy, and Pi), and third-party agents arrive as imported Markdown engine definitions maintained by their publishers.
The docs ship those as unsupported samples with no compatibility or maintenance commitment (OpenCode, Cursor, Kiro, Aider, Crush, DeepSeek Harness, Goose, Factory Droid, LangGraph, and mini-SWE-agent, with Pydantic AI linked to its publisher's definition), and an imported definition is executable configuration you review before use.
Gemini is deprecated in favor of Agy but stays selectable.
It is built by GitHub Next with Microsoft Research, MIT-licensed, in public preview.

## Status

**Active preview with real traction.**
About 5.4k stars as of 2026-10-13, 21,306 commits and 666 forks as of 2026-12-05 in `github/gh-aw`.
The February 2026 Hacker News launch thread drew 302 points and 141 comments.
The trust story has kept moving: an August 2026 billing bug forced the retirement of releases 0.68.4 through 0.71.3, a critical security advisory published August 27 forced the pre-emptive retirement of releases 0.83.3 through 0.85.3 (patched in 0.85.4), a notice that still sits in the README while the billing one was cleared, and a high-severity advisory published September 23 added an HTTPS egress allowlist bypass via TLS SNI domain fronting, affecting releases through 0.89.17 and patched in 0.89.17.
Four more critical advisories landed on 2026-10-14: the worst (CVSS 9.2) lets sandboxed agent code steal the workflow job token through the credential sidecar and exfiltrate it past the egress filter, and three more cover MCP flag injection, an ungated `mcp-inspect` command path, and argv injection into spawned `gh aw` subcommands, all patched in the v0.91.12 to v0.91.13 window with no README notice for this batch as of 2026-10-16.
A medium advisory published 2026-10-31 (GHSA-fqvc-336c-4fp9, OTLP authentication credentials exposed in eval logs and artifacts, listed as affecting releases below v0.91.3) is the first advisory since that batch, and its own body notes the affected and patched ranges are still being verified.
Two more advisories landed on 2026-11-05, both patched in the v1.2.0 prerelease published the same day: a high-severity one on a predictable non-exclusive .tmp file write with permissive mode retention in the compile pipeline's `writeMCPCompileProgress`, and a medium one where the Copilot backend of `universal-llm-consumer` engines sets `OPENAI_API_KEY` to the Copilot credential and sends it to api.openai.com (affected and patched ranges as listed in each advisory).
A high-severity advisory published 2026-11-11 (GHSA-4fwp-8v7m-jhhr) covers safe-output patch generation: when `create_pull_request` generates its patch, a `git fetch` it triggers can execute an agent-controlled Git remote helper inside the safe-outputs container with `GITHUB_TOKEN` in its environment (listed as affecting releases through 0.92.0 and patched in 1.2.0).
Two medium advisories published 2026-12-01 are both patched in 1.4.4: agent-session code can rewrite the workflow intent that threat detection reads (GHSA-8hm9-7ccc-h54m, affecting 1.2.2 through 1.4.3), and the Copilot SDK shell permission handler approves allowlisted commands containing command substitution, bypassing `tools.bash` (GHSA-8hc4-gpq8-h754, affecting everything below 1.4.4).
The release line keeps churning and crossed its first 1.0 mark: v1.0.0 published as a prerelease on 2026-10-26 and v1.0.1 stable-marked on 2026-10-27, with the v1.4.8 prerelease (2026-12-05) now topping the train above v1.4.6 (2026-12-04), v1.4.5 (2026-12-01), v1.4.4 (2026-12-01), v1.4.2 (2026-11-30), and the v1.4.1 (2026-11-28), v1.4.0 (2026-11-23), v1.3.1 (2026-11-18), and v1.3.0 (2026-11-16) prereleases, v1.2.3 (2026-11-13) and the v1.2.1 and v1.2.0 prereleases below, and v1.2.2 (2026-11-10, stable-marked, still the newest stable), which shows how quickly this preview will break its users.
v1.4.0 carries breaking changes of its own: workflows that select no model now route through cost-first automatic model routing on Copilot inference, `pull_request_target` admits same-repository pull requests only unless forks are listed, safe-output authorization fails closed, and `latest` downloads of the runtime and the Copilot CLI fail closed without a pinned checksum digest.
v1.4.1 adds two more: the work-queue protocol moves to v4 (pool limits come from the compiled policy on every run and effects apply at least once, so a worker that dies after applying an effect can run again), and `gh aw logs --dry-run` is renamed `--only-dry-run` with the old flag kept as a deprecated alias.
v1.4.2 (2026-11-30) is the largest breaking cut so far: Go 1.27.4 is required for builds, eligible workflows with no model or routing setting default to `goal: cost` and `mode: auto` routing on Copilot inference, the native Jira, Linear, and Azure DevOps integrations are removed in favor of declarative connectors (with a codemod), runtime and Copilot CLI downloads require a pinned checksum digest, `merge-pull-request` blocks pull requests that change protected files unless configured otherwise, `issue-intent` is off by default for the issue safe outputs, the `--outcomes` flags are renamed `--adoption`, and the work-queue config moves to `work_queue` in `aw.json`.
v1.4.4 and v1.4.5 (both 2026-12-01) make Cursor and Kiro vendor egress opt-in and reject schedule intervals cron cannot represent evenly (such as `every 90 minutes`), and v1.4.5 hardens security scanning (scan evidence tracked apart from finding counts, planted symlinks rejected in post-agent host copies) and consolidates model tier selection across engine launches.
v1.4.6 (2026-12-04) lists no new breaking change: it guards the Cursor and Kiro vendor network opt-ins, adds `on.activation-context` (`base` or `current`), lets Aider, OpenCode, Crush, and DeepSeek Harness opt into task routing on GitHub Copilot, and adds scheduled per-pool dispatchers and a typed JavaScript queue API to the work queue.
v1.4.8 (2026-12-05, with no v1.4.7 published) carries three more breaking changes: `goal: cost-speed` now fails compilation on every AWF version, a configuration that sets both the deprecated `repos` field and `allowed-repos` fails validation, and project-mode work queues stop using the Projects API and track work with task Issues labelled `<label>:<pool>` (so `issues: false` with project mode is rejected).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=github/gh-aw&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=github/gh-aw&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=github/gh-aw&type=date&legend=top-left" />
</picture>

## Strengths

- **The guardrail stack is the product**: read-only tokens by default, secrets isolated from the agent runtime, an agent workflow firewall, validated safe-output jobs that apply writes with scoped permissions, threat detection scans, and prompt-injection integrity filtering.
- Cost controls are first-class: `max-ai-credits` caps a run (default 1,000 AIC, where 1 AIC = $0.01), `max-daily-ai-credits` caps a workflow per day (default 5,000 AIC), and `gh aw logs` and `gh aw audit` give spend visibility.
- Engine choice means you are not locked to one model vendor inside your CI.
- It complements rather than replaces deterministic Actions: use Actions for builds, agentic workflows for triage, CI investigation, and docs drift.

## Cautions

- **Public preview, and the project says so bluntly**: the README closes its security section with "use it with caution, and at your own risk".
- The dogfooding record is instructive: HN commenters found agent-authored PRs in the gh-aw repo itself that mis-implemented a dependency bump and were still merged by a human maintainer.
- Compiling Markdown into generated workflows adds a layer few people will read; one early user reported `gh aw init` pushing a token secret to the wrong repo (since fixed with extra confirmations).
- AIC estimates are best-effort and may not match provider invoices, so budget on your provider's dashboard, not gh-aw's numbers.

## Pricing

Two costs stack: GitHub Actions minutes plus inference billed by the engine.
With the Copilot engine, usage maps to Copilot AI credits; third-party engines bill through their providers.
Self-hosted and ARC runners are supported, which can zero out the Actions-minutes side.

## Compared to

- [Claude Code Action](../claude-code-action/index.md): the official single-agent incumbent on the same platform (9,497 stars as of 2026-10-13), better for the @claude mention workflow, weaker on multi-engine guardrails.
- [Copilot automations](../copilot-automations/index.md): GitHub's hosted scheduled and event triggers, no files in your repo, Copilot-only.
- [Claude Code hooks](../claude-code-hooks/index.md): event triggers inside one harness session, versus repository-level automation across engines.

## Bottom line

**Recommended for maintainers automating issue triage, CI failure investigation, and documentation upkeep, provided a human still reviews every write.**
Not for teams that need stability guarantees, since a billing bug and a critical security advisory each forced release retirements as recently as August 2026.
My disagreeable claim: even in preview, I would start here rather than hand-rolling a script that shells out to a coding agent, because the safe-outputs gate is worth more than any bespoke wrapper your team will write and abandon.

## Changes

- 2026-08-24 - Created among the seed notes of the Executions category.
- 2026-08-30 - Recorded the retired-release notice cleared from the README after the August billing-bug retirements.
- 2026-09-12 - Corrected the release line: every v0.89.x release is a prerelease, with v0.88.7 the last stable.
- 2026-09-16 - Recorded the critical security advisory that forced the pre-emptive retirement of releases 0.83.3 through 0.85.4, a notice still live in the README, and refreshed the release train to v0.89.15.
- 2026-09-18 - Refreshed the fork count (541 to 544) and re-confirmed the release line unchanged, v0.89.15 still the newest prerelease and v0.88.7 the last stable.
- 2026-09-20 - Refreshed the release train to v0.89.17 (September 19) and re-confirmed v0.88.7 as the last stable release and the security-advisory notice still live in the README.
- 2026-09-24 - Refreshed the release train to v0.89.21 (September 23) and re-confirmed v0.88.7 as the last stable release; fork count refreshed to 558.
- 2026-09-27 - Recorded the prerelease-versus-stable flip: v0.89.21 (2026-09-23) is now the newest stable-marked release and v0.89.22 (2026-09-27) runs as a prerelease, retiring the v0.88.7-last-stable record; forks refreshed to 562.
- 2026-09-29 - Refreshed the release train to v0.90.0 (2026-09-28, a prerelease) and re-confirmed v0.89.21 as the newest stable-marked release; forks refreshed to 564.
- 2026-10-01 - Reworded banned-term words out of the prose; meaning unchanged.
- 2026-10-02 - Release train refreshed to v0.90.1 (2026-09-30, a prerelease) with v0.89.21 still the newest stable-marked release, the README advisory notice re-confirmed live, and growth refreshed (about 5.3k stars, 571 forks).
- 2026-10-03 - Corrected the retired-release range to 0.83.3 through 0.85.3, since the advisory patches in 0.85.4 rather than retiring it, refreshed the release train to v0.90.3 (2026-10-03, a prerelease) with v0.89.21 still the newest stable-marked release, and refreshed forks to 572.
- 2026-10-06 - Refreshed the release train to v0.91.0 (2026-10-05, a prerelease) with v0.89.21 still the newest stable-marked release, re-confirmed the security-advisory notice still live in the README, and refreshed forks to 574.
- 2026-10-06 - Release train refreshed again to v0.91.1 (2026-10-06, a prerelease), and the daily cost cap (`max-daily-ai-credits`, 5,000 AIC default) added to the cost-controls strength; the claude-code-action star count moved to about 9.4k as a routine refresh.
- 2026-10-07 - Recorded the high-severity advisory published September 23 (GHSA-x78f-wrrj-4h24, an HTTPS egress allowlist bypass via TLS SNI domain fronting, patched in 0.89.17) as the newest entry in the advisory record, refreshed the release train to v0.91.4 (2026-10-06, a prerelease) with v0.89.21 still the newest stable-marked release, updated the imported-sample engine list to eight after DeepSeek Harness, Goose, and Pydantic AI joined, and refreshed growth to about 5.4k stars and 576 forks.
- 2026-10-08 - Refreshed the release train to v0.91.5 (2026-10-07, a prerelease) with v0.89.21 still the newest stable-marked release, re-confirmed the security-advisory notice still live in the README and no new advisory published, and refreshed forks to 578.
- 2026-10-09 - Refreshed the release train to v0.91.6 (2026-10-08, a prerelease) with v0.89.21 still the newest stable-marked release, re-confirmed the security-advisory notice still live in the README, and refreshed forks to 581.
- 2026-10-10 - Refreshed the release train to v0.91.7 (2026-10-09, a prerelease) with v0.89.21 still the newest stable-marked release, re-confirmed the security-advisory notice still live in the README and no new advisory published since September 23, refreshed forks to 582, and moved the claude-code-action count to about 9.5k as a routine refresh.
- 2026-10-11 - Recorded the sixth built-in engine (experimental Agy, with Gemini deprecated in its favor) against the current engines reference, re-confirmed the release train unchanged (v0.91.7 still newest, v0.89.21 still the newest stable-marked) and no new advisory, and refreshed forks to 584.
- 2026-10-11 - Repointed the Claude Code Action comparison to its new research note in this category after the official-Actions family admission.
- 2026-10-13 - Refreshed the release train to v0.91.11 (2026-10-13, a prerelease, the fourth in the three days since October 11) with v0.89.21 still the newest stable-marked release, re-confirmed the security-advisory notice still live in the README and no new advisory, and refreshed growth (about 5.4k stars, 585 forks, roughly 18,700 commits).
- 2026-10-16 - Recorded the four critical advisories published October 14 (the sandbox job-token exfiltration through the credential sidecar, CVSS 9.2, patched in v0.91.12, plus three MCP-surface flaws) and refreshed the release train to v0.92.2 with the stable line moved to v0.91.12 and v0.92.0, the first stable-marked releases since September 23; the full note was re-verified out of rotation with every cited URL re-fetched and the six-engine, eight-import, cost-cap, and README-notice claims confirmed against the live docs.
- 2026-10-20 - Repointed the two GitHub docs references to their current paths after a docs reorganization (the old paths now redirect); each new target re-fetched and its claim re-confirmed (AIC billing, the rationale and approvals layer).
- 2026-10-22 - Added the github/gh-aw star history chart to the Status section; the note's subject repository was the only one in the category still missing it.
- 2026-10-24 - Refreshed the release train to v0.93.3 (2026-10-24, a prerelease) with the stable line at v0.93.2 (October 23) and v0.93.0 (October 21), re-confirmed the README advisory notice still live and no new advisory published since the October 14 batch, and refreshed forks to 597.
- 2026-10-25 - Refreshed the release train to v0.93.4 (2026-10-25), stable-marked, with the prerelease flag on v0.93.3 since cleared and only v0.93.1 still a prerelease, re-confirmed the README advisory notice still live and no new advisory published since the October 14 batch, and refreshed forks to 601.
- 2026-10-26 - Refreshed the release train to v0.93.5 (2026-10-25, stable-marked) and v0.93.6 (2026-10-26, a prerelease), re-confirmed the README advisory notice still live and no new advisory published since the October 14 batch, and refreshed forks to 603.
- 2026-10-27 - Recorded the v1.0.0 prerelease (2026-10-26), the first 1.x cut, published above v0.93.6; the README advisory notice and the no-new-advisory record re-confirmed against the advisories list, and forks refreshed to 604.
- 2026-10-30 - Refreshed the release train to v1.0.1 (2026-10-27, stable-marked) above the v1.0.0 prerelease, re-confirmed the README advisory notice still live and no new advisory published since the October 14 batch, and refreshed forks to 609.
- 2026-11-01 - Recorded the medium advisory GHSA-fqvc-336c-4fp9 published 2026-10-31 (OTLP authentication credentials exposed in eval logs and artifacts, listed as affecting below v0.91.3, with the advisory itself flagging the ranges as still unverified), the first since the October 14 batch; re-confirmed the README advisory notice still live and v1.0.1 still the newest release, and refreshed forks to 614.
- 2026-11-05 - Recorded the two advisories published 2026-11-05, both patched in v1.2.0 (the high-severity predictable .tmp-file write and permissive-mode retention in the compile pipeline, GHSA-796w-fvw2-ccmp, and the medium Copilot-token-to-api.openai.com exposure in universal-llm-consumer engines, GHSA-vc9g-q5h8-x44c), recorded the v1.2.0 prerelease (2026-11-04) topping the train above v1.0.1, still the newest stable-marked release, re-confirmed the README advisory notice still live, and refreshed forks to 615.
- 2026-11-07 - Refreshed the release train to v1.2.1 (2026-11-06, a prerelease) above v1.2.0, with v1.0.1 still the newest stable-marked release, re-confirmed the README advisory notice still live and no advisory published since the 2026-11-05 pair, and refreshed forks to 619.
- 2026-11-08 - Refreshed forks to 621 and re-confirmed the release train unchanged (v1.2.1 still the newest release above v1.0.1, still the newest stable-marked) and no advisory published since the 2026-11-05 pair.
- 2026-11-11 - Refreshed the release train to v1.2.2 (2026-11-10, stable-marked) above the v1.2.1 and v1.2.0 prereleases, taking the newest-stable slot from v1.0.1; the README advisory notice re-confirmed live, no advisory published since the 2026-11-05 pair, and the counters refreshed (625 forks, roughly 19,900 commits).
- 2026-11-13 - Recorded the high-severity advisory published 2026-11-11 (GHSA-4fwp-8v7m-jhhr, safe-output patch generation can execute an agent-controlled Git remote helper with the job token in its environment, affecting through 0.92.0, patched in 1.2.0), and refreshed the release train to the v1.2.3 prerelease (2026-11-13) above v1.2.2, still the newest stable-marked release; the counters refreshed (625 to 626 forks).
- 2026-11-15 - Refreshed the commit count (roughly 19,900 to roughly 20,200) after the 2026-11-15 push; forks and the release train re-confirmed unchanged (v1.2.3 prerelease still the newest, v1.2.2 still the newest stable), no advisory published since the 2026-11-11 one, and the README advisory notice still live.
- 2026-11-20 - Refreshed the release train to the v1.3.1 (2026-11-18) and v1.3.0 (2026-11-16) prereleases above v1.2.3, with v1.2.2 still the newest stable-marked release; no advisory published since the 2026-11-11 one, and the counters refreshed after the 2026-11-20 push (626 to 638 forks, roughly 20,200 to roughly 20,400 commits).
- 2026-11-22 - Refreshed the counters after the 2026-11-22 push (638 to 639 forks, roughly 20,400 to roughly 20,500 commits); the release train re-confirmed unchanged (the v1.3.1 prerelease still the newest, v1.2.2 still the newest stable) and no advisory published since the 2026-11-11 one.
- 2026-11-24 - Fully re-verified in rotation with every cited URL re-fetched: the product page (AIC billing at 1 AIC = $0.01), the reference site (the 1,000 and 5,000 AIC caps, self-hosted and ARC runners, the GitHub Next and Microsoft Research credit), all seven advisory records, the README notice for the August 27 advisory, the 302-point launch thread, and the rationale page all re-confirmed; corrected the engine record after the docs moved the imported samples to a Custom AI engines page that lists them as unsupported (ten samples now, with Factory Droid, LangGraph, and mini-SWE-agent added and Pydantic AI a publisher definition), recorded the v1.4.0 prerelease (2026-11-23) topping the train with its breaking changes (cost-first automatic model routing by default, same-repository-only `pull_request_target` forks, fail-closed safe-output authorization, fail-closed `latest` downloads), fixed the See also engine count from five to six, and refreshed the counters after the 2026-11-24 push (639 to 640 forks, roughly 20,500 to roughly 20,600 commits); no advisory published since the 2026-11-11 one and v1.2.2 still the newest stable.
- 2026-11-29 - Volatile re-verification after the 2026-11-29 push: recorded the v1.4.1 prerelease (2026-11-28) topping the train with its two breaking changes (the work-queue protocol at v4 with at-least-once effects, and `gh aw logs --dry-run` renamed `--only-dry-run` with the old flag a deprecated alias), and refreshed the counters (644 to 652 forks, roughly 20,700 to roughly 20,900 commits); the advisories list re-checked with nothing published since the 2026-11-11 one, the README's August 27 retirement notice still live, and v1.2.2 still the newest stable.
- 2026-12-02 - Volatile refresh after the push signal: the release train moved to the v1.4.5 prerelease (2026-12-01) above v1.4.4 and v1.4.2, the breaking changes of the three cuts recorded (Go 1.27.4, cost-first auto routing by default, native Jira, Linear, and Azure DevOps integrations moved to declarative connectors, checksum pins required for downloads, Cursor and Kiro vendor egress opt-in, uneven schedule intervals rejected), two medium advisories of 2026-12-01 recorded (both patched in 1.4.4), the counters refreshed (21,060 commits, 661 forks), and v1.2.2 still the newest stable.
- 2026-12-04 - Recorded the v1.4.6 prerelease (2026-12-04), now topping the train with no new breaking change: the Cursor and Kiro vendor network opt-ins guarded, `on.activation-context` added, task-routing opt-ins for Aider, OpenCode, Crush, and DeepSeek Harness on GitHub Copilot, and scheduled per-pool dispatchers with a typed JavaScript queue API for the work queue; the advisories list re-checked with nothing published since the 2026-12-01 pair, and the counters refreshed (21,060 to 21,233 commits, 661 to 664 forks, pushed 2026-12-04).
- 2026-12-05 - Fully re-verified in rotation with every cited URL re-fetched: the product page (AIC billing at 1 AIC = $0.01), the reference site (the cost caps, self-hosted and ARC runners, the GitHub Next and Microsoft Research credit, the six built-in engines with Agy experimental and Gemini deprecated, and the unsupported custom engine samples), all nine advisory records, the README's notice for the August 27 retirement and its use-at-your-own-risk line, the 302-point launch thread, and the v1.4.0 through v1.4.6 release notes all re-confirmed; recorded the v1.4.8 prerelease (2026-12-05) topping the train with three breaking changes (`goal: cost-speed` fails compilation, conflicting `repos` and `allowed-repos` scopes rejected, project-mode work queues on task Issues instead of the Projects API) and no v1.4.7 published; the counters refreshed (21,233 to 21,306 commits, 664 to 666 forks, pushed 2026-12-05), nothing published to the advisories list since the 2026-12-01 pair, and v1.2.2 still the newest stable.

## See also

- [Copilot automations](../copilot-automations/index.md) - the hosted, Copilot-only sibling on the same platform
- [Claude Code](../../harnesses/claude-code/index.md) - one of the six built-in engines
- [Claude Code hooks](../claude-code-hooks/index.md) - in-harness event triggers versus repo-level automation

## References

- https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/about-github-agentic-workflows - product definition, security model, AIC billing
- https://github.github.com/gh-aw/ - full reference: engines, guardrails, cost management
- https://github.github.com/gh-aw/reference/engines/ - the built-in engine list (six, with Agy experimental and Gemini deprecated; the imported samples moved to the Custom AI engines page), as of 2026-10-11 (re-checked 2026-10-24, 2026-11-24, and 2026-12-05)
- https://github.github.com/gh-aw/reference/third-party-agent/ - the Custom AI engines page: an imported engine definition is executable configuration, and the unsupported sample list (OpenCode, Aider, Crush, Cursor, DeepSeek Harness, Factory Droid, Goose, Kiro, LangGraph, mini-SWE-agent, with Pydantic AI as a publisher definition) carries no compatibility or maintenance commitment (fetched 2026-11-24 and 2026-12-05)
- https://github.com/github/gh-aw - repository scale, MIT license, as of 2026-10-13
- https://api.github.com/repos/github/gh-aw/releases?per_page=6 - the release train (the v1.4.8 prerelease on 2026-12-05 above v1.4.6 (2026-12-04), the v1.4.5 and v1.4.4 prereleases of 2026-12-01, v1.4.2 on 2026-11-30, and the v1.4.1 prerelease of 2026-11-28; v1.4.0 (2026-11-23) and the stable v1.2.2 cut of 2026-11-10 now sit past the six-item page; re-fetched 2026-12-05)
- https://api.github.com/repos/github/gh-aw/releases/tags/v1.4.0 - the v1.4.0 prerelease notes: the breaking changes (cost-first automatic model routing by default, same-repository-only `pull_request_target` forks, fail-closed safe-output authorization, fail-closed `latest` downloads without a pinned checksum digest; fetched via the API 2026-11-24 and 2026-12-05)
- https://api.github.com/repos/github/gh-aw/releases/tags/v1.4.1 - the v1.4.1 prerelease notes: the work-queue protocol v4 breaking change (pool limits from the compiled policy, at-least-once effects) and the `--dry-run` to `--only-dry-run` rename (fetched via the API 2026-11-29 and 2026-12-05)
- https://api.github.com/repos/github/gh-aw/releases/tags/v1.4.2 - the v1.4.2 prerelease notes: the breaking changes (Go 1.27.4, cost-first auto routing by default, native Jira, Linear, and Azure DevOps integrations moved to declarative connectors, checksum pins required for downloads, tightened merge and fork gates, `issue-intent` off by default, the `--adoption` rename, `work_queue` in `aw.json`, graders in a separate job) and the live routing learning highlight (fetched via the API 2026-12-02 and 2026-12-05)
- https://api.github.com/repos/github/gh-aw/releases/tags/v1.4.4 - the v1.4.4 prerelease notes: Cursor and Kiro vendor egress opt-in, uneven schedule intervals rejected, reserved JavaScript names rejected for MCP servers (fetched via the API 2026-12-02 and 2026-12-05)
- https://api.github.com/repos/github/gh-aw/releases/tags/v1.4.5 - the v1.4.5 prerelease notes: the same two migration items plus the security-hardening list (fetched via the API 2026-12-02 and 2026-12-05)
- https://api.github.com/repos/github/gh-aw/releases/tags/v1.4.6 - the v1.4.6 prerelease notes: no breaking-change section, the Cursor and Kiro vendor network opt-ins guarded, `on.activation-context` added, task-routing opt-ins for Aider, OpenCode, Crush, and DeepSeek Harness on GitHub Copilot, and scheduled per-pool dispatchers with a typed JavaScript queue API (fetched via the API 2026-12-04 and 2026-12-05)
- https://api.github.com/repos/github/gh-aw/releases/tags/v1.4.8 - the v1.4.8 prerelease notes, now topping the train: three breaking changes (`goal: cost-speed` fails compilation on every AWF version, conflicting `repos` and `allowed-repos` scopes fail validation, and project-mode work queues track work with task Issues instead of the Projects API), with no v1.4.7 published (fetched via the API 2026-12-05)
- https://api.github.com/repos/github/gh-aw/security-advisories - the repository advisory list: the two 2026-12-01 medium advisories (GHSA-8hm9-7ccc-h54m and GHSA-8hc4-gpq8-h754, both patched in 1.4.4) above the 2026-11-11 high (re-fetched via the API 2026-12-05, nothing published since the 2026-12-01 pair)
- https://github.com/github/gh-aw/security/advisories/GHSA-8h78-hpm7-29gg - the critical advisory (safe-output artifacts may expose CI trigger tokens) behind the 0.83.3-0.85.3 retirement, patched in 0.85.4
- https://github.com/github/gh-aw/security/advisories/GHSA-x78f-wrrj-4h24 - the high-severity September 23 advisory (HTTPS egress allowlist bypass via TLS SNI domain fronting), patched in 0.89.17
- https://github.com/github/gh-aw/security/advisories/GHSA-9jxf-w4wc-5g93 - the 2026-10-14 critical job-token exfiltration advisory (CVSS 9.2, affected below v0.91.13, the body telling users to upgrade to v0.91.12 or later and the patched-version field reading v0.91.13; re-fetched 2026-11-24 and 2026-12-05)
- https://github.com/github/gh-aw/security/advisories/GHSA-fqvc-336c-4fp9 - the 2026-10-31 medium advisory (OTLP authentication credentials exposed in eval logs and artifacts, listed as affecting below v0.91.3, ranges still unverified per its own body, whose header now reads v0.91.14 as the patched version; re-fetched 2026-11-24 and 2026-12-05)
- https://api.github.com/repos/github/gh-aw/security-advisories/GHSA-796w-fvw2-ccmp - the 2026-11-05 high advisory (predictable non-exclusive .tmp write and permissive-mode retention in writeMCPCompileProgress, patched in 1.2.0; the github.com advisory page re-fetched 2026-11-24 and listing 1.2.0 as the patched version, the API record re-fetched 2026-12-05)
- https://api.github.com/repos/github/gh-aw/security-advisories/GHSA-vc9g-q5h8-x44c - the 2026-11-05 medium advisory (the Copilot backend of universal-llm-consumer engines sends the Copilot credential to api.openai.com, patched in 1.2.0; the github.com advisory page re-fetched 2026-11-24 and listing 1.2.0 as the patched version, the API record re-fetched 2026-12-05)
- https://api.github.com/repos/github/gh-aw/security-advisories/GHSA-4fwp-8v7m-jhhr - the 2026-11-11 high advisory (safe-output patch generation executing an agent-controlled Git remote helper, affected through 0.92.0, patched in 1.2.0; fetched via the API record 2026-11-13, the github.com advisory page re-fetched 2026-11-24 and listing 1.2.0 as the patched version, the API record re-fetched 2026-12-05)
- https://news.ycombinator.com/item?id=46934107 - February 2026 launch discussion (302 points) including dogfooding criticism
- https://github.com/anthropics/claude-code-action - the single-agent alternative on the same platform
- https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/about-automation-rationale-and-approvals - shared rationale and approvals layer, including its limits
