#!/usr/bin/env python3
"""Emit a slim dispatch file for one refresh worker and print the chat prompt.

The dispatch file carries everything variable about a dispatch (scope, run
date, mapped sources, handoff flags from earlier waves) so the chat prompt
stays two lines. Rules live in agents/worker-contract.md; per-scope data in
agents/worklists/<scope>.yaml. Flags come from flags-<date>.md, written by
collect_reports.py.

Pass every scope of a wave in one call: the coordinator pays one turn for the
whole wave instead of one per scope. Each dispatch carries the scope's turn
budget, so a worker stops at the budget and hands the remainder back instead of
re-reading a growing context until the scope is done.
"""
import argparse, os, re, sys

AG = "/home/tomzx/src/blog.tomrochette.com-content/agents"
REPORTS = "/tmp/opencode/agent-reports"
TURN_BUDGET = 30


def mapped_sources(scope):
    wl = os.path.join(AG, "worklists", f"{scope}.yaml")
    if not os.path.exists(wl):
        return None
    sources, inside = [], False
    for line in open(wl, encoding="utf-8"):
        if line.startswith("mapped_sources:"):
            inside = True
            continue
        if inside:
            m = re.match(r"\s*- repo: (\S+)", line)
            if m:
                sources.append(m.group(1))
            elif line.strip() and not line[0].isspace():
                break
    return sources


def flags_for(scope, date):
    fp = os.path.join(REPORTS, f"flags-{date}.md")
    if not os.path.exists(fp):
        return []
    out = []
    for line in open(fp, encoding="utf-8"):
        s = line.strip()
        if s.startswith("- ") and s[2:].split(":")[0].strip() == scope:
            out.append(s[2:])
    return out


def preflight_for(scope, date):
    """Lines preflight.py routed to this scope: dead or walled URLs, license mismatches."""
    pp = os.path.join(REPORTS, f"preflight-{date}.md")
    if not os.path.exists(pp):
        return []
    out = []
    for line in open(pp, encoding="utf-8"):
        s = line.strip()
        if not s.startswith("- "):
            continue
        head, _, rest = s[2:].partition(": ")
        if head == scope:
            out.append(rest)
    return out


def scope_path(scope):
    if scope in ("section-root", "cross-category"):
        return ("agents/ (essays, trackers, the model-provider matrix, the section index); writes only in the directories the contract's variants section names"
                if scope == "section-root" else
                "no category; writes nothing under agents/ except by coordinator instruction")
    return f"agents/{scope}/"


def known_scopes():
    scopes = {"section-root", "cross-category"}
    scopes |= {f[:-5] for f in os.listdir(os.path.join(AG, "worklists")) if f.endswith(".yaml")}
    return scopes


def handoffs_from_file(path, scope):
    """Lines of a `- <scope>: <text>` file (collect_reports.py's unfinished-<date>.md)
    that belong to this scope; unprefixed lines pass through."""
    out = []
    if not path or not os.path.exists(path):
        return out
    known = known_scopes()
    for line in open(path, encoding="utf-8"):
        s = line.strip()
        if not s.startswith("- "):
            continue
        s = s[2:].strip()
        m = re.match(r"([a-z0-9-]+):\s+(.+)", s)
        if m and m.group(1) == scope:
            out.append(m.group(2))
        elif m and m.group(1) in known:
            continue
        else:
            out.append(s)
    return out


def report_path(scope, date, run):
    suffix = f"-{run}" if run else ""
    return os.path.join(REPORTS, f"{scope}-{date}{suffix}.md")


def write_dispatch(scope, date, handoffs, budget, run):
    lines = [f"scope: {scope}",
             f"run date: {date}",
             "repo root: /home/tomzx/src/blog.tomrochette.com-content",
             f"scope path: {scope_path(scope)}",
             f"turn budget: {budget} assistant turns",
             f"report file: {report_path(scope, date, run)}"]
    wl = os.path.join(AG, "worklists", f"{scope}.yaml")
    if os.path.exists(wl):
        lines.append(f"work list: agents/worklists/{scope}.yaml")
    sources = mapped_sources(scope)
    if sources is None:
        lines.append("mapped sources: none; no work list for this scope (the contract's variants section applies)")
    elif sources:
        lines.append("mapped sources: " + ", ".join(sources))
    else:
        lines.append("mapped sources: none dedicated; broad sources ride the cross-category scanner")
    fl = flags_for(scope, date)
    if fl:
        lines.append("handoff flags naming this scope (resolve in this run):")
        lines += [f"  - {f}" for f in fl]
    pf = preflight_for(scope, date)
    if pf:
        lines.append("preflight findings naming this scope (fix these; a 200 is liveness, not verification):")
        lines += [f"  - {f}" for f in pf]
    if handoffs:
        lines.append("coordinator handoffs:")
        lines += [f"  - {h}" for h in handoffs]

    os.makedirs(REPORTS, exist_ok=True)
    out = os.path.join(REPORTS, f"dispatch-{scope}.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return out


def prompt_for(scope, out, date, run):
    return (f"You are the {scope} worker in the daily refresh of the agents section at "
            f"/home/tomzx/src/blog.tomrochette.com-content. Read agents/worker-contract.md, "
            f"your dispatch file {out}, and your work list agents/worklists/{scope}.yaml "
            f"once, then execute on the dispatch's run date. Respect the dispatch's turn budget: "
            f"at the budget with work left, finish the file you are editing, put the remainder in "
            f"your report's ## Unfinished section, and stop. Write your full report to "
            f"{report_path(scope, date, run)} and end with the five-line summary; "
            f"never paste the report into the reply.")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--scope", nargs="+", required=True,
                   help="one or more scopes; every dispatch of a wave in one call")
    p.add_argument("--date", required=True)
    p.add_argument("--handoff", action="append", default=[],
                   help="coordinator handoff text; repeatable, applies to the single named scope")
    p.add_argument("--handoff-file",
                   help="unfinished-<date>.md written by collect_reports.py; this scope's lines become handoffs")
    p.add_argument("--budget", type=int, default=TURN_BUDGET,
                   help=f"assistant turns per worker session (default {TURN_BUDGET})")
    p.add_argument("--run", default="",
                   help="report suffix for a repeat dispatch, e.g. c2 -> <scope>-<date>-c2.md "
                        "(a second dispatch without it would overwrite the first report)")
    args = p.parse_args()

    if len(args.scope) > 1 and (args.handoff or args.handoff_file):
        sys.exit("--handoff/--handoff-file name one scope's handoff; dispatch a continuation on its own")

    for scope in args.scope:
        existing = report_path(scope, args.date, args.run)
        if os.path.exists(existing):
            label = f"--run {args.run}" if args.run else "a continuation runs with --run c2"
            sys.exit(f"refusing to overwrite {existing}: {label} keeps an earlier report readable; "
                     f"pass --run <label> for a repeat dispatch so both reports survive collection")
        handoffs = args.handoff + handoffs_from_file(args.handoff_file, scope)
        out = write_dispatch(scope, args.date, handoffs, args.budget, args.run)
        print(f"dispatch file: {out}")
        print("\nchat prompt:")
        print(prompt_for(scope, out, args.date, args.run))
        print()


if __name__ == "__main__":
    main()
