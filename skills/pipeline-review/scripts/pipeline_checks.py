#!/usr/bin/env python3
"""Look for signs that a deal list is not honest, and compare it with last week's.
Standard library only.

Usage:
    python scripts/pipeline_checks.py deals.csv --today 2026-01-20
    python scripts/pipeline_checks.py deals.csv --period-end 2026-03-31
    python scripts/pipeline_checks.py deals.csv --previous last-week.csv

Same columns as pipeline_report.py. Pass --stages "new,demo,quote" with your own open
stages in order, earliest first. The script points at rows. A person decides what is
wrong with them. Exit code 0 means it ran, 2 means the input needs fixing.
"""
import argparse
import calendar
import csv
import re
import sys
from datetime import date

NEEDED = ["deal", "stage", "amount", "last_activity", "close_date", "next_step"]
DATED = re.compile(r"\b\d{1,2}(?:st|nd|rd|th)?\b|\b(mon|tues|wednes|thurs|fri)day\b|\btomorrow\b", re.I)
PASSIVE = re.compile(r"\b(waiting|wait|follow up|check in|touch base|chase|tbc|tbd|pending|keep warm)\b", re.I)


def stop(message):
    print("Cannot check this list. " + message)
    sys.exit(2)


def parse_date(text, line, column, path):
    if not text:
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:
        stop("%s, row %d has %r in %s. Write dates as YYYY-MM-DD." % (path, line, text, column))


def load(path, stages):
    try:
        with open(path, newline="", encoding="utf-8-sig") as fh:
            raw_rows = list(csv.DictReader(fh))
    except OSError as err:
        stop("%s could not be opened (%s)." % (path, err.strerror))
    if not raw_rows:
        stop("%s has no rows under the header." % path)
    deals = []
    for line, raw in enumerate(raw_rows, 2):
        row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items() if isinstance(v, (str, type(None)))}
        missing = [c for c in NEEDED if c not in row]
        if missing:
            stop("%s is missing these columns: %s." % (path, ", ".join(missing)))
        if not row["deal"]:
            continue
        stage = row["stage"].lower()
        if stage not in stages and stage not in ("won", "lost"):
            stop("%s, row %d has the stage %r. Pass your own with --stages, earliest first." % (path, line, row["stage"]))
        cleaned = re.sub(r"[^0-9.]", "", row["amount"])
        try:
            amount = float(cleaned) if cleaned else 0.0
        except ValueError:
            stop("%s, row %d has %r in amount. Use a number." % (path, line, row["amount"]))
        deals.append({
            "deal": row["deal"], "stage": stage, "amount": amount, "line": line,
            "last": parse_date(row["last_activity"], line, "last_activity", path),
            "close": parse_date(row["close_date"], line, "close_date", path),
            "next": row["next_step"], "reason": row.get("reason", ""),
        })
    return deals


def key(name):
    return re.sub(r"[^a-z0-9]+", " ", name.lower()).strip()


def money(value):
    return "{:,.0f}".format(value)


def table(head, rows):
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    for row in rows:
        print("| " + " | ".join(str(c) for c in row) + " |")
    print()


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Honesty checks on a deal list.")
    parser.add_argument("deals", help="CSV file of deals")
    parser.add_argument("--today", default="", help="date to measure from, YYYY-MM-DD (default is today)")
    parser.add_argument("--period-end", default="", help="last day of the period, YYYY-MM-DD")
    parser.add_argument("--previous", default="", help="the same export from the last review")
    parser.add_argument("--stages", default="qualified,discovery,proposal,negotiation", help="open stages in order, earliest first")
    parser.add_argument("--big-share", type=int, default=30, help="share of the open total that makes one deal a risk (default 30)")
    args = parser.parse_args()

    dates = {}
    for name, text in (("today", args.today), ("period_end", args.period_end)):
        try:
            dates[name] = date.fromisoformat(text) if text else None
        except ValueError:
            stop("The date %r is not written as YYYY-MM-DD." % text)
    today = dates["today"] or date.today()
    stages = [s.split("=")[0].strip().lower() for s in args.stages.split(",") if s.strip()]
    deals = load(args.deals, stages)
    live = [d for d in deals if d["stage"] in stages]
    total = sum(d["amount"] for d in live)

    rows = []

    def flag(d, what):
        rows.append((d["line"], d["deal"], what))

    names = {}
    for d in live:
        first = " ".join(key(d["deal"]).split()[:2])
        if first in names:
            flag(d, "May repeat row %d" % names[first]["line"])
        names.setdefault(first, d)
        if d["last"] and d["last"] > today:
            flag(d, "Last contact is in the future, so it may be a planned meeting")
        if d["next"] and not DATED.search(d["next"]):
            flag(d, 'Next step has no date, "%s"' % d["next"])
        if d["next"] and PASSIVE.search(d["next"]):
            flag(d, 'Next step waits on someone, "%s"' % d["next"])
        if d["close"] and d["close"] >= today and (d["close"] - today).days <= 14 and stages.index(d["stage"]) < len(stages) / 2:
            flag(d, "Closes in %d days but is only in %s" % ((d["close"] - today).days, d["stage"]))
        if d["close"] and d["close"].day == calendar.monthrange(d["close"].year, d["close"].month)[1]:
            flag(d, "Close date is the last day of a month, so it may be a placeholder")
        if total and 100 * d["amount"] / total >= args.big_share:
            flag(d, "Holds %d percent of the open total" % round(100 * d["amount"] / total))
    for d in deals:
        if d["stage"] == "lost" and not d["reason"]:
            flag(d, "Lost with no reason recorded")
        if d["stage"] in ("won", "lost") and d["close"] and d["close"] > today:
            flag(d, "Marked %s with a close date in the future" % d["stage"])

    print("Honesty checks as of %s. %d open deals worth %s." % (today.isoformat(), len(live), money(total)))
    print()
    if rows:
        table(["Row", "Deal", "Look at"], sorted(rows))
    else:
        print("Nothing to look at.\n")

    if dates["period_end"]:
        end = dates["period_end"]
        inside = [d for d in live if d["close"] and today <= d["close"] <= end]
        after = [d for d in live if d["close"] and d["close"] > end]
        late = [d for d in live if d["close"] and d["close"] < today]
        none = [d for d in live if not d["close"]]
        print("Which open deals can count for the period ending %s" % end.isoformat())
        print()
        table(["Close date", "Deals", "Amount"], [
            ("Inside the period", len(inside), money(sum(d["amount"] for d in inside))),
            ("After the period", len(after), money(sum(d["amount"] for d in after))),
            ("Already passed", len(late), money(sum(d["amount"] for d in late))),
            ("No date", len(none), money(sum(d["amount"] for d in none)))])

    if args.previous:
        before = {key(d["deal"]): d for d in load(args.previous, stages)}
        now = {key(d["deal"]): d for d in deals}
        order = stages + ["won"]
        moves = []
        for k, d in now.items():
            old = before.get(k)
            if old is None:
                moves.append((d["deal"], "New, in %s, %s" % (d["stage"], money(d["amount"]))))
                continue
            if old["stage"] in ("won", "lost") and old["stage"] == d["stage"]:
                continue
            what = []
            if old["stage"] != d["stage"]:
                word = "Moved"
                if d["stage"] in order and old["stage"] in order:
                    word = "Forward" if order.index(d["stage"]) > order.index(old["stage"]) else "Back"
                what.append("%s from %s to %s" % (word, old["stage"], d["stage"]))
            if old["amount"] != d["amount"]:
                what.append("Amount %s to %s" % (money(old["amount"]), money(d["amount"])))
            if d["stage"] in stages and old["close"] and d["close"] and old["close"] != d["close"]:
                days = (d["close"] - old["close"]).days
                what.append("Close date %s by %d days" % ("slipped" if days > 0 else "came forward", abs(days)))
            if d["stage"] in stages and old["close"] and not d["close"]:
                what.append("Close date removed")
            if not what and d["stage"] in stages:
                what.append("No change, and no new contact" if old["last"] == d["last"] else "Contact made, nothing else moved")
            if what:
                moves.append((d["deal"], ". ".join(what)))
        for k, old in before.items():
            if k not in now:
                moves.append((old["deal"], "Gone from the list. It was in %s, %s" % (old["stage"], money(old["amount"]))))
        print("What moved since the last review")
        print()
        table(["Deal", "Change"], moves)
    print("These are pointers. Ask the owner of the deal before you change a row.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
