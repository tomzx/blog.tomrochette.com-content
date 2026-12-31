---
showArticleList: false
title: Skills
created: 2026-09-24
visible: true
status: in progress
tags: [agents, skills]
readability: 3
---

The reusable capability format and its ecosystem: the open skill format spec, the vendor-neutral packaging envelope over it, the vendor implementations, the harness mechanisms, the optimizers, the security scanners, the registries and curated packs, and the hosted-execution marketplace.

- [Agent Plugins](agent-plugins/index.md) - the vendor-neutral packaging standard bundling Agent Skills and MCP servers into one portable plugin.json folder, from a Vercel-proposed TSC of five launch vendors, six since Google DeepMind joined on 2026-12-05, its charter placing the project under LF Projects, LLC and its v1.1.0 specification published on 2026-12-16.
- [Agent Skills open standard](agent-skills-open-standard/index.md) - the agentskills.io spec for SKILL.md capability directories.
- [Agent-Native](agent-native/index.md) - Builder.io's curated pack of 30 skills plus the app framework they bridge to, the discipline skills portable to any harness.
- [Anthropic Agent Skills](anthropic-agent-skills/index.md) - Anthropic's SKILL.md folder format for reusable agent capabilities.
- [EvoSkill](evoskill/index.md) - Sentient Labs' Apache-2.0 toolkit that induces SKILL.md skills from a coding agent's failed benchmark runs, v1 selecting on a held-out Pareto gate and the v2.0.0 release (2026-10-26) moving to a stateful evolver on its own branch.
- [GEPA](gepa/index.md) - the MIT reflective prompt optimizer from the Databricks research lineage that mechanically evolves prompts, code, and agent skills against any metric, about 7k stars.
- [Headcount](headcount/index.md) - Chris Brock's 16-department plugin marketplace for Claude Code, ChatGPT, Copilot CLI, Cursor, and Gemini CLI, plus a combined Claude plugin-directory plugin since 2026-12-19; skills owned by write surface and reviewer-class departments that can block; its GitHub account has vanished three times, 2026-11-08 (back 2026-11-28), 2026-12-22 (back 2026-12-28 with main active again), and 2026-12-31 hours after its most active merge morning, the Pages dying with the third vanishing.
- [OpenCode skills and plugins](opencode-skills-and-plugins/index.md) - OpenCode's two extension mechanisms: skills for the model, plugins for the harness.
- [Sepia](sepia/index.md) - Nanako0129's research-grounded de-AI writing skill, repairing narrative structure instead of word choice, portable across 77+ agents.
- [SkillMD](skillmd/index.md) - the verification-first open registry, publishing lint and scanner verdicts per skill; since 2026-11-19 its hero labels the whole index safety-reviewed (1,765,911 skills as of 2026-12-15) and the separate reviewed count (last displayed at 2,233) is no longer shown.
- [SkillOpt](skillopt/index.md) - Microsoft Research's optimizer that trains skill markdown against held-out validation, skills as trainable parameters.
- [skills.md](skills-md/index.md) - Hasna's hosted-execution marketplace, skills that run server-side with quoted per-run credits and a $20-per-month Pro plan (Max $49 and Ultra $99 added at the 1.0 relaunch).
- [skills.sh](skills-sh/index.md) - Vercel's directory and leaderboard for the open skills ecosystem.
- [SkillSpector](skillspector/index.md) - NVIDIA's Apache-2.0 scanner for agent skills, 71 patterns plus an optional LLM pass scoring each skill SAFE, CAUTION, or DO NOT INSTALL before you install it.
- [Snyk Agent Scan](snyk-agent-scan/index.md) - Snyk's Apache-2.0 machine-wide auditor, discovering every installed harness, MCP server, and skill and scoring each for prompt injection and malware risk.

Its members are compared on shared rows in the [Skills Feature Matrix](skills-feature-matrix/index.md).

## Changes

- 2026-08-24 - Added Agent Skills open standard.
- 2026-08-24 - Added Anthropic Agent Skills.
- 2026-08-24 - Added OpenCode skills and plugins.
- 2026-08-24 - Added skills.sh.
- 2026-08-30 - Added SkillOpt.
- 2026-09-13 - Added Agent-Native.
- 2026-09-27 - Added Headcount.
- 2026-09-27 - Added Sepia.
- 2026-10-05 - Added SkillMD.
- 2026-10-06 - Added Agent Plugins.
- 2026-10-06 - Added skills.md.
- 2026-10-12 - Added SkillSpector.
- 2026-10-13 - Added GEPA.
- 2026-10-13 - Added EvoSkill.
- 2026-10-20 - Added Snyk Agent Scan.
