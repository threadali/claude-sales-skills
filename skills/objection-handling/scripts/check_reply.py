#!/usr/bin/env python3
"""Check a reply to an objection before a person approves it. Standard library only.

Usage:
    python scripts/check_reply.py reply.txt
    python scripts/check_reply.py reply.txt --max-words 60

The file holds the reply as it would be sent. A greeting on the first line and a short
name on the last line are not counted. The script points at wording that tends to turn
a reply into an argument, a discount or a promise. It cannot tell whether the reply
answers the real concern, so read it next to the buyer's message.
Exit code 0 means nothing to fix, 1 means at least one problem, 2 means the file could not be read.
"""
import argparse
import re
import sys
from pathlib import Path

GREETING = re.compile(r"^(hi|hello|hey|dear|good (morning|afternoon))\b.{0,40}$", re.I)
CHECKS = [
    ("Accept then argue", "FIX", r"\b(?:understand|hear you|appreciate|agree|fair|respect)\b[^.?!]{0,60}\b(?:but|however)\b",
     "the but cancels the first half. End the sentence, then ask"),
    ("Discount offered", "FIX", r"\b\d+ ?(?:%|percent) (?:off|discount)|\bdiscount\b|\b(?:lower|reduce|drop|cut) (?:the|our|my) price\b|\bbest price\b",
     "trade scope or terms, do not cut the price"),
    ("Promise", "FIX", r"\b(?:guarantee\w*|promise|definitely|always works|no risk|risk[- ]free|immediately)\b",
     "say what you will do and how it is checked"),
    ("Pressure", "FIX", r"\b(?:if you sign by|only (?:until|today|a few)|last chance|before it is too late|limited (?:time|spots)|offer ends)\b",
     "remove it unless the date is real and explained"),
    ("Claim about others", "NOTE", r"\b(?:most|many|all|our) (?:of our )?(?:clients|customers|companies)\b|\bstudies\b|\bresearch shows\b",
     "name a true case or remove it"),
    ("Runs down a rival", "FIX", r"\b(?:they|your (?:current )?(?:agency|supplier|provider)) (?:are|is|were|was) (?:bad|cheap|slow|overpriced|wrong|failing)\b",
     "ask what works and what does not"),
    ("Defensive wording", "NOTE", r"\b(?:actually|to be honest|with respect|as i (?:said|mentioned|explained)|obviously|clearly)\b", "cut it"),
    ("Empty close", "NOTE", r"\b(?:just let me know|let me know your thoughts|any thoughts|hope that helps|feel free to)\b", "end with the one question"),
]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Check a reply to an objection.")
    parser.add_argument("reply", help="text file with the reply")
    parser.add_argument("--max-words", type=int, default=90, help="longest reply (default 90, for email)")
    args = parser.parse_args()
    try:
        lines = Path(args.reply).read_text(encoding="utf-8-sig").replace("\u2019", "'").splitlines()
    except (OSError, UnicodeDecodeError):
        print("Cannot check this reply. The file could not be read as text.")
        return 2
    lines = [l.strip() for l in lines if l.strip()]
    if lines and lines[0].lower().startswith("subject:"):
        lines = lines[1:]
    if lines and GREETING.match(lines[0]):
        lines = lines[1:]
    if len(lines) > 1 and len(lines[-1].split()) <= 3 and not lines[-1].endswith((".", "?", "!")):
        lines = lines[:-1]
    text = " ".join(lines)
    count = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9',.]*", text))
    if not count:
        print("Cannot check this reply. The file is empty.")
        return 2

    rows = [("Length", "OK" if count <= args.max_words else "FIX", "%d words, aim for %d or fewer" % (count, args.max_words))]
    asks = text.count("?")
    rows.append(("Asks something", "FIX" if asks == 0 else ("OK" if asks <= 2 else "FIX"),
                 "no question, so the real concern stays hidden" if asks == 0 else
                 "%d question%s%s" % (asks, "" if asks == 1 else "s", "" if asks <= 2 else ", keep the one that matters")))
    for name, level, pattern, fix in CHECKS:
        found = [m.group(0) for m in re.finditer(pattern, text, re.I)]
        rows.append((name, level if found else "OK", '"%s". %s' % ('", "'.join(found[:3]), fix) if found else "none found"))

    print("| Check | Result | Detail |")
    print("|---|---|---|")
    for row in rows:
        print("| %s | %s | %s |" % row)
    fixes = sum(r[1] == "FIX" for r in rows)
    notes = sum(r[1] == "NOTE" for r in rows)
    print()
    if fixes:
        print("Result: FIX %d problem%s. %d to consider." % (fixes, "" if fixes == 1 else "s", notes))
        return 1
    print("Result: PASS. %d to consider. A person still reads and approves it before it is sent." % notes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
