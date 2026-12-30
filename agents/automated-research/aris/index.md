---
title: ARIS
created: 2026-10-10
updated: 2026-12-30
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, automated-research, agentic-llm, machine-learning, open-source, skills]
readability: 3
audience_notes: >
  Engineers running unattended ML research loops on the coding agent they already use, and researchers comparing cross-model review against kernel or benchmark judges.
  Assumes you know what a Claude Code skill and an MCP server are.
---

ARIS (Auto-Research-In-Sleep) is wanshuiyin's MIT-licensed set of markdown-defined skills that turns Claude Code, Codex CLI, or another coding agent into an autonomous ML research loop, with a reviewer model from a different family critiquing every artifact at gated passes.

**ARIS is this category's first member whose judge is required to be a different model family: the executor drives and an independent reviewer (Codex MCP by default) demands revisions, an arrangement its technical report builds against the category's shared failure mode, the plausible unsupported success.**

## What it is

A methodology shipped as 87 markdown skills (83 in the standalone CLI bundle) with no framework and no lock-in, created 2026-03-10.
The technical report (arXiv 2605.03042, May 2026, by Ruofeng Yang, Yongcan Li, and Shuai Li) describes three layers: an execution layer with more than 65 reusable markdown skills, MCP model integrations, and a persistent research wiki; a review layer where a reviewer from a different model family critiques intermediate artifacts and requests revisions; and deployment experience from long unattended runs.
The skills cover the research arc end to end: idea discovery, experiment queues (including SSH multi-seed job queues), paper writing, citation audits, integrity forensics, and Overleaf sync.
Adapters exist for Claude Code, Codex CLI, Cursor, Trae, Antigravity, GitHub Copilot CLI, OpenClaw, and DeepSeek Harness.
The family widened on November 8 with SuperARIS, a sibling MIT project that puts ARIS workflows in the hands of a persistent agent team (a coordinating main agent, Codex on experiments, Gemini on ideas and writing, or an all-Codex team), with its own repository and bilingual demo previews.
Beyond the skills, the project ships a standalone Rust CLI (ARIS-Code, v0.4.28 on 2026-09-28, mid a 24-release train) and Claude Code, Codex CLI, and DeepSeek Harness plugins.

## Status

Active: 17,367 stars as of 2026-10-21, 1,498 forks, created 2026-03-10, last pushed 2026-12-30 (after the December 30 docs batch: pull requests #619 to #621 restoring the pixel-art hero and pipeline SVGs at full column width and syncing the agent guide's ARIS 2.0 workflow contracts, after the December 28-29 batch: pull requests #548 to #599 mixing MichaelCao0's harness-fix wave with the README's compact-badge and AutoResearch Arena docs wave, after the December 21 README batch: pull request #547 featuring EasyARIS, Ferry1231's community project, in both README introductions, after the December 15 merges: #530 adding an opt-in WebRouter search and document-reading skill, #536 adding the paper-snowball-no-s2 community project to the docs, and #534 integrating #528 with cited DOIs excluded after Roman-numbered and Chinese introduction headings, after the December 14 batch: seven merged pull requests, #532 checking the research direction after experiments and before automatic review in both ARIS skill packs, #531 verifying Codex plugin skill discovery on Linux with recovery documented, #529 resolving shared-reference paths in flat skill installations, #527 exposing MiniMax-M4 in the chat tool schema, #525 keeping paper prose when stripping TeX environments, and the docs pair #533 and #535 publishing the research-direction article in English with a Chinese switch and showing how ARIS revisits ideas before and after review, after the December 1-2 batch: five merged fix pull requests, #518 using the Antigravity CLI for Gemini literature discovery, #515 keeping build-manifest options, #520 keeping the OpenAlex API key out of error messages, #521 keeping a job ID inside the jobs directory in two MCP servers, and #516 validating incoming request IDs before queued calls are tracked, after the November 27-29 fix batch: five merged pull requests hardening the experiment queue and its periphery, preserving ambiguous screen sessions and quitting only a job's own screen on queue kill, matching watchdog sessions exactly, deduplicating wiki page frontmatter, fixing fetch read timeouts, and canceling queued MCP work), after the November 24 batch (PR #504 updating 12 skills across the Claude Code and Codex skill packs to drop fixed output quotas and score chasing, let refinement finish on a substantive READY verdict, focus talk questions on the audience, and check diagrams against their rendered output, tested on a small same-model prompt comparison and not a full paper or slide workflow run, plus PR #505 stating that 12-skill scope in both README news sections), after the November 17-19 batch (the community-QR refresh, PR #501's watchdog tmux/screen liveness timeout fix, and PR #502's anchored verify-papers arXiv ID match), following November 14's install-script fixes (Windows symlink creation in bash environments, confirmation defaults matched with warnings on Windows copies, and prompt documentation), November 11's SSH experiment-sync fix reusing validated environments, November 8's SuperARIS introduction, November 3's News entry featuring the Absent Author pattern, November 1-2's bilingual News announcement of the model worker with a Goal Pulse reminder, a Claude Code Goal Pulse activation route, and session recovery connected to the HERO handoff skill, and October 31's optional model-worker MCP server that offloads file authoring and writing skills, as of 2026-11-29.
October 2026 widened the loop three ways: a `/lean-formalize` skill that drives a mathematical statement to a checked Lean proof (October 7), Grok and Gemini/Antigravity MCP reviewer bridges that route reviews through existing CLI logins (October 5), and, on October 19, selectable reviewers inside the complete Claude Code and Codex skill packs, a `/citation-crosscheck` skill that diffs local BibTeX entries against freshly fetched records, and shared bounded fan-out rules capping parallel worker batches.
Late October added two community search skills, `/keenable-search` (keyless web search and page fetch, October 23) and `/firecrawl-search` (October 24), lifting the mainline count from 85 to 87, plus a refresh of the OpenAI model defaults and llm-chat request compatibility (October 24).
The technical report carries Hugging Face's #1 Paper of the Day badge on the repository's README, the only independent-attention signal in its footprint beside the PaperWeekly feature.
Unreleased since the last check: the December 1-2 merges are #518 (the Antigravity CLI for Gemini literature discovery), #515 (build-manifest options kept), #520 (the OpenAlex API key kept out of error messages), #521 (job IDs kept inside the jobs directory in two MCP servers), and #516 (incoming request IDs validated before queued calls are tracked), then the December 14 merges #525, #527, #529, #531, #532, #533, and #535 (the research-direction check, the Codex plugin fixes, the MiniMax-M4 schema entry, and the bilingual research-direction article), then the December 15 merges #530 (the opt-in WebRouter search and document-reading skill), #536 (paper-snowball-no-s2 added to External Projects), and #534 (cited DOIs excluded after Roman-numbered and Chinese introduction headings), then the December 21 merge #547 (the EasyARIS feature in both README introductions), with v0.4.28 still the latest tag (as of 2026-12-22).
The December 23-24 batches add the family's own benchmark arena: December 23 installs harrytea's Codex fan-out role at its documented global path with the credit merged as pull request #539, and December 24 leads the README's ARIS-family section with AutoResearch Arena (agentos-openlab/autoresearch-arena), which one command (`python3 scripts/arena.py run --topic all --framework all`) runs head to head through Docker across eight auto-research frameworks (ARIS, AI-Scientist-v2, AI-Researcher, AutoResearchClaw, DeepScientist, Dr. Claw, EvoScientist, and VeriLoop) over five mostly-from-scratch tasks, its leaderboard scoring final results and six evidence-linked process dimensions, with an adapter for plugging in your own framework, an arXiv paper (2612.10395), and the ARIS team stating it took part in building the Arena; the skills directory re-read at 92 raw entries and v0.4.28 still the latest tag, as of 2026-12-25.
The 2026-12-28 pushed_at carries no default-branch commit (the newest stays the December 24 AutoResearch Arena README batch) and no push event for the move in the events feed, the branch-traffic reading per the pushed_at precedents, with v0.4.28 still the latest tag, as of 2026-12-28.

The December 28-29 batch lands past it (sixty commits itemized since December 24, newest 05:44 UTC December 29): December 28 merges the MichaelCao0 fix wave (#560, #563 to #567, and #569 to #572: Claude async terminal state, feishu reply races and concurrent replies, the chat review audit, evidence validation, wiki write consistency, trace preservation, bib fetch, review state, and stale watchdog results), the verify-papers title-consistency check (#551), ARIS Monitor on Swift and macOS (#554), the Pi harness (#574), the feishu bridge's skipped status (#575), the native Codex invocation in idea-discovery notices (#577), a WeChat group credit (#583), and a standalone changelog moving README updates to English and Chinese changelog files and retiring the Codex 0.154 migration banner (#587) beside the compact badge wave (#588); December 29 condenses the family badges (#592 and #593: EasyARIS and SuperARIS grouped with the family badges, ARIS Monitor and Claude Fleet as linked badges, HERO and Anti-Autoresearch descriptions kept in tooltips) and rewrites the AutoResearch Arena copy (what the benchmark measures, #594 and #595, eight frameworks with total counts, #596, leaderboard scoring and adapter support, #597) beside the Absent Author condensing (#598) and the Oracle callout removal (#599), none of it released (v0.4.28 still the latest tag), as of 2026-12-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=wanshuiyin/Auto-claude-code-research-in-sleep&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=wanshuiyin/Auto-claude-code-research-in-sleep&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=wanshuiyin/Auto-claude-code-research-in-sleep&type=date&legend=top-left" />
</picture>

**The Western discussion footprint is zero: a Hacker News search for the repository name returns no stories as of 2026-10-10, and adoption runs through a PaperWeekly feature and the Chinese-language community, the channel pattern DeepAnalyze shows; the Agon paper's own count puts ARIS at 79 roles and 1,157.4 KiB of prompts, roughly four times Agon's surface.**

## Strengths

- The cross-model rule attacks a failure the kernel columns never face: a reviewer from a different family is less likely to inherit the executor's framing, which is where the report locates unsupported claims.
- The skill set covers the whole arc, including integrity tooling (citation audit, fabrication forensics) most research loops leave to the human.
- No lock-in: the same markdown skills port across eight harnesses, so the loop survives any single vendor's churn.
- The maintenance cadence is exceptional: 24 CLI releases between May and September 2026, including a same-week bridge when codex-cli 0.154 removed the reviewer's entry point.

## Cautions

- The report's deployment claims are self-published, and no independent replication surfaced in this run's searches.
- The judge is still a model: cross-model review raises the bar but is not a kernel, a grader, or a benchmark.
- The prompt surface is large (79 roles, 1,157.4 KiB by the Agon paper's count), which makes behavior harder to inspect than Agon's 18 roles.
- The zero-story Hacker News footprint says the 17.2k stars measure attention in one language community, not broad engineering adoption.
- The loop depends on moving harness internals, as the codex-cli 0.154 breakage demonstrated.

## Pricing

Free and MIT; there is no paid tier, so pricing does not apply.
Costs are your own model subscriptions or API keys (Claude executor plus a Codex reviewer by default, with ModelScope-hosted and local-model combinations documented) and your compute.

## Compared to

- [Agon](../agon/index.md): the Claude Code plugin running producer-critic factories; ARIS is the skills-based loop whose reviewers come from other model families and which ports across harnesses.
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md): the founding keep-or-revert loop whose judge is a measured loss; ARIS's judge is another model's critique.
- [OpenResearch](../openresearch/index.md): the workspace that turns your own agents into researchers with an archived evidence tree; ARIS adds adversarial review gates to the same idea.

## Bottom line

**Recommended for ML researchers who want an unattended experiment loop with cross-model review, on the harness they already use, and for studying review-gate design against plausible unsupported successes.**
Not for anyone who needs a machine verifier behind results, a small inspectable prompt surface, or an independently replicated evaluation.

## Changes

- 2026-10-10 - Created.
- 2026-10-21 - Rotation re-verification: counted the main-branch skill set at 85 (from 82), recorded the October additions (the lean-formalize skill, the Grok and Gemini/Antigravity reviewer bridges, selectable reviewers, citation-crosscheck, bounded fan-out rules), moved the last push to October 20, and noted the report's Hugging Face #1 Paper of the Day badge.
- 2026-10-25 - Volatile re-verification: recorded the two new community search skills (keenable-search and firecrawl-search, lifting the mainline count from 85 to 87), the October 24 OpenAI model-defaults refresh, and the push-date move to October 24.
- 2026-11-08 - Rotation re-verification: all eight references re-fetched and live (one API retry passed a rate limit), the skills directory still 91 raw entries (87 carrying SKILL.md by the counting rule), v0.4.28 still the latest release, and no default-branch commit after the November 6 WeChat refresh.
- 2026-11-11 - Volatile re-verification: recorded the November 8 SuperARIS introduction (the sibling team-of-agents project with its own repository) and the November 11 SSH experiment-sync fix, with the push date moved and v0.4.28 still the latest release.
- 2026-11-15 - Volatile re-verification: recorded the November 13-14 install-script fix batch (Windows symlink handling, confirmation defaults matched with warnings on Windows copies, install-script prompt docs), the push date moved to November 14, v0.4.28 still the latest release.
- 2026-11-20 - Volatile re-verification: recorded the November 17-19 batch (the community-QR refresh, PR #501's watchdog tmux/screen liveness timeout fix, and PR #502's anchored verify-papers arXiv ID match), the push date moved to November 19, v0.4.28 still the latest release.
- 2026-11-25 - Volatile re-verification: recorded the November 24 batch (PR #504 updating 12 skills across the Claude Code and Codex skill packs: no fixed output quotas or score chasing, refinement finishing on a substantive READY verdict, talk questions chosen for the audience, diagrams checked against rendered output, with the authors citing a prompt comparison and not a full workflow run; PR #505 stating the 12-skill scope in both README news sections), the push date moved to November 24, the mainline count still 87 skills carrying SKILL.md, v0.4.28 still the latest release.
- 2026-11-29 - Volatile re-verification: recorded the November 27-29 experiment-queue fix batch (five merged pull requests: ambiguous screen sessions preserved and only a job's own screen quit on queue kill, exact watchdog session matching, wiki frontmatter deduplication, fetch read-timeout fixes, and queued-MCP cancellation), the push date moved to November 29, v0.4.28 still the latest release.
- 2026-12-01 - Volatile re-verification: recorded the December 1 merge of pull request #518, which uses the Antigravity CLI for Gemini literature discovery; v0.4.28 remains the latest release.
- 2026-12-03 - Volatile re-verification: recorded the December 2 merges (#515, #516, #520, and #521: request-ID validation, MCP job-ID containment, OpenAlex key redaction, and build-manifest options) beside December 1's #518; v0.4.28 remains the latest release.

- 2026-12-11 - Rotation re-verification: every existing reference re-fetched and live, status unchanged (the December 1-2 batch already recorded in Status on the 2026-12-03 pass), with the commit listing for that batch added as a reference; v0.4.28 remains the latest release.
- 2026-12-14 - Volatile re-verification: recorded the December 14 batch of seven merged pull requests (the research-direction check after experiments and before automatic review in both skill packs, the Codex plugin fixes on Linux discovery and flat shared references, the MiniMax-M4 chat tool schema entry, the TeX-stripping prose fix, and the bilingual research-direction article), with v0.4.28 still the latest release.
- 2026-12-15 - Volatile re-verification: the December 15 merges recorded (#530 the opt-in WebRouter search and document-reading skill, #536 paper-snowball-no-s2 added to External Projects, #534 cited DOIs excluded after Roman-numbered and Chinese introduction headings), the push date moved to December 15.
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched (the batch API 403s re-read through the authenticated API, all live), the skills directory re-read at 92 raw entries (88 carrying SKILL.md by the counting rule, the December 15 WebRouter addition the 88th), v0.4.28 still the latest release, and the December 21 README batch recorded (pull request #547 featuring EasyARIS, Ferry1231's community project, in both README introductions), the push date moved to December 21.
- 2026-12-25 - Volatile re-verification: recorded the December 23-24 batches (pull request #539 installing harrytea's Codex fan-out role at the documented global path with the credit, and the README leading the family section with AutoResearch Arena, the agentos-openlab one-command head-to-head runner across eight auto-research frameworks whose leaderboard scores final results and six evidence-linked process dimensions, with the arXiv paper and the ARIS team's stated participation in building it), the push date moved to December 24, the skills directory re-read at 92 raw entries, and v0.4.28 still the latest release.

- 2026-12-28 - Volatile re-verification: the 2026-12-28 pushed_at read as branch traffic with no commit and no push event behind it, no default-branch commit since December 24, and v0.4.28 still the latest tag.

- 2026-12-29 - Volatile re-verification: recorded the December 28-29 batch (sixty commits itemized since December 24, newest 05:44 UTC December 29: MichaelCao0's harness-fix wave, the verify-papers title-consistency check #551, ARIS Monitor on Swift and macOS #554, the Pi harness #574, the standalone changelog #587, and the compact-badge and AutoResearch Arena README copy wave #588 and #592 to #599), the status push date moved to December 29, and v0.4.28 still the latest tag.
- 2026-12-30 - Volatile re-verification: recorded the December 30 docs batch (pull requests #619 to #621: the pixel-art hero and pipeline SVGs restored and stretched to full column width, reviewer labels refreshed to Codex in the hero SVGs, the agent guide synced to the ARIS 2.0 workflow, audit, profile, and Research Wiki contracts, and the workflows section reordered before community), and the push date moved to December 30, with v0.4.28 still the latest tag.

## See also

- [Agon](../agon/index.md) - the producer-critic plugin that measured ARIS's prompt surface
- [Karpathy Autoresearch](../karpathy-autoresearch/index.md) - the keep-or-revert ancestor of the loop family
- [DeepAnalyze](../deepanalyze/index.md) - the other thin-Western-footprint member, judged by itself where ARIS is judged by another model
- [Automated Research Feature Matrix](../automated-research-feature-matrix/index.md) - the category comparison this note joins

## References

- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep/commits?since=2026-11-29T00:00:00Z&per_page=15 - the December 1-2 batch already recorded in Status, cited from this rotation's re-fetch (fetched 200 through the authenticated API, 2026-12-11)

- https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep - repository and README: skill set, harness adapters, executor-reviewer split, release train, HF #1 Paper of the Day badge (fetched 200, 2026-10-25 and 2026-12-11)
- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep - stars, forks, created and pushed dates, MIT license, and topics for the as-of status (fetched 200, 2026-10-29 and 2026-11-20, 2026-12-11)
- https://raw.githubusercontent.com/wanshuiyin/Auto-claude-code-research-in-sleep/main/README.md - the README source: skills, adapter list, ARIS-Code v0.4.28 details, the codex-cli 0.154 bridge note, the October what's-new entries, and the SuperARIS family section (fetched 200, 2026-10-25 and 2026-11-11, 2026-12-11)
- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep/contents/skills - the skills directory listing grounding the 87-skill count (91 entries minus the shared-references docs and the three Codex mirrors) (fetched 200, 2026-10-25 and 2026-12-11)
- https://arxiv.org/abs/2605.03042 - the technical report: cross-model adversarial collaboration, the plausible-unsupported-success failure mode, and the three-layer architecture (fetched 200, 2026-10-21 and 2026-12-11)
- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep/releases?per_page=5 - the release train through v0.4.28 (2026-09-28), still the latest (fetched 200, 2026-11-15 and 2026-12-11)
- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep/releases?per_page=3 - v0.4.28 (2026-09-28) still the latest release at the 2026-11-20 and 2026-11-25 re-fetches (fetched 200, 2026-11-20 and 2026-11-25, 2026-12-11)
- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep/commits?since=2026-11-03T00:00:00Z&per_page=20 - the November 6 WeChat-group QR refresh behind that push-date move (documentation only), following the November 1-3 News commits (fetched 200, 2026-11-07 and 2026-12-11)
- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep/commits?since=2026-11-08T00:00:00Z&per_page=10 - the November 8 SuperARIS promotion and the November 11 SSH experiment-sync fix behind that push-date move (fetched 200, 2026-11-11 and 2026-12-11)
- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep/commits?since=2026-11-11T00:00:00Z&per_page=10 - the November 13-14 install-fix commits behind this push-date move (fetched 200, 2026-11-15 and 2026-12-11)
- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep/commits?since=2026-11-15T00:00:00Z&per_page=10 - the November 17-19 batch behind this push-date move: the community-QR refresh, the PR #501 watchdog tmux/screen liveness timeout fix, and the PR #502 anchored verify-papers arXiv ID match (fetched 200, 2026-11-20 and 2026-12-11)
- https://api.github.com/repos/wanshuiyin/SuperARIS - the sibling project: created 2026-11-08, MIT, 77 stars as of 2026-11-11 (fetched 200, 2026-11-11 and 2026-12-11)
- https://hn.algolia.com/api/v1/search?query=claude-code-research-in-sleep - the zero-story Hacker News footprint (fetched 200, 2026-10-21 and 2026-12-11)
- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep/commits?since=2026-11-20T00:00:00Z&per_page=30 - the November 24 batch behind this refresh: the PR #504 merges (08:42 to 08:58 UTC) and PR #505 (fetched 200, 2026-11-25 and 2026-12-11)
- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep/pulls/504 - PR #504's description: the quota removals, the READY verdict, the rendered-diagram check, and its stated test scope (fetched 200, 2026-11-25 and 2026-12-11)
- https://api.github.com/repos/wanshuiyin/Auto-claude-code-research-in-sleep/commits?since=2026-11-25T00:00:00Z&per_page=8 - the November 27-29 fix batch behind this refresh (fetched 200 through the GitHub API, 2026-11-29 and 2026-12-11)
