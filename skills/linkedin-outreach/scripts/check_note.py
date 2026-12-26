#!/usr/bin/env python3
"""Count and check LinkedIn drafts before a person sends them. Standard library only.

Usage:
    python scripts/check_note.py drafts.txt
    python scripts/check_note.py drafts.txt --note-limit 300

The file holds one or more drafts. Each starts with a line that names its kind in
square brackets: [note], [first], [followup] or [inmail]. The text comes after it.
The limits are the defaults in SKILL.md. Check what your own account shows.
The script counts and points. It cannot tell whether a line is true or kind.
Exit code 0 means nothing to fix, 1 means at least one FIX, 2 means the file could not be read.
"""
import argparse
import re
import sys

KINDS = {"note": ("Connection note", None), "first": ("First message", 80),
         "followup": ("Follow up", 50), "inmail": ("InMail", 100)}
STOCK = (r"\b(impressive (?:profile|background)|came across your profile|expand my network|great (?:content|work|profile)|"
         r"just checking in|touching base|circle back|pick your brain|hope (?:this|you)|love what you)\b")
PITCH = (r"\b(we help|we offer|our (?:service|product|platform|solution|software)s?|book a (?:call|demo|meeting)|"
         r"schedule a|15 minutes|30 minutes|quick call|calendly|demo)\b")
LINK = r"https?://|www\.|\b[a-z0-9-]+\.(?:com|io|co|net|org)\b"


def stop(message):
    print("Cannot check these drafts. " + message)
    sys.exit(2)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Check LinkedIn drafts.")
    parser.add_argument("drafts")
    parser.add_argument("--note-limit", type=int, default=200, help="characters your account allows in a note (default 200)")
    args = parser.parse_args()
    try:
        with open(args.drafts, encoding="utf-8-sig") as fh:
            text = fh.read().replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError) as err:
        stop("The file could not be read (%s)." % err)
    parts = re.split(r"^\[([A-Za-z]+)\][ \t]*$", text, flags=re.M)
    if len(parts) < 3:
        stop("Start each draft with a line such as [note] or [first].")

    failed = False
    print("| Draft | Characters | Words | Questions | Result | Detail |")
    print("|---|---|---|---|---|---|")
    for i in range(1, len(parts), 2):
        kind = parts[i].lower()
        if kind not in KINDS:
            stop("[%s] is not a kind. Use note, first, followup or inmail." % parts[i])
        name, limit = KINDS[kind]
        # A line break inside a paragraph is only wrapping, so it counts as a space.
        paragraphs = [" ".join(p.split()) for p in re.split(r"\n\s*\n", parts[i + 1]) if p.strip()]
        body = "\n\n".join(paragraphs)
        words, questions = len(body.split()), body.count("?")
        fix, note = [], []
        if not body:
            fix.append("empty")
        if kind == "note" and len(body) > args.note_limit:
            fix.append("%d characters over" % (len(body) - args.note_limit))
        if limit and words > limit:
            fix.append("%d words over" % (words - limit))
        if re.search(r"[\[{<][^\]}>]+[\]}>]", body):
            fix.append("a gap still to fill")
        m = re.search(STOCK, body, re.I)
        if m:
            fix.append('stock phrase "%s"' % m.group(0))
        if re.search(LINK, body, re.I):
            (fix if kind in ("note", "first") else note).append("holds a link")
        m = re.search(PITCH, body, re.I)
        if m:
            (fix if kind == "note" else note).append('pitch wording "%s"' % m.group(0))
        if kind == "first" and questions != 1:
            fix.append("needs one question")
        if questions > 1 and kind != "first":
            note.append("more than one question")
        if "!" in body:
            note.append("exclamation mark")
        failed = failed or bool(fix)
        result = "FIX" if fix else "READ" if note else "OK"
        print("| %s | %d | %d | %d | %s | %s |" % (name, len(body), words, questions, result, "; ".join(fix + note)))
    print()
    print("A person checks that the signal is true and sends each message by hand.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
