#!/usr/bin/env python3
"""Check a proposal draft before a person reads it for approval. Standard library only.

Usage:
    python scripts/check_proposal.py proposal.md
    python scripts/check_proposal.py proposal.md --max-words 1200

Reads a Markdown or plain text draft that follows references/proposal-template.md. It
counts and points at suspect lines. It cannot tell whether a figure is true, whether
the scope is right or whether the buyer would agree.
Exit code 0 means nothing to fix, 1 means at least one problem, 2 means the file could not be read.
"""
import argparse
import re
import sys
from pathlib import Path

PARTS = [
    ("Summary", r"\bsummary\b"), ("Evidence", r"\b(evidence|found|findings)\b"),
    ("Scope", r"\bscope\b"), ("Options", r"\b(options?|pricing|investment)\b"),
    ("Risks and assumptions", r"\b(risks?|assumptions?)\b"), ("Terms", r"\bterms\b"),
    ("Next step", r"\bnext steps?\b"),
]
PROMISE = r"\b(guarantee\w*|will (?:double|triple|increase|boost|rank|grow)|ensure\w*|100 percent|no risk|risk[- ]free|number one|#1)\b"
OPEN_ENDED = r"\b(unlimited|as needed|as required|ongoing support|etc|and more|various|all necessary|whatever|ad hoc|and so on)\b"
FILLER = (r"\b(leverage|utili[sz]e|synerg\w+|cutting[- ]edge|world[- ]class|best[- ]in[- ]class|robust|seamless\w*|holistic|"
          r"bespoke|tailored solutions?|passionate|we are delighted|we are excited|thank you for the opportunity)\b")
MONTH = r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
DATE = r"\b\d{1,2}(?:st|nd|rd|th)? " + MONTH + r"\b|\b" + MONTH + r" \d{1,2}\b|\b\d{4}-\d{2}-\d{2}\b|\b(?:mon|tues|wednes|thurs|fri)day\b"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Check a proposal draft.")
    parser.add_argument("proposal", help="Markdown or text file")
    parser.add_argument("--max-words", type=int, default=1200, help="longest sensible proposal (default 1200, about three pages)")
    args = parser.parse_args()
    try:
        text = Path(args.proposal).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError):
        print("Cannot check this proposal. The file could not be read as text.")
        return 2
    lines = text.split("\n")
    if not text.strip():
        print("Cannot check this proposal. The file is empty.")
        return 2

    rows = []

    def add(check, result, detail):
        rows.append((check, result, detail))

    def hits(pattern):
        found = []
        for n, line in enumerate(lines, 1):
            for m in re.finditer(pattern, line, re.I):
                if pattern is PROMISE and re.search(r"\b(not|never|no|cannot|n't)\s+(?:\w+\s+)?$", line[:m.start()], re.I):
                    continue  # "we do not guarantee" is the wording we want
                found.append('line %d "%s"' % (n, m.group(0)))
        return found

    def show(found, limit=6):
        more = len(found) - limit
        return ", ".join(found[:limit]) + (" and %d more" % more if more > 0 else "")

    # Sections, taken from the headings
    sections, current = {}, None
    for n, line in enumerate(lines, 1):
        head = re.match(r"^#{1,6}\s+(.*)$", line)
        if head:
            current = None
            for name, pattern in PARTS:
                if name not in sections and re.search(pattern, head.group(1), re.I):
                    sections[name] = []
                    current = name
                    break
        elif current:
            sections[current].append((n, line))
    missing = [name for name, _ in PARTS if name not in sections]
    add("Seven parts", "FIX" if missing else "OK", "missing " + ", ".join(missing) if missing else "all there")

    words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\u2019,.]*", text))
    add("Length", "OK" if words <= args.max_words else "NOTE", "%d words, aim for %d or fewer" % (words, args.max_words))

    slots = hits(r"\[[A-Za-z][^\]\n]*\](?!\()|\bTBC\b|\bTBD\b|\bXXX+\b|lorem ipsum|\{\{[^}]*\}\}")
    add("Unfilled slots", "FIX" if slots else "OK", show(slots) if slots else "none")
    found = hits(PROMISE)
    add("Promise wording", "FIX" if found else "OK", show(found) if found else "none found")
    found = hits(OPEN_ENDED)
    add("Open ended scope", "FIX" if found else "OK", show(found) if found else "none found")
    found = hits(FILLER)
    add("Filler wording", "NOTE" if found else "OK", show(found) if found else "none found")

    out = re.search(r"\b(not included|out of scope|excluded|exclusions|does not include)\b", text, re.I)
    add("Out of scope list", "OK" if out else "FIX", "found" if out else "nothing says what is left out")
    need = re.search(r"\b(need from you|your side|you provide|client responsibilities)\b", text, re.I)
    add("What you need from them", "OK" if need else "FIX", "found" if need else "not stated")

    options = []
    for n, line in sections.get("Options", []):
        if line.lstrip().startswith("|") and not re.match(r"^\s*\|[\s|:-]+\|\s*$", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            options.append((n, cells))
    if options:
        body = options[1:]
        priced = [c for _, c in body if any(re.search(r"\d[\d,.]{2,}", x) for x in c[1:])]
        add("Options", "OK" if len(body) == 3 else "NOTE", "%d in the table, three is the default" % len(body))
        add("Every option priced", "OK" if len(priced) == len(body) else "FIX", "%d of %d hold a figure" % (len(priced), len(body)))
    elif "Options" in sections:
        add("Options", "NOTE", "no table found, so options were not counted")
    advice = re.search(r"\brecommend(?:ed)?\b", " ".join(l for _, l in sections.get("Options", [])), re.I)
    add("One is recommended", "OK" if advice else "FIX", "found" if advice else "the options section recommends none")

    pay = [(n, l) for n, l in enumerate(lines, 1) if re.search(r"\b(payment|deposit|invoice)", l, re.I)]
    for n, line in pay:
        shares = [int(x) for x in re.findall(r"\b(\d{1,3}) ?(?:%|percent)", line)]
        if len(shares) > 1:
            add("Payment shares", "OK" if sum(shares) == 100 else "FIX", "line %d adds up to %d percent" % (n, sum(shares)))
    signs = sorted(set(re.findall(r"[$\u00a3\u20ac]|\b(?:USD|GBP|EUR|CAD|AUD|dollars|pounds|euros)\b", text)))
    if not signs:
        add("Currency", "FIX", "no currency is named")
    else:
        add("Currency", "OK" if len(signs) == 1 else "NOTE", "found " + ", ".join({"\u00a3": "pound sign", "\u20ac": "euro sign", "$": "dollar sign"}.get(s, s) for s in signs))
    valid = [l for l in lines if re.search(r"\bvalid (?:until|for|to)\b", l, re.I)]
    add("Valid until", "OK" if valid else "FIX", "found" if valid else "the quote has no end date")
    step = " ".join(l for _, l in sections.get("Next step", []))
    if "Next step" in sections:
        dated = re.search(DATE, step, re.I)
        add("Next step has a date", "OK" if dated else "FIX", dated.group(0) if dated else "no day or date in the next step")

    summary = " ".join(l for _, l in sections.get("Summary", []))
    if summary:
        low = re.findall(r"[a-z']+", summary.lower())
        you = sum(w in ("you", "your", "yours") for w in low)
        we = sum(w in ("we", "our", "us", "i", "my") for w in low)
        add("Summary is about them", "OK" if you >= we else "NOTE", "you and your %d, we and our %d" % (you, we))
        add("Summary holds a number", "OK" if re.search(r"\d", summary) else "NOTE", "found" if re.search(r"\d", summary) else "no figure from the buyer")

    print("| Check | Result | Detail |")
    print("|---|---|---|")
    for row in rows:
        print("| %s | %s | %s |" % row)
    fixes = sum(r[1] == "FIX" for r in rows)
    notes = sum(r[1] == "NOTE" for r in rows)
    print()
    figures = [n for n, l in enumerate(lines, 1) if re.search(r"\d[\d,.]*", re.sub(r"^#+.*", "", l))]
    print("Lines that hold a figure, each needs a source: %s." % ", ".join(map(str, figures)))
    if fixes:
        print("Result: FIX %d problem%s. %d to consider." % (fixes, "" if fixes == 1 else "s", notes))
        return 1
    print("Result: PASS. %d to consider. A person still reads and approves it before it is sent." % notes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
