---
title: Agent Plugins
created: 2026-10-06
updated: 2026-12-10
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, skills, plugins, open-standards, packaging]
readability: 3
audience_notes: >
  Engineers packaging skills and MCP servers for more than one agent client, who need to know what the new plugin envelope standardizes and what it leaves to each vendor.
  Assumes familiarity with SKILL.md and at least one MCP server.
---

Agent Plugins is an open, vendor-neutral standard, proposed by Vercel and published as version 1.0.0 on 2026-08-06, that packages Agent Skills and MCP server configurations into one portable directory with a root `plugin.json` manifest.

**It is the packaging layer this ecosystem was missing, and its restraint is the design: six competing vendors agreed precisely because it defines only the folder layout, the manifest, and how clients discover and load the two portable component types.**

## What it is

A plugin is a directory: `plugin.json` at the root, skills under `skills/` (conformant to the Agent Skills spec), MCP servers in `mcp.json` (stdio, Streamable HTTP, or legacy HTTP+SSE), and reverse-domain namespace folders where clients bolt on their own extras without touching the portable core.
The manifest is closed: ten permitted top-level fields, only `$schema` and `name` required, and any schema violation other than an unknown top-level field rejects the plugin.
Distribution, installation, permissions, marketplaces, commands, hooks, and agents are all explicitly out of scope.
Vercel initiated the proposal and refined it with AWS, Anysphere (Cursor), GitHub, Microsoft, and OpenAI, and the initial Technical Steering Committee draws its core maintainers from Amazon (named AWS in the launch post), Cursor, Microsoft, OpenAI, and Vercel.

## Status

**Active and vendor-backed, and still under a year old.**
The specification repository (agentplugins/agent-plugins-spec) shows 1,382 stars and 76 forks as of 2026-10-13 (86 forks as of 2026-12-05, 84 as of 2026-12-10), created 2026-04-03, main pushed 2026-12-10 (the draft activity below, 129 commits), with the spec, JSON schemas, conformance suite, example plugin, and site in five public repos under one organization.
The 2026-11-06 push landed the first work toward a second version: the repo's spec directory now carries a v1.1.0 Working Draft alongside v1.0.0, adding a `displayName` manifest field, a portable `assets/` directory with icon discovery rules, optional per-server extension data inside `mcp.json` entries, and simplified manifest-validation language, while the published spec site still serves v1.0.0 and v1.0.0 remains the only git tag.
The draft kept moving: on 2026-11-13 the TSC merged the portable-hooks proposal (PR #89), which adds hook handlers to the draft's component model as a third portable component type discovered from `hooks.json`, with `command` containment rules and a confirmation policy for hook approvals, and on 2026-11-14 main landed regex-portable plugin-name validation plus MCP `cwd` containment-pattern fixes (PRs #79 and #80). On 2026-12-01 main added optional publisher policy URLs to the draft manifest (PR #96): `privacyPolicyUrl` and `termsOfServiceUrl` fields naming the plugin publisher's own policies and no independently operated service, with a conformance clause that clients presenting them attribute them to the publisher, and metadata fields validated only by their JSON types.
On 2026-12-04 main relaxed the draft's extension scope (PR #99): section 8 is now Extensions rather than Client extensions, an extension's namespace is an extension identifier rather than a client-owned one, and the `extensions` fields on the manifest, the MCP servers, and the hook handlers hold extension data keyed by namespace, so an extension can be defined independently of a client and shared by several clients or tools. On 2026-12-09 main defined the draft's MCP PostToolUse result (PR #104): for the `mcp` profile, `result` is the completed `CallToolResult` returned to the agent, reflecting any client limits, removals, or replacements applied before the agent sees it and need not equal the server's response. On 2026-12-10 main said how portable `PreToolUse` handlers fit alongside a client's native input rewrites (PR #102): the client emits `PreToolUse` after applying any client-side transformation of the call's name or input, including a native hook's rewrite, and the draft's same-input and no-ordering rules bind portable handlers, not native hooks or other client mechanisms.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=agentplugins/agent-plugins-spec&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=agentplugins/agent-plugins-spec&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=agentplugins/agent-plugins-spec&type=date&legend=top-left" />
</picture>

At launch, ChatGPT and Codex, Cursor, GitHub Copilot, Kiro, and VS Code supported the format, while Anthropic and Google appeared on neither the partner list nor the steering committee.
The committee has since grown: the repository's MAINTAINERS.md lists Tamara Mitrovska (Google DeepMind) among six core members after PR #106 merged 2026-12-05, so Google now sits on it and Anthropic is the one of the two still absent.
In practice the `plugins` CLI translates the format into Claude Code, Codex, Cursor, GitHub Copilot, VS Code, Grok Build, and Kimi Code, so plugins install into Claude Code today even though Claude Code does not natively parse `plugin.json`.
Vendor surfaces are building the discovery and vouching layer the spec leaves open: codeg v0.48.0 (2026-11-24) installs SRN Harness plugins such as superpowers into Claude Code, Codex, and OpenCode from its Discover page, per agent as a plugin, as skills only, or not at all, and disables a plugin its catalog no longer vouches for while keeping its files.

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

## See also

- [Agent Skills open standard](../agent-skills-open-standard/index.md) - the skill format every plugin packages
- [skills.sh](../skills-sh/index.md) - the distribution layer whose CLI already bridges `.claude-plugin` manifests
- [Anthropic Agent Skills](../anthropic-agent-skills/index.md) - the vendor format that became the skills half of every plugin
- [MCP](../../protocols/mcp/index.md) - the protocol standardizing what Agent Plugins packages
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map this packaging layer sits over
- [Codeg](../../surfaces/codeg/index.md) - the coding workspace whose Discover page installs SRN Harness plugins into Claude Code, Codex, and OpenCode, a vendor catalog and per-agent translation outside the spec

## References

- https://agent-plugins.org/ - the spec site: package model, component types, open governance, and the TSC, five vendors through the 2026-12-03 read (re-fetched 2026-11-21, 2026-11-25, 2026-12-02, and 2026-12-03, unchanged; re-fetched 2026-12-05, the sixth member, Tamara Mitrovska of Google DeepMind, read from the repository's MAINTAINERS.md)
- https://agent-plugins.org/specification - the normative v1.0.0 spec: the closed ten-field manifest, required `$schema` and `name`, report-and-ignore for unknown fields, MCP transports, and the `PLUGIN_ROOT`/`PLUGIN_DATA` environment contract (re-fetched 2026-11-21, 2026-11-25, 2026-12-02, and 2026-12-03, unchanged; re-fetched 2026-12-05 with the v1.0.0 Published page and the PLUGIN_ROOT/PLUGIN_DATA contract holding; the site does not yet carry the v1.1.0 draft)
- https://vercel.com/blog/introducing-agent-plugins - the launch announcement (2026-08-06): Vercel initiated, refined with AWS, Anysphere, GitHub, Microsoft, and OpenAI, and the launch client list (re-fetched 2026-11-21, 2026-11-25, 2026-12-02, and 2026-12-03, unchanged)
- https://api.github.com/repos/agentplugins/agent-plugins-spec - the specification repo (newest reading 2026-12-10: pushed 2026-12-10, main at 129 commits, 84 forks, v1.0.0 the only tag, after the 2026-12-05 reading at 125 commits and 86 forks): 1,382 stars, 76 forks, created 2026-04-03, pushed 2026-09-28 through the 2026-11-01 re-fetch, pushed 2026-11-06 as of 2026-11-07, pushed_at reading 2026-11-13 on side branches with main still at 2026-11-06, then main itself pushed 2026-11-14 with the portable-hooks merge and validation fixes, then pushed_at reading 2026-11-20 on side branches with main still at 2026-11-14, and main itself pushed 2026-12-01 with the publisher policy URLs merge (PR #96), 121 commits and 85 forks as of 2026-12-02 (GitHub API, as of 2026-10-13; re-fetched 2026-11-07, 2026-11-13, 2026-11-14, 2026-11-21, 2026-12-02, and 2026-12-03 through the authenticated API); GitHub asserts no license for the repository because its root LICENSE.md is a split license, CC BY 4.0 for specification text and documentation and Apache 2.0 for schemas and software, read 2026-12-02 <!-- preflight-license: unknown -->
- https://raw.githubusercontent.com/agentplugins/agent-plugins-spec/main/LICENSE.md - the licensing terms: CC BY 4.0 for specification text, documentation, examples, and images, Apache 2.0 for schemas, source code, and scripts, third-party material under its original license, and contributions under the license of the material they modify (fetched 2026-12-02, re-fetched 2026-12-03)
- https://raw.githubusercontent.com/agentplugins/agent-plugins-spec/main/spec/1.1.0.md - the v1.1.0 Working Draft landed on main 2026-11-06: `displayName`, the portable `assets/` icon directory, per-server MCP extension data, and the simplified validation language, marked Status: Working Draft (re-fetched 2026-12-05, still a Working Draft with section 8 renamed Extensions by PR #99; fetched 2026-11-07, re-fetched 2026-11-14, 2026-11-21, and 2026-11-25; the draft carries hook handlers as a third portable component type with `hooks.json` discovery, hook `command` containment, and per-event input and output schemas); re-fetched 2026-12-02 and 2026-12-03, now carrying the optional `privacyPolicyUrl` and `termsOfServiceUrl` publisher policy fields and the JSON-type-only metadata validation clause (PR #96, merged 2026-12-01); re-fetched 2026-12-10 with the PostToolUse result definition and the native-input-rewrite clarifications (PRs #104 and #102)
- https://agenticskills.io/learn/what-are-agent-plugins - the critical reading: the `plugin.json` naming collision, the absent Anthropic and Google, the CLI-versus-native-support distinction, and what remains unsolved (re-fetched 2026-11-21, 2026-11-25, 2026-12-02, and 2026-12-03, unchanged; re-fetched 2026-12-05, its absent-Anthropic-and-Google reading predating the TSC's 2026-12-05 Google DeepMind member)
- https://api.github.com/repos/spacering-net/codeg/releases/tags/v0.48.0 - codeg v0.48.0 release notes, published 2026-11-24: one-step install of SRN Harness plugins such as superpowers from Discover into Claude Code, Codex, and OpenCode, per agent as a plugin, as skills only, or not at all, with an installed-plugins section that disables a plugin SRN Harness no longer vouches for while keeping its files (fetched 2026-11-25); the release re-read 2026-12-02 and 2026-12-03 through the authenticated API, with v0.50.2 (2026-12-01) the newest codeg release on 2026-12-02 and v0.51.1 (2026-12-03) the newest on 2026-12-03
