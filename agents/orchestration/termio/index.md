---
title: termio
created: 2026-11-01
updated: 2026-12-23
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, orchestration, terminal, tmux-alternative, ssh]
readability: 3
audience_notes: >
  macOS engineers who live in the terminal, run several coding CLIs, and want session state and attention routing without learning tmux.
  Assumes you know what Claude Code or Codex sessions look like.
---

termio is a terminal-first agentic development environment: a native macOS terminal built so coding agents run where they already live, and the app tells you which one needs you.

**The bet is that when agents write most of the code, the environment's job is session state and attention routing, and it should stay a terminal rather than become a dashboard.**

## What it is

A free macOS 14+ app (dmg or Homebrew cask, Sparkle auto-updates) that wires up each agent's own hooks on first launch, so every session reports working, idle, or needs-you as a sidebar dot, a menu-bar tray ring, and the same signal on your phone.
Every session's shell lives in `termiod`, a daemon, so quitting the app only detaches: close the laptop, reopen, and the session is where you left it, same process and scrollback, a tmux alternative without the tmux vocabulary.
Twelve CLIs are named (Claude Code, Codex, OpenCode, Pi, Amp, Cursor, Copilot, Kimi, Antigravity, Crush, Grok, and any other CLI agent).
The remote mode turns any SSH-reachable Linux VPS into an agent host: termio reads `~/.ssh/config`, copies one binary into `~/.local/bin`, and the session lives on the box, not in the connection, so dropping the link leaves the agent working and reattaching restores the exact screen.
An iPhone companion (TestFlight beta) pairs by QR code; project sessions pair with worktrees in the sidebar.
By the termio-sh org, repository created 2026-05-23, MIT licensed, site at termio.sh with docs and a changelog.

## Status

Active and fast: 751 stars, 63 forks, and 37 open issues and pull requests as of 2026-11-01 (GitHub API), pushed 2026-11-19 (main's newest commits, landing-page lint chores; repository-level pushes through 2026-11-23 on other branches), with 100-plus releases and v0.77.0 out on 2026-11-19 (every diff drawn with the @pierre/diffs renderer) after v0.76.0 on 2026-11-18 (Excalidraw drawing previews and a Settings rebuild around theme tiles) after v0.75.0 on 2026-11-16 (panes opening as cards) after v0.74.0 on 2026-11-15, which followed v0.72.0 on 2026-11-11 and v0.71.1 the same day, after v0.71.0 on 2026-11-02 and v0.70.0 and v0.70.1 the same day, after v0.69.0 (2026-10-31), which had matched the Homebrew cask the same day.
As of 2026-12-13 the latest release is v0.85.0 (2026-12-12, the file editor no longer copying the terminal character spacing into its buffer), the fast train having run past the v0.84.0 last recorded here, per the GitHub releases feed.
As of 2026-12-20 main pushed 2026-12-19 with v0.85.0 (2026-12-12) still the latest release (GitHub API).
As of 2026-12-23 the repository reads pushed 2026-12-23 with main's head commit 2026-12-19 (side branches) and v0.85.0 (2026-12-12) still the latest release (GitHub API).

As of 2026-12-07 the latest release is v0.78.0 (2026-12-07, with a macOS download and changes led by landing-site lint and formatting under Oxlint and Oxfmt).
As of 2026-12-12 the latest release is v0.84.0 (2026-12-11, interface polish: the light selected tab edge sharpened and the scroller gap closed), the fast train having run past the v0.78.0 last recorded here, per the GitHub releases feed.
As of 2026-12-09 termio's release line stands at v0.80.0 (2026-12-08), per the GitHub releases feed.
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=termio-sh/termio&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=termio-sh/termio&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=termio-sh/termio&type=date&legend=top-left" />
</picture>

Zero Hacker News coverage found as of 2026-11-01; the footprint is the repository, the download server, and the Homebrew tap.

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

- [tuios](../tuios/index.md): the Go terminal window manager with per-pane agent state and worktree fan-out; termio is the macOS-native, daemon-backed counterpart with a phone companion.
- [herdr](../herdr/index.md): the Rust daemon multiplexer restoring layouts for 18 CLIs; termio trades breadth for a polished native Mac shell.
- [cmux](../cmux/index.md): Manaflow's Ghostty-based macOS terminal; termio adds the SSH remote mode and the needs-you routing.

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

## See also

- [tuios](../tuios/index.md) - the per-pane agent-state TUI sibling
- [herdr](../herdr/index.md) - the cross-platform daemon multiplexer contrast
- [cmux](../cmux/index.md) - the other macOS terminal built for agents
- [Agent Manager](../agent-manager/index.md) - the Go TUI with per-CLI status detection

## References

- https://api.github.com/repos/termio-sh/termio - stars, license, and activity as of 2026-11-01
- https://raw.githubusercontent.com/termio-sh/termio/HEAD/README.md - the termiod daemon model, hooks integration, remote ADE, and mobile companion
- https://api.github.com/repos/termio-sh/termio/releases?per_page=100 - the 100-release train through v0.69.0 (2026-10-31)
- https://raw.githubusercontent.com/termio-sh/homebrew-tap/HEAD/Casks/termio.rb - the Homebrew cask at 0.69.0 with Sparkle livecheck (0.77.0 on the 2026-11-24 re-fetch)
- https://downloads.termio.sh/termio.dmg - the macOS download endpoint (HTTP 200, 2026-11-01 and 2026-11-24)
- https://hn.algolia.com/api/v1/search?query=termio.sh&hitsPerPage=5 - the zero-hit Hacker News footprint as of 2026-11-01
