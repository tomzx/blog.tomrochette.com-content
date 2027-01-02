---
title: SkillSpector
created: 2026-10-12
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, skills, security, supply-chain, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who install third-party agent skills and want a safety verdict
  before install instead of reading every SKILL.md and script by hand.
  Assumes you know what a SKILL.md is and what prompt injection means.
---

SkillSpector is NVIDIA's Apache-2.0 security scanner for AI agent skills: point it at a git repo, URL, zip, directory, or a single SKILL.md, and it returns a 0-100 risk score with a SAFE, CAUTION, or DO NOT INSTALL recommendation before you install the thing.

**Its bet is that skills execute with implicit trust and minimal vetting, and it opens with its own research numbers: in a 31,132-skill analyzed subset, 26.1% of skills contained vulnerabilities and 5.2% showed likely malicious intent.**

## What it is

A Python CLI from NVIDIA, built as two analysis stages.
Stage one is static analysis covering dozens of vulnerability patterns, from prompt injection to supply chain, with live CVE lookups.
Stage two is an optional LLM pass on your own provider that can confirm or dispute findings but never removes one.
Reports land as JSON or SARIF for CI gates, and an MCP server mode lets an MCP host gate installs at runtime.
It is free under Apache-2.0, made by NVIDIA, and is the security tier in NVIDIA's Verified Skills pipeline.

## Status

**Active.**
Pushed 2026-12-31 (two tp4 fixes merged as PR #1571, unreleased past v2.14.0).
402 open issues and pull requests by open_issues_count as of 2026-12-31 (202 issues by the search API).
Latest release v2.14.0, published 2026-12-15.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=NVIDIA/SkillSpector&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=NVIDIA/SkillSpector&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=NVIDIA/SkillSpector&type=date&legend=top-left" />
</picture>

## Strengths

- **Fail-closed engineering is rare in this ecosystem**: ingest caps (100 MiB per source, 10,000 zip members), coverage accounting where any excluded file blocks a SAFE verdict, and an exit-code contract built for CI gates.
- **A third party ships it by default**: CodeRabbit's 2026-06-11 changelog entry turned the scanner on inside its pull request reviews, which reaches teams that never install the CLI.
- Deterministic findings are immovable: the LLM stage can confirm or dispute, but every static finding stays in the report.
- Baseline suppression lets a team accept known findings once and resurface only new ones, with evidence-bound fingerprints that reactivate when the source changes.
- The README states its own limits, including moderate static precision, no guaranteed LLM precision, and a disabled codex_cli provider whose sandbox permits host-file reads.

## Cautions

- **The pattern set is one vendor's opinion: the README's 71-pattern taxonomy is now the only published count, the hosted guide having dropped its 68 count on its 2026-12-18 revision, and the taxonomy can still move under that single number.**
- The OpenCode in-session provider fails closed on any OpenCode release outside its verified list (ten individually verified versions in the README as of 2026-11-25, 1.18.31 through 1.18.35 and 1.19.0 through 1.19.4, where the README read one pinned version, 1.18.33, on 2026-10-22), so in-session semantic scans break on the next OpenCode release until the list catches up.
- The CodeRabbit integration is a static-only pass pinned behind the CLI: the vendor's tool guide says reviews run SkillSpector v2.13.7 inside the sandbox with LLM analysis disabled (static analysis, no LLM or network calls), the same rules in Chill and Assertive modes, and the scan skipped when no changed file carries one of the six names or a candidate path is absolute or contains `..`, `|`, a newline, or a null byte, so a review verdict is the pattern stage alone, three releases behind the v2.14.0 CLI, and the scanner's own README and hosted docs still do not mention CodeRabbit.
- LLM-stage scans bill your own provider, and the batch scanner's default model targeted DeepSeek, which the README expects to sunset.
- The MCP HTTP transport ships without authentication by design (loopback-only binding, credential-free https targets only), a documented but easy-to-misuse trust model.
- A clean scan inspects the artifact pre-install; it says nothing about whether the skill improves your output, which is SkillEvaluator's separate question.

## Pricing

Free and Apache-2.0, with no hosted tier of its own.
Static scans cost nothing; LLM-stage scans run on your own provider credentials and bill your tokens.

## Compared to

- [SkillMD](../skillmd/index.md): the registry that publishes lint and scanner verdicts per indexed skill; SkillSpector is the scanner you run yourself on a skill SkillMD has not reviewed.
- [skills.sh](../skills-sh/index.md): the registry whose audit columns aggregate third-party scanner output after the fact; SkillSpector is the gate run before install rather than a column read after.
- [OpenCode skills and plugins](../opencode-skills-and-plugins/index.md): the harness-side allow/deny/ask gate at load time; SkillSpector inspects content before it ever reaches a harness, so the two compose rather than compete.

## Bottom line

**Recommended for teams that install third-party skills into CI or shared images, where the exit codes and SARIF output make a pre-install scan a cheap gate, and for anyone about to run an unvetted skill against a repo with production secrets.**
Not for runtime policy enforcement (that is the harness or a control plane), for output-quality questions (that is SkillEvaluator's separate tier), or as a clean bill of health, since its static stage advertises moderate precision and the LLM stage guarantees nothing removed.

## Changes

- 2026-10-12 - Created from the daily-refresh scan resolution, with five fetched sources, the one-vendor-pattern-set caution, and the docs-versus-README pattern-count drift recorded as the critical angle.
- 2026-10-17 - The release train moved to v2.13.0 (published 2026-10-16), a security-hardening backport of 55 selected PRs onto v2.12.0 that pins the loopback-only MCP HTTP restriction and the disabled Codex CLI provider into the release contract; the Cautions on both now rest on release notes as well as the README.
- 2026-10-24 - The release train moved to v2.13.1 (published 2026-10-23), a patch on the v2.13.0 maintenance branch carrying false-positive fixes and three backported security fixes (atomic report-file writing, failed batch gap-fill passes now reported as incomplete with exit code 2, bounded tool-misuse context) while preserving the dependency lock and provider defaults.
- 2026-10-27 - Volatile refresh: the release train held at v2.13.1 with main's last commit still 2026-10-22 (the pushed date moved to 2026-10-27 on non-main activity) and open issues up from 164 to 181.
- 2026-10-31 - The release train moved to v2.13.2 (published 2026-10-28), a patch on the v2.13.1 maintenance branch backporting three false-incomplete-analysis fixes (wrapper commands like timeout, sudo, nice, and xargs at proven clause boundaries no longer trip parser-limit reports) while preserving the dependency lock and provider defaults; main pushed again to 2026-10-30 with scanner false-positive and LLM-batching fixes, and open issues moved down to 147.
- 2026-11-07 - The release train moved twice more: v2.13.3 (published 2026-11-02, selected P0 security and scan-integrity fixes with four dependency security updates, a configurable tool-description batch limit defaulting to 256, and the workflow deadline raised to 1,080 seconds) and v2.13.4 (published 2026-11-04, provider compatibility for GPT-6.1 Sol and Claude Opus 5.5, bounded parsing of shell, PowerShell, JavaScript template, Python string, and Markdown sources, no-execution inspection of generated helpers and archived sources, and bounded TAR/GZIP inspection); main pushed again to 2026-11-06 (contributor-onboarding verification docs plus parser-boundary, LLM-batch-admission, and refusal-accounting fixes), and open issues moved to 171.
- 2026-11-12 - Volatile refresh: main pushed to 2026-11-11 with five merged PRs (generated-shell-source inspection, bounded static pattern matching, workspace alias checks preserved, restricted inherited report access, credential access detection), the pushed date's 11-12 move landing on side-branch activity, and open issues moved down to 158; v2.13.4 still the newest release.
- 2026-11-13 - Volatile refresh: main pushed again to 2026-11-13 (one fix keeping npm link slots from borrowing ancestor pins) and open issues moved down to 150; v2.13.4 still the newest release.
- 2026-11-14 - Volatile refresh: main pushed to 2026-11-14 with five merged PRs since the 11-13 reading (bare JSON wrapper-name completion, MiniMax regional support with M3.1 Flash defaults, ignore-list code fences in Markdown treated as ignore-file entries, perseus-ctx and mimir-mcp removed from the popular-PyPI package list, the nv_build default model switched to z-ai/glm-5.3-flash), and open issues moved down to 145; v2.13.4 still the newest release.
- 2026-11-17 - Volatile refresh: the release train moved twice on 2026-11-16, v2.13.5 (improved bounded parsing and inspection of large skills and structured data with explicit exhausted-limit diagnostics, preserving the 2.13.4 provider defaults and output-file protections) and v2.13.6 hours later (complete JSON metadata with bare wrapper names like `{"name":"nice"}` no longer trips false static_parse_limit or command_word_boundary diagnostics, plus documentation updates on --min-coverage thresholds, JSON archive-member provenance, and least-privilege remediation guidance); main pushed again to 2026-11-16 (README documentation links, CLI import deferral for help and registry commands, an MCP-registry UTF-8 BOM fix), and open issues moved up to 157.
- 2026-11-19 - Volatile refresh: main pushed to 2026-11-19 with the parser-boundary batch (command boundaries and printf braces, reconstructed Python operands requiring viable options, runtime command bindings, PRs #1151 through #1154) and open issues moved up to 163; v2.13.6 still the newest release.
- 2026-11-22 - Volatile refresh: main's 11-19 batch grew past the recorded parser-boundary PRs with a second same-day batch (supply-chain scanning of tool-specific pyproject.toml dependency tables for Poetry, PDM, Hatch, and uv, tool-poisoning findings tagged ATLAS AML.T0110, sanitized input acquisition-origin retention, AST source-line indexing at Python line breaks only, and locked pyasn1, cryptography, and pyjwt dependency-security bumps), the pushed date's 11-20 move landing on side-branch activity, and open issues moved down to 156; v2.13.6 still the newest release.
- 2026-11-24 - Added the SkillEvaluator See also link (NVIDIA's output-quality evaluator for skills, admitted to evaluation-review), the quality-side question beside this scanner's security verdict; and the release train moved to v2.13.7 (published 2026-11-24: recursive root scope exclusions reported, RP3 findings at the manifest version field, a completeness-aware scanner install gate, PyPI trusted publishing), past the recorded v2.13.6.
- 2026-11-25 - Recorded the CodeRabbit integration the note lacked: the changelog entry of 2026-06-11 says CodeRabbit's pull request reviews run SkillSpector by default on changed SKILL.md, mcp.json, mcp-config.json, claude_desktop_config.json, .cursorrules, and codex.yaml files, switched off through reviews.tools.skillspector.enabled: false; added the CodeRabbit See also link.
- 2026-11-25 - Corrected the OpenCode in-session caution on the README's current text: the provider no longer pins one exact OpenCode version (1.18.33 at the 2026-10-22 reading) and fails closed outside ten individually verified releases (1.18.31 through 1.18.35 and 1.19.0 through 1.19.4); the install paragraph and the matrix carry the first PyPI release (2.13.7, uploaded 2026-11-24), which retires the matrix's no-registry reading, and the matrix's runtimes and explicit-invocation cells carry the CodeRabbit pass.
- 2026-11-25 - Rotation re-verification: every cited URL re-fetched live, the duplicate releases/latest reference collapsed into one entry reading v2.13.7, and the 71-versus-68 pattern-count drift and the single 49-point Hacker News thread both held.
- 2026-11-27 - Corrected the CodeRabbit caution on the vendor's tool guide, which answered 200 after the 2026-11-25 404: reviews run SkillSpector v2.12.0 inside the sandbox with LLM analysis disabled (static analysis, no LLM or network calls), the same rules in Chill and Assertive modes, and the scan skipped when no changed file matches the six names or a candidate path is absolute or contains `..`, `|`, a newline, or a null byte; the guide added to References, and main's last commit moved to 2026-11-25 (risk-score and MCP HTTP direct-file-input docs, deferred provider SDK imports, offline OSV snapshots, per-skill SARIF locations) with open issues at 174.
- 2026-11-29 - Volatile refresh: main pushed to 2026-11-28 with one analyzer fix (CMD `if exist` directory quoting, #1201) after the recorded 11-25 batch, and open issues moved up to 199 with forks at 2,526; v2.13.7 still the newest release on GitHub and PyPI, and CodeRabbit's tool guide still names v2.12.0 as its static-only pin.
- 2026-12-02 - Volatile refresh: v2.13.8 published 2026-12-02 (Python zipapp and wheel-archive inspection, literal Markdown fence examples, Ruby and Go HTTP client upload detection, bundled settings that turn agent sandboxing off reported, recursive SARIF coverage diagnostics, command-parsing fixes, Windows scan startup diagnostics) and on PyPI the same day, main pushed to 2026-12-02 with the 11-29 to 12-01 detector and fix batch, open issues at 194 and forks at 2,564.
- 2026-12-03 - Volatile refresh on the work list's pushed signal: main's last commit moved to 2026-12-03 with #1270, restoring the scanner fixes staged for 2.13.9 (unreleased, v2.13.8 still the newest release); forks re-read at 2574 and open_issues_count at 205 as of 2026-12-03.
- 2026-12-04 - Rotation re-verification with every cited URL re-fetched live and all claims held: v2.13.8 still the newest release on GitHub and PyPI, main still at the 2026-12-03 #1270 restoration with 2.13.9 unreleased, the README at 71 patterns against the hosted guide's 68, CodeRabbit's guide still at v2.12.0, the one 49-point Hacker News thread, and forks at 2,593 with open_issues_count at 212 (112 issues by the search API) as of 2026-12-04.
- 2026-12-05 - The release train moved to v2.13.9 on GitHub (published 2026-12-04 at main's release commit, #1269, with no release assets: a patch release restoring scanner behavior that shipped on the 2.13 maintenance line, among it scanning that continues past malformed links, partial inspection when a transformed Python command stays unresolved, bounded processing for Markdown fence markers and TypeScript declaration matching, and the native OpenAI and Anthropic model defaults of 2.13.6), while PyPI still served 2.13.8 at the 2026-12-05 reading; main's last commit is the release commit, forks at 2,610 with open_issues_count at 212 (112 issues by the search API) as of 2026-12-05, and the README's 71 patterns against the hosted guide's 68 held.
- 2026-12-05 - Brought the Status paragraph's release tail to the same reading (v2.13.9 the newest GitHub release since 2026-12-04, PyPI still at 2.13.8 at a second 2026-12-05 reading), which the targeted refresh had left at v2.13.8.
- 2026-12-10 - Volatile refresh on the pushed signal: main's last commit moved to 2026-12-09 with PR #1259 (an optional-dependencies refresh), v2.13.9 still the newest release on GitHub and PyPI still at 2.13.8 at the 2026-12-10 reading, forks at 2,670 with open issues at 303 by open_issues_count (132 by the search API) as of 2026-12-10.
- 2026-12-11 - Volatile refresh on the pushed signal: main's last commit moved to 2026-12-10 with PR #1334 (static coverage fixed for extensionless Python and Markdown examples), v2.13.9 still the newest release on GitHub with PyPI still at 2.13.8 at the 2026-12-11 reading, forks at 2,679 with open issues at 305 by open_issues_count (134 by the search API) as of 2026-12-11.
- 2026-12-15 - Rotation re-verification with every cited URL re-fetched live plus volatile refresh on the pushed signal: main's last commit moved to 2026-12-15 with PR #1411 (the maintenance parser restore for Markdown and quoted commands) after the 2026-12-14 parser day (shell array writes through the command prelude, scalar and whole-array operands, argument policies on resolved wrappers, binding proofs across helper definitions, redirected wrapper coverage, and Windows path authorization verified through the standalone scanner, PRs #1346, #1365, #1369, and #1372), v2.13.9 still the newest release on GitHub with PyPI still at 2.13.8, forks at 2,713 with open issues at 295 by open_issues_count (144 by the search API), the README's 71 patterns and the hosted guide's 68 both holding, and CodeRabbit's tool guide moved its pin from v2.12.0 to v2.13.7 (the caution updated); every other claim held.
- 2026-12-16 - Volatile refresh on the released signal: the release train moved to v2.14.0 on GitHub (published 2026-12-15T18:20Z at main's release merge, PR #1410) and on PyPI the same evening (2.14.0 uploaded 18:24Z, closing the split), a consolidation release bringing the 2.13 maintenance fixes onto the current line (closed-Markdown and nested-list command detection with table header labels read as documentation, quoted-command finding locations, shell-wrapper command following with incomplete-inspection reporting, extensionless Python inspection, bounded long-fence, shell-output, and PowerShell processing, un-inspectable archive content reported, and install gates weighing active critical findings); main's last commit is now the release merge after the same-day parser restore (#1411), forks at 2,722 with open issues at 301 by open_issues_count (149 by the search API) as of 2026-12-16, and CodeRabbit's tool guide still pins v2.13.7 (now three releases behind), a pin the What-it-is paragraph had left at v2.12.0.
- 2026-12-18 - Volatile refresh on the pushed signal: main's 2026-12-17 batch is six housekeeping merges past v2.14.0 (the formatting-recovery warning clarified when policy acceptance is revoked, PR #1460, the 2.13.9 regression fix from issue #1396, PR #1397, the analyzer guide's default-model docs, PR #1419, contributor draft-PR testing, PR #1423, reproducible-first-scan docs, PR #1435, and a community code of conduct, PR #1442), all unreleased with v2.14.0 still the newest on GitHub and PyPI; open issues and pull requests at 326 (166 by the search API) and forks at 2,745 as of 2026-12-18.
- 2026-12-23 - Rotation re-verification with every cited URL re-fetched live (the two api.github.com endpoints answering 403 rate limits to the unauthenticated check and re-read through the authenticated CLI the same run) and all claims held except the documentation drift: the hosted guide's 2026-12-18 revision dropped its 68-pattern count and defers to the README's 71-pattern taxonomy, resolving the drift the Status and Cautions carried; main's last commit moved to 2026-12-18 (the README badges merge, PR #1480, a seventh unreleased commit past v2.14.0), open issues and pull requests at 369 (184 issues by the search API) with forks at 2,793 as of 2026-12-23, v2.14.0 still the newest release on GitHub and PyPI, CodeRabbit's guide still pinning v2.13.7, and the single 49-point Hacker News thread holding.
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live and all claims held (the README's 71-pattern count and its ten-version OpenCode fail-closed list, the hosted guide still carrying no count, v2.14.0 still the newest release on GitHub and PyPI, CodeRabbit's guide still pinning v2.13.7, the single 49-point Hacker News thread); main unchanged since 2026-12-18 with nothing unreleased past the seven recorded commits, open issues and pull requests at 388 (194 issues by the search API) with forks at 2,852 as of 2026-12-28; no claims moved.
- 2026-12-30 - Volatile refresh on the pushed signal: main's last commit moved to 2026-12-29 (the README paper badge linking arXiv 2612.38115, PR #1556) after the 2026-12-28 merge batch (three untimed post-match checks matched in linear time, PR #1550; marketplace-plugin hook reading without a plugin.json, PR #1549; a projection-limit reason expected for truncated archive members, PR #1551; and merged doc and accuracy batches, #1293, #1400, #1273, #1316), all unreleased past v2.14.0; the badge records the scanner's first paper, the tool team's own preprint submitted 2026-12-23; open issues and pull requests at 387 (195 issues by the search API) with forks at 2,876 as of 2026-12-30.
- 2026-12-31 - Volatile refresh on the pushed signal: main's last commit moved to 2026-12-31 (two tp4 fixes merged as PR #1571, the mismatches located in the assessed helper or code block and physical source lines counted in helpers and Markdown fences, all unreleased past v2.14.0); open issues and pull requests at 402 (202 issues by the search API) with forks at 2,890 as of 2026-12-31.

- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install commands, the analyzer and provider enumerations, and the CodeRabbit integration detail; the facts and the references that still ground claims are unchanged.

## See also

- [SkillMD](../skillmd/index.md) - the verification-first registry, the at-scale version of the per-scan verdict SkillSpector computes
- [skills.sh](../skills-sh/index.md) - the registry whose audit columns aggregate scanner output, the market SkillSpector's verdicts feed
- [SkillOpt](../skillopt/index.md) - the other tool that operates on skill artifacts as inputs, training rather than grading
- [Anthropic Agent Skills](../anthropic-agent-skills/index.md) - the vendor framing of skills as untrusted inputs that motivates pre-install scanning
- [Agent Skills open standard](../agent-skills-open-standard/index.md) - the format whose six fields carry none of the security posture this scanner checks
- [SkillEvaluator](../../evaluation-review/skillevaluator/index.md) - NVIDIA's output-quality evaluator for skills, the quality-side question beside this scanner's security verdict
- [CodeRabbit](../../code-review/coderabbit/index.md) - the review bot whose pull request reviews run this scanner by default on changed skill and MCP config files

## References

- https://api.github.com/repos/NVIDIA/SkillSpector - Apache-2.0, created 2026-03-21, main's last commit 2026-12-31 (the tp4 fixes, PR #1571), 402 open issues and pull requests by open_issues_count with 202 issues by the search API as of 2026-12-31
- https://raw.githubusercontent.com/NVIDIA/SkillSpector/main/README.md - the 71-pattern taxonomy, two-stage pipeline, MCP mode, install paths, risk scoring, and the 31,132-skill research numbers (the OpenCode provider listing ten verified releases)
- https://docs.nvidia.com/skills/scanning-agent-skills - the hosted guide (its 2026-12-18 revision no longer counts patterns, deferring to the README's taxonomy), the triage policy, and the SkillEvaluator security-tier framing
- https://api.github.com/repos/NVIDIA/SkillSpector/releases/latest - v2.14.0 published 2026-12-15T18:20Z, the newest release, a consolidation release bringing the 2.13 maintenance fixes onto the current scanner line
- https://pypi.org/pypi/skillspector/json - the PyPI package: 2.14.0, uploaded 2026-12-15T18:24Z, requires_python 3.12 through 3.15, project URLs pointing at NVIDIA/SkillSpector
- https://www.coderabbit.ai/changelog - the SkillSpector entry under Tools dated 2026-06-11: CodeRabbit runs NVIDIA's SkillSpector during pull request reviews on changed SKILL.md, mcp.json, mcp-config.json, claude_desktop_config.json, .cursorrules, and codex.yaml files, enabled by default with reviews.tools.skillspector.enabled: false as the opt-out
- https://docs.coderabbit.ai/tools/skillspector - CodeRabbit's per-tool guide: reviews run SkillSpector v2.13.7 inside the sandbox with LLM analysis disabled (static analysis, no LLM or network calls), the same rules in Chill and Assertive modes, skipped when no changed file matches or a candidate path is absolute or contains `..`, `|`, a newline, or a null byte
