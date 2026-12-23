#!/usr/bin/env python3
"""Check each skill description against the phrases people type. Standard library only.

Run from anywhere:
    python scripts/check_triggers.py
    python scripts/check_triggers.py --show "write a cold email to a dentist"

Every skill keeps five phrases that should load it and three that should not in
skills/<name>/evals/triggers.json. This is a word overlap check, not Claude. It
scores each phrase against every description and fails when the wrong skill
comes first. It catches a description that lacks the words people use, and two
descriptions that fight over the same words. Exit code 0 means every phrase held.
"""
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STOP = set("""a an the and or of to for in on at by with from my our your their this that these those is are
was were be been it its i we you they me us do does did can could should would how what which who why when
where there here have has had not no so if then than as into about after before out up over under any some
more most all get got let make need want give tell help please just also too very will am them he she his
her one two three said say says use asked ask""".split())


def stem(word):
    w = word
    if len(w) > 4 and w.endswith("ies"):
        w = w[:-3] + "y"
    elif len(w) > 4 and re.search(r"(s|x|z|ch|sh)es$", w):
        w = w[:-2]
    elif len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        w = w[:-1]
    for suffix in ("ing", "ed"):
        if w.endswith(suffix) and len(w) - len(suffix) >= 3:
            w = w[: -len(suffix)]
            if len(w) > 3 and w[-1] == w[-2] and w[-1] not in "ls":
                w = w[:-1]
            break
    if len(w) > 4 and w.endswith("e"):
        w = w[:-1]
    return w


def tokens(text):
    return [stem(w) for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


def load():
    skills = {}
    for folder in sorted((ROOT / "skills").iterdir()):
        page = folder / "SKILL.md"
        if not page.is_file():
            continue
        match = re.search(r"^description:\s*(.+)$", page.read_text(encoding="utf-8"), re.M)
        if not match:
            continue
        words = tokens(match.group(1))
        skills[folder.name] = {
            "words": set(words),
            "pairs": set(zip(words, words[1:])),
            "name": set(tokens(folder.name.replace("-", " "))),
        }
    return skills


def weights(skills):
    count = len(skills)
    seen = {}
    for s in skills.values():
        for w in s["words"] | s["name"]:
            seen[w] = seen.get(w, 0) + 1
    return {w: math.log((count + 1) / (n + 0.5)) for w, n in seen.items()}


def rank(phrase, skills, idf):
    words = tokens(phrase)
    pairs = set(zip(words, words[1:]))
    out = []
    for name, s in skills.items():
        score, strong = 0.0, 0
        for w in set(words):
            if w in s["words"] or w in s["name"]:
                score += idf.get(w, 0) * (1.5 if w in s["name"] else 1.0)
                if idf.get(w, 0) >= 1.0:
                    strong += 1
        score += 1.0 * len(pairs & s["pairs"])
        out.append((round(score, 2), strong, name))
    out.sort(key=lambda r: (-r[0], r[2]))
    return out


def main():
    skills = load()
    idf = weights(skills)
    if len(sys.argv) == 3 and sys.argv[1] == "--show":
        for score, strong, name in rank(sys.argv[2], skills, idf)[:5]:
            print("%6.2f  %d strong  %s" % (score, strong, name))
        return 0

    checked, problems, notes = 0, [], []
    for name in skills:
        path = ROOT / "skills" / name / "evals" / "triggers.json"
        if not path.is_file():
            problems.append("%s has no evals/triggers.json" % name)
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if len(data.get("should_trigger", [])) < 5 or len(data.get("should_not_trigger", [])) < 3:
            problems.append("%s needs five phrases that should load it and three that should not" % name)
        for phrase in data.get("should_trigger", []):
            checked += 1
            top = rank(phrase, skills, idf)
            tied = len(top) > 1 and top[0][0] == top[1][0]
            if top[0][2] != name or tied or top[0][0] == 0:
                problems.append('"%s" should load %s but %s came first' % (phrase, name, top[0][2]))
        for item in data.get("should_not_trigger", []):
            checked += 1
            phrase, owner = item["phrase"], item.get("belongs_to", "none")
            top = rank(phrase, skills, idf)
            mine = next(r for r in top if r[2] == name)
            if owner == "none":
                if mine[1] >= 2:
                    problems.append('"%s" belongs to no skill here but matches %s strongly' % (phrase, name))
                continue
            if owner not in skills:
                problems.append('%s names %s, which is not a skill here' % (name, owner))
            elif top[0][2] == name:
                problems.append('"%s" should not load %s (it belongs to %s)' % (phrase, name, owner))
            elif top[0][2] != owner:
                notes.append('"%s" belongs to %s but %s came first' % (phrase, owner, top[0][2]))

    for line in problems:
        print("FAIL ", line)
    for line in notes:
        print("NOTE ", line)
    print("%d skills, %d phrases, %d failed, %d notes" % (len(skills), checked, len(problems), len(notes)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
