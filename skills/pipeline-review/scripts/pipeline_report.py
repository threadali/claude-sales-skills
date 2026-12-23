#!/usr/bin/env python3
"""Turn a deal list into a pipeline report. Standard library only.

Usage:
    python scripts/pipeline_report.py deals.csv --today 2026-01-20
    python scripts/pipeline_report.py deals.csv --target 60000 --stale-days 14
    python scripts/pipeline_report.py deals.csv --stages "new=0.1,demo=0.4,quote=0.7"

The CSV needs a header row with these columns:
    deal, stage, amount, last_activity, close_date, next_step

    stage          an open stage, or won, or lost
    amount         a number, currency signs and commas are ignored
    last_activity  YYYY-MM-DD, the last real contact with the buyer
    close_date     YYYY-MM-DD, the expected or actual close
    next_step      what happens next, empty when nothing is agreed

An optional reason column on lost deals is counted at the end.
Default open stages and chances: qualified 0.2, discovery 0.4, proposal 0.6, negotiation 0.8.
Exit code 0 means the report was printed, 2 means the input needs fixing.
"""
import argparse
import csv
import re
import sys
from datetime import date

DEFAULT_STAGES = [("qualified", 0.2), ("discovery", 0.4), ("proposal", 0.6), ("negotiation", 0.8)]
NEEDED = ["deal", "stage", "amount", "last_activity", "close_date", "next_step"]


def stop(message):
    print("Cannot build the report. " + message)
    sys.exit(2)


def money(value):
    return "{:,.0f}".format(value)


def parse_date(text, line, column):
    if not text:
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:
        stop("Row %d has %r in %s. Write dates as YYYY-MM-DD." % (line, text, column))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Pipeline report from a CSV of deals.")
    parser.add_argument("deals", help="CSV file of deals")
    parser.add_argument("--today", default="", help="date to measure from, YYYY-MM-DD (default is today)")
    parser.add_argument("--target", type=float, default=0, help="sales target for the period, as a number")
    parser.add_argument("--stale-days", type=int, default=14, help="days without contact before a deal is stale (default 14)")
    parser.add_argument("--stages", default="", help='open stages and chances such as "new=0.1,demo=0.4,quote=0.7"')
    args = parser.parse_args()

    today = date.today()
    if args.today:
        try:
            today = date.fromisoformat(args.today)
        except ValueError:
            stop("The date %r is not written as YYYY-MM-DD." % args.today)

    stages = DEFAULT_STAGES
    if args.stages.strip():
        stages = []
        for part in args.stages.split(","):
            if "=" not in part:
                stop("The stage entry %r has no equals sign. Write it as name=chance." % part.strip())
            name, chance = part.split("=", 1)
            try:
                value = float(chance)
            except ValueError:
                value = -1
            if not 0 <= value <= 1:
                stop("The stage %r needs a chance between 0 and 1." % name.strip())
            stages.append((name.strip().lower(), value))
    chance_of = dict(stages)

    try:
        with open(args.deals, newline="", encoding="utf-8-sig") as fh:
            raw_rows = list(csv.DictReader(fh))
    except OSError as err:
        stop("The file could not be opened (%s)." % err.strerror)
    if not raw_rows:
        stop("The file has no rows under the header.")

    open_deals, won, lost = [], [], []
    for line, raw in enumerate(raw_rows, 2):
        row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()}
        if line == 2:
            missing = [c for c in NEEDED if c not in row]
            if missing:
                stop("The header is missing these columns: " + ", ".join(missing) + ".")
        if not row["deal"]:
            continue
        stage = row["stage"].lower()
        cleaned = re.sub(r"[^0-9.]", "", row["amount"])
        try:
            amount = float(cleaned) if cleaned else 0.0
        except ValueError:
            stop("Row %d has %r in amount. Use a number." % (line, row["amount"]))
        record = {
            "deal": row["deal"], "stage": stage, "amount": amount,
            "last": parse_date(row["last_activity"], line, "last_activity"),
            "close": parse_date(row["close_date"], line, "close_date"),
            "next": row["next_step"], "reason": row.get("reason", ""),
        }
        if stage == "won":
            won.append(record)
        elif stage == "lost":
            lost.append(record)
        elif stage in chance_of:
            open_deals.append(record)
        else:
            stop("Row %d has the stage %r. Known stages: %s, won, lost. Pass --stages to use your own."
                 % (line, row["stage"], ", ".join(n for n, _ in stages)))

    print("Pipeline as of %s" % today.isoformat())
    print()
    print("| Stage | Deals | Amount | Chance | Weighted |")
    print("|---|---|---|---|---|")
    open_total = weighted_total = 0.0
    for name, chance in stages:
        rows = [d for d in open_deals if d["stage"] == name]
        amount = sum(d["amount"] for d in rows)
        open_total += amount
        weighted_total += amount * chance
        print("| %s | %d | %s | %d percent | %s |"
              % (name.capitalize(), len(rows), money(amount), round(chance * 100), money(amount * chance)))
    print("| Open total | %d | %s |  | %s |" % (len(open_deals), money(open_total), money(weighted_total)))

    won_total = sum(d["amount"] for d in won)
    closed = len(won) + len(lost)
    win_rate = (len(won) / closed) if closed else None
    print()
    print("Won %d deals worth %s. Lost %d." % (len(won), money(won_total), len(lost)))
    if win_rate is None:
        print("Win rate not known yet, because no deal in this file is closed.")
    else:
        print("Win rate %d percent of closed deals (%d of %d)." % (round(win_rate * 100), len(won), closed))
        if closed < 10:
            print("That is a small sample, so treat the win rate as a rough guide.")

    if args.target > 0:
        gap = args.target - won_total
        print()
        if gap <= 0:
            print("Target %s is met. Won so far %s." % (money(args.target), money(won_total)))
        else:
            cover = open_total / gap
            print("Target %s. Still to win %s. Open pipeline covers that %.1f times." % (money(args.target), money(gap), cover))
            if win_rate:
                need = 1 / win_rate
                verdict = "enough" if cover >= need else "not enough"
                print("At your win rate you need about %.1f times, so coverage is %s." % (need, verdict))
            else:
                print("With no win rate yet, 3 times is a common starting point.")
            print("The weighted forecast adds %s, which would bring the period to %s."
                  % (money(weighted_total), money(won_total + weighted_total)))

    flagged = []
    for d in open_deals:
        flags = []
        if d["last"] is None:
            flags.append("No last contact date")
        elif (today - d["last"]).days > args.stale_days:
            flags.append("Stale, %d days since contact" % (today - d["last"]).days)
        if d["close"] is None:
            flags.append("No close date")
        elif d["close"] < today:
            flags.append("Close date passed on %s" % d["close"].isoformat())
        if not d["next"]:
            flags.append("No next step")
        if d["amount"] == 0:
            flags.append("No amount")
        if flags:
            flagged.append((len(flags), d, flags))
    flagged.sort(key=lambda f: (-f[0], -f[1]["amount"]))
    print()
    print("Deals that need attention (%d of %d open)" % (len(flagged), len(open_deals)))
    if flagged:
        print()
        print("| Deal | Stage | Amount | What is wrong |")
        print("|---|---|---|---|")
        for _, d, flags in flagged:
            print("| %s | %s | %s | %s |" % (d["deal"], d["stage"].capitalize(), money(d["amount"]), ". ".join(flags)))
        at_risk = sum(f[1]["amount"] for f in flagged)
        if open_total:
            print()
            print("%s of the open pipeline (%d percent) sits in flagged deals." % (money(at_risk), round(100 * at_risk / open_total)))

    reasons = {}
    for d in lost:
        key = d["reason"] or "No reason recorded"
        reasons[key] = reasons.get(key, 0) + 1
    if reasons:
        print()
        print("| Why deals were lost | Count |")
        print("|---|---|")
        for key in sorted(reasons, key=lambda k: (-reasons[k], k)):
            print("| %s | %d |" % (key, reasons[key]))
    print()
    print("The chances per stage are defaults. Replace them with your own history when you have it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
