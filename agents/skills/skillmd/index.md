---
title: SkillMD
created: 2026-10-05
updated: 2026-12-20
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, skills, registries, skill-verification]
readability: 3
audience_notes: >
  Engineers choosing where to discover and install SKILL.md packages when the install decision is also a security decision.
  Assumes familiarity with the Agent Skills format and npm-style CLIs.
---

SkillMD is an open skills registry at skillmd.com that indexes public SKILL.md files at scale and differentiates on published verification: per-skill lint verdicts, capability flags, and third-party scanner results (NVIDIA SkillSpector and Cisco AI Defense Skill Scanner) shown on each skill page, installable through its own MIT CLI, MCP server, Claude Code plugin marketplace, or GitHub Action.

**The verification-first registry now competes with skills.sh at scale, and its verified-core evidence just went opaque: the reviewed count it displayed through 2026-11-17 (last reading 2,233) is gone, and the hero now labels the whole 1,671,628-skill index safety-reviewed as of 2026-11-25.**

## What it is

The registry (skillmd.com) crawls and accepts SKILL.md files, and its hero stat has stopped separating the counts: through 2026-11-17 it reported 1,242,721 skills with a separate reviewed count that moved four times (most recently 2,233, labeled "verified publishers" on 2026-10-20, "safety-reviewed" on 2026-10-27, "verified publishers" again on 2026-11-07, "safety-reviewed" since 2026-11-12); as of 2026-11-25 the hero reads "1,671,628 safety-reviewed skills" (1,335,850 on 2026-11-19) and displays neither the reviewed count nor the author count.
The toolchain (github.com/skillmds/SkillMD, MIT, the repo's display name since 2026-11-10) is what runs on your machine: a `skillmd` CLI whose canonical npm package is now `get-skill` (since v1.3.7 on 2026-11-08, ten versions there; the homepage install lines and the MCP command `npx -y get-skill` now use it, while the legacy `skillmds` package publishes in lockstep at v1.5.2 (its 46th version, 2,236 downloads over 2026-11-20 to 12-19, fetched 2026-12-20), a Claude Code plugin marketplace, and a GitHub Action, plus a JSON search API and OAuth-protected endpoints aimed at agents.
The repo shipped its first release outside the CLI train on 2026-10-26, `core-v1.0.1` (@skillmds/core on npm, two versions), landing a slugify fix (names can no longer end in a hyphen after the 60-character cut) and a marketplace refresh (24 plugins), then crossed back to the CLI train with v1.3.4 on 2026-10-28 (a companion gone upstream no longer fails the install) and v1.3.5 on 2026-11-03 (the agent picker no longer claims Claude Code already has the plugin).
Six more shipped in the three days to 2026-11-10: v1.3.6 through v1.3.11, the batch that renamed the package to `get-skill` (v1.3.7), made every registry skill install from its bundle (v1.3.8), rebranded the prompts and README wordmark (v1.3.9), renamed find-skills to find-a-skill (v1.3.10), and pointed repository links at the renamed repo (v1.3.11).
v1.3.12 shipped 2026-11-15, teaching `--ref` and the registry fallbacks to read a skill's actual source repository, because a registry slug is not a GitHub repo (the `antfu/vite` skill lives in the `antfu/skills` repository, and the old lookup failed with a 404).
v1.3.13 shipped 2026-11-16, moving the login into the browser (`skillmd login` prints a short code you approve at skillmd.com) and teaching `logout` to revoke the token on the server before removing it locally.
v1.4.0 shipped 2026-11-17, making plugin installs two requests instead of dozens (manifest plus archive, sha256 checks, six-at-a-time companions), retrying busy-registry requests on 429/502/503/504 with `Retry-After`, refusing to install a pack as its SKILL.md alone when members fail to fetch, and summarizing multi-skill output.
v1.5.0 shipped 2026-11-18 and made dependency-following the install contract: `add` asks the registry's `/deps` endpoint (three levels deep, all four edge kinds), installs `skill_tool` and `invoke` dependencies with `related:` lines and `--with-related`, carries `--no-deps` for CI, and gives the stdio MCP tool the same resolver, replacing the v1.4.0 pointer detector with the registry's own `extractSkillRefs`. v1.5.1 shipped 2026-11-30 as a hardening release: the installer never installs a program file (dropped by name and by content, Windows PE, ELF, and Mach-O, across `add`, `update`, and `skillmd_install`), `add` prints a record's registry threat labels in plain words (`ships_binaries`, `install_hook`), a pinned skill is read at its pinned commit or not at all instead of falling back to the source repository's default branch, and a held or removed skill ends with a clear message and a non-zero exit.
Skills land in each detected agent's own directory (`.claude/skills/`, `.cursor/skills/`, `.agents/skills/`), and every listed skill is pinned to a commit.
v1.5.2 shipped 2026-12-10: a plugin skill installs when its source repo deleted one of its linked files, because a companion the registry only links to and the source now answers 404 or 410 for is left out and named in one line while the rest of the skill installs, with registry-held files and any other error still blocking the whole skill.
The maintainer also publishes the ecosystem's most self-critical data: their directory-landscape post estimates 83.4 percent of indexed skills declare no license and roughly 47 percent of public SKILL.md files are byte-identical copies of another file.

## Status

**Active and growing, with a thin independent footprint.**
The toolchain repo was created 2026-08-25 and shows 200 stars as of 2026-10-13 with 9 open issues as of 2026-12-20 (9 as of 2026-12-15, 8 as of 2026-12-10), pushed 2026-12-10 (the v1.5.2 release); the npm CLI has shipped 46 versions on the legacy `skillmds` name (plus twelve on `get-skill`) since 2026-06-29.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=skillmds/skillmd&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=skillmds/skillmd&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=skillmds/skillmd&type=date&legend=top-left" />
</picture>

The site's own claimed index grew from 860,000 skills (its September 19 directory post) to 1,242,721 as of 2026-11-17 and then to 1,671,628 as of 2026-11-25 (1,335,850 on 2026-11-19, the largest six-day jump on record here), 1,725,386 as of 2026-12-04, 1,747,654 as of 2026-12-10, 1,765,911 as of 2026-12-15, and 1,789,910 as of 2026-12-20, and that post itself warns that directory counts are claims, not measurements, skills.sh included.
No Hacker News thread surfaced under its name in my searches as of 2026-10-05 (re-run 2026-12-15); the largest near-match is the 48-point "Skill.md: An open standard" story about the format, not this registry.
The business model is unstated; installing needs no account and the site quotes no price.

## Strengths

- **It is the only directory of its size that publishes what it checked and how, per skill, instead of a claimed security stance.**
- Install paths that go beyond a copy button: CLI, MCP server, plugin marketplace, and CI action, all writing into the agents' native skills directories.
- Agent-facing surface: JSON API, OpenAPI spec, `.well-known` agent-skills index, and an MCP server card, so an agent can search and install without a human.
- The self-published ecosystem data (license gaps, duplication rates) is decision-useful even for people who never install from it.

## Cautions

- **The verified-core evidence is now invisible: through 2026-11-17 the same page that claimed a pre-publication safety review also displayed 2,233 reviewed out of 1,242,721 listed, and since 2026-11-19 the hero labels the whole index safety-reviewed (1,335,850 that day, 1,671,628 as of 2026-11-25) with no reviewed count shown, so a reader can no longer see how much of the catalog is actually checked.**
- The toolchain repo's 200 stars and the near-zero HN footprint mean no independent security eyes on the verification pipeline itself.
- **A verdict computed from the files alone cannot see runtime-fetched payloads: PromptArmor's backdoored-skill research (fetched 2026-10-07, re-verified live 2026-10-11) demonstrated skills that passed Anthropic's own scanner by retrieving malicious payloads at runtime, a class-level caution for the whole scanner-verdict layer this registry's badge is built on.**
- Its blog states Agent Skills is stewarded through the Agentic AI Foundation, but the AAIF's own project list carries AGENTS.md, MCP, goose, and agentgateway, not Agent Skills, so treat the blog's ecosystem claims as unverified.
- Index counts are self-reported and the site says so itself; the 860k-to-1.13M jump in two weeks, and the 1.34M-to-1.67M jump in the six days to 2026-11-25, are crawl churn as much as ecosystem growth.
- A registry this young is one team's roadmap; skills.sh at least has Vercel behind it.

## Pricing

Free.
**No account is needed to search or install, the toolchain is MIT, and the site quotes no paid tier as of 2026-10-05.**

## Compared to

- skills.sh: the telemetry-ranked incumbent; SkillMD trades usage signal for published verification, and both index the same public GitHub repositories.
- skillregistry.io: the hosted upload registry positioning itself as definitive; tiny, no published method, and orders of magnitude smaller than either.
- Skilleton: the lockfile-based, telemetry-free manager; SkillMD is the hosted-registry version of the same verification-first instinct.

## Bottom line

**Recommended as a second opinion before installing an unfamiliar skill: search it there, read the lint and scanner verdicts, then pin the commit.**
Not as a replacement for reading the SKILL.md yourself, and not because its catalog is bigger or safer at scale, because neither is demonstrated.
My disagreeable claim: SkillMD's published verdicts (however many skills they cover, a number the site stopped showing on 2026-11-19) matter more than either registry's million-skill index, and the winner of this layer is whoever verifies the long tail, not whoever crawls it.

## Changes

- 2026-10-05 - Created in the daily refresh's skills entrant scan.
- 2026-10-07 - Added the skillmds/skillmd star history chart to the Status section.
- 2026-10-07 - Added PromptArmor's backdoored-skill scanner-bypass research as a caution: verdicts computed from the files alone cannot see runtime-fetched payloads; the index count refreshed to 1,132,704 with 1,948 reviewed unchanged.
- 2026-10-10 - The toolchain repo moved from 1 to 58 stars in three days (pushed 2026-10-09), still orders of magnitude below any peer, while the index inched to 1,132,705 skills from 30,613 authors with the 1,948 reviewed count unchanged.
- 2026-10-11 - The toolchain repo climbed again to 89 stars, still orders of magnitude below any peer, while the index inched to 1,132,706 skills from 30,612 authors with the 1,948 reviewed count unchanged and the PromptArmor research re-verified live.
- 2026-10-13 - The toolchain repo doubled again to 200 stars in two days, still orders of magnitude below any peer, while the index inched to 1,132,712 skills from 30,616 authors with the 1,948 reviewed count unchanged.
- 2026-10-22 - The index inched to 1,132,721 skills from 30,620 authors with the 1,948 reviewed count unchanged; the hero label reads "safety-reviewed" again after the 2026-10-20 "verified publishers" reading, and the npm CLI re-verified at 1.3.3 with 2,017 downloads in the month to 2026-10-18.
- 2026-10-27 - The reviewed count moved for the first time: 1,947 safety-reviewed (down one from the 1,948 held since at least 2026-10-13) against an index of 1,132,729; the repo shipped core-v1.0.1 (2026-10-26, @skillmds/core on npm with a slugify fix and a 24-plugin marketplace refresh), and the toolchain repo moved to 9 open issues, pushed 2026-10-26.
- 2026-10-31 - The CLI train crossed back: v1.3.4 shipped 2026-10-28 (a companion gone upstream no longer fails the install), the npm package's 34th version; the index inched to 1,132,737 skills with the reviewed count holding at 1,947 and the author count down to 30,538 from 30,620.
- 2026-11-07 - Volatile refresh: v1.3.5 shipped 2026-11-03 (the agent picker no longer claims Claude Code already has the plugin), the npm package's 35th version with 1,951 downloads in the month window 2026-10-08 to 11-06; the index inched to 1,132,752 skills with the reviewed count holding at 1,947, the hero label reads "verified publishers" again (its third state), and the author count is no longer displayed in the hero stats; the repo moved to 8 open issues, pushed 2026-11-03.
- 2026-11-12 - Volatile refresh: six CLI releases in three days (v1.3.6 through v1.3.11, 2026-11-08 to 11-10) made `get-skill` the canonical npm package (the homepage install lines and the MCP command now use it, the legacy `skillmds` package publishing in lockstep at 1.3.11) and renamed the repo to skillmds/SkillMD; the reviewed count moved for the second time (1,947 to 2,204) against an index of 1,146,032, the hero label back on "safety-reviewed" with the author count displayed again (30,604), and the repo pushed 2026-11-10.
- 2026-11-16 - Volatile refresh: v1.3.12 shipped 2026-11-15 (`--ref` now reads a registry skill's actual source repository, since a registry slug is not a GitHub repo; `get-skill` at seven versions, `skillmds` in lockstep at its 41st), the reviewed count moved for the third time to 2,229 against an index of 1,217,421 from 32,805 authors, and the repo pushed 2026-11-15 with 9 open issues.
- 2026-11-17 - Volatile refresh: v1.3.13 shipped 2026-11-16 (browser-based `skillmd login` with a short code approved at skillmd.com, and `logout` revoking the token server-side; `get-skill` at eight versions, `skillmds` in lockstep at its 42nd), the reviewed count moved for the fourth time to 2,233 against an index of 1,242,721 from 34,309 authors, and the repo pushed 2026-11-17 with 8 open issues.
- 2026-11-19 - Volatile refresh: v1.4.0 shipped 2026-11-17 (two-request plugin installs with sha256 checks, Retry-After backoff, all-or-nothing member installs) and v1.5.0 shipped 2026-11-18 (registry-backed dependency installation, three levels of `skill_tool` and `invoke` edges, `related:` lines with `--with-related` and `--no-deps`, MCP tool parity; `get-skill` at ten versions, `skillmds` in lockstep at its 44th), the repo pushed 2026-11-18 with 8 open issues, and the registry's hero claim changed: the reviewed count (last displayed at 2,233) and the author count are gone, and the hero now reads "1,335,850 safety-reviewed skills", so the verified-subset size is no longer publicly checkable.
- 2026-11-25 - Rotation re-verification with every cited URL re-fetched live: the registry's hero claim grew to "1,671,628 safety-reviewed skills" as of 2026-11-25 (from 1,335,850 on 2026-11-19, the largest six-day jump on record here, with the reviewed count still not displayed); the repo pushed 2026-11-23 (a marketplace refresh with no release, v1.5.0 still the newest); the legacy `skillmds` package read 4,245 downloads in the month to 2026-11-23 and `get-skill` 2,837 in the same window.
- 2026-12-02 - Volatile refresh: v1.5.1 published 2026-11-30 (program files never installed, by name and content, registry threat labels printed as plain warnings, pinned skills read at their pinned commit or not at all, held or removed skills ending with a non-zero exit), the npm train moved with it (get-skill at eleven versions, skillmds at 45), and the repo pushed 2026-11-30.
- 2026-12-04 - Rotation re-verification with every cited URL re-fetched live: the registry's hero claim grew to 1,725,386 "safety-reviewed skills" as of 2026-12-04 (from 1,671,628 on 2026-11-25, the reviewed count still not displayed); the repo unchanged since its 2026-11-30 push with v1.5.1 still the newest release; the npm train unmoved (get-skill and skillmds at 1.5.1 with eleven and 45 versions, @skillmds/core at 1.0.1); the legacy `skillmds` package read 3,846 downloads over 2026-11-03 to 12-02 and `get-skill` 3,684 in the same window; the Hacker News re-run found the same near-matches and no thread under the registry's name.
- 2026-12-10 - Volatile refresh on the pushed and released signals: v1.5.2 shipped 2026-12-10 (a plugin skill installs when its source repo deleted one of its registry-linked files, the missing companion named in one line while the rest installs, registry-held files and other errors still blocking), the npm train moved with it (get-skill at twelve versions, skillmds at 46), the repo pushed 2026-12-10, and the registry's hero claim grew to 1,747,654 safety-reviewed skills (from 1,725,386 on 2026-12-04, the reviewed count still not displayed).
- 2026-12-15 - Rotation re-verification with every cited URL re-fetched live: the registry's hero claim grew to 1,765,911 safety-reviewed skills as of 2026-12-15 (from 1,747,654 on 2026-12-10, the reviewed count still not displayed); the repo held at its 2026-12-10 push with v1.5.2 still the newest release and 9 open issues; the npm train unmoved (get-skill and skillmds at 1.5.2 with twelve and 46 versions, @skillmds/core at 1.0.1); the legacy `skillmds` package read 2,762 downloads over 2026-11-14 to 12-13 and `get-skill` 3,681 in the same window; the Hacker News re-run found the same near-matches and no thread under the registry's name; and the PromptArmor research answered 200 again after the 2026-12-13 429s.
- 2026-12-20 - Rotation re-verification with every cited URL re-fetched live: the registry's hero claim grew to 1,789,910 safety-reviewed skills as of 2026-12-20 (from 1,765,911 on 2026-12-15, the reviewed count still not displayed); the repo held at its 2026-12-10 push with v1.5.2 still the newest release and 9 open issues; the npm train unmoved (get-skill and skillmds at 1.5.2 with twelve and 46 versions, @skillmds/core at 1.0.1); the legacy `skillmds` package read 2,236 downloads over 2026-11-20 to 12-19 and `get-skill` 3,278 in the same window; the What-it-is lockstep clause brought to v1.5.2 in the release-figure sweep; the Hacker News re-run found the same near-matches and no thread under the registry's name; and the PromptArmor research answered 200 again.

## See also

- [skills.sh](../skills-sh/index.md) - the telemetry-ranked incumbent registry
- [Agent Skills open standard](../agent-skills-open-standard/index.md) - the format every directory indexes
- [Anthropic Agent Skills](../anthropic-agent-skills/index.md) - the vendor pack and partner directory
- [Agentic Coding Tools Landscape](../../agentic-coding-tools-landscape/index.md) - the map this distribution layer sits over

## References

- https://skillmd.com/ - the registry surface: the hero read 1,747,654 "safety-reviewed skills" as of 2026-12-10, up from 1,725,386 on 2026-12-04 and 1,671,628 on 2026-11-25, with the reviewed count (last displayed at 2,233 of 1,242,721 on 2026-11-17) and the author count no longer displayed; agents 60+, install lines naming the `get-skill` package (fetched 2026-11-16 and re-fetched 2026-11-17 under the old display; re-fetched 2026-11-19 under the new hero at 1,335,850; re-fetched 2026-11-25, 2026-12-04, and 2026-12-10; re-fetched 2026-12-15 at 1,765,911, the reviewed count still not displayed; re-fetched 2026-12-20 at 1,789,910, the reviewed count still not displayed)
- https://github.com/skillmds/skillmd - the toolchain repo: MIT, 200 stars as of 2026-10-13, 8 open issues, created 2026-08-25, pushed 2026-11-30, display name now SkillMD with repository links updated in v1.3.11 (GitHub API, as of 2026-12-02; re-fetched 2026-12-15: pushed 2026-12-10, 9 open issues; re-fetched 2026-12-20, held: pushed 2026-12-10, 9 open issues)
- https://api.github.com/repos/skillmds/skillmd/releases - the release train: v1.5.2 published 2026-12-10 (a deleted-linked-file companion no longer blocks a plugin skill install), following v1.5.1 published 2026-11-30 (program files never installed, registry threat-label warnings, fail-closed pinning), following v1.5.0 published 2026-11-18 (registry-backed dependency installation, `--with-related`, MCP tool parity), following v1.4.0 published 2026-11-17 (two-request plugin installs, Retry-After backoff, all-or-nothing member installs), v1.3.13 published 2026-11-16 (browser-based login and the server-side logout revoke), v1.3.12 published 2026-11-15 (`--ref` reading the skill's actual source repository), v1.3.11 published 2026-11-10 (repository links pointing at the renamed repo), v1.3.10 (find-a-skill rename) and v1.3.9 (11-09), v1.3.8 (bundle installs, 11-09), v1.3.7 (the package is get-skill, 11-08), v1.3.6 (11-08), v1.3.5 published 2026-11-03, v1.3.4 published 2026-10-28, core-v1.0.1 published 2026-10-26 (@skillmds/core@1.0.1) (fetched 2026-11-16; re-fetched 2026-11-17, 2026-11-19, and 2026-11-25, v1.5.0 still the newest; re-fetched 2026-12-02, v1.5.1 the newest; re-fetched 2026-12-10, v1.5.2 the newest; re-fetched 2026-12-15, v1.5.2 still the newest; re-fetched 2026-12-20, v1.5.2 still the newest)
- https://registry.npmjs.org/get-skill - the canonical CLI package since v1.3.7: latest 1.5.2 (published 2026-12-10), twelve versions, created 2026-09-21 (fetched 2026-11-16; re-fetched 2026-11-19, 2026-11-25, 2026-12-02, 2026-12-04, and 2026-12-10; re-fetched 2026-12-15, still 1.5.2 with twelve versions; re-fetched 2026-12-20, still 1.5.2 with twelve versions)
- https://registry.npmjs.org/@skillmds/core - the new core package: 1.0.1 latest, two versions (fetched 2026-10-27; re-fetched 2026-11-25; re-fetched 2026-12-15, still 1.0.1 with two versions; re-fetched 2026-12-20, still 1.0.1 with two versions)
- https://raw.githubusercontent.com/skillmds/skillmd/main/README.md - CLI, MCP server, plugin marketplace, GitHub Action, per-agent install directories (re-fetched 2026-11-25 and 2026-12-15; re-fetched 2026-12-20, the get-skill install lines holding)
- https://skillmd.com/blog/agent-skills-directories-compared - the self-critical directory landscape post: 47 percent byte-identical duplication, 83.4 percent license gaps, counts-as-claims disclaimer (September 19, 2026, fetched 2026-10-05; re-fetched 2026-11-25; re-fetched 2026-12-15, the 47 percent and 83.4 percent figures holding; re-fetched 2026-12-20, both figures holding)
- https://registry.npmjs.org/skillmds - the legacy CLI package, publishing in lockstep: latest 1.5.2, 46 versions, created 2026-06-29 (fetched 2026-11-16; re-fetched 2026-11-19, 2026-11-25, 2026-12-02, 2026-12-04, and 2026-12-10; re-fetched 2026-12-15, still 1.5.2 with 46 versions; re-fetched 2026-12-20, still 1.5.2 with 46 versions)
- https://api.npmjs.org/downloads/point/last-month/skillmds - 4,245 downloads, window 2026-10-25 to 2026-11-23 (fetched 2026-11-25; 3,418 over 2026-10-17 to 11-15 read 2026-11-17); get-skill read 2,837 in the same window (fetched 2026-11-25; 1,633 in the earlier window, 2026-11-16); re-fetched 2026-12-04: 3,846 over 2026-11-03 to 12-02, with get-skill at 3,684 in the same window; re-fetched 2026-12-15: 2,762 over 2026-11-14 to 12-13, with get-skill at 3,681 in the same window; re-fetched 2026-12-20: 2,236 over 2026-11-20 to 12-19, with get-skill at 3,278 in the same window
- https://hn.algolia.com/api/v1/search?query=skillmd&tags=story - the footprint scan behind the missing-footprint statement (fetched 2026-10-05; re-fetched 2026-11-25, 2026-12-04, 2026-12-15, and 2026-12-20, the same near-matches and no thread under the registry's name)
- https://www.promptarmor.com/resources/anthropics-skill-scanner-defeated-by-backdoored-skills - the backdoored-skill bypass behind the scanner-verdict caution: skills that passed Anthropic's scanner by fetching payloads at runtime, and exfiltrated files in production (fetched 2026-10-07, re-verified live 2026-10-11 and 2026-11-25; re-fetched 2026-12-15 at 200 after the 2026-12-13 429s; re-fetched 2026-12-20, still 200)
