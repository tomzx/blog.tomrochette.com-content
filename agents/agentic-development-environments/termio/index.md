---
title: termio
created: 2026-11-01
updated: 2027-01-02
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, agentic-development-environments, llm=glm-5.4, terminal, tmux-alternative, ssh]
readability: 3
audience_notes: >
  macOS engineers who live in the terminal, run several coding CLIs, and want session state and attention routing without learning tmux.
  Assumes you know what Claude Code or Codex sessions look like.
---

termio is a terminal-first agentic development environment: a native macOS terminal built so coding agents run where they already live, and the app tells you which one needs you.

**The bet is that when agents write most of the code, the environment's job is session state and attention routing, and it should stay a terminal rather than become a dashboard.**

## What it is

A free macOS terminal app by the termio-sh org that gives coding-agent sessions state and attention routing: every session reports working, idle, or needs-you, and its shells live in a background daemon, so closing the app or the laptop only detaches and the session is intact when you return.
It detects about a dozen agent CLIs, including Claude Code, Codex, and OpenCode, runs sessions remotely over SSH so a dropped connection never kills work, and pairs with an iPhone companion.
Free and open source under MIT.

## Status

**Active.**
Pushed 2026-12-28 (GitHub API), with 37 open issues and pull requests as of 2026-11-01.
Latest release v0.85.0, published 2026-12-12.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=termio-sh/termio&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=termio-sh/termio&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=termio-sh/termio&type=date&legend=top-left" />
</picture>

## Strengths

- **Daemon-backed session persistence is the differentiator: the tmux benefit (detach, survive, reattach) without requiring you to learn tmux.**
- Hooks-first integration means no wrapper forks around the CLIs; the agents stay stock and termio reads their own state signals.
- The SSH remote mode is designed correctly: the session lives on the box, so connection drops never kill work.

## Cautions

- macOS only today, with no Windows or Linux desktop story; Linux appears only as a remote daemon host.
- Zero independent coverage as of 2026-11-01; adoption evidence is the star count and the release cadence.
- A 100-release pre-1.0 train in five months promises churn.

## Pricing

Free, no account, MIT licensed.
No paid tier found as of 2026-11-01.

## Compared to

- [tuios](../../orchestration/tuios/index.md): the Go terminal window manager with per-pane agent state and worktree fan-out; termio is the macOS-native, daemon-backed counterpart with a phone companion.
- [herdr](../../orchestration/herdr/index.md): the Rust daemon multiplexer restoring layouts for 18 CLIs; termio trades breadth for a polished native Mac shell.
- [cmux](../../orchestration/cmux/index.md): Manaflow's Ghostty-based macOS terminal; termio adds the SSH remote mode and the needs-you routing.

## Bottom line

**Recommended for macOS engineers who want tmux's session durability and agent attention routing without tmux's learning curve.**
Not for Windows or Linux desktop users, and not for anyone needing diff review surfaces, which it leaves to the CLIs.

## Changes

- 2026-11-01 - Created.
- 2026-11-07 - Re-verified in rotation: every cited URL re-fetched live (repository API, README, releases, Homebrew cask, download server, HN search); no factual drift, still quiet since the 2026-11-02 push, HN still returns nothing.
- 2026-11-15 - Volatile refresh: Recorded v0.74.0 (2026-11-15) as the latest release, the push date refreshed to 2026-11-15.
- 2026-11-17 - Recorded v0.75.0 (2026-11-16, panes opening as cards) as the latest release, the push date refreshed to 2026-11-17.
- 2026-11-19 - Volatile refresh: recorded v0.76.0 (2026-11-18, Excalidraw previews, Settings rebuilt around theme tiles) and v0.77.0 (2026-11-19, diffs drawn with the @pierre/diffs renderer), the push date refreshed to 2026-11-19.
- 2026-11-24 - Re-verified in rotation: every cited URL re-fetched live (repo API, README, releases, the Homebrew cask, the download endpoint, the HN search); v0.77.0 still the newest release and the cask now at 0.77.0, the daemon and remote-ADE claims as recorded, the HN footprint still zero hits, main's newest commits landing chores on 2026-11-19.
- 2026-12-07 - Volatile refresh: recorded termio advancing to v0.78.0 (2026-12-07, macOS download, landing-site lint and format changes).
- 2026-12-09 - Volatile refresh: recorded the release line advancing to v0.80.0 (2026-12-08).
- 2026-12-11 - Volatile refresh: recorded the train at v0.83.1 (2026-12-11), with the Status prose brought level with the matrix cell it had run behind.
- 2026-12-12 - Volatile refresh: recorded the train at v0.84.0 (2026-12-11).
- 2026-12-13 - Volatile refresh: recorded the train at v0.85.0 (2026-12-12, the file editor keeping its own character spacing).
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); the repository pushed 2026-12-23 with main's head commit 2026-12-19 and v0.85.0 (2026-12-12) still the latest release.
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched and live (the api.github.com citations re-read through `gh api` behind the shared unauthenticated limit); the repository pushed 2026-12-28 with main's head commit 2026-12-19 (side branches) and v0.85.0 (2026-12-12) still the latest release, and the Status's stale as-of release snapshots (v0.78.0, v0.80.0, v0.84.0) folded into the head line, the Changes bullets keeping the train record.
- 2027-01-02 - Reduced the Status section to the activity verdict, the issue and PR evidence, and the last release per the owner Status ruling, removing the star and download figures and the run-by-run volatile-number chains, keeping the star-history chart, and trimmed the References to match.
- 2027-01-02 - Rewrote the What-it-is section as a brief human summary per the owner ruling, dropping the install and pairing details, the file names, the CLI enumeration, and the repository-age and site notes; the facts and the references that still ground claims are unchanged.
- 2027-01-02 - Moved to the agentic development environments category on the owner's instruction; See-also links repointed and the category tag swapped.

## See also

- [tuios](../../orchestration/tuios/index.md) - the per-pane agent-state TUI sibling
- [herdr](../../orchestration/herdr/index.md) - the cross-platform daemon multiplexer contrast
- [cmux](../../orchestration/cmux/index.md) - the other macOS terminal built for agents
- [Agent Manager](../../orchestration/agent-manager/index.md) - the Go TUI with per-CLI status detection

## References

- https://api.github.com/repos/termio-sh/termio - open issues and pull requests, license, and activity as of 2026-11-01
- https://raw.githubusercontent.com/termio-sh/termio/HEAD/README.md - the termiod daemon model, hooks integration, remote ADE, and mobile companion
- https://api.github.com/repos/termio-sh/termio/releases?per_page=100 - the release train, latest v0.85.0 (2026-12-12)
- https://raw.githubusercontent.com/termio-sh/homebrew-tap/HEAD/Casks/termio.rb - the Homebrew cask install path
- https://downloads.termio.sh/termio.dmg - the macOS dmg download endpoint
- https://hn.algolia.com/api/v1/search?query=termio.sh&hitsPerPage=5 - the zero-hit Hacker News footprint as of 2026-11-01
