#!/usr/bin/env python3
"""Pre-flight for the daily refresh: dead cited URLs and license claims.

Runs between the work-list regeneration and the dispatch, costs no model
tokens, and writes one routed line per finding:

  - <scope>: dead URL <status> <url> (<file>)
  - <scope>: license claims <X> <slug> api=<spdx> (<repo>)
  - <scope>: license unknown <slug> (GitHub asserts no licence, <repo>)

A note whose text names its repository's license passes. A URL marked
`<!-- preflight-allow: <url> -->` (a 404 cited as evidence of absence) is
skipped, and a note marked `<!-- preflight-license: unknown -->` has already
resolved its repository's unassertable license. Walls (401/403) are left to the
digest's last-read rulings unless `--report-walled` is given.

`make_dispatch.py` copies the lines naming a scope into its dispatch, so a
worker starts from the exact defects instead of rediscovering them with a
fetch per URL.

Liveness is not verification: a 200 says the page answers, not that it still
carries the claim the note cites. Workers still read what they edit.

Usage:
  agents/worklists/preflight.py --date 2026-11-29 [--scope memory ...]
      [--workers 8] [--max-per-scope 25] [--skip-urls] [--skip-license]
      [--report-walled] [--report-missing-license]
"""
import argparse, glob, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS = "/tmp/opencode/agent-reports"
CACHE = "/tmp/opencode/preflight-cache.json"
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from check_urls import status_of  # noqa: E402

URL_RE = re.compile(r"https?://[^\s)\]\"'<>`]+")
SKIP_HOSTS = ("api.star-history.com", "star-history.com", "localhost", "127.0.0.1",
              "0.0.0.0", "example.com", "example.org", "example.net")
CHART_RE = re.compile(r"star-history\.com/chart\?repos=([\w./,-]+)&")
DEAD_CODES = {"DEAD", "ERR"}
WALL_CODES = {"401", "403"}

# Ordered longest first. Every version-qualified pattern allows the word
# "License" between the name and the version, because notes write
# "Elastic License 2.0". A bare "Apache" is deliberately absent: it matches the
# product name "Apache Superset" in another note.
LICENSES = [
    ("AGPL-3.0", r"AGPL\s*(?:v(?:ersion)?\.?\s*|License\s*)?[-\s]?3(?:\.0)?"),
    ("LGPL-3.0", r"LGPL\s*(?:v(?:ersion)?\.?\s*|License\s*)?[-\s]?3(?:\.0)?"),
    ("GPL-3.0", r"GPL\s*(?:v(?:ersion)?\.?\s*|License\s*)?[-\s]?3(?:\.0)?"),
    ("Apache-2.0", r"Apache\s*(?:License\s*)?[-\s]?2(?:\.0)?"),
    ("MPL-2.0", r"MPL\s*(?:License\s*)?[-\s]?2(?:\.0)?"),
    ("BSD-3-Clause", r"BSD[-\s]?3(?:[-\s]Clause)?"),
    ("BSD-2-Clause", r"BSD[-\s]?2(?:[-\s]Clause)?"),
    ("Elastic-2.0", r"Elastic\s*(?:License\s*)?[-\s]?2(?:\.0)?"),
    ("BUSL-1.1", r"BUSL[-\s]?1\.1"),
    ("SSPL-1.0", r"SSPL[-\s]?1(?:\.0)?"),
    ("CC-BY-4.0", r"CC[-\s]BY[-\s]4\.0"),
    ("Unlicense", r"Unlicense"),
    ("MIT", r"MIT"),
    ("ISC", r"ISC"),
]
SPDX_CANON = {
    "AGPL-3.0-only": "AGPL-3.0", "AGPL-3.0-or-later": "AGPL-3.0",
    "GPL-3.0-only": "GPL-3.0", "GPL-3.0-or-later": "GPL-3.0",
    "LGPL-3.0-only": "LGPL-3.0", "LGPL-3.0-or-later": "LGPL-3.0",
    "Apache": "Apache-2.0", "BSD-3-Clause-Clear": "BSD-3-Clause",
}


def scope_of(path):
    rel = os.path.relpath(path, ROOT).split(os.sep)
    if len(rel) >= 2 and os.path.exists(os.path.join(ROOT, rel[0], "_index.md")):
        return rel[0]
    return "section-root"


def content_files():
    out = sorted(glob.glob(os.path.join(ROOT, "*", "index.md")))
    out += sorted(glob.glob(os.path.join(ROOT, "*", "_index.md")))
    out += sorted(glob.glob(os.path.join(ROOT, "*", "*", "index.md")))
    skip = {"logs", "worklists", "scripts"}
    return [p for p in out if os.path.relpath(p, ROOT).split(os.sep)[0] not in skip
            and os.path.relpath(p, ROOT) != "index.md"]


def urls_in(text):
    """Cited URLs, skipping chart endpoints and URLs written as inline code.

    A backticked URL is an endpoint a note mentions (`https://api.example`),
    not a citation a reader clicks, so it is not a liveness finding.
    """
    seen = []
    for m in URL_RE.finditer(text):
        url = m.group(0).rstrip(".,;:")
        if m.start() > 0 and text[m.start() - 1] == "`":
            continue
        if any(h in url for h in SKIP_HOSTS):
            continue
        if url not in seen:
            seen.append(url)
    return seen


def allowed_urls(text):
    """URLs a note marks as deliberately dead or walled, cited as evidence of absence."""
    return set(re.findall(r"preflight-allow:\s*(\S+)", text))


def section_of(text, name):
    m = re.search(rf"^## {re.escape(name)}\s*$", text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


KNOWN_CANON = {c for c, _ in LICENSES}


def license_check(text, api):
    """Compare the API reading against what the note says anywhere.

    A note that names the right license passes even when it also names other
    projects' licenses. Only a note that never names it is a finding, which
    keeps Compared to and See also mentions from firing. Boundaries allow a
    trailing hyphen, so `Apache-2.0` and `MIT-licensed` both match.
    """
    want = SPDX_CANON.get(api, api)
    if want not in KNOWN_CANON:
        return None  # an SPDX id we do not pattern-match: no reliable reading either way
    pats = [p for c, p in LICENSES if c == want]
    if re.search(rf"(?<![A-Za-z0-9])(?:{'|'.join(pats)})(?![A-Za-z0-9])", text):
        return None
    for canon, p in LICENSES:
        if canon != want and re.search(rf"(?<![A-Za-z0-9])(?:{p})(?![A-Za-z0-9])", text):
            return f"claims {canon}"
    return "names no license"


def repo_of(text):
    m = CHART_RE.search(text)
    if not m:
        return None
    return m.group(1).split(",")[0].strip() or None


def load_cache():
    try:
        with open(CACHE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return {}


def save_cache(cache):
    try:
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        with open(CACHE, "w", encoding="utf-8") as f:
            json.dump(cache, f, sort_keys=True)
    except OSError:
        pass


def fresh(entry, today, ttl_days):
    try:
        return (today - date.fromisoformat(entry["at"])).days < ttl_days
    except (KeyError, TypeError, ValueError):
        return False


def gh_license(repo):
    r = subprocess.run(["gh", "api", f"repos/{repo}", "--jq", ".license.spdx_id // \"none\""],
                       capture_output=True, text=True, timeout=45)
    if r.returncode != 0:
        return "err"
    return r.stdout.strip() or "none"


def worklist_licenses():
    """repo -> spdx, read from the generated work lists.

    `generate_worklists.py --signals` already fetches repos/<repo> for every
    member, so the license reading rides that response; the pre-flight only
    calls the API for repos the work lists do not cover (section-root notes).
    """
    out = {}
    for path in glob.glob(os.path.join(ROOT, "worklists", "*.yaml")):
        repo = None
        for line in open(path, encoding="utf-8"):
            m = re.match(r"\s*subject_repo: (\S+)", line)
            if m:
                repo = None if m.group(1) == "null" else m.group(1)
                continue
            m = re.match(r"\s*license: (\S+)", line)
            if m and repo and m.group(1) != "null":
                out[repo] = m.group(1)
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--date", required=True)
    p.add_argument("--scope", action="append", default=[], help="limit to these scopes; repeatable")
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--max-per-scope", type=int, default=25,
                   help="cap findings written per scope (default 25)")
    p.add_argument("--skip-urls", action="store_true")
    p.add_argument("--skip-license", action="store_true")
    p.add_argument("--license-ttl", type=int, default=30,
                   help="days a cached license reading stays fresh (default 30)")
    p.add_argument("--report-walled", action="store_true",
                   help="also report 401/403 walls (off by default: the digest leaves walled pages at their last read)")
    p.add_argument("--report-missing-license", action="store_true",
                   help="also flag notes that never name their repository's license")
    p.add_argument("--timeout", type=int, default=20)
    a = p.parse_args()
    wanted = set(a.scope)

    files = [p_ for p_ in content_files() if not wanted or scope_of(p_) in wanted]
    if not files:
        sys.exit("no content files matched")

    findings = {}

    def add(scope, line):
        findings.setdefault(scope, []).append(line)

    if not a.skip_urls:
        seen = {}
        for path in files:
            text = open(path, encoding="utf-8").read()
            rel = os.path.relpath(path, ROOT)
            skip = allowed_urls(text)
            for url in urls_in(text):
                if url in skip:
                    continue
                seen.setdefault(url, (scope_of(path), rel))
        with ThreadPoolExecutor(max_workers=a.workers) as ex:
            results = list(ex.map(lambda u: (u, status_of(u, a.timeout)), list(seen)))
        for url, code in results:
            if code == "200":
                continue
            scope, rel = seen[url]
            if code in WALL_CODES:
                if a.report_walled:
                    add(scope, f"walled URL {code} {url} ({rel})")
            elif code in DEAD_CODES:
                add(scope, f"dead URL {code} {url} ({rel})")

    if not a.skip_license:
        cache = load_cache()
        known = worklist_licenses()
        today = date.fromisoformat(a.date)
        wanted = {}
        for path in files:
            text = open(path, encoding="utf-8").read()
            repo = repo_of(text)
            if not repo:
                continue
            wanted.setdefault(repo, (scope_of(path), os.path.basename(os.path.dirname(path)), text))
        todo = [r for r in wanted
                if r not in known and (r not in cache or not fresh(cache[r], today, a.license_ttl))]
        if todo:
            with ThreadPoolExecutor(max_workers=min(a.workers, 6)) as ex:
                for repo, spdx in zip(todo, ex.map(gh_license, todo)):
                    cache[repo] = {"spdx": spdx, "at": a.date}
            save_cache(cache)
        for repo, (scope, slug, text) in wanted.items():
            api = known.get(repo) or (cache.get(repo) or {}).get("spdx") or ""
            if api in ("err",):
                continue  # the read failed; a wall or a rate limit, not a licence fact
            if api in ("none", "NOASSERTION", ""):
                if "preflight-license:" not in text:
                    add(scope, f"license unknown {slug} (GitHub asserts no licence, {repo})")
                continue
            why = license_check(text, api)
            if why == "names no license" and not a.report_missing_license:
                continue
            if why:
                add(scope, f"license {why} {slug} api={SPDX_CANON.get(api, api)} ({repo})")

    os.makedirs(REPORTS, exist_ok=True)
    out = os.path.join(REPORTS, f"preflight-{a.date}.md")
    with open(out, "w", encoding="utf-8") as f:
        for scope in sorted(findings):
            for line in findings[scope][: a.max_per_scope]:
                f.write(f"- {scope}: {line}\n")
            extra = len(findings[scope]) - a.max_per_scope
            if extra > 0:
                f.write(f"- {scope}: ... +{extra} more (rerun preflight.py --scope {scope})\n")

    print(f"scanned {len(files)} files")
    for scope in sorted(findings):
        dead = sum(1 for l in findings[scope] if l.startswith("dead URL"))
        walled = sum(1 for l in findings[scope] if l.startswith("walled URL"))
        lic = sum(1 for l in findings[scope] if l.startswith("license "))
        print(f"  {scope:28} dead={dead:3d} walled={walled:3d} license={lic:2d}")
    print(f"preflight findings: {out}")


if __name__ == "__main__":
    main()
