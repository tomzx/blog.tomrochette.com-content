---
title: CC Safety Net
created: 2026-10-07
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, control-planes, policy-enforcement, guardrails, security, open-source, llm=glm-5.4, llm=deepseek-v4.1-flash]
readability: 3
audience_notes: >
  Engineers who run AI coding agents on their own machine and want destructive commands and secret reads blocked before they execute.
  Assumes you know what a PreToolUse hook is and the difference between a policy gate and a sandbox.
---

CC Safety Net (Coding CLI Safety Net) is an MIT pre-execution guard that parses each command or file access an AI coding agent is about to make and blocks destructive git and filesystem operations plus secret-file reads before the tool call runs.

**Its design point is parse-then-decide: it reads what a command would actually do, so wrapping it or reordering flags does not sneak past, and it fails open on its own breakage (a broken config never blocks anything), the opposite trade from the sandboxes it explicitly says it is not.**

## What it is

A TypeScript CLI installed with `npx cc-safety-net install` into the hook surface of eighteen coding-agent CLIs, including Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot CLI, OpenCode, OpenClaw, Hermes Agent, Kimi Code, Pi, DeepSeek Harness, Amp Code, Antigravity CLI, Devin CLI, Factory Droid, Grok Build, VS Code, and Qwen Code, on Windows, macOS, and Linux.
Blocked by default are destructive commands (`git reset --hard`, `git push --force`, `rm -rf` on dangerous targets, including inside `bash -c` or `python -c`) and secret access (SSH keys, `.env` files, `~/.aws`, coding-CLI credentials) from both the shell and the agent's file tools.
Policy is tuned through a GUI (`npx cc-safety-net gui`) across Standard, Strict, and Paranoid presets, extended through official rulebooks (Terraform, AWS, gcloud, Azure) or your own JSON, and shared by committing the `.cc-safety-net/` directory so clones and cloud sessions inherit the same rules; a `checkCommand` library API embeds the engine in other tools.
It states plainly that it is not a sandbox: it contains no processes, sets no filesystem permissions, and watches no network egress.
MIT, single-repo open source, with full documentation at ccsafetynet.com.

## Status

**Active.**
Pushed 2027-01-01, with the default branch's newest commit the sponsor removal chore.
8 open issues and 1 open pull request as of 2027-01-01 by the search API.
Latest release v2.13.0, published 2026-12-31.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=kenryu42/cc-safety-net&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=kenryu42/cc-safety-net&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=kenryu42/cc-safety-net&type=date&legend=top-left" />
</picture>

## Strengths

- Command parsing rather than pattern matching: reordering flags or hiding the payload in `bash -c` or `python -c` does not evade the check.
- Eighteen harness surfaces behind one install command, with policy distributable through the repo itself, which fits how teams already sync tool config.
- The GUI preset ladder (Standard, Strict, Paranoid) and rulebook packs make the policy approachable without reading YAML.
- The fail-open stance is stated up front, which is more candor than most guards offer about their own failure mode.

## Cautions

- It decides before execution and contains nothing after, so it complements rather than replaces an isolation boundary, and the README says so itself.
- Fail-open cuts both ways: a crashed or bypassed guard stops protecting silently, which is the wrong default for a threat model where the agent is adversarial rather than merely error-prone; since v2.10.0 the allow-on-check-failure posture is the explicit default across every hook and plugin, with `CC_SAFETY_NET_BLOCK_ON_HOOK_FAILURE=1` the opt back into blocking.
- Zero Hacker News footprint and no independent audit; the claims about parsing resistance are the project's own.
- The npm path has its own wrinkle the README warns about: a bare `cc-safety-net` spec can resolve a stale copy from the npx cache, so the `@latest` qualifier matters.

## Pricing

Free and open source under MIT, no paid tiers or hosted offering found as of 2026-10-07.

## Compared to

- [Veto](../veto/index.md): the same enforcement point (before the tool handler runs) with a different scope and audit depth, since Veto adds an allow/warn/require-approval ladder, approval routing, and offline-verifiable receipts for money-and-data actions, while CC Safety Net guards a workstation's git and secrets with none of that machinery.
- [OpenAPPA](../openappa/index.md): information-flow policy over what an agent reads, in-process or as a sidecar; CC Safety Net is a command-surface hook with secret-path denial, not a labeling engine.
- [Microsoft Agent Governance Toolkit](../microsoft-agent-governance-toolkit/index.md): the heavier multi-language program with policy engines, identity, and compliance; choose it for org-scale governance, CC Safety Net for a same-hour personal guardrail.

## Bottom line

**Recommended for developers who want destructive-command and secret-access guardrails across many agent CLIs on their own machine, installed in one command, accepting that the guard is a hook and not a boundary.**
Not for org-scale governance, audited enforcement, or anything where a silently crashed guard is unacceptable.

## Changes

- 2026-10-07 - Created from the daily-refresh entrant resolution, profiling the parse-then-decide pre-execution guard and its zero-HN footprint.
- 2026-10-10 - Recorded the npm train at 2.6.7 (published 2026-10-10) and the open-issue count falling from 9 to 1; scale refreshed (1,582 stars, pushed 2026-10-10).
- 2026-10-11 - npm train moved to 2.6.8 (published 2026-10-11); scale refreshed (1,583 stars, pushed 2026-10-11).
- 2026-10-13 - npm train moved to 2.6.10 (published 2026-10-12); scale refreshed (1,606 stars, pushed 2026-10-13).
- 2026-10-16 - npm train moved to 2.6.12 (published 2026-10-15).
- 2026-10-17 - npm train moved to 2.6.13 (published 2026-10-17).
- 2026-10-18 - npm train moved to 2.6.14 (published 2026-10-18).
- 2026-10-19 - npm train moved to 2.6.15 (published 2026-10-19).
- 2026-10-23 - npm train moved to 2.6.18 (published 2026-10-23), after 2.6.16 (2026-10-19) and 2.6.17 (2026-10-22).
- 2026-10-25 - npm train moved to 2.6.19 (published 2026-10-24), closing a gap that let recursive deletes of the root or home directory written as Python, Perl, Node, or Ruby interpreter code through unchecked.
- 2026-10-25 - Corrected the star-history chart fallback markup (the img fallback carried the dark-theme parameter; it now points at the default chart).
- 2026-10-26 - Corrected the star-history chart light-source markup (the light source carried the dark-theme parameter; it now points at the default chart, matching the fallback fix of 2026-10-25).
- 2026-10-28 - npm train moved to 2.7.0 (published 2026-10-27, release v2.7.0): cloud-metadata credential reads, remote data uploads, and `unshare` user-namespace root escalations now blocked, commands that run a shell script from disk get the script analyzed, and the minimum Node.js version rose to 22, a breaking change for Node 18 and 20.
- 2026-11-01 - npm train moved to 2.7.1 (published 2026-10-30, release v2.7.1): remotely fetched programs handed to an interpreter or PowerShell (`curl | python3`, `irm | iex`, `curl -o` then `bash`) now stop as unverifiable shell execution sources, and a host tool's working-directory argument can no longer move the boundary the recursive-delete rules protect.
- 2026-11-05 - npm train moved to 2.7.2 (published 2026-11-02) then 2.7.3 (published 2026-11-04): 2.7.2 extends secret protection behind `env`, `sudo`, and `command` wrapper options and fixes an `allow_paths` entry ignored for a sensitive file named in an environment assignment, and 2.7.3 moves remote `curl`/`wget` uploads from the default Standard level to Strict and Paranoid only while recursive deletes with a variable or wildcard target from the home directory now block at Standard.
- 2026-11-07 - npm train moved to 2.7.4 (published 2026-11-06): PowerShell here-strings with CR line breaks and expansions now parse instead of passing through, and the counters refreshed (pushed 2026-11-06).
- 2026-11-08 - npm train moved to 2.7.5 (published 2026-11-08, release v2.7.5): shell tools that run their commands on another machine (an adb-shell or ssh-backed plugin tool) can be declared with `--no-cwd-arg` or `cwd: false`, so their commands are analyzed instead of passing unchecked.
- 2026-11-11 - npm train moved through 2.7.6 (2026-11-08, user and project policy files readable and writable again on Windows across affected Node.js versions), 2.7.7 and 2.7.8 (2026-11-09, standard mode stopped treating an `ssh`, `scp`, or `sftp -i` identity file as a secret read), and 2.7.9 (2026-11-10, Windows backslash paths and colon-attached PowerShell parameters such as `Get-Content -Path:C:\\proj\\.env` now parse, closing unblocked secret reads), to 2.7.10 (2026-11-11, a `.startswith(".env")` literal counts as data instead of secret access, a false-positive fix); the counters refreshed (3 open issues, pushed 2026-11-11).
- 2026-11-13 - npm train moved to 2.7.11 (2026-11-11, a quoted heredoc passed to a data sink is no longer scanned as shell text when a wrapper or environment assignment precedes the sink, with `CC_SAFETY_NET_PROJECT_TIGHTEN_ONLY` now honoring only wrappers declared in the user's own policy) and 2.7.12 (2026-11-12, PowerShell recursive `Remove-Item` deletes outside the working directory are now judged on `-Recurse` alone instead of requiring `-Force` alongside it); the counters refreshed (5 open issues, pushed 2026-11-12).
- 2026-11-15 - npm train moved to 2.7.13 (published 2026-11-14, release v2.7.13): local PowerShell `.ps1` and `.psm1` scripts are now read and analyzed before they run, `docker compose config` counts as a read of the project `.env`, heredoc bodies handed to data sinks parse as text instead of commands, PowerShell `-OutFile` downloads are tracked so a downloaded script cannot dodge its later dot-source, a glued PowerShell assignment parses like the spaced form, and a Windows fix unblocks `.cmd` launchers whose path contains a space; the security entry fixes sensitive-path checks being suppressed for a whole command line when an unquoted heredoc body contained an apostrophe; the counters refreshed (2 open issues and pull requests, pushed 2026-11-15 with the default branch's latest commit docs-only).
- 2026-11-18 - npm train moved to 2.7.14 (published 2026-11-16) and 2.7.15 (published 2026-11-17): 2.7.14 closes a Paranoid-level gap where a recursive `rm` piped through `xargs` (`find . -name node_modules | xargs rm -r`) was allowed, now blocked as `xargs.rm-recursive-force-dynamic` with Standard and Strict unchanged, and 2.7.15 adds a container carve-out under which `docker`, `podman`, and `nerdctl` runs whose every mount is read-only and that carry no privileged, PID, user-namespace, device, socket, or capability flags count as isolated for local-file deletion rules, so `docker run --rm -w /tmp/app alpine sh -c 'rm -rf .git'` now runs while `git.push-*`, network, and interpreter rules still block inside the payload; the counters refreshed (3 open issues and pull requests, pushed 2026-11-18 with the default branch's latest commit security-policy docs).
- 2026-11-20 - npm train moved through 2.8.0 (published 2026-11-19, release v2.8.0: user policy can replace what the agent is told when a built-in rule blocks, a required `reason` plus an optional closing `intent` per rule id at user scope only, with an inline block-message editor and live preview in the policy GUI) to 2.8.1 (published 2026-11-20, release v2.8.1: version 2 rulebooks can declare `options_with_values` so a value-taking option before the subcommand still matches, and rulebook fixtures verify through the same analyzer the hook runs); the counters refreshed (3 open issues and pull requests, pushed 2026-11-20).
- 2026-11-22 - Counters refreshed (5 open issues and pull requests); no npm release past 2.8.1 with the default branch on 2026-11-20 and the 2026-11-22 repository push a side branch.
- 2026-11-25 - Rotation re-verification: every cited URL re-fetched and live (the README, the repo and releases APIs, the docs site, the npm registry, and the zero-thread HN check); the npm train moved to 2.8.2 (2026-11-22, source installs no longer abort without lefthook or outside a Git work tree) and 2.8.3 (2026-11-23, Linux path resolution stops at the kernel's 40-symlink limit so a self-referential symlink no longer hangs the guard); the counters refreshed (3 open issues and pull requests, default branch 2026-11-23).
- 2026-12-03 - No release past v2.9.0 with npm in step at 2.9.0 (published 2026-11-28); the default branch's newest commits (2026-11-29 to 2026-12-01) are README changes leading the Quick start with the agent install prompt and adding sponsor lines, with the 2026-12-03 repository push landing off main; the stale npm figure in What it is moved from 2.8.3 to 2.9.0, and the counters refreshed (5 open issues and pull requests as of 2026-12-03).
- 2026-12-07 - No release past v2.9.1 and the default branch unchanged since the 2026-12-03 release commit; the repository pushed 2026-12-07 off it, and the open counters moved to 12 issues and pull requests, 9 of them issues.
- 2026-12-10 - Release train moved to v2.9.3 (2026-12-10) with npm in step: the gate's wildcard and tilde evasion gaps closed (wildcard operands judged like their literal spellings, quoted home-path deletes blocked) beside three false-block fixes; the counters refreshed (4 open issues, no open pull requests).
- 2026-12-17 - Release train moved to v2.10.0 (2026-12-17) with npm in step: a new PreSkillShellCommand hook event guards the shell commands a Claude Code skill or slash command injects while loading (Claude Code 2.1.332 or later, unverifiable commands denied on the event), and hook and plugin failures now allow the tool call with a stderr notice instead of blocking, with `CC_SAFETY_NET_BLOCK_ON_HOOK_FAILURE=1` restoring the block, recorded under Cautions; this run's full rotation re-verification re-fetched every cited URL, all live (the README's sixteen-host install table unchanged, the docs site, the npm registry, and the zero-thread HN search); the counters refreshed (7 open issues, no open pull requests).
- 2026-12-23 - Full rotation re-verification: every cited URL re-fetched, live or answering their documented walls (the unauthenticated GitHub API 403, the state read through `gh`), with the README's mechanism claims and supported-CLI table re-read unchanged, the docs site serving, and the zero-thread HN search re-confirmed; the default branch moved to the 2026-12-23 plugin-tree git-metadata reason fix (#463), the npm figure refreshed to 2.10.3 (last published 2026-12-22), and the counters refreshed by type (9 open issues, no open pull requests as of 2026-12-23); no drift.
- 2026-12-25 - The npm train's v2.11.0 and v2.11.1 (both 2026-12-24) restored the blocking this note's core claim rests on: marketplace plugin installs had allowed destructive commands such as `rm -rf .git` since 2.10.0, a fail-open window of about three weeks, and a destructive `git` option reaching a command through a shell function argument was allowed at every safety level until 2.11.1 closed it; both holes were self-found and self-closed within days, consistent with the caution that the security claims have no public adversarial review.
- 2026-12-26 - The release train moved to v2.12.0 (2026-12-26, npm in step at 2.12.0): Qwen Code joined the supported hosts, with the managed PreToolUse hook registered through `install --qwen-code` so destructive commands and secret access block in Qwen Code sessions; counters unchanged (7 open issues, no open pull requests).
- 2026-12-27 - Volatile refresh: the train moved through v2.12.1 (2026-12-26, the Hermes Agent integration working on native Windows without manual configuration) to v2.12.2 (2026-12-27, the tool packaged in the Agent Plugins format so it installs as a GitHub Copilot CLI plugin, existing plugin installs unchanged) with npm in step at 2.12.2; the What-it-is and Strengths host counts aligned to eighteen, naming the VS Code (v2.11.0) and Qwen Code (v2.12.0) additions the earlier bullets recorded; the counters refreshed by type (8 open issues, 1 open pull request as of 2026-12-27).
- 2026-12-28 - Volatile refresh: v2.12.3 (2026-12-27) let a declared command tool name the argument that carries its shell command (a `command` key on `command_tools` entries, `--command-arg` on rule tool add), closing the window where such a tool passed through unanalyzed, with v2.12.4 (a strict-safety apostrophe false positive fixed) and v2.12.5 (an install verification pointer and GUI documentation links) beside it and npm in step at 2.12.5; counters refreshed by type (7 open issues, no open pull requests as of 2026-12-28).
- 2026-12-29 - The release train moved through v2.12.6 (2026-12-28, the unclosed-quote hang fix returning decisions in about 30 ms) and v2.12.7 (2026-12-28, DeepSeek Harness execution-host bash calls analyzed in the host's named directory instead of the empty local workspace, closing the false denials) with npm in step at 2.12.7; the npm line's stale 2.12.2 figure corrected to the registry read; the counters holding (7 open issues, no open pull requests).
- 2027-01-01 - The release train moved to v2.13.0 (2026-12-31), closing the gate gap where a tool declared in `command_tools` could run a script through `script_path` without analysis (a governance-surface change: a script_path call with no command is now analyzed as `bash <script_path>` in the call's working directory) beside the Pi extension's read-only message declaration; the counters refreshed by type (8 open issues, 1 open pull request as of 2027-01-01) with npm in step at 2.13.0.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and fork figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.

## See also

- [Control Planes Feature Matrix](../control-planes-feature-matrix/index.md) - the category comparison this note joins
- [Veto](../veto/index.md) - the same enforcement point with approval workflow and receipts
- [OpenAPPA](../openappa/index.md) - the information-flow alternative over what agents read
- [Sandboxing Feature Matrix](../../sandboxing/sandboxing-feature-matrix/index.md) - the boundaries this guard explicitly is not

## References

- https://github.com/kenryu42/cc-safety-net - repository: mechanism, supported CLIs, features, license
- https://raw.githubusercontent.com/kenryu42/cc-safety-net/main/README.md - the README whose mechanism and feature claims this note traces to
- https://ccsafetynet.com/docs - the documentation site (a client-rendered shell to fetchers, so linked rather than quoted)
- https://api.github.com/repos/kenryu42/cc-safety-net - repository API: creation and push dates, read through 2027-01-01, and the open issue and pull request counts
- https://registry.npmjs.org/cc-safety-net - the npm package, most recently 2.13.0
- https://hn.algolia.com/api/v1/search?query=%22cc-safety-net%22&tags=story - the zero-thread footprint check as of 2026-10-07
