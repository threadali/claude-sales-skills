#!/usr/bin/env python3
"""Point at the lines of a call worth reading closely. Standard library only.

Usage:
    python scripts/call_points.py transcript.txt --seller Ali
    python scripts/call_points.py transcript.txt --seller "Ali,Sam" --long-turn 80

It numbers every turn, sorts the seller's questions into open, closed, leading and
stacked, and lists the buyer and seller lines that hold a number, a worry, a soft
answer, a person, a promise or a pitch. It judges nothing. Word matching misses
things and flags harmless lines, so read each turn it points at, and the turns
around it, before you write a finding. Same transcript layout as talk_ratio.py.
Exit code 0 means the transcript was read, 2 means the input needs fixing.
"""
import argparse
import re
import sys

from talk_ratio import count_words, read_turns, stop

OPEN_START = re.compile(r"^(?:\W*(?:and|so|but|then|ok|okay|well|now)\b\W*)?"
                        r"(?:\w+ ){0,2}?(?:how|what|why|where|when|who|which|tell me|walk me|describe)\b", re.I)
LEADING = re.compile(r"\b(would you agree|don't you|wouldn't you|isn't (?:it|that)|surely)\b|, right\?$", re.I)

BUYER = [
    ("number", r"\d|\b(two|three|four|five|six|seven|eight|nine|ten|twelve|fifteen|twenty|thirty|forty|fifty|sixty|"
               r"seventy|eighty|ninety|hundred|thousand|million|dozen|half|quarter|third|percent|twice)\b"),
    ("worry", r"\b(worr\w+|concern\w*|risk\w*|afraid|nervous|burned|problem\w*|annoy\w*|frustrat\w*|struggl\w*|"
              r"not sure|(?:do not|don't) want|hardly|difficult|failed)\b"),
    ("soft answer", r"\b(send (?:me|us|something|it|over)|think about it|get back to you|sounds good|"
                    r"we(?: will|'ll) see|interesting|let me check)\b|^\W*sure\b"),
    ("person", r"\b(boss|partner|manager|director|board|finance|procurement|legal|owner|ceo|cfo|cto|head of \w+)\b"),
    ("timing", r"\b(january|february|march|april|june|july|august|september|october|november|december|"
               r"next (?:week|month|quarter|year)|this (?:month|quarter|year)|deadline|urgent|month project)\b"),
]
SELLER = [
    ("pitch", r"\b(?:we (?:are|do|have|offer|help|build|rebuild|provide|specialise|specialize|work with)|"
              r"our (?:platform|product|service|team|tool|software|solution|company|clients|customers))\b"),
    ("promise", r"\b(guarantee\w*|definitely|absolutely|no problem|easily|always|promise|100 percent|we can do that)\b"),
    ("price", r"\b(pric(?:e|es|ing)|discount|fee|per month|a month|quote)\b"),
    ("weak wording", r"\b(just|sort of|kind of|hopefully|i guess|obviously|to be honest)\b"),
]


def questions_in(text):
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip().endswith("?")]


def kind_of(question):
    if LEADING.search(question):
        return "leading"
    if any(OPEN_START.match(part.strip()) for part in question.split(",")):
        return "open"
    return "closed"


def tags(text, rules):
    return [name for name, pattern in rules if re.search(pattern, text, re.I)]


def cell(text, limit=170):
    text = text.replace("|", "/")
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + " ..."


def table(title, head, rows):
    print("%s (%d)" % (title, len(rows)))
    if rows:
        print()
        print("| " + " | ".join(head) + " |")
        print("|" + "---|" * len(head))
        for row in rows:
            print("| " + " | ".join(str(c) for c in row) + " |")
    print()


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Point at the lines of a call worth reading closely.")
    parser.add_argument("transcript", help="text file with speaker labels")
    parser.add_argument("--seller", required=True, help="name of the seller, or several separated by commas")
    parser.add_argument("--long-turn", type=int, default=100, help="words in a seller turn before it is listed (default 100)")
    args = parser.parse_args()

    turns = read_turns(args.transcript)
    wanted = [n.strip().lower() for n in args.seller.split(",") if n.strip()]
    if not any(speaker.lower() in wanted for speaker, _ in turns):
        stop("The seller %r is not a speaker in this file. Speakers found: %s."
             % (args.seller, ", ".join(sorted(set(s for s, _ in turns)))))
    total = sum(count_words(said) for _, said in turns) or 1

    asked, buyer_rows, seller_rows, buyer_questions = [], [], [], []
    kinds = {"open": 0, "closed": 0, "leading": 0}
    stacked = done = 0
    first_pitch = None
    for number, (speaker, said) in enumerate(turns, 1):
        place = round(100.0 * done / total)
        done += count_words(said)
        found = questions_in(said)
        if speaker.lower() in wanted:
            if len(found) > 1:
                stacked += 1
            for q in found:
                kind = kind_of(q)
                kinds[kind] += 1
                asked.append((number, kind + (", stacked" if len(found) > 1 else ""), cell(q)))
            why = tags(said, SELLER)
            if "pitch" in why and first_pitch is None:
                first_pitch = (number, place)
            if count_words(said) > args.long_turn:
                why.insert(0, "long turn, %d words" % count_words(said))
            if why:
                seller_rows.append((number, "%d percent" % place, ", ".join(why), cell(said)))
        else:
            for q in found:
                buyer_questions.append((number, cell(q)))
            why = tags(said, BUYER)
            if why:
                buyer_rows.append((number, "%d percent" % place, ", ".join(why), cell(said)))

    print("Seller questions. %d open, %d closed, %d leading. %d turns with more than one question."
          % (kinds["open"], kinds["closed"], kinds["leading"], stacked))
    if first_pitch:
        print("First pitch wording at turn %d, %d percent of the way through the words." % first_pitch)
    else:
        print("No pitch wording found in the seller's turns.")
    print()
    table("Seller questions", ["Turn", "Kind", "Question"], asked)
    table("Buyer lines to read", ["Turn", "Place", "Why", "Line"], buyer_rows)
    table("Questions the buyer asked", ["Turn", "Question"], buyer_questions)
    table("Seller lines to read", ["Turn", "Place", "Why", "Line"], seller_rows)
    print("These are pointers, not findings. Read each turn in full, with the turns around it, before you use it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
