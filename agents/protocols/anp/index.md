---
title: Agent Network Protocol (ANP)
created: 2026-10-05
updated: 2026-12-28
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, protocols, interoperability, decentralized-identity, multi-agent]
readability: 3
audience_notes: >
  Engineers tracking agent-to-agent interoperability who want to know whether the
  decentralized, open-web alternative to A2A is worth watching.
  Assumes you know what A2A and MCP are and what a DID is at a handshake level.

---

ANP (Agent Network Protocol) is an open-source protocol suite for connecting agents on the open web, built on DID-based identity, description and discovery documents, and end-to-end encrypted messaging profiles.

**ANP is the only protocol in this index betting that agent-to-agent interconnection should be decentralized and web-native rather than mediated by enterprise platforms, and after two years it has the spec depth to show for it and almost none of the adoption, and I read that mismatch as the bet's unproven state.**

## What it is

A versioned specification suite published at agent-network-protocol.com: a technical white paper, an agent description protocol, an agent discovery protocol, the DID:WBA identity method (a did:web derivative), and a nine-part messaging profile ladder (core binding, discovery, direct and group messaging, direct and group end-to-end encryption, attachments, federation, mentions), with an agent communication meta-protocol, an agent payment protocol, and a DID-based authorization protocol (v0.7, unreleased) still in draft.
Apache-2.0, driven by a community working group with bilingual English and Chinese documentation, currently at spec version 1.2 (1.0 and 1.1 archived).
Working code exists around the spec: the `anp` implementation repository, an open DID server, npm packages under the `@agent-network-protocol` scope, and an `mcp2anp` bridge that turns MCP tools into ANP-advertised services.

## Status

**Active but unanswered by the market.**
The main repository (created 2024-10-23) shows 1,448 stars (as of 2026-10-13) and 117 forks (re-read 2026-12-28) with its default branch carrying two docs commits on 2026-12-17 (initiator profile links added to the README and README.cn.md contact sections, 14:14 and 14:38 UTC, the pushed_at moving with them), its first default-branch commits since the 2026-12-10 docs commit that restored the ANP-05 VC authorization section (GitHub API, as of 2026-12-28), with the companion `anp` repo at 352 stars and the spec hub serving ANP 1.2 (re-read 2026-12-28).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=agent-network-protocol/AgentNetworkProtocol&type=date&theme=dark&legend=top-left" />
  <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=agent-network-protocol/AgentNetworkProtocol&type=date&legend=top-left" />
  <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=agent-network-protocol/AgentNetworkProtocol&type=date&legend=top-left" />
</picture>

The community footprint is the weak signal: the only Hacker News stories are 2 points (2025-08), 1 point (2025-11), and 1 point (2026-01, an HMP post the phrase search pulls in), and the only third-party comparative coverage I found is a 2026-02 survey published by the OSSA project, which scores ANP under 1 percent production use while promoting its own contract layer, so even the comparative source is self-interested.
No enterprise platform ships ANP support; adoption evidence is confined to the project's own examples, SDKs, and bridge tools.

## Strengths

- **DID-based identity is a genuinely different answer to the trust problem**: A2A verifies agent identity with signed Agent Cards inside enterprise trust, while DID:WBA wants cross-domain verification with no platform in the middle.
- The messaging profile ladder is the most complete transport-and-encryption story in the category on paper, ending in federated, end-to-end encrypted group messaging that no rival spec even attempts.
- The `mcp2anp` bridge is a pragmatic on-ramp: an MCP server's tools can be advertised as ANP services, so adoption does not require abandoning MCP.
- Versioned, archived specifications (1.0, 1.1, 1.2) show specification discipline most community protocols never reach.

## Cautions

- **Adoption is near zero, and the parts that would make it matter have not moved**: no harness, surface, or platform in this index speaks it, and its discussion footprint is three stories totaling 4 points.
- The complexity budget is large: DID resolution, namespace specifications, nine messaging profiles, and two draft protocols are a lot of machinery for a network that does not exist yet.
- The README carries a disclaimer that the project has issued no digital currency, an unusual line that hints at impersonation noise around the identity technology.
- Governance is a single community working group with no foundation and no corporate backer on the order of A2A's eight-company steering committee.

## Pricing

Free and open under Apache-2.0, with nothing to buy.
The cost is specification and implementation tracking across a broad, still-moving suite.

## Compared to

- [A2A](../a2a/index.md): the enterprise, platform-mediated counterpart; A2A has the coalition, the SDKs, and the production deployments, ANP has the decentralization. Choose A2A where platforms support it.
- [MCP](../mcp/index.md): agent-to-tool rather than agent-to-agent, and the bridge makes them compose rather than compete.
- [ACP](../acp/index.md): editor-to-agent over local stdio, a different lane entirely from open-web discovery.

## Bottom line

**Recommended for researchers and builders prototyping open-web agent discovery, where ANP is the only developed option in this index.**
Not for production engineering teams today: use A2A where your platforms already speak it and MCP for tools.
My disagreeable claim: if autonomous agents on the open web ever emerge, ANP's DID-and-discovery design is a more likely base than A2A, but the probability that they emerge on either spec is the number to discount.

## Changes

- 2026-10-05 - Created from the 2026-10-05 entrant scan (the decentralized agent-interop slot), with the thin adoption footprint recorded as the central caution.
- 2026-10-07 - Added the agent-network-protocol/AgentNetworkProtocol star history chart to the Status section.
- 2026-10-20 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec hub still serves ANP 1.2 as latest with 1.0 and 1.1 archived and the nine messaging profiles plus the meta-protocol and payment drafts unchanged, the repository and the companion org re-checked (pushed 2026-10-15, the `anp` implementation at 353 stars, `mcp2anp` dormant since 2026-01), and the footprint scan still finds the same three stories at 2, 1, and 1 points.
- 2026-10-24 - Re-verification: the release train re-confirmed v1.2 as the latest spec release (2026-09-24) with the repository pushed 2026-10-22; the spec hub hung unreachable all run (a first since this note was created), so the version was confirmed from the release train and the hub needs watching at the next pass.
- 2026-10-25 - The spec hub stayed unreachable a second consecutive run; the release train re-confirmed v1.2 (2026-09-24) as the latest spec release, and the hub watch continues.
- 2026-10-31 - The spec hub recovered after two unreachable runs and still serves ANP 1.2 with 1.0 and 1.1 archived, so the hub watch closes; the release train stays at v1.2 (2026-09-24).
- 2026-11-03 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec hub still serves ANP 1.2 with 1.0 and 1.1 archived, the footprint scan still finds the same three stories at 2, 1, and 1 points, the release train stays at v1.2 (2026-09-24), and the repository's default branch was pushed 2026-10-30, which the Status now records.
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec hub still serves ANP 1.2 with 1.0 and 1.1 archived and the 1.2 white paper live, the release train stays at v1.2 (2026-09-24), the footprint scan still finds the same three stories at 2, 1, and 1 points, and the 2026-10-30 push recorded last run was corrected to a side-branch push, the default branch quiet since 2026-10-22, per the standing pushed_at ruling.
- 2026-11-12 - Re-verification: the 2026-11-09 pushed_at confirmed another side-branch push (zero default-branch commits since 2026-10-31), so the default branch stays quiet since 2026-10-22; the release train stays at v1.2 (2026-09-24) and nothing else moved.
- 2026-11-14 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec hub still serves ANP 1.2 with 1.0 and 1.1 archived and the meta-protocol and payment drafts open, the footprint scan still finds the same three stories at 2, 1, and 1 points, the OSSA survey stands unchanged, the default branch carries zero commits since 2026-10-31 (the 2026-11-09 pushed_at still a side-branch push), and the companion `anp` implementation was pushed 2026-11-13 on maintenance work.
- 2026-11-19 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec hub still serves ANP 1.2 with 1.0 and 1.1 archived, the nine messaging profiles (P6 still a candidate), and the meta-protocol and payment drafts open, the footprint scan still finds the same three stories at 2, 1, and 1 points, the OSSA survey URL stands, the default branch stays quiet since 2026-10-31 (the 2026-11-09 pushed_at still a side-branch push), the companion `anp` repo still pushed 2026-11-13, and the README now carrying an unreleased DID-based authorization draft (ANP-05, v0.7) beside the meta-protocol and payment drafts; the What-it-is draft list moved with the sighting, and forks refreshed to 113 as of 2026-11-19.
- 2026-12-03 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec hub still serves ANP 1.2 as latest with 1.1 and 1.0 archived, the footprint scan still finds the same three stories at 2, 1, and 1 points, the default branch stays quiet since 2026-10-22 (its HEAD commit, Remove scheduled workflow triggers) with the 2026-11-09 pushed_at unchanged and still a side-branch push, the companion anp repo pushed 2026-11-13, and forks 113 and open issues 25 as of 2026-12-03
- 2026-12-05 - Rotation re-verification: every cited URL re-fetched live with no dead sources (the org API line answered 403 to the scripted fetch and 20 repositories through the GitHub API); the spec hub still serves ANP 1.2 as latest with 1.1 and 1.0 archived, the footprint scan still finds the same three stories at 2, 1, and 1 points, the default branch stays quiet since 2026-10-22 with the 2026-11-09 pushed_at unchanged and still a side-branch push, the companion anp repo pushed 2026-11-13, and forks 113 and open issues 25 as of 2026-12-05
- 2026-12-10 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec hub still serves ANP 1.2 as latest with 1.1 and 1.0 archived (re-read 2026-12-10), the footprint scan still finds the same three stories at 2, 1, and 1 points (2025-08 to 2026-01), the README still carries the digital-currency disclaimer and the ANP-05 v0.7 draft outside the 1.2 release, and the default branch moved for the first time since 2026-10-31 with a docs commit restoring the ANP-05 VC authorization section (2026-12-10, 09:28 UTC); forks 113 and open issues 25 re-read as of 2026-12-10
- 2026-12-13 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec hub still serves ANP 1.2 as latest with 1.1 and 1.0 archived, the README still carries the digital-currency disclaimer and the ANP-05 v0.7 draft outside the 1.2 release, the footprint scan still finds the same three stories at 2, 1, and 1 points, the OSSA survey stands, the default branch stays quiet since the 2026-12-10 docs commit, and the companion anp repo still pushed 2026-11-13; forks 113 and open issues 25 re-read as of 2026-12-13
- 2026-12-18 - Re-verification on the pushed signal: two docs commits moved the default branch on 2026-12-17 (initiator profile links added to the README and README.cn.md contact sections, 14:14 and 14:38 UTC, the pushed_at moving with them), its first default-branch commits since the 2026-12-10 docs commit; forks re-read to 114 as of 2026-12-18 with open issues holding at 25; the README reference line moved with the re-fetch
- 2026-12-22 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec hub still serves ANP 1.2 as latest with 1.1 and 1.0 archived, the footprint scan still finds the same three stories at 2, 1, and 1 points, the default branch stays quiet since the two 2026-12-17 docs commits (forks 114 and open issues 25 re-read as of 2026-12-22), and the OSSA survey citation moved to its Wayback snapshot after the live page went behind a GitLab Pages access gate (401 through the redirect)
- 2026-12-28 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec hub still serves ANP 1.2 as latest with 1.1 and 1.0 archived, the README still carries the digital-currency disclaimer and the ANP-05 v0.7 draft outside the 1.2 release, the footprint scan still finds the same three stories at 2, 1, and 1 points, the default branch stays quiet since the two 2026-12-17 docs commits with open issues holding at 25, forks re-read to 117 as of 2026-12-28, and the companion org re-read unchanged (the anp repo still pushed 2026-11-13, mcp2anp dormant since 2026-01)

## See also

- [Protocols Feature Matrix](../protocols-feature-matrix/index.md) - the category comparison this note joins as the seventh column
- [A2A](../a2a/index.md) - the enterprise counterpart whose adoption gap ANP inherits in worse form
- [Model Context Protocol](../mcp/index.md) - the tool layer the mcp2anp bridge advertises into ANP
- [Agent Client Protocol](../acp/index.md) - the local editor-to-agent lane ANP does not touch

## References

- https://github.com/agent-network-protocol/AgentNetworkProtocol - repository, 1,448 stars, Apache-2.0, activity as of 2026-10-13 (GitHub API)
- https://raw.githubusercontent.com/agent-network-protocol/AgentNetworkProtocol/master/README.md - vision, protocol-suite framing, the digital-currency disclaimer (re-fetched 2026-12-28, unchanged)
- https://agent-network-protocol.com/ - spec hub: ANP 1.2 latest, 1.0 and 1.1 archived, core protocols and messaging profiles (re-fetched 2026-12-28, unchanged)
- https://agent-network-protocol.com/specs/1.2/white-paper - the ANP 1.2 technical white paper
- https://api.github.com/orgs/agent-network-protocol/repos - the companion implementations (anp 352 stars, open-did-server, mcp2anp, anp-open-sdk), fetched 2026-10-10
- https://hn.algolia.com/api/v1/search?query=%22Agent%20Network%20Protocol%22&tags=story - the footprint scan: stories at 2, 1, and 1 points (2025-08 to 2026-01, re-fetched 2026-12-28, the same three stories)
- https://web.archive.org/web/20260611001624/https://openstandardagents.org/research/agent-communication-protocol-survey/ - the only third-party comparative coverage found, itself published by a competing project (2026-02-20), read through the Wayback snapshot of 2026-06-11 after the live page went behind a GitLab Pages access gate (401 through the redirect) by the 2026-12-22 rotation (fetched 2026-12-22)
