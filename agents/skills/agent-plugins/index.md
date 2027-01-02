---
title: Agent Plugins
created: 2026-10-06
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, skills, plugins, open-standards, packaging, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers packaging skills and MCP servers for more than one agent client, who need to know what the new plugin envelope standardizes and what it leaves to each vendor.
  Assumes familiarity with SKILL.md and at least one MCP server.
---

Agent Plugins is an open, vendor-neutral standard, proposed by Vercel and published as version 1.0.0 on 2026-08-06, that packages Agent Skills and MCP server configurations into one portable directory with a root `plugin.json` manifest.

**It is the packaging layer this ecosystem was missing, and its restraint is the design: six competing vendors agreed precisely because it defines only the folder layout, the manifest, and how clients discover and load the two portable component types.**

## What it is

Agent Plugins is an open, vendor-neutral specification that packages Agent Skills and MCP server configurations into one portable directory under a single root manifest, so one artifact carries both across agent clients.
A plugin's layout is closed and validated against the manifest, with clients adding their own extras in separate namespace folders that leave the portable core untouched, and distribution, permissions, and marketplaces are explicitly out of scope.
The specification is free under a split license, CC BY 4.0 for the text and documentation and Apache 2.0 for schemas and software.
Vercel initiated the standard and refined it with AWS, Cursor, GitHub, Microsoft, and OpenAI, whose engineers steward it through a technical steering committee.

## Status

**Active.**
Pushed 2026-12-16 (the v1.1.0 publish, PR #109).
14 open issues as of 2026-12-18, with PRs still landing, the latest merged #109 (2026-12-16).
Latest release v1.1.0, published 2026-12-16.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=agentplugins/agent-plugins-spec&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=agentplugins/agent-plugins-spec&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=agentplugins/agent-plugins-spec&type=date&legend=top-left" />
</picture>

## Strengths

- **The closed manifest with a versioned `$schema` is the first packaging contract in this ecosystem that fails loudly: a stray field copied from a package.json gets reported, not silently ignored.**
- The containment rules (plugin-relative paths, `${PLUGIN_ROOT}` and `${PLUGIN_DATA}` expansion, per-component failure isolation) read like they came from client implementers rather than a paper exercise.
- Skills keep the Agent Skills format unchanged, so an ordinary SKILL.md folder migrates by moving under `skills/`.
- Governance is public: a Technical Charter, open GitHub Discussions, and a split open license, CC BY 4.0 for the spec text, documentation, and examples and Apache 2.0 for schemas and software (LICENSE.md, read 2026-12-02).

## Cautions

- **Anthropic and Google are not launch partners, so the format's fate depends on clients that did not sign it, and the SKILL.md format inside every plugin is Anthropic's, which makes the absence odd as well as risky.**
- The root `plugin.json` name collides with Claude Code's `.claude-plugin/plugin.json`, a different file with a different schema, and little coverage flags the trap.
- Packaging and transport are solved, but discovery and trust are not: there is no resolution story, no security story, and permissions stay client-defined, so the same plugin holds different privileges per client.
- Coverage disagrees with the spec on one point: a widely-cited guide says unknown top-level fields are rejected outright, while the spec text says clients report and ignore them, and the spec governs.

## Pricing

Not applicable.
The specification, schemas, guides, and conformance tooling are free under a split license: specification text, documentation, examples, and images under CC BY 4.0, schemas and software under Apache 2.0, unless a file carries its own notice (LICENSE.md, read 2026-12-02), a split GitHub's detector cannot reduce to one identifier, which is why the repository shows no license.

## Compared to

- [Agent Skills open standard](../agent-skills-open-standard/index.md): the skill format Agent Plugins packages; an envelope, not a competing format.
- Claude Code plugins: `.claude-plugin/plugin.json` marketplaces solve the same bundling job for one vendor; Agent Plugins is the portable version, weaker but cross-client.
- MCP: the wire protocol for live tool connections; Agent Plugins references it for behavior and standardizes only the packaging around it.

## Bottom line

**Recommended as the packaging target when one artifact must carry skills plus MCP config across the launch clients, and keep your skills as plain spec-conformant SKILL.md folders either way, since that is what makes every translation layer work.**
Not for teams needing enforced permissions, discovery, or trust, none of which the standard defines.
My disagreeable claim: the interesting question is no longer whether skills and MCP are the durable primitives but who solves resolution and trust for the plugin layer, and a steering committee of six vendors since Google DeepMind joined on 2026-12-05 has no structural incentive to be the neutral third party that does it.

## Changes

- 2026-10-06 - Created in the daily refresh's skills entrant scan.
- 2026-10-07 - Added the agentplugins/agent-plugins-spec star history chart to the Status section.
- 2026-10-17 - Rotation re-verification: every cited URL re-fetched live, all claims held (spec still v1.0.0 published, the ten-field closed manifest and report-and-ignore rule unchanged, the TSC and launch-client lists unchanged, the repo still pushed 2026-09-28); no cells or figures moved.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched live, all claims held again (spec still v1.0.0 with the ten-field closed manifest, report-and-ignore rule, and PLUGIN_ROOT/PLUGIN_DATA contract unchanged, the TSC and launch-client lists unchanged, the repo still pushed 2026-09-28); no cells or figures moved.
- 2026-11-01 - Rotation re-verification: every cited URL re-fetched live, all claims held a third time (spec still v1.0.0 published with the ten-field closed manifest, the report-and-ignore rule for unknown fields, and the PLUGIN_ROOT/PLUGIN_DATA contract unchanged, the TSC and launch-client lists unchanged, the repo still pushed 2026-09-28); no cells or figures moved.
- 2026-11-07 - Volatile re-verification on the repo's first push since 2026-09-28: main landed a v1.1.0 Working Draft on 2026-11-06 (a `displayName` manifest field, a portable `assets/` directory with icon discovery, optional per-server extension data in `mcp.json` entries, simplified manifest-validation language) while the published site still serves v1.0.0 and v1.0.0 stays the only tag, so the Status gained the draft fact and the pushed date moved.
- 2026-11-14 - Rotation re-verification plus volatile update: every cited URL re-fetched live and all v1.0.0 claims held (published spec, launch post, and critical guide unchanged), and the draft activity resolved: main moved past the 11-06 push with the portable-hooks proposal merged 2026-11-13 (PR #89, hook handlers as a third portable component type discovered from `hooks.json`, with `command` containment and a hook-approval confirmation policy) and regex-portable plugin-name validation plus MCP `cwd` containment fixes on 2026-11-14 (PRs #79 and #80), while the published site still serves v1.0.0 and v1.0.0 stays the only tag.
- 2026-11-21 - Rotation re-verification: every cited URL re-fetched live, all claims held a fifth time (the spec site still serves v1.0.0 Published with the closed ten-field manifest, the report-and-ignore rule for unknown fields, and the PLUGIN_ROOT/PLUGIN_DATA contract, the TSC and launch-client lists unchanged, the critical guide still carrying its report-and-override disagreement with the spec text, and the v1.1.0 Working Draft still carrying `displayName`, the portable `assets/` icon directory, hooks as a third component type from `hooks.json`, and per-server MCP extension data), and the repo's 2026-11-20 pushed_at is a side-branch push with main's newest commit still the 2026-11-14 merge (verified through the commits API); no cells or figures moved.
- 2026-11-25 - Recorded the SRN Harness catalog as ecosystem evidence in Status (codeg v0.48.0, released 2026-11-24, installs its plugins such as superpowers into Claude Code, Codex, and OpenCode per agent as a plugin, as skills only, or not at all, and disables a plugin the catalog stops vouching for), a vendor discovery-and-vouching layer the spec leaves out of scope, with the Codeg See also link; every cited URL re-fetched live before the edit, the spec site still on v1.0.0 Published, the draft still a Working Draft, and main still at 2026-11-14 with pushed_at reading 2026-11-20.
- 2026-12-02 - Rotation re-verification plus license resolution: every cited URL re-fetched live (the spec site still on v1.0.0 Published with the closed ten-field manifest, the report-and-ignore rule for unknown fields, and the PLUGIN_ROOT/PLUGIN_DATA contract, the launch post, the critical guide still carrying its rejected-outright disagreement, the draft still a Working Draft, and the codeg v0.48.0 notes), the repository's LICENSE.md read for the preflight's unknown-license finding (a split license, CC BY 4.0 for spec and documentation, Apache 2.0 for schemas and software, which is why GitHub asserts no single license) and recorded in Pricing and Strengths with the LICENSE.md reference added, the steering committee's AWS seat now worded Amazon on the site, and the draft activity updated: main's 2026-12-01 push added optional `privacyPolicyUrl` and `termsOfServiceUrl` manifest fields (PR #96), so the Status gained the draft fact and the pushed date moved (85 forks as of 2026-12-02).
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched live, all claims held a sixth time (the spec site still on v1.0.0 Published with the closed ten-field manifest, the report-and-ignore rule for unknown fields, and the PLUGIN_ROOT/PLUGIN_DATA contract, the launch post and the critical guide unchanged, the draft still a Working Draft carrying the publisher policy fields, the LICENSE.md split unchanged, main still at the 2026-12-01 merge of PR #96 with 85 forks and v1.0.0 the only tag); the codeg reference's newest release moved to v0.51.1 (2026-12-03); no cells or figures moved.
- 2026-12-05 - Volatile refresh on the pushed signal, with every cited URL re-fetched: PR #99 (merged 2026-12-04) relaxed the draft's extension scope, section 8 now Extensions, an extension's namespace an extension identifier rather than a client-owned one, and the `extensions` fields on the manifest, MCP servers, and hook handlers holding data keyed by namespace, so an extension can be defined independently of a client and shared by several clients or tools; PR #106 (merged 2026-12-05) added Tamara Mitrovska (Google DeepMind) to the TSC, now six core members, which moves the Status, the Bottom line, and the index one-liner off the five-vendor count; main at 125 commits with 86 forks, the spec site still on v1.0.0 Published, v1.0.0 still the only tag, and codeg still at v0.51.1.
- 2026-12-10 - Volatile refresh on the pushed signal, read through the repository's PR and commit APIs and the raw draft: PR #104 (merged 2026-12-09) defined the draft's MCP PostToolUse result as the completed CallToolResult returned to the agent, reflecting client limits, removals, or replacements and need not equal the server's response, and PR #102 (merged 2026-12-10) scoped the draft's same-input and no-ordering rules to portable PreToolUse handlers and required the client to emit the event after any client-side input transformation including a native hook's rewrite; main at 129 commits with 84 forks, the published spec site unchanged since its 2026-12-05 reading, v1.0.0 still the only tag, and the draft still a Working Draft.
- 2026-12-15 - Volatile refresh on the pushed signal, read through the repository's PR and file APIs: PR #108 (merged 2026-12-14) rewrote the charter's governance for foundation hosting, GOVERNANCE.md's section 10 now General Project Policies naming Agent Plugins a series of LF Projects, LLC with its policy set at lfprojects.org/policies/ and charter amendments subject to LF Projects approval, a Developer Certificate of Origin sign-off now required for code contributions, and the TSC-meetings openness sentence removed; PR #98 (merged 2026-12-15) polished the 1.1.0 draft's text, per its body purely cosmetic with semantics unchanged (tables compacted, sentences repeating requirements stated elsewhere removed); main at 131 commits, pushed 2026-12-15, 84 forks, 14 open issues, the published spec site still serving v1.0.0 and v1.0.0 still the only tag; no cells or figures moved.
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live and all claims held (the spec site still serving v1.0.0 Published with the closed ten-field manifest, the launch post and the critical guide unchanged in their collision and absent-Anthropic readings, the v1.1.0 draft still a Working Draft carrying the Extensions section, the MAINTAINERS.md six-member TSC with the Google DeepMind seat, main unchanged since the 2026-12-10 merge with 84 forks and 16 open issues); the codeg reference's newest release moved to v0.54.0 (2026-12-11); no cells or figures moved.
- 2026-12-16 - The specification repository published v1.1.0 (PR #109, merged 2026-12-16T00:35Z): spec/1.1.0.md now reads Status: Published, tags list v1.1.0 beside v1.0.0, and the manifest's permitted top-level fields grew from ten to thirteen (`displayName`, `privacyPolicyUrl`, `termsOfServiceUrl` added), ending the Working-Draft era opened 2026-11-06, while the spec site still served v1.0.0 at the same-day reading; main at 138 commits.
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched live and all claims held (the launch post, the critical guide's plugin.json versus .claude-plugin collision and absent-Anthropic readings, the LICENSE.md split, the published spec/1.1.0.md with Status: Published and the thirteen permitted manifest fields, and the v0.48.0 codeg release notes' SRN Harness install facts); the published spec site caught up with the repository by 2026-12-18, both pages now reading Spec Version 1.1.0 after the site lagged at v1.0.0 on the 2026-12-16 publish day, and the codeg release train moved to v0.56.0 (2026-12-18).
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched live and all claims held (the published spec/1.1.0.md with Status: Published and the thirteen permitted manifest fields, the spec site's home and specification pages still serving v1.1.0, the LICENSE.md split, the launch post's vendor list, the critical guide's collision and absent-Anthropic readings, and the repo unchanged since the 2026-12-16 publish at 85 forks and 14 open issues); the codeg release train moved to v0.58.0 (2026-12-22); no cells or figures moved.
- 2026-12-26 - Rotation re-verification: every cited URL re-fetched live and all claims held (the spec site still serving v1.1.0 on its home and specification pages, the published spec/1.1.0.md with Status: Published and the thirteen permitted manifest fields, the LICENSE.md split, the launch post's vendor list, the critical guide's collision and absent-Anthropic readings, and the MAINTAINERS.md six-member TSC with the Google DeepMind seat); the repo unchanged since the 2026-12-16 publish at 88 forks; the codeg release train moved to v0.60.0 (2026-12-25); no cells or figures moved.
- 2026-12-31 - Rotation re-verification: every cited URL re-fetched live and all claims held (the spec site still serving v1.1.0 on its home and specification pages, the published spec/1.1.0.md with Status: Published and the thirteen permitted manifest fields, the LICENSE.md split, the launch post's vendor list, and the critical guide's collision and absent-Anthropic readings); the repo unchanged since the 2026-12-16 publish at 88 forks; the codeg release train moved to v0.62.0 (2026-12-30); no cells or figures moved.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the file-name enumeration, the manifest-field counts, and the version history; the facts and the references that still ground claims are unchanged.

## See also

- [Agent Skills open standard](../agent-skills-open-standard/index.md) - the skill format every plugin packages
- [skills.sh](../skills-sh/index.md) - the distribution layer whose CLI already bridges `.claude-plugin` manifests
- [Anthropic Agent Skills](../anthropic-agent-skills/index.md) - the vendor format that became the skills half of every plugin
- [MCP](../../protocols/mcp/index.md) - the protocol standardizing what Agent Plugins packages
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map this packaging layer sits over
- [Codeg](../../surfaces/codeg/index.md) - the coding workspace whose Discover page installs SRN Harness plugins into Claude Code, Codex, and OpenCode, a vendor catalog and per-agent translation outside the spec

## References

- https://agent-plugins.org/ - the spec site: package model, component types, open governance, the TSC, serving Spec Version 1.1.0
- https://agent-plugins.org/specification - the normative spec: the closed manifest, required `$schema` and `name`, report-and-ignore for unknown fields, MCP transports, and the `PLUGIN_ROOT`/`PLUGIN_DATA` environment contract (serving Spec Version 1.1.0 as of 2026-12-18)
- https://vercel.com/blog/introducing-agent-plugins - the launch announcement (2026-08-06): Vercel initiated, refined with AWS, Anysphere, GitHub, Microsoft, and OpenAI, and the launch client list
- https://api.github.com/repos/agentplugins/agent-plugins-spec - the specification repo: pushed 2026-12-16 with the v1.1.0 publish (PR #109), 138 commits, 14 open issues as of 2026-12-18, GitHub asserting no license because of the split LICENSE.md <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/agentplugins/agent-plugins-spec/main/LICENSE.md - the licensing terms: CC BY 4.0 for specification text, documentation, examples, and images, Apache 2.0 for schemas, source code, and scripts, third-party material under its original license, and contributions under the license of the material they modify
- https://raw.githubusercontent.com/agentplugins/agent-plugins-spec/main/spec/1.1.0.md - the v1.1.0 specification: thirteen permitted top-level manifest fields including `displayName` and the `privacyPolicyUrl`/`termsOfServiceUrl` publisher policy fields, hook handlers as a third portable component type, the PostToolUse result definition, and the Extensions section
- https://agenticskills.io/learn/what-are-agent-plugins - the critical reading: the `plugin.json` naming collision, the absent Anthropic and Google, the CLI-versus-native-support distinction, and what remains unsolved
