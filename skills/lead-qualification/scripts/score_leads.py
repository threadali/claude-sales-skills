#!/usr/bin/env python3
"""Score a lead list for fit and print it best first. Standard library only.

Usage:
    python scripts/score_leads.py leads.csv

The CSV needs a header row with these columns:
    name, company, role_level, company_fit, signal, engaged, reachable, opted_out

    role_level   decision | senior | manager | other
    company_fit  3 (meets every must have), 2 (misses one), 1 (misses two), 0 (outside)
    signal       verified | inferred | none
    engaged      yes | no   (they replied or asked a question)
    reachable    yes | no   (a verified work email or a direct line)
    opted_out    yes | no

An optional column red_flag with the value stop also removes a lead.
Exit code 0 means the list was scored, 2 means the input needs fixing.
"""
import csv
import sys

ROLE = {"decision": 3, "senior": 2, "manager": 1, "other": 0}
SIGNAL = {"verified": 2, "inferred": 1, "none": 0}
YESNO = {"yes": 1, "no": 0, "y": 1, "n": 0, "true": 1, "false": 0, "1": 1, "0": 0, "": 0}
NEEDED = ["name", "company", "role_level", "company_fit", "signal", "engaged", "reachable", "opted_out"]
TIERS = [
    (8, "A", "Personal message this week"),
    (6, "B", "Standard sequence"),
    (4, "C", "Nurture with a light touch"),
    (0, "D", "Do not contact now"),
]


def stop(message):
    print("Cannot score this list. " + message)
    sys.exit(2)


def pick(table, value, column, line):
    key = (value or "").strip().lower()
    if key not in table:
        choices = ", ".join(k for k in table if k and len(k) > 1)
        stop("Row %d has %r in %s. Use one of these: %s." % (line, value, column, choices))
    return table[key]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if len(sys.argv) == 2 else 2
    try:
        with open(sys.argv[1], newline="", encoding="utf-8-sig") as fh:
            raw_rows = list(csv.DictReader(fh))
    except OSError as err:
        stop("The file could not be opened (%s)." % err.strerror)
    if not raw_rows:
        stop("The file has no rows under the header.")

    scored, removed = [], []
    for line, raw in enumerate(raw_rows, 2):
        row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()}
        if line == 2:
            missing = [c for c in NEEDED if c not in row]
            if missing:
                stop("The header is missing these columns: " + ", ".join(missing) + ".")
        if not row["name"] and not row["company"]:
            continue
        role = pick(ROLE, row["role_level"], "role_level", line)
        try:
            fit = int(row["company_fit"])
        except ValueError:
            fit = -1
        if fit not in (0, 1, 2, 3):
            stop("Row %d has %r in company_fit. Use 0, 1, 2 or 3." % (line, row["company_fit"]))
        signal = pick(SIGNAL, row["signal"], "signal", line)
        engaged = pick(YESNO, row["engaged"], "engaged", line)
        reach = pick(YESNO, row["reachable"], "reachable", line)
        opted = pick(YESNO, row["opted_out"], "opted_out", line)

        reason = ""
        if opted:
            reason = "Opted out"
        elif row.get("red_flag", "").lower() == "stop":
            reason = "Red flag check said stop"
        elif fit == 0:
            reason = "Outside the customer profile"
        if reason:
            removed.append((row["name"], row["company"], reason))
            continue

        score = role + fit + signal + engaged + reach
        tier, step = next((t, s) for floor, t, s in TIERS if score >= floor)
        scored.append((score, role, row["name"], row["company"], fit, signal, engaged, reach, tier, step))

    scored.sort(key=lambda r: (-r[0], -r[1], r[2].lower()))

    print("| Rank | Lead | Company | Role | Fit | Signal | Engaged | Reach | Score | Tier | Suggested next step |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for rank, r in enumerate(scored, 1):
        score, role, name, company, fit, signal, engaged, reach, tier, step = r
        print("| %d | %s | %s | %d | %d | %d | %d | %d | %d | %s | %s |"
              % (rank, name, company, role, fit, signal, engaged, reach, score, tier, step))

    if removed:
        print()
        print("| Removed | Company | Reason |")
        print("|---|---|---|")
        for name, company, reason in removed:
            print("| %s | %s | %s |" % (name, company, reason))

    counts = {t: sum(1 for r in scored if r[8] == t) for t in "ABCD"}
    print()
    print("%d leads scored. A %d, B %d, C %d, D %d. Removed %d."
          % (len(scored), counts["A"], counts["B"], counts["C"], counts["D"], len(removed)))
    print("Scores are suggestions. A person confirms each row before anyone is contacted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
