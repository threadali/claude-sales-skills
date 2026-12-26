#!/usr/bin/env python3
"""Measure who talked, who asked and how long the longest stretch was in a call transcript.
Standard library only.

Usage:
    python scripts/talk_ratio.py transcript.txt --seller Ali
    python scripts/talk_ratio.py transcript.txt --seller "Ali,Sam"

The transcript is plain text with one speaker label per turn, such as
    Ali: Thanks for making the time.
    [00:01:12] Sara: Happy to.
    Sara (02:40): We lose about ten bookings a week.
Lines with no label belong to the speaker above them.
Exit code 0 means the transcript was read, 2 means the input needs fixing.
"""
import argparse
import re
import sys
from pathlib import Path

LABEL = re.compile(
    r"^\s*(?:\[?\(?\d{1,2}:\d{2}(?::\d{2})?\)?\]?\s*[-]?\s*)?"   # optional time before the name
    r"([A-Za-z][A-Za-z0-9 .'_-]{0,39}?)"                          # the speaker
    r"(?:\s*[\[(]\d{1,2}:\d{2}(?::\d{2})?[\])])?"                 # optional time after the name
    r"\s*:\s+(\S.*)$"
)
NEXT_STEP = re.compile(
    r"\b(monday|tuesday|wednesday|thursday|friday|tomorrow|next week|this week|calendar|invite|"
    r"send (you|me|over)|by (the )?(end of|monday|tuesday|wednesday|thursday|friday)|"
    r"next step|follow up|book(ed)? (a|the|in)|schedule|proposal)\b", re.I)


def stop(message):
    print("Cannot read this transcript. " + message)
    sys.exit(2)


def count_words(text):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\u2019]*", text))


def read_turns(path):
    """Return the transcript as a list of [speaker, text]. call_points.py uses this too."""
    try:
        text = Path(path).read_text(encoding="utf-8-sig")
    except OSError as err:
        stop("The file could not be opened (%s)." % err.strerror)

    turns = []  # [speaker, text]
    for line in text.replace("\r\n", "\n").split("\n"):
        if not line.strip():
            continue
        match = LABEL.match(line)
        if match:
            turns.append([match.group(1).strip(), match.group(2).strip()])
        elif turns:
            turns[-1][1] += " " + line.strip()
    if not turns:
        stop("No speaker labels were found. Each turn should start with a name and a colon.")

    # A label seen once in a long call is usually a stray colon inside a sentence. Fold it back.
    seen = {}
    for speaker, _ in turns:
        seen[speaker] = seen.get(speaker, 0) + 1
    if len(seen) > 2 and len(turns) > 6:
        merged = []
        for speaker, said in turns:
            if seen[speaker] == 1 and merged:
                merged[-1][1] += " " + speaker + ": " + said
            else:
                merged.append([speaker, said])
        turns = merged
    return turns


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Talk share, questions and longest stretch per speaker.")
    parser.add_argument("transcript", help="text file with speaker labels")
    parser.add_argument("--seller", default="", help="name of the seller, or several separated by commas")
    parser.add_argument("--max-share", type=int, default=50, help="highest seller talk share in percent (default 50)")
    parser.add_argument("--max-stretch", type=int, default=150, help="longest seller turn in words (default 150, about a minute)")
    parser.add_argument("--min-questions", type=int, default=6, help="fewest seller questions (default 6)")
    args = parser.parse_args()

    turns = read_turns(args.transcript)

    stats = {}
    for speaker, said in turns:
        s = stats.setdefault(speaker, {"words": 0, "turns": 0, "questions": 0, "longest": 0})
        n = count_words(said)
        s["words"] += n
        s["turns"] += 1
        s["questions"] += said.count("?")
        s["longest"] = max(s["longest"], n)
    total = sum(s["words"] for s in stats.values())
    if total == 0:
        stop("The transcript has labels but no words.")

    wanted = [n.strip().lower() for n in args.seller.split(",") if n.strip()]
    sellers = [name for name in stats if name.lower() in wanted]
    if wanted and not sellers:
        stop("The seller %r is not a speaker in this file. Speakers found: %s."
             % (args.seller, ", ".join(sorted(stats))))

    print("| Speaker | Side | Words | Talk share | Turns | Questions | Longest turn |")
    print("|---|---|---|---|---|---|---|")
    for name in sorted(stats, key=lambda n: -stats[n]["words"]):
        s = stats[name]
        side = "Seller" if name in sellers else ("Buyer" if sellers else "")
        print("| %s | %s | %d | %d percent | %d | %d | %d words |"
              % (name, side, s["words"], round(100.0 * s["words"] / total), s["turns"], s["questions"], s["longest"]))
    print()
    print("%d words in %d turns." % (total, len(turns)))

    tail = " ".join(said for _, said in turns[-max(3, len(turns) // 6):])
    found = sorted(set(m.group(0).lower() for m in NEXT_STEP.finditer(tail)))

    if sellers:
        share = round(100.0 * sum(stats[n]["words"] for n in sellers) / total)
        asked = sum(stats[n]["questions"] for n in sellers)
        longest = max(stats[n]["longest"] for n in sellers)
        print()
        print("| Check | Result | Detail |")
        print("|---|---|---|")
        print("| Seller talk share | %s | %d percent, aim for %d or less on a discovery call |"
              % ("OK" if share <= args.max_share else "WORK ON", share, args.max_share))
        print("| Seller questions | %s | %d asked, aim for %d or more |"
              % ("OK" if asked >= args.min_questions else "WORK ON", asked, args.min_questions))
        print("| Longest seller turn | %s | %d words, aim for %d or fewer |"
              % ("OK" if longest <= args.max_stretch else "WORK ON", longest, args.max_stretch))
        print("| Next step near the end | %s | %s |"
              % ("LIKELY" if found else "NOT FOUND", ", ".join(found) if found else "No date, invite or next step wording in the closing turns"))
        print()
        print("The targets are starting points for a discovery call. A demo or a walk through has more seller talk.")
    else:
        print("Pass --seller NAME to get the checks against the targets.")
    print("Counts come from the text as written. A poor transcript gives poor counts.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
