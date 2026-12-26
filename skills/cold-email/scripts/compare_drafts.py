#!/usr/bin/env python3
"""The paste test for a batch of cold emails. Standard library only.

Usage:
    python scripts/compare_drafts.py drafts-folder
    python scripts/compare_drafts.py email-1.txt email-2.txt email-3.txt --max-shared 20

Give it one text file per draft, in the same layout check_email.py reads. It lists
sentences that appear in more than one draft, how much each pair shares and subjects
used twice. For a batch to different companies a repeat means the line is not about
the reader. For a sequence to one person a repeat means the later email adds nothing.
Exit code 0 means nothing over the limit, 1 means something repeats, 2 means the
input needs fixing.
"""
import argparse
import re
import sys
from itertools import combinations
from pathlib import Path

from check_email import GREETING, words_of

RUN = 4  # words in a row that count as the same wording


def stop(message):
    print("Cannot compare these drafts. " + message)
    sys.exit(2)


def read_draft(path):
    try:
        lines = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n").split("\n")
    except (OSError, UnicodeDecodeError):
        stop("%s could not be read as text." % path.name)
    subject = ""
    if lines and lines[0].lower().startswith("subject:"):
        subject = lines[0].split(":", 1)[1].strip()
        lines = lines[1:]
    body = []
    for line in lines:
        if line.strip() == "--":
            break
        if GREETING.match(line.strip()) and len(words_of(line)) <= 4:
            continue
        body.append(line.strip())
    text = " ".join(l for l in body if l)
    sentences = [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if len(words_of(s)) >= 4]
    words = [w.lower() for w in words_of(text)]
    runs = set(tuple(words[i:i + RUN]) for i in range(len(words) - RUN + 1))
    return {"name": path.name, "subject": subject, "sentences": sentences, "runs": runs}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Find wording shared between cold email drafts.")
    parser.add_argument("drafts", nargs="+", help="text files, or one folder that holds them")
    parser.add_argument("--max-shared", type=int, default=20, help="share of wording two drafts may have in common, in percent (default 20)")
    args = parser.parse_args()

    paths = []
    for item in map(Path, args.drafts):
        paths.extend(sorted(item.glob("*.txt")) if item.is_dir() else [item])
    if len(paths) < 2:
        stop("At least two drafts are needed.")
    drafts = [read_draft(p) for p in paths]

    problems = 0
    where = {}
    for d in drafts:
        for s in d["sentences"]:
            place = where.setdefault(" ".join(w.lower() for w in words_of(s)), (s, []))
            if d["name"] not in place[1]:
                place[1].append(d["name"])
    repeats = [(s, names) for s, names in where.values() if len(names) > 1]
    print("Sentences in more than one draft (%d)" % len(repeats))
    if repeats:
        print()
        print("| Sentence | Drafts |")
        print("|---|---|")
        for s, names in repeats:
            print("| %s | %s |" % (s.replace("|", "/"), ", ".join(names)))
    problems += len(repeats)
    print()

    subjects = {}
    for d in drafts:
        if d["subject"]:
            subjects.setdefault(d["subject"].lower(), []).append(d["name"])
    same = [(s, n) for s, n in subjects.items() if len(n) > 1]
    print("Subjects used more than once (%d)" % len(same))
    for s, names in same:
        print('  "%s" in %s' % (s, ", ".join(names)))
    problems += len(same)
    print()

    print("| Pair | Shared wording | Result |")
    print("|---|---|---|")
    pairs = []
    for a, b in combinations(drafts, 2):
        smaller = min(len(a["runs"]), len(b["runs"]))
        share = round(100.0 * len(a["runs"] & b["runs"]) / smaller) if smaller else 0
        pairs.append((share, a["name"], b["name"]))
    pairs.sort(key=lambda p: -p[0])
    for share, a, b in pairs[:15]:
        over = share > args.max_shared
        problems += over
        print("| %s and %s | %d percent | %s |" % (a, b, share, "REWRITE" if over else "OK"))
    if len(pairs) > 15:
        problems += sum(1 for p in pairs[15:] if p[0] > args.max_shared)
        print("%d more pairs with less in common." % (len(pairs) - 15))
    print()
    print("A repeated sign off or a legal line is fine. A repeated observation or question is not.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
