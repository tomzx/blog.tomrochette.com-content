#!/usr/bin/env python3
"""Check URL liveness for a whole scope in one call, printing one line per URL.

A worker re-verifying a rotation slice fetches tens of cited URLs; one shell
call per URL costs a model turn each, and every turn re-reads the worker's whole
context. This prints only a status line per URL, so batching costs one turn and
adds a few hundred bytes instead of page bodies.

Usage:
  agents/scripts/check_urls.py URLS_FILE [URLS_FILE ...]
  agents/scripts/check_urls.py NOTE.md [NOTE.md ...]
  agents/scripts/check_urls.py --urls-file - < urls.txt
  agents/scripts/check_urls.py https://example.com/a https://example.com/b

  URLS_FILE holds one URL per line. A markdown note or any other text file
  works too: every http(s) URL in it is checked, so a rotation slice is one
  call over its note files. Lines starting with # are skipped. Or pass URLs
  as arguments, or pipe text on stdin with `-`.

Output: `status<TAB>url` per URL on stdout, sorted by status then URL, plus a
one-line summary on stderr. Status is the final HTTP code after redirects, or
`ERR` when the request failed and `DEAD` for 404/410.
"""
import argparse, re, sys
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
DEAD = {404, 410}
URL_RE = re.compile(r"https?://[^\s<>\"'`\[\]|]+")
TRAILING = ".,;:!?'\""


def tidy(url):
    """Drop the sentence punctuation and unbalanced closing brackets a prose line leaves on a URL."""
    while url:
        last = url[-1]
        unbalanced = (last == ")" and url.count(")") > url.count("(")) or \
                     (last == "]" and url.count("]") > url.count("["))
        if last in TRAILING or unbalanced:
            url = url[:-1]
        else:
            break
    return url


def urls_in(text):
    """Every URL in a piece of text, one per line; lines starting with # are comments."""
    out = []
    for line in text.splitlines():
        if line.strip().startswith("#"):
            continue
        out.extend(tidy(m.group(0)) for m in URL_RE.finditer(line))
    return out


def collect(files, args, use_stdin):
    urls = list(args)
    for path in files:
        if path == "-":
            use_stdin = True
            continue
        if URL_RE.fullmatch(path):
            urls.append(path)
            continue
        try:
            with open(path, encoding="utf-8") as f:
                urls.extend(urls_in(f.read()))
        except OSError as e:
            sys.exit(f"not a file or a URL: {path} ({e.strerror})")
    if use_stdin and not sys.stdin.isatty():
        urls.extend(urls_in(sys.stdin.read()))
    seen, out = set(), []
    for u in urls:
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def status_of(url, timeout):
    code = None
    for attempt in (1, 2):
        req = Request(url, headers={"User-Agent": UA}, method="GET")
        try:
            with urlopen(req, timeout=timeout) as r:
                code = r.status
            break
        except HTTPError as e:
            code = e.code
            if e.code == 429 and attempt == 1:
                from time import sleep
                sleep(30)
                continue
            break
        except (URLError, OSError, ValueError):
            code = None
            if attempt == 1:
                continue
            break
    if code is None:
        return "ERR"
    return "DEAD" if code in DEAD else str(code)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("files", nargs="*", help="files of URLs, one per line; - for stdin")
    p.add_argument("--urls-file", dest="files_opt", action="append", default=[],
                   help="same as a positional file, named explicitly")
    p.add_argument("--workers", type=int, default=6, help="parallel requests (default 6)")
    p.add_argument("--timeout", type=int, default=20, help="seconds per request (default 20)")
    args = p.parse_args()

    files = args.files + args.files_opt
    use_stdin = not files and not args.files
    urls = collect(files, [], use_stdin)
    if not urls:
        sys.exit("no URLs given")

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        results = list(ex.map(lambda u: (status_of(u, args.timeout), u), urls))

    results.sort(key=lambda r: (r[0] != "200", r[0], r[1]))
    for code, url in results:
        print(f"{code}\t{url}")
    bad = [r for r in results if r[0] != "200"]
    print(f"checked {len(results)} URLs: {len(results) - len(bad)} ok, {len(bad)} not 200",
          file=sys.stderr)


if __name__ == "__main__":
    main()
