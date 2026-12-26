#!/usr/bin/env python3
"""Check the question list for a discovery call. Standard library only.

Usage:
    python scripts/check_questions.py questions.txt
    python scripts/check_questions.py questions.txt --minutes 20

One question per line, in the order you plan to ask. Numbers and bullets in front are
ignored, and so are lines that start with a hash. It marks questions that can be
answered with yes or no, that lead, that hold two questions or that run long, and it
names areas nothing on the list covers. It reads wording only, so decide yourself.
Exit code 0 means nothing to fix, 1 means at least one problem, 2 means the file could not be read.
"""
import argparse
import re
import sys
from pathlib import Path

WH = r"(?:how|what|why|where|when|who|which)"
OPEN = re.compile(r"^(?:(?:and|so|if [^,]+,|when [^,]+,|of [^,]+,)\s*)*(?:" + WH +
                  r"|tell me|walk me|talk me|describe|is there (?:a|any)|(?:can|could|would) you (?:walk|talk|tell|show|describe))\b", re.I)
LEADING = re.compile(r"\b(would(?:n't| not)? you agree|don't you|isn't (?:it|that)|surely|wouldn't it be)\b|, right\?$", re.I)
SECOND = re.compile(r"(?:,| and| or)\s+(?:and |or )?" + WH + r"\s+(?:\w+\s+){0,2}(?:is|are|was|were|do|does|did|would|will|can|much|many|long|happened)\b", re.I)
BLUNT = [
    (r"\bwhat(?:'s| is) your budget\b", 'blunt, try "is there a range in mind"'),
    (r"\bare you the (?:decision maker|person who decides)\b", 'puts them on the spot, try "who else would want a say"'),
    (r"\bkeeps you (?:up|awake) at night\b", 'a cliche, try "where does it break down"'),
    (r"\bpain points?\b", 'sales talk, say "problem" or use their word'),
]
AREAS = [
    ("Problem", r"\b(problem|break|wrong|difficult|stuck|slow|give up|gave up|gives up)\w*"),
    ("Recent example", r"\b(last time|recent|example|walk me through)\b"),
    ("Cost", r"\b(cost|worth|lose|losing|hours|spend on (?:it|this|that))\b"),
    ("What they tried", r"\b(tried|before|last supplier|so far)\b"),
    ("If nothing changes", r"\b(nothing changes|do nothing|leave it|stays? the same|in six months)\b"),
    ("Result wanted", r"\b(fixed|success|worked|different|result|know it)\b"),
    ("People", r"\b(who else|want a say|involved|against)\b"),
    ("How they decide", r"\b(decisions?|decide|approve\w*|process|sign)\b"),
    ("Money", r"\b(budget|range|price|paid for|spending)\b"),
    ("Timing", r"\b(date|deadline|when|by when|timing|start)\b"),
]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Check a discovery call question list.")
    parser.add_argument("questions", help="text file with one question per line")
    parser.add_argument("--minutes", type=int, default=30, help="length of the call (default 30)")
    parser.add_argument("--max-words", type=int, default=20, help="longest sensible question (default 20)")
    args = parser.parse_args()
    try:
        raw = Path(args.questions).read_text(encoding="utf-8-sig").splitlines()
    except (OSError, UnicodeDecodeError):
        print("Cannot check these questions. The file could not be read as text.")
        return 2
    items = [re.sub(r"^\s*(?:[-*]|\d+[.)])\s*", "", l).strip().replace("\u2019", "'") for l in raw if not l.lstrip().startswith("#")]
    items = [i for i in items if i]
    if not items:
        print("Cannot check these questions. The file is empty.")
        return 2

    fixes = 0
    print("| Number | Question | Result | Why |")
    print("|---|---|---|---|")
    for n, q in enumerate(items, 1):
        why = []
        if LEADING.search(q):
            why.append("leads the buyer")
        elif not OPEN.match(q):
            why.append("can be answered with yes or no")
        if q.count("?") > 1 or SECOND.search(re.sub(r"^(?:if|when|of) [^,]+,", "", q, flags=re.I)):
            why.append("more than one question")
        count = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9']*", q))
        if count > args.max_words:
            why.append("%d words" % count)
        why += [note for pattern, note in BLUNT if re.search(pattern, q, re.I)]
        fixes += bool(why)
        print("| %d | %s | %s | %s |" % (n, q.replace("|", "/"), "FIX" if why else "OK", ", ".join(why)))

    text = "\n".join(items)
    blank = [name for name, pattern in AREAS if not re.search(pattern, text, re.I)]
    print()
    print("Areas nothing on the list covers. %s." % (", ".join(blank) if blank else "None"))
    room = max(1, args.minutes // 3)
    print("%d questions for %d minutes. About %d fit, so %s."
          % (len(items), args.minutes, room, "choose which to drop" if len(items) > room else "there is room to follow answers"))
    print("The areas are matched by words, so check them by eye.")
    return 1 if fixes or blank else 0


if __name__ == "__main__":
    sys.exit(main())
