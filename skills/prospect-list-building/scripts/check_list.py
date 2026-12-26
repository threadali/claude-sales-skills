#!/usr/bin/env python3
"""Check a prospect list before anyone is contacted. Standard library only.

Usage:
    python scripts/check_list.py list.csv
    python scripts/check_list.py list.csv --remove do-not-contact.csv --today 2026-01-20

The CSV uses the column names in SKILL.md. The file for --remove needs a website column,
an email column or both. Put opt outs, customers, open deals and rivals in it. Repeat
--remove for several files.

It finds doubles, missing sources, failed must haves, guessed routes, old rows and rows
that should not be there. It opens no web page, so it cannot tell whether a row is true.
Exit code 0 means nothing to fix, 1 means at least one row to fix, 2 means the input needs fixing.
"""
import argparse
import csv
import re
import sys
from datetime import date

NEEDED = ["company", "website", "must_haves", "contact_name", "route", "route_status", "source", "added", "status"]


def stop(message):
    print("Cannot check this list. " + message)
    sys.exit(2)


def domain(text):
    text = re.sub(r"^[a-z]+://", "", (text or "").strip().lower())
    return re.sub(r"^www\.", "", re.split(r"[/?#:]", text)[0])


def load(path):
    try:
        with open(path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
    except OSError as err:
        stop("%s could not be opened (%s)." % (path, err.strerror))
    if not rows:
        stop("%s has no rows under the header." % path)
    return [{(k or "").strip().lower(): (v if isinstance(v, str) else "").strip() for k, v in r.items()} for r in rows]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Check a prospect list.")
    parser.add_argument("list")
    parser.add_argument("--remove", action="append", default=[], help="CSV of websites or emails that must not be on the list")
    parser.add_argument("--today", help="YYYY-MM-DD, default today")
    parser.add_argument("--max-age", type=int, default=90, help="days after which a row is looked up again (default 90)")
    args = parser.parse_args()
    try:
        today = date.fromisoformat(args.today) if args.today else date.today()
    except ValueError:
        stop("Write --today as YYYY-MM-DD.")
    rows = load(args.list)
    missing = [c for c in NEEDED if c not in rows[0]]
    if missing:
        stop("The header is missing these columns: " + ", ".join(missing) + ".")

    barred_sites, barred_mail = set(), set()
    for path in args.remove:
        extra = load(path)
        if "website" not in extra[0] and "email" not in extra[0]:
            stop("%s needs a website or an email column." % path)
        barred_sites |= {domain(r.get("website")) for r in extra} - {""}
        barred_mail |= {r.get("email", "").lower() for r in extra} - {""}

    first, findings, active, clean = {}, [], 0, 0
    for line, r in enumerate(rows, 2):
        if r["status"].lower() != "new":
            continue
        active += 1
        site, fix, note = domain(r["website"]), [], []
        if not site:
            fix.append("no website")
        elif site in first:
            fix.append("same website as row %d" % first[site])
        else:
            first[site] = line
        if site in barred_sites or r.get("email", "").lower() in barred_mail:
            fix.append("on a do not contact file")
        if not r["source"]:
            fix.append("no source")
        if "fail" in r["must_haves"].lower():
            fix.append("a must have failed")
        elif not r["must_haves"]:
            fix.append("must haves not checked")
        if not r["route"]:
            fix.append("no contact route")
        if "guess" in r["route_status"].lower():
            note.append("guessed route")
        if not r["contact_name"]:
            note.append("no person named")
        if not r.get("signal"):
            note.append("no signal")
        try:
            age = (today - date.fromisoformat(r["added"])).days
            if age > args.max_age:
                note.append("added %d days ago" % age)
        except ValueError:
            fix.append("no readable date")
        clean += not fix
        if fix or note:
            findings.append((line, r["company"], "; ".join(fix), "; ".join(note)))

    print("| Row | Company | Fix or drop | Look at |")
    print("|---|---|---|---|")
    for f in findings:
        print("| %d | %s | %s | %s |" % f)
    print()
    print("%d rows with status new. %d with nothing to fix, %d to fix or drop." % (active, clean, active - clean))
    if not args.remove:
        print("No do not contact file was given, so opt outs and customers were not checked.")
    print("The check reads the file only. Open the source of a few rows yourself.")
    return 1 if clean < active else 0


if __name__ == "__main__":
    sys.exit(main())
