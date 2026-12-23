#!/usr/bin/env python3
"""Check a cold email draft before it goes to a person for approval. Standard library only.

Usage:
    python scripts/check_email.py draft.txt
    python scripts/check_email.py draft.txt --max-words 75 --followup

Layout of the draft file:
    Subject: your subject        (first line, optional)
    the message
    --                           (optional, a line with two hyphens)
    name, company, postal address and opt out line

Everything under the two hyphen line is the signature and footer. It is not counted
as part of the message. Banned phrases are read from references/banned-phrases.txt.
Exit code 0 means nothing to fix, 1 means at least one problem, 2 means the file could not be read.
"""
import argparse
import re
import sys
from pathlib import Path

PHRASE_FILE = Path(__file__).resolve().parent.parent / "references" / "banned-phrases.txt"
FIRST_PERSON = {"i", "i'm", "i've", "i'd", "i'll", "we", "we're", "we've", "we'd", "we'll", "my", "our", "us", "me"}
SECOND_PERSON = {"you", "your", "you're", "you've", "you'd", "you'll", "yours"}
GREETING = re.compile(r"^(hi|hello|hey|dear|good (morning|afternoon))\b", re.I)


def load_phrases():
    try:
        text = PHRASE_FILE.read_text(encoding="utf-8")
    except OSError:
        return []
    return [l.strip().lower() for l in text.splitlines() if l.strip() and not l.lstrip().startswith("#")]


def words_of(text):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'\u2019]*", text)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Check a cold email draft.")
    parser.add_argument("draft", help="text file with the draft")
    parser.add_argument("--max-words", type=int, default=60, help="longest body allowed (default 60)")
    parser.add_argument("--min-words", type=int, default=20, help="shortest sensible body (default 20)")
    parser.add_argument("--followup", action="store_true", help="a later email in the thread, so one link and a Re subject are fine")
    args = parser.parse_args()

    try:
        text = Path(args.draft).read_text(encoding="utf-8-sig")
    except OSError as err:
        print("Cannot check this draft. The file could not be opened (%s)." % err.strerror)
        return 2
    lines = text.replace("\r\n", "\n").split("\n")
    subject = None
    if lines and lines[0].lower().startswith("subject:"):
        subject = lines[0].split(":", 1)[1].strip()
        lines = lines[1:]
    else:
        # A short first line, a blank line and then a greeting is read as a subject.
        rest = [l.strip() for l in lines[1:] if l.strip()]
        first = lines[0].strip() if lines else ""
        if (first and len(lines) > 2 and not lines[1].strip() and len(words_of(first)) <= 8
                and rest and GREETING.match(rest[0]) and not GREETING.match(first)):
            subject = first
            lines = lines[1:]
    footer = ""
    for number, line in enumerate(lines):
        if line.strip() == "--":
            footer = "\n".join(lines[number + 1:]).strip()
            lines = lines[:number]
            break
    body = "\n".join(lines).strip()
    if not body:
        print("Cannot check this draft. The body is empty.")
        return 2

    rows = []

    def add(check, result, detail):
        rows.append((check, result, detail))

    # Subject line
    if subject is None:
        add("Subject line", "NOTE", "No Subject line in the file, so it was not checked")
    else:
        count = len(words_of(subject))
        add("Subject length", "OK" if 2 <= count <= 5 else "FIX", "%d words, aim for 2 to 5" % count)
        add("Subject case", "OK" if subject == subject.lower() else "FIX",
            "lowercase" if subject == subject.lower() else "Write it in lowercase like a note to a colleague")
        marks = sorted(set(re.findall(r"[!?:;,.]", subject)))
        fake = re.match(r"^(re|fwd?)\s*:", subject, re.I) and not args.followup
        if fake:
            add("Subject honesty", "FIX", "Re or Fwd on a first email is a fake thread")
        elif marks and not (args.followup and marks == [":"]):
            add("Subject punctuation", "FIX", "Remove " + " ".join(marks))
        else:
            add("Subject punctuation", "OK", "none")

    # Length
    count = len(words_of(body))
    if count > args.max_words:
        add("Body length", "FIX", "%d words, the limit is %d" % (count, args.max_words))
    elif count < args.min_words:
        add("Body length", "NOTE", "%d words, which may be too thin to say anything specific" % count)
    else:
        add("Body length", "OK", "%d words" % count)

    # Banned phrases
    flat = re.sub(r"\s+", " ", body.lower().replace("\u2019", "'"))
    hits = [p for p in load_phrases() if re.search(r"(?<![a-z])" + re.escape(p) + r"(?![a-z])", flat)]
    add("Banned phrases", "FIX" if hits else "OK", ", ".join(hits) if hits else "none found")

    # Placeholders
    slot = r"\{\{[^}]*\}\}|\{[A-Za-z_ ]+\}|\[[A-Za-z_ ]+\]|<[A-Za-z_ ]+>|%[A-Z_]+%|\bFNAME\b"
    slots = re.findall(slot, body)
    add("Unfilled placeholders", "FIX" if slots else "OK", ", ".join(slots) if slots else "none")
    footer_slots = re.findall(slot, footer)
    if footer_slots:
        add("Footer to fill in", "NOTE", "Fill before sending: " + ", ".join(footer_slots))

    # Links
    links = len(re.findall(r"https?://|www\.", body, re.I))
    limit = 1 if args.followup else 0
    if links > limit + 1 or (links > 1):
        add("Links", "FIX", "%d links, keep it to %d" % (links, max(limit, 1)))
    elif links > limit:
        add("Links", "NOTE", "A first email lands better with no link")
    else:
        add("Links", "OK", "%d" % links)

    # One ask
    asks = body.count("?")
    if asks == 0:
        add("One clear ask", "FIX", "No question, so there is nothing easy to reply to")
    elif asks > 2:
        add("One clear ask", "NOTE", "%d questions, one is easier to answer" % asks)
    else:
        add("One clear ask", "OK", "%d question%s" % (asks, "" if asks == 1 else "s"))

    # Tone and format
    shout = body.count("!")
    add("Exclamation marks", "FIX" if shout else "OK", "%d" % shout)
    fmt = []
    if re.search(r"^\s*([-*\u2022]|\d+[.)])\s+\S", body, re.M):
        fmt.append("bullets or a numbered list")
    if "**" in body or re.search(r"^#+ ", body, re.M):
        fmt.append("markdown")
    if "\u2014" in body or "\u2013" in body or " -- " in body:
        fmt.append("long dashes")
    add("Plain text", "FIX" if fmt else "OK", ", ".join(fmt) if fmt else "plain")
    loud = [w for w in re.findall(r"\b[A-Z]{5,}\b", body)]
    if loud:
        add("Capital letters", "NOTE", "Words in capitals: " + ", ".join(sorted(set(loud))))

    # Who the email is about
    lower = [w.lower().replace("\u2019", "'") for w in words_of(body)]
    me = sum(1 for w in lower if w in FIRST_PERSON)
    you = sum(1 for w in lower if w in SECOND_PERSON)
    add("About them", "OK" if you >= me else "NOTE", "you and your %d, I and we %d" % (you, me))
    body_lines = [l.strip() for l in body.split("\n") if l.strip()]
    opening = body_lines[0]
    if GREETING.match(opening) and len(words_of(opening)) <= 4 and len(body_lines) > 1:
        opening = body_lines[1]
    first = (words_of(opening) or [""])[0].lower().replace("\u2019", "'")
    if first in FIRST_PERSON:
        add("Opening line", "NOTE", "It opens with the sender. Open with what you noticed about them")
    else:
        add("Opening line", "OK", "Opens with them")

    if subject is not None:
        print('Subject  "%s"' % subject)
    print("Body     %d words" % count)
    if footer:
        print("Footer   %d lines, not counted" % len([l for l in footer.split("\n") if l.strip()]))
    print()
    print("| Check | Result | Detail |")
    print("|---|---|---|")
    for check, result, detail in rows:
        print("| %s | %s | %s |" % (check, result, detail))
    fixes = sum(1 for r in rows if r[1] == "FIX")
    notes = sum(1 for r in rows if r[1] == "NOTE")
    print()
    if fixes:
        print("Result: FIX %d problem%s before approval. %d to consider." % (fixes, "" if fixes == 1 else "s", notes))
        return 1
    print("Result: PASS. %d to consider. A person still reads and approves it before it is sent." % notes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
