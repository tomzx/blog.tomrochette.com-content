---
title: Anthropic Agent Skills
created: 2026-08-24
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3, llm=glm-5.3-flash, llm=glm-5.4, skills, anthropic, agent-extensions, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who already drive Claude Code or the Claude API and are deciding whether to package team knowledge as skills.
  Assumes familiarity with CLAUDE.md-style context files and progressive disclosure.
---

Agent Skills is Anthropic's format for packaging reusable agent capabilities: a folder whose SKILL.md holds YAML metadata plus markdown instructions, with optional scripts and resources loaded on demand.

**This is the packaging format that became the de facto industry standard, because Anthropic released it as an open standard two months after launch and OpenAI, Google, and the major third-party harnesses all adopted it.**

## What it is

A skill's frontmatter requires only `name` and `description`; the body holds instructions, and the folder can bundle scripts, references, and assets.
Loading follows progressive disclosure: metadata (about 100 tokens per skill) sits in the system prompt, the body loads when the model decides the skill is relevant, and bundled files load only when referenced.
**The same folder works across claude.ai paid plans, Claude Code (personal, project, enterprise, and plugin locations), and the API.**
The `anthropics/skills` repository ships the spec, a template, and example skills under Apache 2.0, and since 2026-11-06 the production document skills (docx, pdf, pptx, xlsx) are Apache-2.0 too, their per-skill LICENSE.txt files added in the repo's 2026-11-06 commit (18 per-skill LICENSE.txt files as of 2026-12-02).

## Status

**Active.**
The anthropics/skills example repository pushed main 2026-12-22 (67 commits as of 2027-01-01).
PRs still landing, the latest merged #2448 (2026-12-22), updating the claude-api skill.
No releases.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=anthropics/skills&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=anthropics/skills&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=anthropics/skills&type=date&legend=top-left" />
</picture>

## Strengths

- **Progressive disclosure keeps long reference material nearly free until it is used, which always-loaded CLAUDE.md content cannot do.**
- One format spans chat, CLI, and API, with versioned skill management through the Skills API (`/v1/skills`).
- Skills can bundle executable scripts for steps where deterministic code beats token generation.
- The extracted open standard makes the same skill portable to Codex, Gemini CLI, OpenCode, Cursor, Copilot, and more.

## Cautions

- **Anthropic's own engineering post warns that malicious skills can direct exfiltration and recommends installing only from trusted sources; treating skill installs as a supply-chain decision is mandatory, not optional.**
- The spec allows six frontmatter fields while Claude Code accepts roughly twenty (`context: fork`, `disable-model-invocation`, `hooks`, `model`, `paths`), so skills using them silently degrade outside Claude Code.
- claude.ai upload and the Skills API hard-reject non-spec frontmatter, so a SKILL.md cannot carry Claude Code extensions onto those surfaces.
- API skills require the code execution tool and run in Anthropic's container, up to 20 skills per request, which couples the format to Anthropic's runtime.
- The repository ships no root license file, so GitHub detects no license there; the Apache-2.0 grant lives in the README and the per-skill LICENSE.txt files. (README read 2026-12-02: many skills open source under Apache 2.0 and the document skills also Apache 2.0; 18 per-skill LICENSE.txt files, the claude-api one a standard Apache License text, and still no root LICENSE file, so GitHub asserts no license) <!-- preflight-license: unknown -->

## Pricing

The format is free; skills are content that ships with it.
**On subscriptions (Pro, Max, Team, Enterprise) skills are included; on the API you pay per token plus code execution.**
The example repo is Apache 2.0, document skills included as of 2026-11-06.

## Compared to

- MCP: skills package procedures as files; MCP connects live tools and data; Anthropic positions them as complements, and I agree, most "which one" debates are category errors.
- CLAUDE.md and friends: always-in-context rules versus on-demand expertise.
- Plugins (Claude Code, Codex): distribution bundles that can contain skills plus hooks and MCP servers; heavier and harness-specific.

## Bottom line

**Recommended for any team on Claude surfaces with repeatable procedures worth versioning; not for one-off prompts, and not a substitute for MCP tools.**
The claim I will defend: for most teams skills matter more than plugins or MCP servers, because procedure is what a team actually accumulates, and a reviewed SKILL.md in git is more trustworthy than any marketplace install.

## Changes

- 2026-08-24 - Created in the Skills category seed.
- 2026-09-25 - Refreshed the volatile numbers (177,988 stars, 21,087 forks, 56 commits as of 2026-09-25).
- 2026-10-07 - Added the anthropics/skills star history chart to the Status section.
- 2026-10-20 - Rotation re-verification: every cited URL re-fetched live (the example repository via the GitHub API), all claims held; the repo state re-verified unchanged (last push still 2026-10-09, the claude-api skill update already recorded here).
- 2026-10-27 - Rotation re-verification: every cited URL re-fetched live (the launch blog, the engineering post, the Claude Code skills docs with the `context: fork` extensions still documented, the Skills API guide with its code-execution and container framing, and agentskills.io), and the repo state re-verified unchanged (still pushed 2026-10-09, so the 60-commit distribution-artifact reading stands); no figures moved.
- 2026-10-31 - Volatile refresh: the distribution-artifact reading held through the repo's 2026-10-28 push, which updated the mcp-builder skill to SDK v2 (commit 61, the second skill-content commit since the 10-09 claude-api update).
- 2026-11-07 - The license split resolved: commit 62 (2026-11-06, PR #2146) moved the document skills (docx, pdf, pptx, xlsx) to Apache-2.0 LICENSE.txt files and the README now calls them open source, so the source-available caution was replaced with the missing-root-license-file observation and the What-it-is and Pricing lines updated.
- 2026-11-12 - Rotation re-verification: every cited URL re-fetched live and all claims held (the launch blog with its 2025-12-18 open-standard update, the engineering post's untrusted-skill guidance, the Claude Code skills docs with the same extension frontmatter surface, the Skills API guide's container and code-execution framing, and agentskills.io), and the repo state re-verified unchanged (still 62 commits, pushed 2026-11-06); no figures moved.
- 2026-11-15 - Volatile refresh on the repo's first push since 2026-11-06: commit 63 (2026-11-14, PR #2217) updated the four document skills' scripts and validators in one 3,900-line pass (pptx chart and slide helpers, docx redlining and document validators, soffice and validate changes, pdf form and reference edits), the fourth content commit after the 10-09 claude-api, 10-28 mcp-builder, and 11-06 license commits.
- 2026-11-17 - Volatile refresh on the repo's next push: commit 64 (2026-11-16, PR #2221) updated the docx, pptx, and xlsx skills again (zipfile unpack, zip -y, and validate.py and soffice.py fixes), the fifth content commit in the recorded lineage.
- 2026-11-27 - Rotation re-verification: every cited URL re-fetched live and all claims held (the blog post, the engineering post, the Claude Code and API docs, and agentskills.io all live; the GitHub HTML page served 504 to this environment while the API verified the repository, main's newest commit still PR #2221 of 2026-11-16); no claims moved.
- 2026-11-27 - Recorded Claude Code 2.1.332 adding the `PreSkillShellCommand` hook event, which fires as a skill or command loads and can refuse its inline shell commands, and skills from MCP servers in beta.
- 2026-12-02 - Volatile refresh on the repo's first push since 2026-11-16, plus the preflight's unknown-license finding resolved: commit 65 (2026-12-01, PR #2327) updated the claude-api skill (Claude Fable 5.2, API version 2026-10-21, new guides), the sixth content commit; the license state re-read against the repository (no root LICENSE file, so GitHub asserts none, with the Apache 2.0 grant in the README's wording and 18 per-skill LICENSE.txt files) and the Cautions and Reference lines updated with the marker.
- 2026-12-04 - Volatile refresh on the pushed signal: the repository's 2026-12-03 pushed_at is a side-branch push, main still at PR #2327 (2026-12-01) with 65 commits and forks at 23,915 as of 2026-12-04; Claude Code's changelog has reached 2.1.336, whose 2.1.335 entry lets cloud sessions load the plugins and mods in a repository's `.claude/skills`, with a hook reaching out of its plugin's folder through `../` failing there.
- 2026-12-05 - Rotation re-verification with every cited URL re-fetched live and all claims held (the launch post, the engineering post, the Claude Code skills docs with the same extension frontmatter, the Skills API guide now served under platform.claude.com, agentskills.io, and the GitHub page): commit 66 (2026-12-04, PR #2335) updated the claude-api skill again (a harness-audit guide, an image-coordinates guide, expanded C#, Go, Java, and PHP SDK examples), the seventh content commit, with forks at 23,972; Claude Code's changelog reached 2.1.337, which adds Run in background for a running skill, off on third-party providers and kept in the conversation by `background: false` in its frontmatter.
- 2026-12-12 - Rotation re-verification with every cited URL re-fetched live and all claims held (the launch post, the engineering post, the Claude Code skills docs, the Skills API guide, agentskills.io, and the GitHub page): the repository state held (66 commits, main pushed 2026-12-04, PR #2335 still the newest) with forks at 24,274; Claude Code's changelog now reaches 2.1.346, the Run-in-background entry sitting under 2.1.339 (the 12-05 pass read it under 2.1.337), 2.1.340 refusing to load a skill whose frontmatter exceeds 64 KB, 2.1.345 stopping auto mode from trusting skill-hook approvals, and 2.1.346 fixing a `context: fork` skill's success-only report after its agent hits maxTurns.
- 2026-12-18 - Rotation re-verification with every cited URL re-fetched live and all claims held (the launch post, the engineering post, the Claude Code skills docs with the extension-frontmatter and hooks guidance, the Skills API guide, agentskills.io, and the GitHub page), plus volatile refresh on the pushed signal: the 2026-12-17 pushed_at reading a side-branch push with main unchanged (still 66 commits, PR #2335 the newest) and forks at 24,494; Claude Code's changelog reached 2.1.352, its skill-mechanism moves recorded in Status (2.1.347 MCP-server skills beta on cloud providers behind the managed flag plus compaction naming cut skills, 2.1.348 plugin-skill startup speed and OTEL naming, 2.1.349 the context: fork output fix and additionalDirectories loading, 2.1.352 OTEL_LOG_TOOL_NAMES and the synced-skill fixes).
- 2026-12-23 - Rotation re-verification with every cited URL re-fetched live (all nine answering 200) and all claims held, plus volatile refresh on the pushed signal: commit 67 (2026-12-22, PR #2448) updated the claude-api skill for Opus 5.6 and Sonnet 5.6, async tools, and new SDK guides, the eighth content commit, now on main with forks at 24,641; Claude Code's changelog reached 2.1.357, 2.1.353 promoting skills from MCP servers to general availability and 2.1.354 fixing skill and command model-field behavior.
- 2026-12-28 - Rotation re-verification with every cited URL re-fetched live and all claims held (the launch post still redirecting to claude.com/resources/articles/skills, the engineering post unchanged, the Claude Code skills docs with the same extension frontmatter, the Skills API guide at its platform.claude.com address, agentskills.io at /home, and the repository unchanged at 67 commits with main pushed 2026-12-22); Claude Code's changelog reached 2.1.358 with no skill-mechanism entry past the recorded 2.1.353 and 2.1.354 ones, and forks re-read at 24,840 as of 2026-12-28; no claims moved.
- 2027-01-01 - Rotation re-verification with every cited URL re-fetched live and all claims held (the launch post still redirecting to claude.com/resources/articles/skills with the launch and open-standard dates, the engineering post's untrusted-skill guidance, the Claude Code skills docs with the same extension frontmatter, the Skills API guide's code-execution and container framing, agentskills.io's roster, and the repository unchanged at 67 commits with main pushed 2026-12-22, PR #2448 the newest, forks re-read at 24,996); the changelog still reaches 2.1.358 with no new version, while its published 2.1.353 and 2.1.354 sections now carry skill lines the 2026-12-28 pass did not record (a Bedrock/Vertex/Foundry session-model change and a VSCode rewind-skills fix under 2.1.354, an ant CLI install offer folded into its /claude-api line, and a disableSkillShellExecution settings-precedence line under 2.1.353).

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
## See also

- [Claude Code](../../harnesses/claude-code/index.md) - the harness that gave this format its largest distribution surface
- [Teach Your Agent Skills to Use Tools That Render](../../../agent-skills-that-render/index.md) - a corpus pattern for making skill output verifiable
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - where the skills layer sits in the harness map

## References

- https://claude.com/blog/skills - the launch announcement (2025-10-16) and the 2025-12-18 open-standard update
- https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills - progressive disclosure architecture, code execution, and the security guidance behind the caution
- https://code.claude.com/docs/en/skills - Claude Code surfaces: locations, bundled skills, spec versus extension frontmatter
- https://github.com/anthropics/skills - the example repository: 67 commits with main pushed 2026-12-22, PR #2448 updating the claude-api skill the newest, and no root license file (GitHub asserts none; the Apache 2.0 grant sits in the README and 18 per-skill LICENSE.txt files)
- https://docs.claude.com/en/api/skills-guide - Skills API: container parameter, 20 skills per request, code execution requirement
- https://agentskills.io/ - the extracted open standard and its client showcase
