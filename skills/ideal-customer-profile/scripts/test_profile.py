#!/usr/bin/env python3
"""Test the must haves of a customer profile on past customers. Standard library only.

Usage:
    python scripts/test_profile.py customers.csv

The CSV needs a header row with customer, group and one column for each trait.
    group    best or won, worst or lost. Any other word is left out and counted
    trait    yes, no, or empty when it is not known

It shows how often each trait appears in the good group and in the bad one.
A handful of customers is a hint and not a proof, and the script says so.
Exit code 0 means the table was printed, 2 means the input needs fixing.
"""
import csv
import sys

GOOD = {"best", "won", "good"}
BAD = {"worst", "lost", "bad"}
YES = {"yes", "y", "true", "1"}
NO = {"no", "n", "false", "0"}


def stop(message):
    print("Cannot test this profile. " + message)
    sys.exit(2)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if len(sys.argv) == 2 else 2
    try:
        with open(sys.argv[1], newline="", encoding="utf-8-sig") as fh:
            reader = csv.DictReader(fh)
            names = [(n or "").strip() for n in reader.fieldnames or []]
            raw = [{(k or "").strip(): (v or "").strip() for k, v in row.items() if not isinstance(v, list)}
                   for row in reader]
    except OSError as err:
        stop("The file could not be opened (%s)." % err.strerror)
    if "customer" not in names or "group" not in names:
        stop("The header needs the columns customer and group.")
    traits = [n for n in names if n and n not in ("customer", "group")]
    if not traits:
        stop("Add at least one trait column.")

    good, bad, left = [], [], 0
    for line, row in enumerate(raw, 2):
        group = row["group"].lower()
        for t in traits:
            value = row.get(t, "").lower()
            if value and value not in YES | NO:
                stop("Row %d has %r in %s. Use yes, no or leave it empty." % (line, row[t], t))
        if group in GOOD:
            good.append(row)
        elif group in BAD:
            bad.append(row)
        else:
            left += 1
    if not good or not bad:
        stop("Both groups are needed. Found %d good and %d bad." % (len(good), len(bad)))

    def count(rows, trait):
        known = [r[trait].lower() for r in rows if r.get(trait)]
        return sum(v in YES for v in known), len(known)

    print("| Trait | Good customers | Bad customers | Gap | Reading |")
    print("|---|---|---|---|---|")
    for t in traits:
        (g, gn), (b, bn) = count(good, t), count(bad, t)
        if not gn or not bn:
            print("| %s | %d of %d | %d of %d |  | Not enough known |" % (t, g, gn, b, bn))
            continue
        gap = 100.0 * g / gn - 100.0 * b / bn
        reading = "Separates them" if gap >= 50 else "Leans the right way" if gap >= 20 else \
            "Points the wrong way" if gap <= -20 else "Tells you little"
        print("| %s | %d of %d | %d of %d | %+.0f points | %s |" % (t, g, gn, b, bn, gap, reading))

    print()
    print("| Customer | Group | Traits met | Not known |")
    print("|---|---|---|---|")
    for row in good + bad:
        met = sum(row.get(t, "").lower() in YES for t in traits)
        unknown = sum(not row.get(t) for t in traits)
        print("| %s | %s | %d of %d | %s |" % (row["customer"], row["group"], met, len(traits), unknown or ""))

    total = len(good) + len(bad)
    print()
    print("%d good, %d bad, %d left out." % (len(good), len(bad), left))
    if total < 20:
        print("That is a small sample, so one customer can change a reading. Treat it as a hint.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
