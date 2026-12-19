---
title: Aeon
created: 2026-10-08
updated: 2026-12-19
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, executions, github-actions, scheduling, autonomous-agents]
readability: 3
audience_notes: >
  Engineers who want an always-on personal agent running on their own GitHub Actions minutes and can accept a single-maintainer, token-adjacent project.
  Assumes you know Actions workflows and cron.
---

Aeon (renamed Diel Cloud with its v0.2.0 release on 2026-12-14, the repository now `aeonfun/diel-cloud` with the old URL redirecting) is an MIT-licensed framework that turns a GitHub repository plus Actions into an unattended agent, firing Markdown-file skills on cron, reactive triggers, or chains through any of ten coding-agent harnesses.

**Aeon has the deepest third-party unattended-agent trigger surface I have found, and the least governance: the project's own stance, built "for the work you want done while you're away" where other tools "keep you in the loop", is the caution.**

## What it is

An instance is a template copy of the Diel Cloud repo: skills (one SKILL.md prompt file each, 93 bundled), memory as committed Markdown, and a diel-cloud.yml holding cron schedules (the rename moved the config, the runner workflow, and the launcher to diel-cloud names, with the aeon names still working during the move).
The scheduler workflow ticks every 30 minutes by default (off-peak minutes 11 and 41, tunable in the runner workflow, scheduler.yml before the rename) and dispatches due skills to GitHub Actions, where they run through a harness adapter (Claude Code by default, plus Grok, Codex, Pi, Vibe, Kimi, fx, Cursor, Hermes, and Droid, ten in all as of 2026-12-04) against ten supported model providers: a Claude subscription, Anthropic API keys, and eight LLM gateways.
Every run gets a Haiku quality score, failures file structured issues in the repo, and three consecutive failures auto-open a repair PR, which is the self-healing loop.
It is built by Aaron Elijah Mars (Aeon Inc), and deployment is a fork or template copy, so your repo is the runtime and your secrets stay in your repo's encrypted store.

## Status

**Active and single-maintainer, renamed Diel Cloud.**
773 stars as of 2026-10-13, 339 forks and 1,658 commits as of 2026-12-19, created 2026-03-04 and pushed 2026-12-16, with the default branch's head the 2026-12-16 run-harness sandbox-gating test-stub commit above the README commit pointing users who run skills on their own machines to Diel (#1490) and the v0.2.0 rename work.
The maintainer wrote about 83% of tracked contributor commits, and there are three tagged releases, v0.1.0 (2026-07-09), the v0.1.1 security fix (2026-12-01), and v0.2.0 (2026-12-14), the first under the new name, so development is otherwise trunk-based on main.
The v0.1.1 cut closes GHSA-9fm5-78hq-cp9j (medium, published 2026-12-01): a community pack could overwrite `skills/security/trusted-sources.txt` and switch off the install scan for later packs.
Installers now never replace a skill that came from another source, and a skill folder `skills.lock` does not know (for example an old manual install) has to be removed by hand before reinstalling it.
v0.2.0 completes the rename (the repository, config, runner workflow, launcher, and env vars moved to diel-cloud names, the old ones still working during the move, and the hosted dashboard once Aeon Connect is now Diel Cloud too) and hardens skill installs: skill-scan flags reverse shells, persistence backdoors, sudoers and PAM changes, preload backdoors, and base64 piped into a shell, with SARIF output, and validate-pack warns when a skill's code goes beyond its declared capabilities.
A Hacker News search returned no coverage as of 2026-12-15 (the aeonfun query's hits are unrelated stories; a diel-cloud query returns zero), and the fork count is inflated as an adoption signal because every deployed instance is a fork by design.
The project's proof-of-work page self-reports 211 fixes shipped across 150 products securing 7.5M GitHub stars, with 17 published CVEs (counts re-fetched 2026-12-19), substantial evidence that is curated by the project itself.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=aeonfun/diel-cloud&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=aeonfun/diel-cloud&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=aeonfun/diel-cloud&type=date&legend=top-left" />
</picture>

## Strengths

- **The trigger surface is the category's deepest outside the vendors**: a 30-minute cron tick by default (tunable per repo), reactive triggers on run-state conditions kept in cron-state.json (such as consecutive failures or status changes), skill chains with parallel upstream steps feeding downstream consumers, and chat inbound over Telegram, Discord, and Slack, with Telegram slash commands plus an instant webhook mode.
- Git is the database: memory, run state, config, and the failure tracker are committed files, so the whole agent is inspectable and revertible with git alone.
- Ten harnesses behind one run contract and ten supported model providers mean a skill written once fires on any CLI, with a Claude subscription token as one of the credential options.
- The self-healing loop (score every run, file issues, auto-repair after three failures) is the most complete automated-maintenance story in this category.

## Cautions

- **The project keeps a crypto token link**: the README carries a $AEON on Bankr button, and the authentication docs list Bankr as a gateway selling discounted Opus access via bankr.bot; the wallet address, the onchain fund-moving skills, and the Uniswap v4 hook fee this note recorded at creation were gone from the README, the skill-packs page, and the homepage on 2026-12-04.
- Bus factor: one maintainer, three tagged releases in five months (the second a security fix, the third the Diel Cloud rename), and no third-party documentation.
- Unattended by design, with a safety policy in place of approvals: the self-healing page's auto-merge skill merges green PRs that pass its safety policy (allowlisted paths, at most 500 changed lines, a clean merge), and cross-repo skills want a classic PAT with repo and workflow scopes.
- Skill blast radius is a self-declared frontmatter hint, not a sandbox: the docs pair the hint with a CI parity check and a bwrap sandbox that covers read-only-mode skills only, so nothing technical stops a mislabeled mutating skill.
- No independent coverage or benchmarking exists as of 2026-10-13, so every quality claim traces back to the project's own pages.

## Pricing

Free and MIT-licensed; there is no Aeon tier.
Your costs are GitHub Actions minutes (free on public repos, metered on private) plus model inference on whichever gateway you connect, and the hosted dashboard (Aeon Connect, renamed Diel Cloud with v0.2.0) is free, with no hosted runtime because runs happen on your own GitHub Actions.

## Compared to

- [GitHub Agentic Workflows](../github-agentic-workflows/index.md): the vendor-built Actions layer compiles guarded workflows with cost caps and a firewall; Aeon is broader (chat inbound, run-metric triggers, self-healing, any harness) but swaps guardrails for self-declared capability hints.
- [Claude Code routines](../claude-code-routines/index.md): hosted scheduled sessions inside a Claude subscription with no repo artifacts; Aeon is repo-native, runs on your minutes, and keeps state in git.
- [n8n](../n8n/index.md): the SaaS-webhook canvas with an agents preview; Aeon is CLI-and-repo-native with skills instead of nodes and no hosted execution path.

## Bottom line

**Recommended for solo operators who want an always-on agent on their own Actions minutes, will read every SKILL.md before enabling it, and accept a single-maintainer token-adjacent project.**
Not for teams that need a governed execution layer (gh-aw is the answer there) or anyone unwilling to take a self-reported track record on faith.

## Changes

- 2026-10-08 - Created.
- 2026-10-11 - Refreshed the repository counters (forks 279 to 280) and re-dated the as-of claims after the docs, security page, founder page, and coverage search all re-verified unchanged.
- 2026-10-13 - Corrected the bundled-skill count from 85 to 86 against the current docs; the remaining doc claims and all counters re-verified unchanged.
- 2026-10-22 - Fully re-verified in rotation with every cited URL re-fetched: the docs (nine harnesses, ten gateways, the 86-skill catalog), the repo page (MIT, template deployment, the token links still in the README and footer), the founder site, and the empty HN footprint all re-confirmed; the proof-of-work counters moved (141 findings across 105 repositories to 143 across 107) and the repository counters refreshed (293 forks, 1,486 commits, pushed 2026-10-22).
- 2026-10-27 - Fully re-verified in rotation with every cited URL re-fetched: the docs (nine harnesses, ten gateways, the 86-skill catalog re-confirmed against skills.json), the repo README (the $aeon Bankr button and the footer wallet address still present), the security page (findings moved to 147 across 109 repositories securing 5.3M stars), the founder site, and the still-empty HN footprint all re-confirmed; the blast-radius caution now names the docs' bwrap read-only sandbox and CI parity check, and the counters refreshed (291 forks, 1,499 commits, pushed 2026-10-26).
- 2026-11-01 - Refreshed the repository counters (294 forks, 1,511 commits, pushed 2026-11-01) and the proof-of-work page counts (150 findings across 112 repositories securing 5.4M stars).
- 2026-11-07 - Refreshed the repository counters (300 forks, 1,546 commits, pushed 2026-11-05, the default branch's head dated the same day) and the proof-of-work page counts (152 findings across 113 repositories securing 5.4M stars).
- 2026-11-08 - Refreshed the repository counters (1,546 to 1,547 commits, pushed 2026-11-08) and re-confirmed the proof-of-work page counts unchanged (152 findings across 113 repositories securing 5.4M stars) and the single v0.1.0 release.
- 2026-11-11 - Refreshed the repository counters (300 to 306 forks, 1,547 to 1,552 commits, pushed 2026-11-10 with the default branch's head dated the same day) and the proof-of-work page counts (5.4M to 5.6M stars secured, findings steady at 152 across 113 repositories).
- 2026-11-13 - Refreshed the repository counters (306 to 308 forks, 1,552 to 1,560 commits, pushed 2026-11-13 with the default branch's head dated 2026-11-12) after the 2026-11-11 verification; the proof-of-work page re-confirmed unchanged (152 findings across 113 repositories securing 5.6M stars).
- 2026-11-15 - Refreshed the repository counters (1,560 to 1,565 commits, pushed 2026-11-14 with the default branch's head dated the same day); the proof-of-work page re-confirmed unchanged (152 findings across 113 repositories securing 5.6M stars) and the single v0.1.0 release.
- 2026-11-20 - Refreshed the repository counters after the 2026-11-20 push (308 to 309 forks, 1,565 to 1,572 commits, the default branch's head dated the same day) and the proof-of-work page counts (152 to 156 findings across 113 to 116 repositories securing 5.6M to 5.7M stars, page star counts dated November 18, 2026).
- 2026-11-22 - Fully re-verified in rotation with every cited URL re-fetched, and the scheduler record corrected: the shipped `.github/workflows/scheduler.yml` defaults to a 30-minute off-peak tick (11,41 * * * *) against the docs' own stale five-minute file-table line, so the What-it-is line and the trigger strength were re-worded and both matrix cells re-dated; recorded the bundled-skill catalog at 93 skills (86 before) against `catalog/skills.json` and the README hero, and the docs' newly documented Discord and Slack inbound channels beside Telegram; the docs (nine harnesses, ten gateways), the security page (156 findings across 116 repositories securing 5.7M stars, re-fetched unchanged), the README (the $aeon token and wallet links still present, now at `.github/README.md` since the 2026-07-03 consolidation), the founder site, and the still-empty HN footprint all re-confirmed, and the counters refreshed (309 to 310 forks, 1,572 to 1,578 commits, pushed 2026-11-21 with the default branch's head dated the same day).
- 2026-11-29 - Volatile re-verification after the 2026-11-28 push: the harness count corrected from nine to ten (the docs' harness reference now describes the ten agent CLIs behind one run-harness contract, with Droid added to the run-harness list, and the README's onboarding line says ten harnesses), the What-it-is line, the trigger strength, and the matrix lock-in cell updated; the security page counts moved (156 to 178 findings across 116 to 124 repositories securing 5.7M to 6.0M stars), the $aeon Bankr token links re-confirmed in the README, the HN footprint re-confirmed still empty, and the counters refreshed (310 to 318 forks, 1,578 to 1,598 commits, pushed 2026-11-28 with the default branch's head dated the same day).
- 2026-12-02 - Volatile refresh after the 2026-12-01 push and release signals, and the single-release claim broke: v0.1.1 (2026-12-01) is a security-fix release closing GHSA-9fm5-78hq-cp9j (medium), where a community pack could overwrite `skills/security/trusted-sources.txt` and switch off the install scan for later packs, so installers now never replace a skill from another source and an unknown skill folder must be removed by hand before reinstalling; the counters refreshed (318 to 322 forks, 1,598 to 1,605 commits, pushed 2026-12-01 with the default branch's head dated the same day).
- 2026-12-04 - Fully re-verified in rotation with every cited URL re-fetched after the docs site moved its detail pages off the landing page: the claims the landing page carried now sit on its sub-pages (scheduling, self-healing, harnesses, authentication, notifications, reactive triggers, chains, security), cited line by line; the crypto caution re-grounded because the wallet address, the onchain fund-moving skills, and the Uniswap v4 hook fee are gone from the README, the skill-packs page, and the homepage, leaving the README's $AEON on Bankr button and the Bankr gateway; the "no approval loops" quote replaced by the README's current wording; the gateway count corrected to ten supported model providers, eight of them gateways; the per-run auto-merge cap, the success-rate and last-status trigger list, and the score-gated chain routing dropped as no longer on their pages; the bus-factor caution and the repository reference corrected from one tagged release to two; the security page's counts refreshed (170 fixes, 124 repositories, 6.0M stars); the counters refreshed (322 to 325 forks, 1,605 to 1,608 commits, pushed 2026-12-03).
- 2026-12-10 - Volatile re-verification after the 2026-12-09 push: the default branch's head moved to a dashboard path-resolution fix dated 2026-12-09, above a skill-scan dynamic-linker preload backdoor detection and the CodeQL critical-and-high alert fixes (#1435), with the week's run also adding sudoers and PAM escalation, systemd persistence, and secrets-leaving-the-box checks beside the WebRouter community skill pack; the proof-of-work page counts refreshed (181 to 183 fixes, 127 to 129 repositories, 6.1M to 6.2M stars, 14 CVEs unchanged), and the counters refreshed (1,621 to 1,624 commits, forks steady at 335, pushed 2026-12-09).
- 2026-12-13 - Volatile refresh after the 2026-12-12 push: the push recorded off main with the default branch's head unchanged (the sc-audit commit #1440 of 2026-12-11, with the Enclaus Pack docs listing #1441 named between it and the installer change #1442), the proof-of-work page counts refreshed (183 to 201 fixes, 129 to 142 products, 6.2M to 7.3M stars, 14 CVEs unchanged), and the counters refreshed (1,624 to 1,627 commits, 335 to 340 forks).
- 2026-12-15 - Fully re-verified in rotation with every cited URL re-fetched, and the rename recorded: v0.2.0 (2026-12-14) renames the project to Diel Cloud (the repository now aeonfun/diel-cloud with the old URL redirecting, the config, runner workflow, launcher, and env vars moved to diel-cloud names with the old ones still working, and the hosted dashboard once Aeon Connect now Diel Cloud too) and hardens skill installs (skill-scan's reverse-shell, persistence, sudoers and PAM, preload, and base64 checks with SARIF output, validate-pack's capability warnings); the chart and repository references moved to the new name, the bundled-skill catalog re-confirmed at 93 (skills.json regenerated 2026-12-14), the ten-harness reference re-confirmed, the proof-of-work counts refreshed (201 to 202 fixes, 142 to 143 products, 14 to 15 CVEs, 7.3M stars unchanged), the HN footprint re-checked (no project coverage; the diel-cloud query returns zero), and the counters refreshed (340 to 341 forks, 1,627 to 1,647 commits, pushed 2026-12-15 with the head on the default branch).

- 2026-12-16 - Volatile refresh after the 2026-12-16 push: the default branch's head moved to the README commit pointing users who run skills on their own machines to Diel (#1490), the proof-of-work page counts refreshed (202 to 206 fixes, 143 to 147 products, 15 to 17 CVEs, 7.3M to 7.4M stars secured), and the counters refreshed (1,647 to 1,655 commits, 341 to 340 forks, pushed 2026-12-16).
- 2026-12-19 - Fully re-verified in rotation with every cited URL re-fetched: the docs sub-pages (scheduling, self-healing, harnesses, auth, notifications, reactive, chains, security), the README, the founder site, the skills catalog (93 skills, regenerated 2026-12-16), the ten-harness list, and the still-unrelated HN hits all re-confirmed; the proof-of-work page counts refreshed (206 to 211 fixes, 147 to 150 products, 7.4M to 7.5M stars secured, 17 CVEs unchanged), and the counters refreshed (340 to 339 forks, 1,655 to 1,658 commits, pushed 2026-12-16 unchanged) with the default branch's head moving to the same day's run-harness sandbox-gating test-stub commit above the Diel-pointer README commit (#1490).
## See also

- [GitHub Agentic Workflows](../github-agentic-workflows/index.md) - the guardrail-first way to run agents on the same Actions runners
- [Claude Code routines](../claude-code-routines/index.md) - the hosted scheduler for Claude-subscribed teams
- [n8n](../n8n/index.md) - webhook-first automation with a preview agents layer
- [Claude Code](../../harnesses/claude-code/index.md) - the default harness every Aeon run drives

## References

- https://github.com/aeonfun/diel-cloud - repository scale, template deployment model, MIT license, the 93-skill count, the classic PAT line, and the $AEON on Bankr button of its README, three tagged releases, founder line, as of 2026-10-08 (counters re-verified 2026-12-15; the repository renamed with v0.2.0, the old URL redirecting)
- https://www.aeon.fun/docs - the documentation hub, a short overview since its detail pages moved to sub-pages, each cited below (re-fetched 2026-12-04)
- https://www.aeon.fun/docs/scheduling - the scheduler workflow ticking every 30 minutes at off-peak minutes (11,41 * * * *) by default and dispatching due skills in parallel (fetched 2026-12-04)
- https://www.aeon.fun/docs/self-healing - Haiku scoring every run 1-5, internal issue filing, automated fix PRs, the 3-consecutive-failure trigger, and the auto-merge skill's safety policy (fetched 2026-12-04)
- https://www.aeon.fun/docs/harnesses - ten coding-agent CLIs behind one run contract and the cross-harness parity section (fetched 2026-12-04)
- https://www.aeon.fun/docs/auth - ten supported providers: Claude subscription OAuth, Anthropic API keys, eight LLM gateways including Bankr, and cross-repo GitHub PATs (fetched 2026-12-04)
- https://www.aeon.fun/docs/notifications - Telegram, Discord, Slack, Email, and Buzz delivery, Telegram slash commands, and webhook delivery (fetched 2026-12-04)
- https://www.aeon.fun/docs/reactive - reactive triggers on cron-state.json conditions such as consecutive failures or status changes (fetched 2026-12-04)
- https://www.aeon.fun/docs/chains - skill chains as pipelines with parallel upstream skills feeding downstream consumers (fetched 2026-12-04)
- https://www.aeon.fun/docs/security - read-only runs inside a Linux bwrap read-only root filesystem with write, git, and gh tools stripped (fetched 2026-12-04)
- https://www.aeon.fun/security - the self-reported vulnerability-disclosure record (211 fixes shipped, 150 products, 7.5M stars, 17 published CVEs, counts re-fetched 2026-12-19)
- https://aaronjmars.com - the founder's own description of Aeon, MiroShark, and Hyperstitions (re-fetched 2026-12-04)
- https://www.aeon.fun/llms.txt - the documentation index for agents: the not-affiliated disclaimer against the AEON payments network and a Diel Cloud section presenting the renamed open-source project on your own repo, keys, and GitHub Actions (fetched 2026-12-04, re-fetched 2026-12-15)
- https://hn.algolia.com/api/v1/search?query=aeonfun&tags=story - the coverage search returning no hits on the project (re-checked 2026-12-15; a diel-cloud query returns zero)
- https://api.github.com/repos/aeonfun/diel-cloud - exact counters (created 2026-03-04, 773 stars as of 2026-10-13, 339 forks, 1,658 commits as of 2026-12-19, pushed 2026-12-16; re-verified 2026-12-19) and the three tagged releases (v0.1.0, v0.1.1, and v0.2.0; re-verified 2026-12-15)
- https://api.github.com/repos/aeonfun/diel-cloud/releases/tags/v0.1.1 - the v0.1.1 security-fix release notes (2026-12-01): installers never replace a skill that came from another source (GHSA-9fm5-78hq-cp9j), and a skill folder `skills.lock` does not know must be removed by hand before reinstalling (re-fetched via the API 2026-12-04 and 2026-12-15)
- https://api.github.com/repos/aeonfun/diel-cloud/releases/tags/v0.2.0 - the v0.2.0 release notes (2026-12-14): the Diel Cloud rename announcement (repository, config, runner workflow, launcher, env vars, hosted dashboard) and the skill-scan and validate-pack hardening with SARIF output (fetched via the API 2026-12-15)
- https://api.github.com/repos/aeonfun/diel-cloud/security-advisories - the repository advisory list: GHSA-9fm5-78hq-cp9j (medium, published 2026-12-01, a community pack replacing `skills/security/trusted-sources.txt` to switch off the install scan) above three July 2026 highs (re-fetched via the API 2026-12-04 and 2026-12-15)
- https://raw.githubusercontent.com/aeonfun/diel-cloud/main/docs/harnesses.md - the harness reference describing the ten agent CLIs behind one run-harness contract, with the run-harness additions (codex, pi, vibe, kimi, fx, cursor, hermes, droid) beside the two native ones (re-fetched 2026-12-15)
