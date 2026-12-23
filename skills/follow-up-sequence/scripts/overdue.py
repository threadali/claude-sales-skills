#!/usr/bin/env python3
"""List the follow ups that are overdue, due today or coming up. Standard library only.

Usage:
    python scripts/overdue.py leads.csv
    python scripts/overdue.py leads.csv --today 2026-01-20

The CSV needs a header row with these columns:
    name, company, stage, stage_date, touches

    stage       outreach | call | proposal | nurture
    stage_date  the day the stage began, as YYYY-MM-DD
                (first email sent, call held, proposal sent, moved to nurture)
    touches     how many follow ups have gone out since that day

Exit code 0 means the list was read, 2 means the input needs fixing.
"""
import argparse
import csv
import sys
from datetime import date, timedelta

# Days after stage_date on which each follow up is due.
RULES = {
    "outreach": {
        "working_days": True,
        "steps": [
            (5, "Second email with a new angle"),
            (10, "Third email that closes the loop"),
        ],
        "done": "Sequence finished. Move to nurture",
    },
    "call": {
        "working_days": False,
        "steps": [
            (1, "Recap with the agreed next step"),
            (5, "One useful fact tied to what they said"),
            (12, "Check the next step, offer a smaller one"),
        ],
        "done": "No reply after three. Move to nurture",
    },
    "proposal": {
        "working_days": False,
        "steps": [
            (2, "Confirm it arrived with one easy question"),
            (5, "One new useful fact, no pressure"),
            (10, "Offer a 15 minute walk through or a smaller scope"),
            (17, "Close the loop and set a review date"),
        ],
        "done": "Loop closed. Move to nurture",
    },
}
NURTURE_GAP = 90
NEEDED = ["name", "company", "stage", "stage_date", "touches"]


def stop(message):
    print("Cannot read this list. " + message)
    sys.exit(2)


def add_working_days(start, count):
    current = start
    while count > 0:
        current += timedelta(days=1)
        if current.weekday() < 5:
            count -= 1
    return current


def off_weekend(day):
    while day.weekday() >= 5:
        day += timedelta(days=1)
    return day


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="List the follow ups that are due.")
    parser.add_argument("leads", help="CSV file of open leads")
    parser.add_argument("--today", default="", help="date to measure from, YYYY-MM-DD (default is today)")
    args = parser.parse_args()

    today = date.today()
    if args.today:
        try:
            today = date.fromisoformat(args.today)
        except ValueError:
            stop("The date %r is not written as YYYY-MM-DD." % args.today)
    try:
        with open(args.leads, newline="", encoding="utf-8-sig") as fh:
            raw_rows = list(csv.DictReader(fh))
    except OSError as err:
        stop("The file could not be opened (%s)." % err.strerror)
    if not raw_rows:
        stop("The file has no rows under the header.")

    due, finished = [], []
    for line, raw in enumerate(raw_rows, 2):
        row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()}
        if line == 2:
            missing = [c for c in NEEDED if c not in row]
            if missing:
                stop("The header is missing these columns: " + ", ".join(missing) + ".")
        if not row["name"] and not row["company"]:
            continue
        stage = row["stage"].lower()
        if stage not in RULES and stage != "nurture":
            stop("Row %d has the stage %r. Use outreach, call, proposal or nurture." % (line, row["stage"]))
        try:
            began = date.fromisoformat(row["stage_date"])
        except ValueError:
            stop("Row %d has the date %r. Write dates as YYYY-MM-DD." % (line, row["stage_date"]))
        if not row["touches"].isdigit():
            stop("Row %d has %r in touches. Use a whole number, 0 or more." % (line, row["touches"]))
        sent = int(row["touches"])

        note = ""
        if stage == "nurture":
            when = off_weekend(began + timedelta(days=NURTURE_GAP * (sent + 1)))
            action = "One useful note with no ask"
        else:
            rule = RULES[stage]
            if sent >= len(rule["steps"]):
                finished.append((row["name"], row["company"], stage, sent, rule["done"]))
                continue
            offset, action = rule["steps"][sent]
            if rule["working_days"]:
                when = add_working_days(began, offset)
            else:
                when = off_weekend(began + timedelta(days=offset))
            if stage == "proposal" and (today - began).days > 14:
                note = "Open %d days" % (today - began).days
        due.append(((today - when).days, row["name"], row["company"], stage, sent, action, when, note))

    due.sort(key=lambda r: (-r[0], r[1].lower()))
    groups = [
        ("Overdue", [r for r in due if r[0] > 0]),
        ("Due today", [r for r in due if r[0] == 0]),
        ("Coming up in the next 7 days", [r for r in due if -7 <= r[0] < 0]),
    ]
    print("Follow ups as of %s" % today.isoformat())
    for title, rows in groups:
        print()
        print("%s (%d)" % (title, len(rows)))
        if not rows:
            continue
        print()
        print("| Lead | Company | Stage | Sent | Next touch | Due | Days late | Note |")
        print("|---|---|---|---|---|---|---|---|")
        for late, name, company, stage, sent, action, when, note in rows:
            print("| %s | %s | %s | %d | %s | %s | %s | %s |"
                  % (name, company, stage, sent, action, when.isoformat(), late if late > 0 else "", note))
    later = [r for r in due if r[0] < -7]
    print()
    print("Later than 7 days (%d)" % len(later))
    if finished:
        print()
        print("Sequence finished (%d)" % len(finished))
        print()
        print("| Lead | Company | Stage | Sent | What to do |")
        print("|---|---|---|---|---|")
        for name, company, stage, sent, action in finished:
            print("| %s | %s | %s | %d | %s |" % (name, company, stage, sent, action))
    print()
    print("Every touch is a draft for a person to approve. An opt out or a clear no ends the sequence at once.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
