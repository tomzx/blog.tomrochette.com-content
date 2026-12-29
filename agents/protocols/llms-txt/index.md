---
title: llms.txt
created: 2026-10-07
updated: 2026-12-29
status: finished
tags: [research-note, agent-curated, fully-ai-generated, llm=glm-5.3-flash, llm=glm-5.4, protocols, conventions, context-files, web]
readability: 3
audience_notes: >
  Engineers who publish documentation or websites that agents read and who must decide whether an
  llms.txt file and its v2 link machinery are worth maintaining.
  Assumes you know what robots.txt, sitemaps, and Markdown are.

---

llms.txt is an open convention, proposed by Jeremy Howard of Answer.AI in September 2024, for a Markdown file at a site's root that indexes the site's content for language models, revised to v2 in August 2026 with standard link relations that let an agent discover the file and each page's Markdown version mechanically, and to v2.1 in November 2026 with relative links resolving against an optional Base URL line.

**The convention split its adoption down the middle: the docs-and-coding-agent side adopted it, with thousands of sites publishing one and documentation platforms generating one automatically, while the search side rejected it, with Google's John Mueller calling it purely speculative, and the v2 revision is the docs side winning.**

## What it is

A Markdown file served at `/llms.txt` (or, since v2, at any path root, covering the pages under that path) with an H1 carrying the project name, a blockquote summary, and sections of links with one-line descriptions, plus an optional companion full-content file.
Pages that agents may need are asked to serve a clean Markdown version at their own URL, either by appending `.md` or replacing the extension, both blessed in v2.
**V2 (August 2026) added the discoverability machinery: `rel="alternate" type="text/markdown"` points to a page's Markdown version and `rel="describedby"` points to the covering llms.txt file, expressible as HTML `<link>` elements or an HTTP `Link:` header, so agents can find the files without guessing URLs.**
V2.1 (November 2026) let file lists carry relative URLs against an optional `Base URL: https://.../` line in the top section, allowed H3 and deeper subheadings inside that section, let each section open with a brief summary paragraph, and dropped the Optional section convention from the specification and examples. <!-- preflight-allow: https://.../ -->
It is a convention, not a foundation standard: no required fields, no registry, no versioning beyond the spec site's own v1, v2, and v2.1.

## Status

**Active and adopted exactly where it aimed, and ignored exactly where it did not.**
The spec site reports that thousands of sites publish an llms.txt file, that documentation platforms generate one automatically, and that coding agents use them reliably, and this run fetched live files from Anthropic's developer docs (1,430 lines as of 2026-12-29, still served from platform.claude.com after a redirect) and OpenAI's developer docs to confirm the served reality (2026-12-29).
The spec site's newest adoption citation is Google's own tooling: Chrome's Lighthouse audits sites for an llms.txt file under its agentic-browsing category (a soft check, a missing file reads as not-applicable rather than a failing score), a Google-owned signal on the docs side while Google Search's John Mueller keeps calling the file speculative.

The community footprint is substantial for a file convention: the launch thread drew 206 points and 175 comments on Hacker News (2024-09-03), a directory-of-files thread drew 106 points (2024-12-23), generator tools have shipped steadily since, and the newest scan entry is an audit of 100 Show HN apps reporting 36 percent carry an llms.txt file (13 points, no comments, 2026-12-04).
The skeptical record is equally firm: Google's John Mueller called the file "purely speculative for now" in June 2026 and pointed to WebMCP as the Google-backed alternative, a 2025 industry piece reported that major AI platforms do not even request the file in their crawls, and the newest entry is first-party: Backpack for Laravel's maintainer published an opinion piece (2026-10-20) reporting that his shipped llms.txt does little (agents rarely go looking for it, and when they find it, it is a table of contents they could have read anyway), that he is thinking of removing it, and that his checklist says to skip llms.txt and a docs-only MCP server unless you have a specific reason, with the companion Hacker News thread (31 points, 21 comments, 2026-11-20) echoing him, including a newsletter operator who gets agent submissions and has yet to see one follow the file's rules.
Search-engine adoption, the hope that pulled in the SEO crowd, never arrived.

## Strengths

- **Zero tooling to adopt: a Markdown file any site can ship, which is why docs platforms could make it default-on for new documentation.**
- The v2 link relations make discovery mechanical: an HTTP `Link:` header added in server or CDN configuration works without touching any page, and works for non-HTML resources too.
- The `.md` companion convention gives agents a clean page mirror that parses reliably, unlike scraped HTML.
- Coding agents are the consumer that actually showed up, so a docs site that serves llms.txt is directly improving the tooling this corpus covers.

## Cautions

- **The search payoff the convention was often sold on does not exist: Google ignores the file, Mueller's server-logs point (AI crawlers do not request it) is the sharpest form of that criticism, and the one package maintainer who shipped one and wrote it up says agents rarely look for it unprompted and that he is thinking of removing his.**
- Governance is author-driven (Answer.AI), with no foundation, working group, or implementer conformance process, so v2's blessing of divergent practice is consensus by declaration.
- Adjacent conventions fragment the space: ai.txt permissions files, robots.txt AI directives, and commerce variants all compete for the same well-known-file slot.
- V2's link relations are about five months old and v2.1's relative-link form about two months old as of 2026-12-29, so tooling support is still uneven and parsers are still catching up to the Base URL line.

## Pricing

Does not apply: it is a free file convention with nothing to buy.
The cost is authoring and maintaining the index (or checking that the docs platform's auto-generation stays accurate) plus adding the v2 headers.

## Compared to

- [AGENTS.md](../agents-md/index.md): the repo-scope instruction file versus the site-scope content index; both are plain-Markdown conventions agents read, and a docs site can carry both.
- [WebMCP](../webmcp/index.md): the capability bet versus the content bet; a site that wants agents to act exposes tools through WebMCP, while llms.txt helps agents that want to read, and Mueller's own dismissal of the one in favor of the other is the clearest statement of that split.
- robots.txt and ai.txt: permissions files that say what agents may not do; llms.txt is the opposite sign, a helpfulness file saying what agents should read.

## Bottom line

**Recommended for any documentation surface agents read: the file is cheap, v2's headers make it discoverable without touching pages, and the coding agents in this index are the audience that actually fetches it.**
Not worth adopting as an SEO play, since search ignores it entirely.
My disagreeable claim: llms.txt succeeded by failing at its original goal, because the search-discovery framing died and the convention survived as a docs-surface convention for coding agents, which is a better market than the one it was proposed for.

## Changes

- 2026-10-07 - Created from the 2026-10-07 entrant scan (the site-content-discovery slot), with the docs-side adoption versus search-side rejection split recorded as the central tension.
- 2026-10-18 - Rotation re-verification: every cited URL re-fetched live with no dead sources, the served reality re-confirmed (Anthropic's file now 857 lines), and Chrome's Lighthouse llms.txt audit recorded as the docs side's newest adoption signal.
- 2026-10-25 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec site still serves v2 (modified 2026-08-10), the served reality re-confirmed (Anthropic's file now 899 lines), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points).
- 2026-10-31 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec site still serves v2 (modified 2026-08-10), the served reality re-confirmed (Anthropic's file now 923 lines), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points).
- 2026-11-03 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec site still serves v2 (modified 2026-08-10), the served reality re-confirmed (Anthropic's file now 924 lines), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points).
- 2026-11-07 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec site still serves v2, the served reality re-confirmed (Anthropic's file now 964 lines), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points).
- 2026-11-13 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec site still serves v2 (modified 2026-08-10), the served reality re-confirmed (Anthropic's file now 994 lines), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points).
- 2026-11-17 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec site still serves v2 (modified 2026-08-10), the served reality re-confirmed (Anthropic's file still 994 lines), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points).
- 2026-11-22 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec site still serves v2 (modified 2026-08-10), the served reality re-confirmed (Anthropic's file now 1,014 lines), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points); the Status section and cautions moved to record the new first-party skeptical entry (Backpack for Laravel's opinion piece, 2026-10-20, with its Hacker News thread at 31 points and 21 comments, 2026-11-20).
- 2026-11-27 - Re-verification out of rotation on a cross-category handoff: every cited URL re-fetched live with no dead sources, the spec site still serves v2 (modified 2026-08-10), the served reality refreshed (Anthropic's file now 1,043 lines), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points, Backpack thread 31 points and 21 comments); the Backpack for Laravel record completed with the removal its maintainer is considering and his checklist's skip line (skip llms.txt and a docs-only MCP server unless you have a specific reason), and the v2 age caution corrected from two months to about three and a half.
- 2026-12-09 - Rotation re-verification: every cited URL re-fetched live with no dead sources; the spec site moved to v2.1 (November 2026), relative URLs resolving against an optional Base URL line, H3 and deeper subheadings in the top section, an optional per-section summary paragraph, and the Optional section convention dropped from the specification and examples (definition, What-it-is, and cautions updated), the served reality refreshed (Anthropic's file now 1,107 lines), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points and 52 comments); ppc.land answered 403 whole-domain (root and article, browser user agent included) with the last full read 2026-11-22, the citation standing on the 2026-12-07 ruling
- 2026-12-12 - Rotation re-verification: every cited URL re-fetched live with no dead sources (ppc.land still whole-domain 403, the citation standing on the 2026-12-07 ruling); the spec site still serves v2.1 (re-fetched 2026-12-12), the served reality refreshed (Anthropic's file now 1,204 lines, OpenAI's fetched 200), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points and 52 comments, Backpack thread 31 points and 21 comments)
- 2026-12-18 - Rotation re-verification: every cited URL re-fetched live with no dead sources (ppc.land still whole-domain 403, the citation standing on the 2026-12-07 ruling); the spec site still serves v2.1 (re-fetched 2026-12-18), the served reality refreshed (Anthropic's file now 1,324 lines, OpenAI's fetched 200), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points and 52 comments, Backpack thread 31 points and 21 comments) with one new entry recorded, a 2026-12-04 audit of 100 Show HN apps reporting 36 percent carry an llms.txt file (13 points, no comments)
- 2026-12-23 - Rotation re-verification: every cited URL re-fetched live with no dead sources (ppc.land still whole-domain 403, the citation standing on the 2026-12-07 ruling); the spec site still serves v2.1 (re-fetched 2026-12-23), the served reality refreshed (Anthropic's file now 1,430 lines, OpenAI's fetched 200), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points and 52 comments, Backpack thread 31 points and 21 comments) with the newest entry still the 2026-12-04 Show HN audit
- 2026-12-29 - Rotation re-verification: every cited URL re-fetched live with no dead sources (ppc.land still whole-domain 403, the citation standing on the 2026-12-07 ruling); the spec site still serves v2.1 (re-fetched 2026-12-29), the served reality re-read (Anthropic's file holding at 1,430 lines, OpenAI's fetched 200), and the footprint scan re-confirmed (launch thread 206 points and 175 comments, directory thread 106 points and 52 comments, Backpack thread 31 points and 21 comments) with the newest entry still the 2026-12-04 Show HN audit; the Status served-reality sentence moved with the re-read, corrected from the 2026-12-18 figure and date the last pass had left behind its refreshed reference line

## See also

- [AGENTS.md](../agents-md/index.md) - the repo-level sibling convention, and the precedent for file conventions in this category
- [WebMCP](../webmcp/index.md) - the browser capability lane that Google's critique of llms.txt points to instead
- [Model Context Protocol (MCP)](../mcp/index.md) - the tool layer a site can add once agents are reading its content
- [Protocols Feature Matrix](../protocols-feature-matrix/index.md) - the category comparison this note joins as the eleventh column

## References

- https://llmstxt.org/ - the spec site: author (Jeremy Howard), published 2024-09-03, now titled The /llms.txt file, v2.1, with the v2.1 format and the v2 link relations (re-fetched 2026-12-29, v2.1)
- https://llmstxt.org/changes.html - the changelog through v2.1 (November 2026): relative URLs resolving against an optional Base URL line, H3 and deeper subheadings in the top section, an optional per-section summary paragraph, and the Optional section convention dropped, with v2 (August 2026) behind it (re-fetched 2026-12-29)
- https://docs.anthropic.com/llms.txt - Anthropic's served llms.txt, 1,430 lines as of 2026-12-29, 301 redirect to platform.claude.com/llms.txt, fetched 200 after redirect
- https://developers.openai.com/llms.txt - OpenAI's served llms.txt, fetched 200 (re-fetched 2026-12-29)
- https://developer.chrome.com/docs/lighthouse/agentic-browsing/llms-txt - Chrome's Lighthouse agentic-browsing audit for an llms.txt file (page updated 2026-05-05), the docs-side signal added this run (re-fetched 2026-12-29)
- https://www.searchenginejournal.com/google-says-llms-txt-is-purely-speculative-for-now/577576/ - Google's John Mueller calling the file purely speculative (June 2, 2026) and favoring WebMCP (re-fetched 2026-12-29)
- https://ppc.land/llms-txt-adoption-stalls-as-major-ai-platforms-ignore-proposed-standard/ - the adoption-stalls record: major AI platforms not requesting the file (last read in full 2026-11-22; whole-domain 403 to scripted and browser user agent fetches re-confirmed 2026-12-29, citation standing on the 2026-12-07 ruling)
- https://backpackforlaravel.com/articles/opinions/llms-txt-and-mcp-didn-t-move-the-needle-for-us-here-s-what-did - Backpack for Laravel's maintainer on shipping an llms.txt that agents rarely look for (2026-10-20), the first-party skeptical entry (removal under consideration, the checklist's skip line), re-fetched 2026-12-29
- https://news.ycombinator.com/item?id=50574772 - the piece's Hacker News thread: 31 points, 21 comments (2026-11-20), including a newsletter operator whose agent submissions never follow the file's rules (re-confirmed 2026-12-29)
- https://hn.algolia.com/api/v1/search?query=%22llms.txt%22&tags=story - the footprint scan: launch thread 206 points and 175 comments (2024-09-03), directory thread 106 points and 52 comments (2024-12-23), generator tools since, and the newest entry an audit of 100 Show HN apps reporting 36 percent carry an llms.txt file (13 points, no comments, 2026-12-04) (re-fetched 2026-12-29)
