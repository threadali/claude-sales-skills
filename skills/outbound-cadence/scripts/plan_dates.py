#!/usr/bin/env python3
"""Print the send dates for an outbound cadence, skipping weekends and days off. Standard library only.

Usage:
    python scripts/plan_dates.py --start 2026-01-12
    python scripts/plan_dates.py --start 2026-01-12 --skip 2026-01-19,2026-01-20
    python scripts/plan_dates.py --start 2026-01-12 --plan "1=Email,4=Phone,8=Email" --per-day 6

Day 1 is the start date. Every later touch is counted in working days.
A custom plan is a list of day=channel pairs separated by commas.
The last line shows the load when --per-day new people start every working day.
Exit code 0 means the dates were printed, 2 means the input needs fixing.
"""
import argparse
import sys
from datetime import date, timedelta

DEFAULT_PLAN = [
    (1, "Email", "First email. One observation and one question"),
    (3, "LinkedIn", "Connection note. No pitch and no link"),
    (6, "Email", "Second email in the same thread. A new angle"),
    (8, "Phone", "One call. One voicemail under 20 seconds"),
    (9, "LinkedIn", "Short message if they connected. Skip if not"),
    (11, "Email", "Third email. Close the loop and leave the door open"),
]


def stop(message):
    print("Cannot plan these dates. " + message)
    sys.exit(2)


def parse_day(text, what):
    try:
        return date.fromisoformat(text.strip())
    except ValueError:
        stop("%s is %r. Write dates as YYYY-MM-DD." % (what, text))


def main():
    parser = argparse.ArgumentParser(description="Print the send dates for an outbound cadence.")
    parser.add_argument("--start", required=True, help="date of the first touch, YYYY-MM-DD")
    parser.add_argument("--skip", default="", help="days off to skip, comma separated, YYYY-MM-DD")
    parser.add_argument("--plan", default="", help='custom plan such as "1=Email,4=Phone,8=Email"')
    parser.add_argument("--per-day", type=int, default=4,
                        help="new people one sender starts each working day (default 4, a starting value)")
    args = parser.parse_args()
    if args.per_day < 1:
        stop("--per-day needs to be 1 or more.")

    start = parse_day(args.start, "The start date")
    off = {parse_day(d, "A skipped day") for d in args.skip.split(",") if d.strip()}

    plan = DEFAULT_PLAN
    if args.plan.strip():
        plan = []
        for part in args.plan.split(","):
            if "=" not in part:
                stop("The plan entry %r has no equals sign. Write it as day=channel." % part.strip())
            day, channel = part.split("=", 1)
            if not day.strip().isdigit() or int(day) < 1:
                stop("The plan entry %r needs a day number of 1 or more." % part.strip())
            plan.append((int(day), channel.strip(), ""))
        plan.sort()
    if plan[-1][0] > 260:
        stop("The last touch is more than a year out. Check the day numbers.")

    def working(d):
        return d.weekday() < 5 and d not in off

    first = start
    while not working(first):
        first += timedelta(days=1)
    if first != start:
        print("The start date %s is not a working day, so day 1 moves to %s." % (start.isoformat(), first.isoformat()))
        print()

    dates = {}
    day_number, current = 1, first
    last_day = plan[-1][0]
    while day_number <= last_day:
        dates[day_number] = current
        current += timedelta(days=1)
        while not working(current):
            current += timedelta(days=1)
        day_number += 1

    print("| Touch | Working day | Date | Weekday | Channel | What goes out | Note |")
    print("|---|---|---|---|---|---|---|")
    for touch, (day, channel, job) in enumerate(plan, 1):
        when = dates[day]
        note = ""
        if channel.lower().startswith("email") and when.weekday() in (0, 4):
            note = "%s send. Check your own log for the days people answer" % when.strftime("%A")
        print("| %d | %d | %s | %s | %s | %s | %s |"
              % (touch, day, when.isoformat(), when.strftime("%A"), channel, job, note))

    final = dates[last_day]
    print()
    print("%d touches over %d working days. The last one goes out on %s." % (len(plan), last_day, final.isoformat()))
    print("A reply or an opt out stops every later touch. With no reply, review this lead again on %s."
          % (final + timedelta(days=90)).isoformat())
    channels = {}
    for _, channel, _ in plan:
        channels[channel] = channels.get(channel, 0) + args.per_day
    print()
    print("The load at %d new people every working day. From working day %d on it is %d touches a day (%s)."
          % (args.per_day, last_day, args.per_day * len(plan), ", ".join("%d %s" % (n, c) for c, n in channels.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
